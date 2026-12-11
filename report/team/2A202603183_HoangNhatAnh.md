# Báo cáo cá nhân · Hoàng Nhật Anh · Day25

- MSSV: 2A202603183
- Nhóm: T005
- Mã vai: P1
- Trạng thái: đã tổng hợp hồ sơ nhóm, 5 slide và ba câu exit ticket. Bổ sung sau submit-d25: P1 xác nhận đã trực tiếp chấm đủ 17 box QC lo1/lo2 và đã nộp URL fork lên LMS. Phần phân tích T1 bổ sung dùng số liệu, giữ rõ giới hạn quan sát.

## Phần việc

Theo kế hoạch, P1 phụ trách kế hoạch audit, mã lỗi, luật quyết định/nguyên nhân gốc, nhắc giờ/đổi vòng và slide. T4: vòng 1 đọc báo cáo lo1/lo2, vòng 2 mở và sửa lo6, vòng 3 xác minh lo5.

Hồ sơ đã chuẩn bị với hỗ trợ AI: TEAM.md và audit_plan.md. Ngân sách đã thống nhất 24 lượt kiểm vòng 2, 12 lượt vòng 3, 4 dự phòng, tổng 40; đầu phiên nhóm xác nhận chưa mở box Day25. Đã nhận/tái lập gói P2 cập nhật 17C3001B1E22 và đưa các file T3 đã kiểm vào repo. Ngưỡng n≥15 được ghi nhận sau khi xem T3 trong mục 5 kế hoạch, giữ bản đầu để truy vết.

Cập nhật sau khi kéo commit 628fdf9: nhóm đã khóa T1–T6 ở c964a39, có 3 phép sửa cho lo1/lo4/lo6, báo cáo sau sửa hết cờ cấp lô, QC 60 dòng hợp lệ và quyết định Release cả 6 lô. Tôi tổng hợp 5 slide từ hồ sơ này, tái lập báo cáo trước/sau, kiểm phép biến đổi của 3 file fixed và đối chiếu hash mẫu QC. Các lượt mở T4 trong audit_log.csv đều là P4, không phải lượt xem của tôi.

Ngày 11/12/2026, tôi xác nhận đã trực tiếp xem/chấm đủ **17 box QC ghi mã P1**, gồm **8 lo1 và 9 lo2**, và đã nộp link LMS. Kết quả trong qc.csv: lo1 có 4 OK, 2 E2 nhe, 2 E2 chinh; lo2 có 8 OK, 1 E3 chinh. Mẫu 17 box khớp phần rút từ seed T005, đúng hash file cuối và không trùng. Xác nhận chấm là do P1 cung cấp; trợ lý chỉ kiểm lại số liệu và tổng hợp, không nhận đã xem camera thay P1. Đây là bổ sung sau tag submit-d25, không chuyển thời điểm xác nhận thành thời điểm đã ghi trong bản khóa.

## Phiếu ghi trong lúc làm

| Phần | Kết luận của P1 | Dấu hiệu đã kiểm | Việc tiếp theo |
| --- | --- | --- | --- |
| T1 · Frame Day24 | Đã xuất v4: 14 box; pp_id14 là Pedestrian; pp_id7/9 occluded=true | Cost 3,1 / 8,1 / 6,0. Phân tích bổ sung chọn pp_id2/4/5 đáng tin tương đối về hình học; 5 box v1 ứng viên chưa ghép với v4 | Xem mục bổ sung T1 dưới đây. Giữ giới hạn nguồn v1 và chưa xác minh camera cho 5 ứng viên E5 |
| Vòng 1 · lo1, lo2 | Bản P2 ban đầu cảnh báo lo2 L-XY; bản khóa dùng luật XY mới và chuyển cờ sang lo1 | Bản cũ: lệch tâm điểm Car lo2 0,556 m. Hồ sơ sửa giữ lại của lo1: world_shift Cyclist 0,415 xuống 0,060 m, Car 0,304 xuống 0,118 m | Hai cách đo khác nhau; không ghép số cũ và mới thành cùng một chỉ số. Chưa có lượt mở lo1/lo2 trong nhật ký T4 |
| Vòng 2 · lo6 | Tôi đọc kết quả nhóm sửa dz=-0,48 m; chưa có lượt mở mang mã P1 | Car đáy−nền +0,518 xuống +0,038 m, Cyclist +0,555 xuống +0,075 m; P4 ghi 2 box sau sửa ở s01f43/p9 và p15 | Hai box ở cùng frame, còn E6/E2 lẻ. Chưa coi đó là quan sát của P1 hoặc đã đủ đối chiếu ở 2 frame |
| Vòng 3 · lo5 | P4 ghi 3 lượt ở vòng 2 đều OK; QC nhóm có 10 dòng lo5 | QC lo5: 6 OK, 3 E2 nhe, 1 E2 chinh; nhóm Release | Chưa có lượt xác minh vòng 3 mang mã P1, không tự ghi đã làm |
| Một cảnh báo script có thể nhầm | Theo phân tích nhóm, L-XY lo2 của bản đầu không phải phép dịch hằng | Chỉ số tâm điểm thô 0,556 m chịu sai số hướng tâm; nhóm đổi cách đo và không sửa lo2 | Không gọi đây là ca tôi tự xác minh bằng một lượt T4; đối chiếu script_note.md |
| Một box cần chỉnh sau khi kiểm kỹ | Trong QC tôi ghi lo2 s01f05/p5, Cyclist, E3 chinh | Kích thước 2,19 × 0,76 × 1,17 m, chiều cao dưới khoảng Cyclist 1,4–2,0 m của Bảng 4.3 | Có bằng chứng cần chỉnh kích thước, chưa ghi phép sửa tay đã thực hiện hoặc ý định giữ box trước khi xem |

Một nhận định tôi cập nhật sau khi đọc hồ sơ mới: tôi từng dùng luật XY thô để lưu ý lo2, nhưng bản khóa đổi cách đo để khử sai số hướng tâm, giữ lo2 và sửa lo1. Đây là cập nhật từ phân tích và bằng chứng nhóm, không phải quyết định tôi đổi sau một lượt mở box cá nhân. Hồ sơ chưa kèm đáp án Coach/T7 để đối chiếu điều bỏ sót với đáp án chính thức.

## Bổ sung T1 sau submit-d25: ba box tin tương đối và vật thể có thể thiếu

P1 yêu cầu trợ lý tự đối chiếu số liệu để hỗ trợ chấm phần này. Bảng sau đánh giá **pre-label gốc** của s04f00 trong 10 box pp_id0–9. Đây là mức tin về hình học dựa trên nhãn ứng viên Day24 và checks.py, không phải xác nhận ảnh camera. Điểm pp_score chỉ là một căn cứ phụ, không phải xác suất nhãn đúng.

| Frame | pp_id / ID CSV gốc | Class | pp_score | Bằng chứng để tin tương đối |
| --- | --- | --- | ---: | --- |
| s04f00 | 2 / p3 | Car | 0,9412 | Khớp v1 ID4080: BEV-IoU 1,000, chênh tâm/cạnh 0 m; 255 điểm trong box, đáy−nền thuật toán +0,197 m; checks.py không phát cờ |
| s04f00 | 4 / p5 | Car | 0,9353 | Khớp v1 ID4082: BEV-IoU 0,994, chênh tâm 0,036 m, chênh cạnh lớn nhất 0,067 m; 217 điểm, đáy−nền +0,045 m; checks.py không phát cờ |
| s04f00 | 5 / p6 | Car | 0,9338 | Khớp v1 ID4083: BEV-IoU 1,000, chênh tâm/cạnh 0 m; 531 điểm, đáy−nền +0,151 m; checks.py không phát cờ |

Tôi tin tương đối hơn vào hình học Car của ba box này vì có nhiều điểm hỗ trợ, lệch nền dưới ngưỡng cờ 0,30 m và cùng class/hình học gần bản v1 ứng viên. Không suy rộng thành cả class hoặc mọi tình huống đều đúng. pp_id4 vẫn có chỉnh hình học nhẹ trong v4; “tin tương đối” không có nghĩa hoàn toàn không cần chỉnh. Bản v1 chưa được xác nhận là nguồn Coach chỉ định và không coi là Gold.

**Vật thể có thể bị bỏ sót:** phép ghép chính thức BEV-IoU≥0,5 giữa v4 và v1 ứng viên còn 5 box v1 chưa ghép: **Pedestrian ID4169, 4170, 4676, 4679 và Truck ID4171**. Đây là lý do công còn lại có thành phần thêm 5 box; chưa đủ để gọi cả 5 là lỗi E5 thật. Không ghi “không còn vật thiếu”, không tự thêm box vào bản người dùng đã sửa. Cần kiểm camera và nguồn v1 trước khi quyết định. Các tệp nguồn/ảnh vẫn giữ local, không đưa lên fork.

Số đo được tính lại từ t1_pre.csv, t1_final_v4.csv và day24_v1.csv, bằng hàm ghép của scripts/prelabel.py và checks.py Day24. Bản ghi phân tích chỉ chứa số liệu ở local/day25_present/t1_numeric_review.json và t1_unmatched_reference.json. Không thay đổi prelabel_report.md hoặc các tệp T1–T6 đã khóa khi ghi bổ sung này.

## Exit ticket

1. **Lỗi hàng loạt khác lỗi một box thế nào?** Lỗi hàng loạt có dấu hiệu lặp trên một phạm vi đủ mẫu, thay vì chỉ một box sai. Ví dụ lo6 L-Z: bản khóa đo 128 Car, trung vị đáy−nền +0,518 m; Cyclist +0,555 m. Rule bản khóa yêu cầu class n≥10, độ lệch với REF_BASE và độ lệch nền cục bộ cùng vượt 0,35 m. Nhóm sửa toàn lô dz=-0,48 m, đưa hai trung vị về +0,038 và +0,075 m. Nguồn: batch_report.json, src/batch_checks.py và fix_log.csv. Theo kế hoạch, kiểm ít nhất 2 box ở 2 frame cùng nền/camera và đối chứng; nhật ký sau sửa lo6 hiện chỉ có 2 box cùng frame nên còn giới hạn xác minh. Nền do script ước lượng có thể lẫn bề mặt, không tự coi trung vị là quan sát bằng mắt.

2. **Sau sửa, giữ hay hoàn tác dựa vào gì?** Tôi giữ khi đo lại đúng chỉ số trên cùng phạm vi thấy giảm sai lệch, đối chiếu nền/camera phù hợp và kiểm box khác không bị phép sửa làm hỏng. Ví dụ từ fix_log.csv: nhóm giữ phép sửa lo6 **dz=-0,48 m trên 192 box**. Trung vị đáy−nền Car giảm **+0,518 xuống +0,038 m**, Cyclist giảm **+0,555 xuống +0,075 m**; đáy Car đổi từ -1,23 sang -1,71 m. batch_report_sau_sua.json trả lo6 L-NONE. Nhật ký P4 ghi kiểm task73 tại **s01f43/p9 (pp_id215, Car)** và **s01f43/p15 (pp_id780, Cyclist)**: còn E6 chinh và E2 nhe riêng lẻ. QC lo6 có **12 box: 5 OK, 5 E2 nhe, 2 E2 chinh**, nhóm giữ Release và ghi lỗi lẻ vào TK-03. Các lỗi còn lại cho thấy hạ trung vị chưa bảo đảm mọi box đúng.

   Để kiểm trên box khác, dùng đúng lo6_fixed.json/hash trong QC, chọn box không trùng lượt chẩn đoán và ở frame khác, xem Side/nền sát vật và camera, rồi ghi mã người xem vào audit_log.csv. Hai box P4 đã ghi cùng frame, nên tôi không nói đã đủ xác minh ở 2 frame hoặc tự nhận tôi đã xem. Nếu phép sửa tạo lỗi mới, làm chỉ số xấu đi hoặc quan sát mâu thuẫn thì so với bản gốc và hoàn tác phép sửa đó. Không dùng mức giảm cost T1 thay cho kiểm chứng sửa lo6.

3. **Nếu sau sửa chỉ còn 7 box đủ điều kiện QC?** Chọn **Hold**, xem hết 7 box, ghi số thực tế và lý do trong decision.md; trong diagnosis.json ghi verdict=Hold, qc_shortfall nêu còn 7 box trong bán kính 50 m và root_cause phù hợp bằng chứng. Giữ Hold đến lúc nộp, không bù box từ lô khác để coi lô này đã đạt 8 box; việc bù chỉ giúp mẫu toàn nhóm đủ 60 khi còn đủ box. Đây là câu trả lời theo quy định T6, chưa phải tình huống đã xảy ra với lô nào của nhóm.

## Bằng chứng

- [Kế hoạch kiểm định](../../ket-qua/audit_plan.md)
- [Báo cáo T1 đang làm](../../ket-qua/prelabel_report.md)
- [Nhật ký sửa có số trước/sau](../../ket-qua/fix_log.csv), [nhật ký mở box và mã người xem](../../ket-qua/audit_log.csv).
- [QC nhóm](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md), [chẩn đoán](../../ket-qua/diagnosis.json).
- [5 slide tổng hợp](../../ket-qua/present.pdf): slide 1 phép sửa, slide 2 ngân sách, slide 3 cảnh báo đúng/nhầm, slide 4 quyết định và điều bỏ sót, slide 5 bài học tin model.
