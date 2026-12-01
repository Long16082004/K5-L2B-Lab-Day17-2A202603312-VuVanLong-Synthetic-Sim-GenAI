# Ảnh sinh bằng AI

- **Model / công cụ:** Google Gemini trên web (gemini.google.com, gói Plus, chế độ chọn model **Auto**), tạo ảnh từ văn bản ngay trong khung chat. Giao diện không hiển thị tên model tạo ảnh. Ảnh gốc ra 2752×1536, đúng cỡ ảnh 2K tỉ lệ 16:9 của **Nano Banana Pro (Gemini 3 Pro Image)**, nên nhiều khả năng đây là model đã dùng (suy luận, chưa xác nhận được). Ảnh gốc là RGBA, đã thu nhỏ còn 1376×768 RGB để gán nhãn và giảm dung lượng repo.
- **Prompt:** toàn bộ 25 prompt nằm trong [`ai_prompts.md`](ai_prompts.md), mỗi ảnh một prompt riêng. Tóm tắt ở mục *Prompt đã dùng* bên dưới.
- **Số ảnh sinh ra:** 28          **Số ảnh giữ lại:** 25 (5 nhóm × 5 ảnh, `g1_01` … `g5_05`). Bỏ 3 ảnh vì lỗi hình học: hai ô tô đè lên nhau, thân xe dính vào nhau, nhìn không ra ranh giới giữa hai xe. Sinh lại bằng cùng prompt thì được ảnh dùng được. Mỗi ảnh được giữ lại đều có prompt riêng trong [`ai_prompts.md`](ai_prompts.md).
- **Gán nhãn:** 302 box trong [`../ai_images/boxes.xml`](../ai_images/boxes.xml), gồm 192 `person`, 89 `car` và 21 `bus`. Cách làm và quy ước xem mục *Gán nhãn*.

## Prompt đã dùng

Mọi prompt đều mở đầu bằng cùng một đoạn để giữ góc nhìn camera trên xe:

```
Photorealistic dashcam photo taken from inside a car, camera behind the windshield at driver eye level, looking straight ahead, wide 16:9 frame.
```

Sau đoạn mở đầu, mỗi ảnh tả một bối cảnh khác nhau. Mình đổi thành phố, giờ trong ngày, loại xe buýt và vị trí người để 5 ảnh trong cùng nhóm không giống nhau. Prompt được viết dài hơn prompt gợi ý trong `SCENARIO.md`, vì prompt ngắn thường ra ảnh nhìn từ trên cao hoặc góc chụp tự do, không giống ảnh dashcam.

| Nhóm | Kịch bản | Nội dung prompt thay đổi qua 5 ảnh |
|---|---|---|
| G1 | Trẻ em xuất hiện từ sau xe buýt đang đỗ | Xe buýt thành phố, xe đưa đón học sinh, xe buýt xanh ở điểm dừng, minibus trước cổng trường, xe khách đỗ lề trái. Trẻ bước ra từ đầu hoặc đuôi xe, có lúc bị che một nửa |
| G2 | Đêm mưa, người băng qua đường | Hà Nội và TP.HCM, mưa to, áo mưa, ô, kính đọng nước, cần gạt nước, người băng qua giữa hai xe đỗ hoặc trước xe buýt |
| G3 | Ngõ hẹp ban ngày, nhiều người và xe đỗ | Phố cổ Hà Nội, ngõ Sài Gòn, ngõ chợ, ngõ Đà Nẵng. Ô tô đỗ một bên, xe tải dỡ hàng, người đi bộ, trẻ con chơi trước cửa |
| G4 | Sương mù hoặc ngược sáng | Sương mù trên cao tốc, đường núi Sa Pa và đường quê miền Tây. Ngược sáng lúc hoàng hôn và bình minh |
| G5 | Giờ tan tầm đông đúc | Đại lộ TP.HCM, ngã tư Hà Nội, trước bến xe khách, khu văn phòng, đèn đỏ ở Đà Nẵng |

## Nhận xét theo nhóm

| Nhóm | person | car | bus | Số box bị che | Nhận xét |
|---|---:|---:|---:|---:|---|
| G1 | 37 | 4 | 5 | 17 | Đúng bối cảnh Việt Nam: khăn quàng đỏ, đồng phục, cổng trường, xe đưa đón học sinh. Nhưng chỉ g1_02 và g1_03 thật sự có trẻ đi ra từ sau xe. Ở g1_01, g1_04 và g1_05, trẻ đứng hẳn bên cạnh hoặc phía trước xe buýt nên nhìn thấy toàn thân, tức là chưa tạo được tình huống "bị che rồi bất ngờ xuất hiện" mà nhóm này cần. Riêng g1_03, mặt người lớn bị model tự làm mờ. |
| G2 | 20 | 18 | 2 | 1 | Nhóm làm tốt nhất: thấy rõ hạt mưa, mặt đường ướt phản chiếu đèn, giọt nước trên kính, cần gạt nước. Đây đúng là phần ảnh CARLA không làm được. Người đi bộ lại sáng và rõ hơn thực tế (g2_01, g2_04), trong khi đêm mưa thật thì người mặc áo mưa tối màu rất khó thấy. Riêng g2_03 thì tối và nhiễu, gần với thực tế nhất. |
| G3 | 42 | 10 | 0 | 16 | Ngõ phố Hà Nội trông thật: nhà ống, dây điện chằng chịt, quán vỉa hè, người đội nón lá, gánh hàng rong. Nhiều người đứng chồng lên nhau nên tỉ lệ bị che cao. Xe máy đỗ dày đặc nhưng không thuộc lớp nào nên không gán nhãn. |
| G4 | 21 | 12 | 4 | 8 | Sương mù đẹp, xa thì mờ dần một cách tự nhiên, đèn pha xe tạo quầng sáng. Ảnh ngược sáng (g4_03, g4_05) lại vẫn phơi sáng khá đều, trong khi camera thật sẽ bị cháy sáng và người gần như thành bóng đen. |
| G5 | 72 | 45 | 10 | 48 | Rất đông, đúng cảnh giờ tan tầm, có nhiều xe buýt cùng lúc (riêng g5_03 có 5 xe). Mỗi ảnh có 17–32 box, chiếm khoảng 40% tổng số nhãn. Vì xe máy rất nhiều mà không được gán, mô hình học từ bộ này sẽ thấy nhiều vật thể cỡ người nhưng không có nhãn. |

## Lỗi thường gặp ở ảnh AI

1. **Logo Gemini ✦** ở góc dưới bên phải của cả 25 ảnh. Nếu đem ảnh đi train, mô hình có thể học luôn chi tiết này. Nên cắt bỏ hoặc che đi trước khi dùng.
2. **Dấu thời gian giả** do model tự vẽ vào ảnh, ví dụ `2024/10/27 23:15:45` ở g2_01, `2023/11/15 21:45:30` ở g2_04, và giờ `17:30`–`18:45` ở g5_01–g5_05. Các con số này không có ý nghĩa gì.
3. **Chữ sai hoặc vô nghĩa** trên xe và biển hiệu, ví dụ "CHỦ ĐỀ BẢN DÂN VĂN" trên xe van ở g4_02, "HÀNÔI" viết dính ở g5_04, và dòng chữ "Coach" khó đọc trên xe khách ở g1_05. Ngoài ra có chi tiết không đúng với Việt Nam: đèn tín hiệu cho người đi bộ hiện chữ **"WALK"** (g5_04), trong khi đèn ở Việt Nam dùng hình người.
4. **Không làm đúng tình huống được yêu cầu.** Ở G1, model hay vẽ trẻ đứng hẳn ra ngoài và nhìn thấy toàn thân, thay vì bị xe buýt che một phần, kể cả khi prompt đã ghi rõ "half of the body still hidden". Tình huống nguy hiểm nhất (trẻ còn bị che) lại là thứ khó sinh nhất.
5. **Thiên về ánh sáng "đẹp".** Nhiều ảnh chụp lúc hoàng hôn hoặc nắng vàng (g1_05, g4_03, g4_05, g5_01, g5_04, g5_05), màu sắc giống ảnh quảng cáo hơn ảnh dashcam thật vốn bị nhiễu, mờ chuyển động và cháy sáng.
6. **Mỗi ảnh một xe khác nhau.** Phần nắp capo và taplo đổi màu, đổi hình dạng giữa các ảnh, nên bộ ảnh không giống được quay từ cùng một xe.
7. **Model tự làm mờ mặt người** (người lớn ở g1_03). Chi tiết này không có trong ảnh dashcam thật.
8. **Xe đè lên nhau.** Đây là lý do bỏ 3 trên 28 ảnh: hai ô tô dính vào nhau thành một khối. Ảnh lỗi kiểu này không gán nhãn được, vì không biết phải vẽ một box hay hai box. Tương tự lỗi xe xuyên qua cây và cột trong lô CARLA.

## Gán nhãn

- **Lớp:**
  - `person`: người đi bộ và người đang lái xe máy hay xe đạp. Bản thân xe máy, xe đạp không gán. Người ngồi trong ô tô hay xe buýt cũng không gán.
  - `car`: ô tô con, taxi, xe tải nhỏ, xe van (Ford Transit, Toyota Hiace).
  - `bus`: xe buýt và xe khách lớn.
- **Thuộc tính:**
  - `occluded`: tick khi vật bị vật khác che từ khoảng 1/5 trở lên. Có 90 box như vậy.
  - `truncated`: tick khi vật bị mép ảnh cắt. Có 17 box như vậy.
  - Không gán vật quá nhỏ, ví dụ người ở xa chỉ cao khoảng 20 px hoặc thấp hơn.
- **Cách làm:** trước hết gán nhãn sơ bộ bằng YOLO11x (COCO, `scripts/prelabel_ai.py`, ngưỡng tin cậy 0.35, đổi `truck` thành `car`) để có khoảng 245 box. Sau đó mở bằng `scripts/label_ai.py --resume` và **rà lại tay toàn bộ 25 ảnh**:
  - Xóa box sai: tài xế ngồi trong xe buýt bị nhận là `person`, box ôm cả gương chiếu hậu, box bị trùng.
  - Thêm những người và xe bị YOLO bỏ sót, nhất là khi đứng sau người khác hoặc chìm trong sương.
  - Chỉnh lại các box cho sát.
  - Tick `occluded`, vì YOLO không tự đánh dấu thuộc tính này.

  Trong file cuối, 122 box có `source = fixed` (vẽ mới hoặc đã chỉnh). 180 box có `source = auto`, nghĩa là YOLO vẽ đã đúng nên chỉ cần xem lại, không phải sửa.
- **Khó khăn:** đếm người trong đám đông ở G3 và G5, và xác định ranh giới các xe chồng lên nhau ở G5. Lúc gán cũng phát hiện YOLO gom nhiều người đứng sát nhau vào một box.

## So với ảnh CARLA

| | Ảnh AI hơn | Ảnh AI kém |
|---|---|---|
| Bối cảnh | Nhìn ra ngay là Việt Nam: xe máy, nón lá, biển hiệu tiếng Việt, nhà ống, đồng phục học sinh. CARLA chỉ có thị trấn kiểu Mỹ. | Chữ trên biển hiệu và xe hay sai, có chi tiết không đúng với Việt Nam (đèn "WALK"). |
| Thời tiết, ánh sáng | Mưa, sương và ngược sáng nhìn thấy rõ. Ở lô CARLA, mưa gần như không thấy và đa số ảnh vẫn sáng. | Ánh sáng quá "đẹp", ít nhiễu và ít bị cháy sáng hơn camera thật. |
| Mật độ, đa dạng | Đông người và xe đúng như yêu cầu, người và xe khác nhau trong từng ảnh. CARLA thì vắng, lặp lại cùng một chiếc bus và cùng một người. | Mỗi ảnh là một cảnh độc lập, không có chuỗi khung hình liên tiếp, nên không theo dõi được chuyển động của người. |
| Nhãn | | **Không có nhãn sẵn.** Phải gán 302 box bằng tay (có YOLO hỗ trợ). CARLA xuất sẵn bbox và độ hiển thị (visibility) chính xác cho từng vật. |
| Kiểm soát | | Không điều khiển được chính xác: không đặt được khoảng cách 10 m, không bắt được trẻ phải bị che một nửa, sinh lại thì ra ảnh khác. CARLA cho chỉnh số liệu và chạy lại y hệt. |
| Độ tin cậy | | Không có gì đảm bảo ảnh đúng vật lý. Ảnh còn dính logo và dấu thời gian giả, phải lọc trước khi dùng. |

**Kết luận:** nên dùng ảnh AI để bù cho phần CARLA còn thiếu, tức bối cảnh Việt Nam, thời tiết xấu và cảnh đông người, chứ không thay được CARLA. Với các tình huống cần nhãn chính xác hoặc cần đặt đúng vị trí (trẻ bị xe buýt che, khoảng cách đến xe), vẫn nên dùng mô phỏng. Ảnh AI phải được rà nhãn kỹ và bỏ logo, dấu thời gian trước khi train.
