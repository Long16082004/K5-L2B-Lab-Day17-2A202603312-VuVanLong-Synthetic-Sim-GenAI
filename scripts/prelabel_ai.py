"""Gán nhãn sơ bộ (pre-label) cho ảnh trong ai_images/ bằng YOLO (COCO), rồi sửa tay bằng label_ai.py --resume.

    python scripts/prelabel_ai.py               # ghi out/prelabel.xml
    python scripts/label_ai.py --resume out/prelabel.xml

Ánh xạ lớp COCO: person -> person; car, truck -> car; bus -> bus. Bỏ xe máy, xe đạp.
Box do máy sinh có thể sai: phải rà lại từng ảnh, thêm box thiếu, xóa box sai, chỉnh cho sát.
"""
import argparse
from pathlib import Path
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml, write_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402

COCO = {"person": "person", "car": "car", "truck": "car", "bus": "bus"}
TITLE = "Day17-ai-images"

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--model", default="yolo11x.pt", help="trọng số YOLO (mặc định yolo11x.pt)")
parser.add_argument("--conf", type=float, default=0.35, help="ngưỡng tin cậy")
parser.add_argument("--min-size", type=int, default=20, help="bỏ box có cạnh nhỏ hơn số px này")
parser.add_argument("--out", type=Path, default=ROOT / "out/prelabel.xml")
args = parser.parse_args()

from ultralytics import YOLO  # noqa: E402

paths = sorted(p for p in (ROOT / "ai_images").iterdir()
               if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"))
if not paths:
    sys.exit("Chưa có ảnh nào trong ai_images/")

model = YOLO(args.model)
sizes, found = {}, {}
for path in paths:
    with Image.open(path) as image:
        w, h = image.size
    sizes[path.name] = (w, h)
    result = model.predict(str(path), conf=args.conf, verbose=False)[0]
    boxes = []
    for (x1, y1, x2, y2), cls in zip(result.boxes.xyxy.tolist(), result.boxes.cls.tolist()):
        label = COCO.get(model.names[int(cls)])
        if not label:
            continue
        x1, y1, x2, y2 = max(0.0, x1), max(0.0, y1), min(float(w), x2), min(float(h), y2)
        if x2 - x1 < args.min_size or y2 - y1 < args.min_size:
            continue
        # Nắp capo / taplo của chính xe đang quay: rộng, nằm sát mép dưới -> bỏ.
        if label == "car" and y2 > 0.9 * h and x2 - x1 > 0.4 * w:
            continue
        truncated = x1 <= 1 or y1 <= 1 or x2 >= w - 1 or y2 >= h - 1
        boxes.append({"label": label, "bounds": [round(v, 2) for v in (x1, y1, x2, y2)], "occluded": "0",
                      "attributes": {"truncated": "true" if truncated else "false", "source": "auto"}})
    found[path.name] = boxes
    counts = {c: sum(b["label"] == c for b in boxes) for c in ROAD}
    print(path.name, counts)

args.out.parent.mkdir(exist_ok=True)
write_xml(args.out, TITLE, sizes, found)
parse_xml(args.out, TITLE, sizes, ROAD)  # kiểm tra file mở lại được bằng label_ai.py
print(f"Tổng {sum(map(len, found.values()))} box -> {args.out}")
