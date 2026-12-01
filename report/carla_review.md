# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt Rosa nằm ngang đường, cách xe khoảng 10 m, một người đi bộ băng ngang ngay trước đầu xe buýt, nhìn thấy toàn thân. Phần này đúng với S-01. Tuy vậy trời không ra "đêm mưa": cảnh được chiếu sáng đều như có đèn pha, không thấy hạt mưa, không có vũng nước, mặt đường chỉ hơi bóng ở góc trái dưới. Đường hoàn toàn trống: không có xe con phía trước như kịch bản yêu cầu, và quanh xe buýt không thấy xe hay người nào khác, nên cảnh vắng hơn nhiều so với một con đường thật. Người đi bộ và xe buýt gần như không có bóng đổ, nhìn như được dán vào cảnh.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và box `person` #3 (vis 1,00) bao sát vật. Mask xe buýt phủ kín thân xe và bánh; box bus rộng sang phải tới gương chiếu hậu, như vậy vẫn đúng. Trong `objects.json` có 11 `car` và 3 `person` có `bbox = null`, visibility 0 (bị xe buýt che hết hoặc nằm ngoài khung hình). Các đối tượng này nên lọc bỏ khi xuất nhãn huấn luyện. Không thấy vật nào nhìn được mà thiếu nhãn. Giữ ảnh này làm mẫu "người lộ rõ trước xe buýt" nhưng không giữ được làm mẫu "đêm mưa".
- Cần cải thiện kịch bản: Tăng mưa từ 42 lên khoảng 80 và bật độ ướt hoặc vũng nước trên đường (`wetness` và `precipitation_deposits` khoảng 70) để mưa thực sự hiện ra trong ảnh. Hạ góc mặt trời từ −8° xuống khoảng −20° để ra đêm thật. Đặt xe con và vài người đi bộ trong vùng camera nhìn thấy (làn đối diện, vỉa hè hai bên), không để phần lớn xe nằm sau xe buýt. Thêm frame có người ló ra một phần từ sau đuôi xe buýt để tạo ca che khuất.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Xe buýt đậu rất gần (khoảng 7–8 m), chiếm gần hết nửa trái ảnh. Người đi bộ đứng sát bánh trước bên phải, đúng tinh thần S-01. Mặt đường có phản chiếu đèn đường nên trông ướt, nhưng không thấy hạt mưa. Lỗi rõ nhất: một cây thông mọc xuyên qua thân xe buýt, gốc cây nằm ngay dưới gầm xe, cành đè lên nóc. Đây là lỗi va chạm hình học, ngoài đời không thể xảy ra. Bên phải là tường đá, không có xe hay người nào khác.
- Nhận xét nhãn: Box `person` #3 (vis 1,00) sát. Mask `bus` #1 (vis 0,94) bị khoét đúng chỗ cành cây che, như vậy là chính xác, nhưng box bus vẫn bao cả vùng cây. Trong file có 29 `car` và 10 `person` với `bbox = null`, cần lọc bỏ. Nên loại ảnh này khỏi tập huấn luyện vì cây xuyên xe sẽ dạy model một hình dạng xe buýt sai.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi đặt xe buýt: bỏ điểm spawn nếu bounding box xe giao với cây, cột hoặc tường. Dời xe buýt ra giữa làn đường, cách lề ít nhất 2 m.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng có đèn đường và đèn giao thông đỏ. Xe buýt nằm ngang, người đi bộ băng qua ngay trước thân xe, nhìn thấy trọn người, đúng bố cục S-01. Trời chập tối, không thấy mưa, mặt đường chỉ hơi loang sáng. Ngã tư hoàn toàn trống, không có xe con phía trước như kịch bản yêu cầu.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát vật, mask đầy đủ. 5 `car` có `bbox = null` cần lọc. Không thấy vật thiếu nhãn.
- Cần cải thiện kịch bản: Ngã tư là nơi lý tưởng để tạo mật độ: spawn xe chờ đèn đỏ ở các hướng còn lại và vài người đứng trên vạch qua đường. Tăng mưa lên khoảng 80 để thấy được vệt mưa dưới ánh đèn đường.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đuôi xe buýt và bánh sau nằm hẳn trên vỉa hè bên trái, đã vượt qua mép lề, thậm chí lùi ra sau hàng cây trồng trên vỉa hè, nên thân cây che một phần đuôi xe. Xe nằm vắt từ vỉa hè ra giữa đường mà thân xe vẫn phẳng; ngoài đời xe khách không đỗ như vậy. Người đi bộ đứng trên vỉa hè cạnh đuôi xe chứ chưa bước xuống lòng đường, nên chưa đúng hành vi "băng qua trước xe buýt". Có một ô tô đỏ ở xa bên phải đang bật đèn, mặt đường phản chiếu đèn và trông ướt. Đây là một trong số ít ảnh có xe con thực sự nhìn thấy được.
- Nhận xét nhãn: Box `car` #16 (vis 1,00) sát xe đỏ. Box `person` #3 (vis 1,00) sát, nhưng nhãn chữ bị đè lên thân xe buýt nên khó đọc trên overlay. Mask `bus` #1 (vis 0,93) bị cắt đúng phần thân cây che. 23 `car` và 11 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Dời xe buýt sang phải khoảng 2–3 m để cả đuôi xe nằm trong lòng đường, cách mép lề ít nhất 0,5 m. Nếu cần che khuất thì dùng chính xe buýt, không để cây chen vào giữa xe và vỉa hè. Cho người đi bộ có quỹ đạo bắt đầu từ vỉa hè và đi hẳn ra giữa làn, rồi chụp nhiều frame dọc quỹ đạo đó. Nên giữ chiếc ô tô ở làn đối diện như ảnh này.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất gần, đuôi xe gần chạm mép trái khung hình (x = 20). Đầu xe gác hẳn lên vỉa hè gạch bên phải trong khi thân xe vẫn nằm phẳng, không nghiêng chút nào. Ngoài đời xe khách không thể đỗ chéo ngang đường mà một đầu gác lên lề như vậy, nên cảnh trông dàn dựng và lệch khỏi S-01 (xe buýt nằm ngang *trên lòng đường*). Người đi bộ đứng giữa đường trước thân xe. Phía sau đầu xe (khoảng x = 700, y = 230) có một vật màu đỏ giống thân xe tải nhưng không có nhãn, cần kiểm tra lại. Không thấy mưa.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. `car` #4 có vis 0,01 và box chỉ cao 5 px (77×5), là dải nhìn thấy dưới gầm xe buýt. Nên lọc vì quá nhỏ để học. Nếu vật đỏ phía sau đầu xe đúng là xe thì đang thiếu nhãn. 2 `car` và 7 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Đẩy xe buýt ra xa hơn (12 m) để thấy trọn xe và không bị cắt ở mép ảnh. Khi spawn, kiểm tra cả 4 góc của xe buýt đều nằm trên làn xe chạy (`lane_type = Driving`); nếu có góc nào rơi vào vỉa hè thì bỏ vị trí đó.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư có nhà trắng mái đỏ, mặt đường khá khô, chỉ hơi bóng nước ở phía phải. Người đi bộ băng ngang trước nửa phải xe buýt và có bóng đổ nhẹ, trông thật hơn các ảnh khác. Không có xe con hay người đi bộ khác dù kịch bản yêu cầu mật độ cao.
- Nhận xét nhãn: Box `bus` #1 (vis 0,98) bao cả gương chiếu hậu, sát. Box `person` #3 (vis 1,00) sát. 8 `car` và 2 `person` có `bbox = null` cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Bật `wetness` hoặc `precipitation_deposits` để mặt đường ướt rõ hơn. Spawn thêm xe đỗ dọc lề đường khu dân cư để cảnh bớt trống.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có một ô tô điện màu xanh đen đỗ ở làn đối diện bên trái, đèn trước bật. Mặt đường dưới xe buýt có vệt phản chiếu đèn đỏ. Người đi bộ băng qua trước giữa thân xe. Đây là ảnh gần đúng S-01 nhất ở phần "có xe con". Chưa thấy mưa rơi.
- Nhận xét nhãn: Box `car` #12 (vis 0,94) sát xe xanh. `car` #7 có vis 0,18 và box 82×18, nằm dưới gầm xe buýt: chỉ thấy đèn pha lọt qua khe gầm. Box cao dưới 20 px nên lọc. Box `bus` #1 và `person` #3 sát. 8 `car` và 2 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Giữ ảnh này làm mẫu tốt. Có thể tạo thêm các frame khác trong đó xe #7 ló ra khỏi đuôi xe buýt (vis 0,3–0,6) để có ca xe bị che một phần.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh nằm trong hầm hoặc bãi đỗ xe ngầm: có trần bê tông, cột lớn bên trái và tường gạch men sáng bên phải. Sàn có vũng nước phản chiếu rất rõ, nhưng ở trong nhà thì không thể có mưa. Như vậy sai bối cảnh "đêm mưa ngoài đường" của S-01. Người đi bộ đứng cạnh đuôi xe buýt gần cột.
- Nhận xét nhãn: Box `person` #3 (vis 1,00) sát, nhưng nhãn chữ bị nhãn của `car` #2 đè lên. `car` #2 có vis 0,03, box 38×9, nằm dưới gầm xe, nên lọc. Box `bus` #1 (vis 0,99) sát. 13 `car` và 5 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Loại các điểm spawn trong hầm hoặc có mái che ra khỏi kịch bản mưa: chỉ chọn waypoint ngoài trời trên Town03. Nếu cần cảnh hầm thì tách thành kịch bản riêng.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Khu phố có nhà trắng nhiều cửa sổ. Xe buýt nằm vuông góc với một con đường hẹp nên chiều dài xe gần bằng bề rộng đường: đuôi xe sát vạch bên trái, còn đầu xe chạm mép vỉa hè và gần đụng tường nhà bên phải. Một chiếc xe khách không thể dừng chắn kín cả lòng đường như vậy trong thực tế, nên tình huống thiếu tự nhiên. Người đi bộ đang bước qua vạch kẻ trước nửa phải xe buýt. Mặt đường có chỗ loang bóng nước nhưng không thấy hạt mưa. Đường vắng, không có xe khác.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. 2 `car` và 4 `person` có `bbox = null` cần lọc. Không thiếu nhãn. Lỗi ở ảnh này nằm ở cách đặt cảnh chứ không nằm ở nhãn.
- Cần cải thiện kịch bản: Ở đường hai làn, giảm góc lệch của xe buýt so với hướng đường xuống khoảng 45–60°, như xe đang quay đầu hoặc rẽ vào bến. Như vậy xe vẫn che tầm nhìn mà không chạm lề. Thêm vài người đứng trên vỉa hè trước nhà để tăng mật độ.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong vùng ngoại ô có bãi cỏ và nhà gỗ, xe buýt nằm chéo qua khúc cua. Người đi bộ mặc đồ nâu tối đứng đè lên bánh sau, gần như lẫn với màu lốp. Mặt đường có mảng tối như ướt nhưng không có mưa. Cảnh tối hơn các ảnh khác, gần với "chập tối" hơn.
- Nhận xét nhãn: Box `person` #3 (vis 1,00) sát, nhưng nhãn chữ đè lên chữ CARLA nên khó đọc. Box `bus` #1 (vis 0,98) sát. 1 `car` và 2 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Đổi trang phục người đi bộ sang màu sáng hoặc có áo mưa để đa dạng hóa, vì cả lô gần như cùng một mẫu người mặc đồ nâu. Giữ ảnh này làm ca người khó tách khỏi nền.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường hai làn có đèn đường, tường gạch và cây bên phải. Người đi bộ băng ngang trước nửa phải xe buýt. Mặt đường loang sáng, có sương nhẹ. Đuôi xe buýt bên trái hơi nhòe như bị mờ chuyển động. Ngoài xe buýt và một người, cảnh hoàn toàn trống.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. Chỉ có 1 `car` có `bbox = null`, tức gần như không có actor nào khác ở gần khu vực camera, nên cảnh quá vắng.
- Cần cải thiện kịch bản: Mức "tối đa 40 xe, 20 người" tính trên cả bản đồ nên actor bị rải xa camera. Nên spawn xe và người trong bán kính khoảng 50 m quanh ego, thay vì rải đều trên cả bản đồ.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần, đuôi xe gần mép trái ảnh. Người đi bộ đứng ngay trước bánh sau, một nửa người đè lên lốp. Bên phải là chung cư nhiều tầng. Mặt đường bóng nhẹ, không thấy mưa. Đường trống dù trong file có rất nhiều actor.
- Nhận xét nhãn: Box `bus` #1 (vis 0,98) và `person` #3 (vis 1,00) sát, nhưng nhãn chữ của person bị đè. Có 21 `car` và 13 `person` với `bbox = null`: actor có được spawn nhưng đều nằm sau xe buýt hoặc ngoài khung hình. Cần lọc.
- Cần cải thiện kịch bản: Kéo xe buýt ra 11–12 m để thấy đủ xe và chừa chỗ phía sau cho người hoặc xe ló ra. Đặt vài actor ở hai bên xe buýt chứ không chỉ phía sau.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đường có đèn đường, bên phải là tường đá với một đèn chiếu sáng gắt tạo vệt trắng lớn. Mũi xe buýt chỉ cách tường đá vài chục cm, như thể xe vừa lao thẳng vào tường rồi dừng lại. Không có tài xế nào đỗ xe như vậy. Người đi bộ băng qua trước nửa phải xe. Mặt đường phản chiếu ánh đèn, trông ướt.
- Nhận xét nhãn: `car` #17 (vis 0,27, box 23×29) là xe bị đuôi xe buýt che gần hết. Kích thước vừa sát ngưỡng 20 px, có thể giữ làm ca che khuất khó. `car` #2 (vis 0,03, box 80×6) dưới gầm xe nên lọc. Box `bus` #1 và `person` #3 sát. 13 `car` và 11 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Thêm khoảng đệm khi spawn: mũi và đuôi xe buýt phải cách tường hoặc lề ít nhất 2 m. Bối cảnh tường đá và đèn chiếu này lặp lại ở nhiều ảnh (02, 15, 30), nên đổi sang vị trí khác trên bản đồ.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Có một ô tô thể thao màu đỏ đang chạy ở bên phải, bị mép khung cắt một phần. Người đi bộ băng qua trước giữa xe buýt. Cột đèn bên trái. Mặt đường khô hơn các ảnh khác, gần như không thấy dấu hiệu mưa.
- Nhận xét nhãn: Box `car` #14 (vis 0,97) sát xe đỏ nhưng bị cắt ở mép phải ảnh (x = 779 + 181 = 960). Nên đánh dấu truncated nếu định dạng nhãn hỗ trợ. Box `bus` #1 và `person` #3 sát. 20 `car` và 10 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Đây là ảnh tốt về mật độ, nên giữ. Cần tăng mưa và độ ướt mặt đường để khớp với kịch bản đêm mưa.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Cùng bối cảnh tường đá với ảnh 02. Xe buýt chắn ngang đường với mũi xe dí sát tường, không còn khe để người hay xe đi qua, nên khó có thật ngoài đời. Người đi bộ đứng ngay trước bánh trước phải, đè lên lốp. Mặt đường có vũng nước phản chiếu ánh đèn khá rõ. Không có xe khác nhìn thấy được.
- Nhận xét nhãn: Box `bus` #1 (vis 0,98) và `person` #3 (vis 1,00) sát. 30 `car` và 11 `person` có `bbox = null`, nhiều nhất cả lô: gần như toàn bộ actor bị che hoặc ngoài khung. Cần lọc.
- Cần cải thiện kịch bản: Đổi vị trí ego camera để không lặp lại tường đá. Cho ego đi đến điểm khác của Town03, hoặc đổi seed giữa các đợt chụp.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Hiếm hoi có 2 người: người chính đứng trước bánh trước xe buýt, thêm một phụ nữ mặc áo ba lỗ đứng trên vỉa hè bên phải. Trang phục mùa hè giữa đêm mưa là không hợp lý. Cảnh có ghế đá, thùng rác, bụi cây, khá đa dạng. Ở góc dưới bên trái có một mảng sáng mờ hình tứ giác, có thể là lỗi render.
- Nhận xét nhãn: Box `person` #7 (vis 1,00) sát. Box `person` #3 và `bus` #1 sát. 2 `car` và 2 `person` có `bbox = null` cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ ảnh này. Thêm áo mưa hoặc ô cho người đi bộ để khớp với thời tiết. Thêm frame có người #7 bước xuống lòng đường.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt rất gần và chiếm gần hết khung. Người đi bộ đứng cạnh bánh sau bên trái. Mặt đường có mảng ướt ở bên trái nhưng không thấy mưa. Tường gạch và cây ở phía sau. Ngoài xe buýt và một người, cảnh hoàn toàn trống.
- Nhận xét nhãn: Box `bus` #1 (vis 0,98) và `person` #3 (vis 1,00) sát, nhãn chữ của person bị đè lên chữ CARLA. Chỉ có 1 `car` với `bbox = null`, nghĩa là gần như không có actor nào được spawn.
- Cần cải thiện kịch bản: Lùi xe buýt ra xa hơn và đặt người đi bộ ra giữa thân xe để không lặp lại bố cục "người sát bánh xe".

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đường có mũi tên rẽ, hàng rào gỗ và bụi hoa bên phải. Xe buýt gần, chiếm phần lớn khung. Người đi bộ đi giữa lòng đường trước thân xe. Mặt đường sáng và bóng, trông ướt nhẹ. Không có xe khác.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. 14 `car` và 12 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Thêm xe đi ngược chiều và người đứng sau hàng rào bên phải. Giảm độ sáng đèn đường để trời trông đúng là đêm.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn giao thông đỏ, nhà gạch có cửa sổ sáng đèn. Mặt đường có vũng nước phản chiếu, đây là một trong các ảnh trông "mưa" nhất. Người đi bộ dáng mảnh đứng trước thân xe. Không có xe nào chờ đèn đỏ dù đang là ngã tư.
- Nhận xét nhãn: Box `person` #3 (vis 1,00) hẹp (27×126) nhưng vẫn sát vật. Box `bus` #1 (vis 0,99) sát. 4 `car` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Giữ ảnh này. Spawn xe dừng chờ đèn đỏ ở các hướng khác của ngã tư.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Xe buýt nằm dưới một cầu cạn hoặc mái kết cấu (thấy dầm phía trên). Mũi xe đâm sát một cột bê tông. Người đi bộ băng qua trước nửa phải xe. Mặt đường loang bóng. Vị trí có mái che nên dù tăng mưa thì vùng này cũng không có mưa.
- Nhận xét nhãn: Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát, nhãn chữ của bus bị khó đọc vì nền sáng. 9 `car` và 5 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Không chọn điểm spawn dưới cầu cạn cho kịch bản mưa. Kiểm tra va chạm giữa xe buýt và cột.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Có một ô tô điện màu xanh đen bật đèn pha, bị đuôi xe buýt che một nửa phía bên trái. Đây đúng là ca che khuất mà S-01 cần. Người đi bộ đứng gần đuôi xe. Mặt đường có ánh đèn pha hắt lên trông ướt. Phông nền phía sau là nhà và cầu.
- Nhận xét nhãn: Box `car` #4 (vis 0,58) bao đúng phần nhìn thấy. `car` #2 có vis 0,00 và box 6×2, chắc chắn phải lọc. Box `bus` #1 và `person` #3 sát. 1 `car` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Giữ ảnh. Tạo thêm chuỗi frame xe #4 tiến dần ra khỏi đuôi xe buýt để có nhiều mức visibility.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Lại là bãi đỗ xe ngầm: có trần, đèn huỳnh quang và tường gạch men. Một khối tường tối bên trái che đuôi xe buýt. Người đi bộ đứng trước bánh trước. Ánh sáng vàng nhạt, sàn khô, không phù hợp với "đêm mưa".
- Nhận xét nhãn: Mask `bus` #1 (vis 0,86) bị cắt đúng phần tường che, nhưng box bắt đầu từ x = 230 lấn vào vùng tường. Box `person` #3 (vis 1,00) sát. 14 `car` và 5 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Loại vị trí trong nhà ra khỏi kịch bản mưa. Nếu muốn giữ ca bị tường che thì làm lại ở ngoài trời, ví dụ dùng góc nhà hoặc xe tải đỗ.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Xe buýt nằm dưới một kết cấu khung vàng trên cao. Bên trái có ghế đá và bụi cây, bên phải là cửa kính tòa nhà. Đầu xe chạm mép vỉa hè trước cửa kính tòa nhà, như thể xe định leo lên lề. Đây là vị trí bất hợp lý cho một xe khách đang dừng. Mặt đường bóng loáng như vừa mưa, nhưng ánh sáng khá sáng, không giống đêm. Người đi bộ băng qua trước giữa xe.
- Nhận xét nhãn: Box `bus` #1 (vis 0,98) và `person` #3 (vis 1,00) sát. Chỉ 1 `car` có `bbox = null`: cảnh gần như không có actor.
- Cần cải thiện kịch bản: Hạ góc mặt trời và giảm cường độ đèn khu vực. Dời xe buýt ra khỏi vùng có mái che, sang đoạn đường từ 4 làn trở lên, để xe nằm ngang mà không chạm lề.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ xe ngầm. Một cột bê tông lớn xuyên thẳng qua thân xe buýt, chia xe làm hai nửa: đây là lỗi va chạm, không thể có ngoài đời. Người đi bộ đứng trong bóng tối trước cột, gần như không thấy bằng mắt.
- Nhận xét nhãn: Mask `bus` #1 (vis 0,66) bị cột cắt làm hai phần nhưng box vẫn bao cả hai, nên box lớn hơn vật thật. Box `person` #3 (vis 1,00) sát nhưng người gần như đen hoàn toàn. 1 `car` có `bbox = null`. Nên loại ảnh này khỏi tập huấn luyện vì lỗi hình học.
- Cần cải thiện kịch bản: Bắt buộc kiểm tra va chạm khi spawn xe buýt. Không dùng bản đồ bãi đỗ xe ngầm cho S-01.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh tối nhất và giống "đêm" nhất cả lô: trời gần đen, có sương. Vạch qua đường rõ phía trước, người đi bộ đứng trên vạch qua đường trước nửa phải xe buýt. Có ô tô đỏ bật đèn pha ló ra sau đầu xe buýt. Mặt đường tối, có ánh đỏ phản chiếu dưới gầm xe. Chưa thấy vệt mưa.
- Nhận xét nhãn: Box `car` #6 (vis 0,46, 57×36) bao đúng phần nhìn thấy. `car` #2 có vis 0,00 và box 3×3, phải lọc. Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. 12 `car` và 1 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Dùng ảnh này làm chuẩn ánh sáng cho cả lô. Chỉ cần tăng mưa để thấy vệt mưa dưới đèn pha.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Xe buýt dưới cầu cạn có dầm thép. Bánh trước và đầu xe nằm trên vỉa hè cạnh nhà gạch đỏ, thân xe vẫn phẳng như đang đứng trên mặt bằng: lỗi đặt xe không có ngoài đời. Ảnh này mà vào tập huấn luyện thì model sẽ quen với hình ảnh "xe buýt trên vỉa hè". Người đi bộ băng qua trước thân xe. Mặt đường loang bóng ướt. Xa phía bên trái có một xe rất nhỏ dưới gầm cầu.
- Nhận xét nhãn: `car` #4 (vis 1,00) có box chỉ 9×4 px, quá nhỏ (dưới 20 px), nên lọc. Box `bus` #1 (vis 0,99) và `person` #3 (vis 1,00) sát. 1 `car` và 3 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Đặt xe buýt hoàn toàn trên lòng đường: lấy waypoint loại `Driving` làm tâm xe và kiểm tra đầu và đuôi xe đều nằm trong lòng đường. Đưa xe phía xa lại gần hơn (20–30 m) để có kích thước đủ học.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Ảnh rất tối. Một khối nhà tối bên trái che đuôi xe buýt. Người đi bộ đứng sát đuôi xe trong bóng tối, chỉ thấy lờ mờ hình dáng. Mặt đường có phản chiếu ánh đèn. Tường đá bên phải, mũi xe gần chạm tường. Đây là ca khó thực sự: người khó nhìn trong đêm.
- Nhận xét nhãn: Box `person` #3 (vis 1,00, 29×131) sát dù người gần như lẫn vào nền tối. Mask `bus` #1 (vis 0,80) bị cắt đúng phần tường che. 6 `car` và 6 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Giữ ảnh làm ca khó. Bổ sung thêm biến thể có mưa nặng để kiểm tra model trong điều kiện xấu nhất.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Có 2 người: người chính đứng trước bánh trước xe buýt, thêm một người mặc áo sơ mi caro đứng trên vỉa hè xa bên phải. Chung cư và gara bên phải. Mặt đường bóng loáng, trông ướt. Không có xe con khác.
- Nhận xét nhãn: Box `person` #29 (vis 1,00, 40×92) sát. Box `person` #3 và `bus` #1 (vis 0,98) sát. 22 `car` và 13 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Giữ ảnh. Thêm xe đỗ dọc vỉa hè hoặc chạy ngược chiều để đủ ba lớp trong một khung.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn giao thông và cột đèn lớn bên phải. Người đi bộ băng qua trước nửa trái xe buýt và có bóng đổ. Mặt đường khô, chỉ hơi bóng. Không có xe chờ đèn dù đang là ngã tư.
- Nhận xét nhãn: Box `person` #3 (vis 1,00) sát nhưng nhãn chữ đè lên chữ CARLA. Box `bus` #1 (vis 0,98) sát. 8 `car` và 2 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Tăng mưa và độ ướt mặt đường. Spawn xe ở các hướng còn lại của ngã tư.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Lại là bối cảnh tường đá với đèn chiếu sáng gắt (giống ảnh 02, 13, 15), mũi xe buýt lại dí sát tường giống ảnh 13 và 15: xe chắn kín lòng đường, không hợp lý cho một xe đang lưu thông hay đang đỗ. Người đi bộ băng qua trước nửa phải xe. Mặt đường loang sáng. Không có xe khác nhìn thấy.
- Nhận xét nhãn: `car` #2 (vis 0,09, box 81×11) dưới gầm xe buýt nên lọc. Box `bus` #1 (vis 0,98) và `person` #3 (vis 1,00) sát. 25 `car` và 9 `person` có `bbox = null` cần lọc.
- Cần cải thiện kịch bản: Nền tường đá lặp lại ít nhất 5 lần trong 30 ảnh. Cần đổi điểm spawn ego sang nhiều đoạn đường khác của Town03 và giới hạn số frame mỗi vị trí.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Không thấy mưa.** Cả 30 ảnh không có hạt mưa hay giọt nước trên ống kính; chỉ một số ảnh có mặt đường bóng ướt (15, 19, 23, 26). Nhiều ảnh lại nằm dưới mái che hoặc trong hầm (08, 20, 22, 23, 24, 26), nơi không thể có mưa. Ánh sáng thường giống chập tối có đèn pha hơn là đêm; chỉ ảnh 25 và 27 thực sự tối.
  2. **Mật độ giao thông quá thấp và cảnh trống.** Chỉ 7/30 ảnh có xe con nhìn thấy được (04, 07, 13, 14, 21, 25 và xe rất nhỏ ở 26), chỉ 2/30 ảnh có thêm người đi bộ (16, 28). Rất nhiều actor được spawn nhưng `bbox = null` (có ảnh lên tới 30 xe), tức nằm sau xe buýt hoặc ngoài khung hình.
  3. **Bố cục và tài sản lặp lại, có lỗi hình học.** Cùng một xe buýt, cùng hướng (đầu xe luôn quay sang phải), cùng một mẫu người mặc đồ nâu, luôn nhìn thấy trọn người (vis 1,00 ở cả 30 ảnh). Nền tường đá lặp lại nhiều lần (02, 13, 15, 27, 30). Có lỗi va chạm: cây xuyên xe (02), cột xuyên xe (24), xe buýt gác lên vỉa hè hoặc mũi xe dí sát tường (04, 05, 09, 13, 15, 23, 26, 30). Nguyên nhân gốc là xe Rosa dài gần bằng bề rộng đường hai làn của Town03, nên khi đặt gần vuông góc thì đầu hoặc đuôi xe gần như chắc chắn chạm lề. Cảnh này không có ngoài đời, và model có thể học nhầm "xe buýt nằm trên vỉa hè".
- Tình huống còn thiếu: người bị xe buýt che một phần và đang ló ra từ đuôi hoặc đầu xe (đây là trọng tâm của S-01 nhưng chưa có ảnh nào); trẻ em; người cầm ô hoặc mặc áo mưa; nhiều người băng qua cùng lúc; xe buýt quay đầu sang trái; xe con ngay phía trước ego; mưa nặng có vệt mưa, giọt nước trên kính và vũng nước lớn.
- Đề xuất kịch bản cho lần chạy sau: (1) Mưa 80–90, `wetness` khoảng 80, `precipitation_deposits` khoảng 60, sương 25, mặt trời −20°. (2) Chỉ chọn waypoint ngoài trời, bỏ hầm, bãi đỗ xe ngầm và gầm cầu; kiểm tra va chạm khi spawn xe buýt và giữ cách lề hoặc vật cản ít nhất 2 m. (3) Xe buýt cách 10–14 m, ngẫu nhiên hướng trái hoặc phải và góc lệch ±20°. (4) Người chính đi theo quỹ đạo từ sau xe buýt ra giữa làn, chụp nhiều frame để visibility trải từ 0,2 đến 1,0; ngẫu nhiên hóa mẫu người, có trẻ em và người mặc áo mưa. (5) Spawn 10–15 xe và 5–10 người trong bán kính khoảng 50 m quanh ego, có ít nhất một xe con ở làn trước mặt. (6) Mỗi vị trí chỉ lấy tối đa 3 frame và đổi seed giữa các lượt để giảm nền lặp lại. (7) Khi xuất nhãn, lọc box dưới 20 px hoặc có visibility dưới 0,1.
