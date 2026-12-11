# Báo cáo cá nhân · Hoàng Nhật Anh · Day25

- MSSV: 2A202603183
- Nhóm: T005
- Mã vai: P1
- Trạng thái: đã cập nhật theo hồ sơ nhóm tại lock-d25 và bổ sung 5 slide; phần quan sát cá nhân chưa có nhật ký vẫn ghi rõ giới hạn.

## Phần việc

Theo kế hoạch, P1 phụ trách kế hoạch audit, mã lỗi, luật quyết định/nguyên nhân gốc, nhắc giờ/đổi vòng và slide. T4: vòng 1 đọc báo cáo lo1/lo2, vòng 2 mở và sửa lo6, vòng 3 xác minh lo5.

Hồ sơ đã chuẩn bị với hỗ trợ AI: TEAM.md và audit_plan.md. Ngân sách đã thống nhất 24 lượt kiểm vòng 2, 12 lượt vòng 3, 4 dự phòng, tổng 40; đầu phiên nhóm xác nhận chưa mở box Day25. Đã nhận/tái lập gói P2 cập nhật 17C3001B1E22 và đưa các file T3 đã kiểm vào repo. Ngưỡng n≥15 được ghi nhận sau khi xem T3 trong mục 5 kế hoạch, giữ bản đầu để truy vết.

Cập nhật sau khi kéo commit 628fdf9: nhóm đã khóa T1–T6 ở c964a39, có 3 phép sửa cho lo1/lo4/lo6, báo cáo sau sửa hết cờ cấp lô, QC 60 dòng hợp lệ và quyết định Release cả 6 lô. Tôi tổng hợp 5 slide từ hồ sơ này, tái lập báo cáo trước/sau, kiểm phép biến đổi của 3 file fixed và đối chiếu hash mẫu QC. Các lượt mở T4 trong audit_log.csv đều là P4, không phải lượt xem của tôi. qc.csv có 17 dòng gán reviewer=P1 cho lo1/lo2 do nhóm cung cấp. Tôi đã đối chiếu danh sách và hash, chưa có ghi nhận riêng để xác nhận tôi tự xem/chấm 17 box đó. Kiểm tra cấu trúc/hash chưa thay cho quan sát bằng mắt.

## Phiếu ghi trong lúc làm

| Phần | Kết luận của P1 | Dấu hiệu đã kiểm | Việc tiếp theo |
| --- | --- | --- | --- |
| T1 · Frame Day24 | Đã xuất v4: 14 box; pp_id14 là Pedestrian; pp_id7/9 occluded=true | Đọc bản Save task58/job58: v4 chỉ đổi hai thuộc tính che khuất so với v3, không đổi hình học/nhãn; cost 3,1 / 8,1 / 6,0; còn 2 cờ E8 chưa xác minh ở 3/14 | Bổ sung 3 box tin và tình trạng vật thiếu; xác nhận nguồn v1 cho T1 |
| Vòng 1 · lo1, lo2 | Bản P2 ban đầu cảnh báo lo2 L-XY; bản khóa dùng luật XY mới và chuyển cờ sang lo1 | Bản cũ: lệch tâm điểm Car lo2 0,556 m. Hồ sơ sửa giữ lại của lo1: world_shift Cyclist 0,415 xuống 0,060 m, Car 0,304 xuống 0,118 m | Hai cách đo khác nhau; không ghép số cũ và mới thành cùng một chỉ số. Chưa có lượt mở lo1/lo2 trong nhật ký T4 |
| Vòng 2 · lo6 | Tôi đọc kết quả nhóm sửa dz=-0,48 m; chưa có lượt mở mang mã P1 | Car đáy−nền +0,518 xuống +0,038 m, Cyclist +0,555 xuống +0,075 m; P4 ghi 2 box sau sửa ở s01f43/p9 và p15 | Hai box ở cùng frame, còn E6/E2 lẻ. Chưa coi đó là quan sát của P1 hoặc đã đủ đối chiếu ở 2 frame |
| Vòng 3 · lo5 | P4 ghi 3 lượt ở vòng 2 đều OK; QC nhóm có 10 dòng lo5 | QC lo5: 6 OK, 3 E2 nhe, 1 E2 chinh; nhóm Release | Chưa có lượt xác minh vòng 3 mang mã P1, không tự ghi đã làm |
| Một cảnh báo script có thể nhầm | Chưa xác minh ca Day25 | Day24 từng có cờ nền nhầm; chưa suy rộng sang Day25 | Ghi đúng frame/box, số đo và view sau khi kiểm |
| Một box định giữ nhưng phải sửa | Chưa có ca được P1 xác minh trong Day25 | Chưa có | P1 tự ghi sau thao tác thật |

Một nhận định tôi cập nhật sau khi đọc hồ sơ mới: tôi từng dùng luật XY thô để lưu ý lo2, nhưng bản khóa đổi cách đo để khử sai số hướng tâm, giữ lo2 và sửa lo1. Đây là cập nhật từ phân tích và bằng chứng nhóm, không phải quyết định tôi đổi sau một lượt mở box cá nhân. Hồ sơ chưa kèm đáp án Coach/T7 để đối chiếu điều bỏ sót với đáp án chính thức.

## Exit ticket — bản nháp để P1 kiểm lại trước nộp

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
