# Kế hoạch kiểm định · Nhóm T005

Trạng thái: bản cập nhật sau khi nhận kết quả P2; **ngưỡng mẫu T3 đã thống nhất n ≥15**, ngân sách giữ **24/12/4**. Chưa có xác nhận push/khóa trên GitHub. Mục 1–4 giữ giả thuyết và phương án ban đầu; mục 5 ghi ngưỡng sàng lọc hiện hành, thời điểm và lý do thay đổi. P1 chủ trì, P3 theo dõi lượt mở, P2 triển khai chỉ số, P4 kiểm tra và push. Không dùng giờ tạo/sửa file thay giờ push.

Thông tin trước khi lập kế hoạch: chỉ chạy `check_setup.py --data data --counts` và lấy danh sách frame; chưa chạy batch_checks.py trên 6 lô. P1 xác nhận nhóm chưa mở xem riêng box Day25 nào ở đầu phiên này: **0 lượt đã dùng**. T1 dùng frame Day24 riêng.

| Batch | Frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 | 192 |
| **Cộng** | **36** | **748** | **279** | **50** | **11** | **4** | **1.092** |

Số trên là toàn bộ box trong prelabel.json, chưa lọc 50 m; không dùng trực tiếp làm mẫu số của các chỉ số sau lọc. Số frame không đồng nghĩa các cảnh độc lập.

## 1. Giả thuyết và cách bác bỏ — bản ban đầu, cập nhật ở mục 5

Chưa gán lô nào là có lỗi. Kiểm bốn giả thuyết dưới trên từng cặp batch × class. Ưu tiên Car và Cyclist vì có ở cả 6 lô. Các ngưỡng là lựa chọn trước khi đo, chưa được hiệu chỉnh bằng kết quả Day25.

Điều kiện đủ mẫu cho cảnh báo cả class: ít nhất 20 box hợp lệ trong 50 m, phủ ít nhất 3 frame. So chéo với trung vị của các trung vị class ở những batch khác đủ mẫu; cần ít nhất 3 batch đối chiếu. Thiếu mẫu/đối chứng thì ghi thiếu bằng chứng, không tự suy ra L-NONE.

- **H1 · L-Z:** một class bị dịch cao/thấp đồng loạt. Dấu hiệu: trung vị sai lệch đáy so với nền sát vật có độ lớn >0,30 m, ít nhất 70% mẫu lệch cùng chiều >0,30 m, và lệch trung vị so với các batch đối chiếu >0,20 m. Bác bỏ giả thuyết lỗi riêng batch nếu các batch khác cũng lệch tương tự, nền sát vật không đủ điểm hoặc đo lại nền cùng bề mặt cho sai lệch ≤0,30 m.
- **H2 · L-SIZE:** một class bị co/giãn đồng loạt ở ít nhất một chiều. Dấu hiệu: trung vị chiều đó chênh >15% so với đối chứng và ít nhất 60% box ra ngoài khoảng hợp lý tương ứng của Bảng 4.3. Bác bỏ dấu hiệu này nếu chênh ≤15% hoặc tỷ lệ ngoài khoảng <60%; vẫn ghi riêng E3 đã xác minh. Xác minh đúng class trước khi kết luận sai kích thước.
- **H3 · L-XY:** tâm box của một class bị dịch trên mặt bằng. Chỉ dùng box có ít nhất 10 điểm bên trong; tính vector từ tâm box đến trung vị XY của điểm. Dấu hiệu: độ lớn vector trung vị >0,30 m, chênh độ lớn so với đối chứng >0,20 m, ít nhất 70% vector lệch hướng không quá 60° so với vector trung vị. Bác bỏ lỗi dịch đồng loạt nếu hướng không nhất quán hoặc xem Top/camera cho thấy chỉ mặt nhìn thấy của vật gây lệch phân bố điểm. Chỉ số điểm trong box tự nó chưa chứng minh tâm vật thật.
- **H4 · L-YAW:** Cyclist ngược đầu so với luồng xe gần đó. Ghép Car gần nhất trong cùng frame, bán kính 8 m; tính chênh yaw nhỏ nhất trên vòng 360°. Dấu hiệu: ít nhất 60% cặp lệch >135° và tỷ lệ cao hơn trung vị các batch đối chiếu ít nhất 35 điểm phần trăm. Chỉ áp điều kiện đủ mẫu trên số cặp ghép được. Bác bỏ lỗi ngược đầu nếu ít nhất 2 kiểm tra camera ở các frame khác nhau cho thấy Cyclist thật sự đi ngược hướng, hoặc đầu/đuôi box đang đúng. Không dùng PCA để chứng minh đúng đầu/đuôi.

Nếu nhiều class cùng dấu hiệu, báo riêng số mẫu từng class; không gộp class để vượt điều kiện đủ mẫu. Truck, Bus và Pedestrian ít mẫu cần ghi giới hạn, đối chiếu Bảng 4.3 và xem box khi cần.

## 2. Thống kê sẽ tính bằng script — bản ban đầu, cập nhật ở mục 5

| Chỉ số | Theo class | So với | Ngưỡng/điều kiện |
| --- | --- | --- | --- |
| Số box trong 50 m, số frame, số mẫu đo được/không đo được | Tất cả | Điều kiện đủ mẫu | n ≥20, ≥3 frame; ghi riêng mẫu không đủ điểm |
| Trung vị đáy z−h/2, sai lệch nền sát vật và tỷ lệ lệch cùng chiều | Tất cả | REF_BASE, nền LiDAR, các batch khác | Theo H1; REF_BASE chỉ là tham chiếu, không thay nền địa phương |
| Trung vị dài/rộng/cao, tỷ lệ ngoài khoảng theo từng chiều | Tất cả | Bảng 4.3, trung vị class của batch khác | Theo H2; ghi chiều và tỷ lệ cụ thể |
| Vector lệch tâm và tỷ lệ cùng hướng | Tất cả có đủ điểm | Điểm trong box, Top/camera, batch khác | Theo H3; không có điểm thì để thiếu, không đặt thành 0 |
| Số cặp Cyclist–Car, tỷ lệ yaw >135° | Cyclist | Car gần nhất ≤8 m, các batch khác | Theo H4; phải xác minh camera |
| Số/tỷ lệ cảnh báo E1–E8 theo class và khoảng cách | Tất cả | Mẫu số box tương ứng | Không gọi cờ chưa xem là lỗi xác nhận; E5 không thể suy từ box có sẵn |

Dải khoảng cách ngang: ≤30 m và 30–50 m. Khoảng cách >50 m không đưa vào mẫu số chỉ số quyết định/QC. Cùng lưu số đo trước/sau trên đúng phiên bản cuối để so sánh công bằng.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Mỗi lượt mở hoặc mở lại ghi một dòng `opened=Y`, đúng reviewer P1–P4; không gộp nhiều lần mở thành một dòng. QC T6 là lượt riêng, không trừ vào 40. Bốn lượt dự phòng có thể chuyển giữa batch nếu P3 ghi rõ thay đổi và tổng vẫn ≤40; không bắt buộc dùng hết.

Cách chọn box ở vòng 2: nếu có cảnh báo, mở một box tiêu biểu có chỉ số lệch mạnh; khi còn nghi ngờ, mở thêm tối đa 3 box để xác nhận, ưu tiên frame khác, cả hai dải khoảng cách nếu có. Nếu không có cảnh báo, chọn box ngẫu nhiên phân tầng bằng seed `T005-T4-lo<n>`, tối đa 4 lượt/batch. Sắp danh sách theo `(frame, box_id)` trước khi rút để tái lập. Lưu danh sách được chọn; không chỉ chọn box có score thấp.

Vòng 3: ít nhất 2 box khác sau mỗi phép sửa, ưu tiên không trùng box kiểm vòng 2, thuộc bản cuối. Nếu không sửa batch thì dùng 2 lượt để kiểm chéo kết luận ban đầu. Không khởi động thêm phép sửa khi không còn đủ lượt xác minh; giữ Hold nếu bằng chứng còn thiếu.

## 4. Khi nào dừng, khi nào kết luận

- Vòng 1 đọc báo cáo, không mở box. Vòng 2 xoay người theo TEAM.md; P1 xử lý lo6. Vòng 3 P1 xác minh lo5.
- Chỉ xác nhận lỗi hàng loạt khi chỉ số đủ mẫu và vượt ngưỡng, lệch rõ so với đối chứng, đồng thời ít nhất 2 box ở 2 frame được xem cho cùng một lỗi. Đây là điều kiện kiểm chứng bổ sung, không thay số đo cả class. Nếu các box kiểm mâu thuẫn thì ghi chưa đủ bằng chứng, dùng dự phòng nếu còn.
- Dừng mở khi đã đủ bằng chứng để kết luận hoặc đã hết hạn mức batch. Mỗi nghi vấn chỉ mở thêm tối đa 3 box; không vượt 40 để cố xác nhận một giả thuyết.
- Chỉ kết luận L-NONE khi các chỉ số đủ dữ liệu trên những class đánh giá được không cho thấy lỗi riêng batch và kiểm ngẫu nhiên không phát hiện lỗi lặp. Class hiếm thiếu mẫu phải ghi giới hạn. Hold áp dụng khi một nghi vấn có thể ảnh hưởng quyết định vẫn chưa phân xử được do thiếu mẫu, thiếu camera để phân biệt đầu/đuôi hoặc nền không đo được.
- Trước sửa lưu bản gốc; phép sửa chỉ áp class/phạm vi đã đo và xác minh. Ghi tham số, số box tác động, lý do, chỉ số trước/sau và box xác minh vào fix_log.csv. Không sửa hàng loạt chỉ vì vài cờ E.
- Chạy lại script trên bản `_fixed.json`. Chỉ giữ phép sửa nếu chỉ số liên quan cải thiện và không tạo lệch mới trên các chỉ số khác; nếu tệ hơn thì hoàn tác. Không gọi giảm số cờ là tăng accuracy.
- QC dùng seed `T005`, ≥60 box hợp lệ trong 50 m, không trùng và ≥8 mỗi batch trên phiên bản cuối. Nếu batch dưới 8 box, xem hết, Hold và ghi qc_shortfall; nếu toàn bộ dưới 60 thì xem hết và ghi số thực tế.
- Release khi bản cuối không còn lỗi hàng loạt; lỗi lẻ đã xác minh ghi vào tickets. Hold khi chưa đủ bằng chứng. Rework khi bản cuối vẫn còn lỗi hàng loạt rõ hơn các batch đối chứng. Nếu nhiều batch cùng model lệch tương tự, ghi điểm yếu model và không tự gọi đó là lỗi riêng batch. Hold/Rework phải nêu root_cause trong một trong: nhãn, model, cảm biến, quy trình.

Kinh nghiệm Day24 cần kiểm lại trong Day25: nền vòng 4 m từng lẫn mặt đường/sân; yaw theo trục chưa phân biệt đầu/đuôi; vật có thật có thể không có điểm trong box. Đây là nguồn chọn cách kiểm, chưa phải kết quả Day25. Dẫn chứng nằm trong script_report.md và guideline_v1.md của repo Day24.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

Chưa có thay đổi sau khóa. Khi đã push, giữ nguyên nội dung gốc; bổ sung từng dòng theo mẫu `thay đổi hh:mm (GMT+7): nội dung, lý do, ảnh hưởng đến ngân sách/ngưỡng`. Không ghi giờ khóa cho đến khi có push thực tế trên GitHub.

### Thay đổi đã thống nhất sau khi nhận P2 — 11/12/2026, 12:31:31 GMT+7

Ghi nhận theo thông báo người dùng và gói `T005_P2_capnhat_NhatAnh_Cuong.zip` (SHA256 `17c3001b1e2228ae269baf623d020514a9da6ed8a6d712cb6f937215e399d5ef`). Thời điểm này là lúc tiếp nhận/kiểm bản cập nhật, **không phải giờ push hay phê duyệt của Coach**. Bản kế hoạch trước cập nhật được giữ nguyên trong `local/received/P2_17C3001B1E22/audit_plan_before_update.md`, SHA256 `dfc99fd3c6718ce431d8a07f154b13da92dbcf6b909e853720d2a7512dc689e2`.

- **Thay đổi ngưỡng mẫu T3 từ n≥20 dự kiến sang n≥15** cho các rule cấp class Z/SIZE/XY. Lý do: trong 50 m, Car có 61–141 box và Cyclist 30–69 box/lô; các class ít mẫu chỉ 2–14 box. Trên bộ hiện tại, n15 và n20 đều xét cùng các nhóm Car/Cyclist và loại các nhóm ít mẫu; lựa chọn 15 là quy ước tối thiểu đã thống nhất, chưa chứng minh tốt hơn 20 về độ đúng.
- Mỗi lô có 6 frame, nhưng cần tính độ phủ riêng theo class. Kiểm lại dữ liệu: Car phủ 6 frame ở cả 6 lô; Cyclist phủ 6 frame ở lo1–lo5 và 5 frame ở lo6. Các nhóm Car/Cyclist hiện đạt điều kiện ≥3 frame; code P2 chưa tự dùng điều kiện số frame để phát cờ.
- **Ngân sách không đổi:** 24 vòng2 + 12 vòng3 + 4 dự phòng =40. Chưa chuyển lượt dự phòng nào. Nếu cần chuyển 1 lượt từ lo1 hoặc lo3 sang lo6 thì P3 ghi riêng giờ/lý do/hạn mức trước–sau khi thật sự chuyển.
- Ngưỡng sàng lọc của bản code P2 được ghi đúng theo bảng dưới. Các điều kiện kiểm chéo/phân bố cùng chiều ở giả thuyết ban đầu vẫn là nội dung cần bổ sung khi xác minh; chưa gọi code đã tự kiểm hết H1–H4. Cảnh báo chỉ dùng để chọn box mở, không tự kết luận lỗi hay chạy phép sửa.

| Rule T3 hiện hành | Mẫu tối thiểu/điều kiện | Ngưỡng phát cảnh báo chưa xác minh |
| --- | --- | --- |
| L-Z | Class ≥15 box; có ≥15 giá trị nền đo được | Độ lớn trung vị đáy−nền >0,30 m |
| L-SIZE | Class ≥15 box | Tỷ lệ cả box nằm trong Bảng 4.3 <0,35 hoặc một cạnh trung vị ngoài khoảng bảng |
| L-XY | Class ≥15 box; dùng ≥15 box có ít nhất 5 điểm bên trong | Độ lớn vector trung vị lệch tâm điểm >0,40 m |
| L-YAW | Cyclist ghép Car gần nhất ≤8 m; **riêng rule này dùng ≥5 cặp**, không đồng nhất với n15 của Z/SIZE/XY | Tỷ lệ chênh yaw >135° ≥0,50; phải kiểm camera trước xác nhận |

P2 đã bổ sung evidence cả Z/SIZE/XY/YAW cho các lô không phát cờ. Tái lập được số cặp yaw: lo1 9/35=25,7%, lo3 7/17=41,2%, lo5 3/23=13,0%. Các tỷ lệ dưới 50% này chưa chứng minh mọi box đúng hướng. lo3 được lưu ý để kiểm camera theo lượt của người được phân công; không tự mở thêm hoặc đổi ngân sách chỉ từ tỷ lệ.

Kết quả P2 vẫn là các **cảnh báo chưa xác minh** lo2 L-XY, lo4 L-SIZE, lo6 L-Z; L-NONE là trạng thái theo ngưỡng script, chưa phải xác nhận sạch lỗi. Bản mới có bảng cờ theo class × khoảng cách đã đối chiếu 55 dòng, tổng 1.060 box trong 50 m và 516 dòng cờ; không gọi 516 dòng cờ là 516 lỗi thật.

## Kiểm lại phần AI hỗ trợ

AI hỗ trợ soạn bản đầu từ quy định repo, thống kê số lượng và hồ sơ Day24; sau khi nhận P2, hỗ trợ đọc code, tái lập số đo và kiểm bảng theo khoảng cách. Thay đổi ngưỡng n15 và các quy tắc T3 hiện hành được công khai ở mục 5, không ghi như đã chốt trước khi xem T3. Chưa mở box T4 hoặc xác nhận lỗi Day25. P1/P2 cần kiểm ca cảnh báo bằng view bên/camera; những thay đổi sau tiếp tục ghi giờ và lý do. Không đưa ảnh/dữ liệu VF lên dịch vụ AI.
