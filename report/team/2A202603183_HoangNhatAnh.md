# Báo cáo cá nhân · Hoàng Nhật Anh · Day25

- MSSV: 2A202603183
- Nhóm: T005
- Mã vai: P1
- Trạng thái: bản nháp đang làm; chưa phải báo cáo hoàn thành.

## Phần việc

Theo kế hoạch, P1 phụ trách kế hoạch audit, mã lỗi, luật quyết định/nguyên nhân gốc, nhắc giờ/đổi vòng và slide. T4: vòng 1 đọc báo cáo lo1/lo2, vòng 2 mở và sửa lo6, vòng 3 xác minh lo5.

Hồ sơ đã chuẩn bị với hỗ trợ AI: TEAM.md và audit_plan.md. Ngân sách đã thống nhất 24 lượt kiểm vòng 2, 12 lượt vòng 3, 4 dự phòng, tổng 40; đầu phiên nhóm xác nhận chưa mở box Day25. Đã nhận/tái lập gói P2 cập nhật 17C3001B1E22 và đưa các file T3 đã kiểm vào repo. Ngưỡng n≥15 được ghi nhận sau khi xem T3 trong mục 5 kế hoạch, giữ bản đầu để truy vết; chưa có chẩn đoán xác nhận trên CVAT hoặc quyết định cuối.

## Phiếu ghi trong lúc làm

| Phần | Kết luận của P1 | Dấu hiệu đã kiểm | Việc tiếp theo |
| --- | --- | --- | --- |
| T1 · Frame Day24 | Đã xuất v4: 14 box; pp_id14 là Pedestrian; pp_id7/9 occluded=true | Đọc bản Save task58/job58: v4 chỉ đổi hai thuộc tính che khuất so với v3, không đổi hình học/nhãn; cost 3,1 / 8,1 / 6,0; còn 2 cờ E8 chưa xác minh ở 3/14 | Bổ sung 3 box tin và tình trạng vật thiếu; xác nhận nguồn v1 cho T1 |
| Vòng 1 · lo1, lo2 | Gói P2 mới trả lo1 L-NONE có evidence, lo2 L-XY; chưa xác minh bằng mắt | Đã tái lập: lo1 yaw 9/35=25,7%; Car lo2 lệch tâm điểm 0,556 m; n15 đã thống nhất | Dùng số đo chọn box theo vòng; kiểm camera/nền và không suy từ cờ sang lỗi xác nhận |
| Vòng 2 · lo6 | Chưa mở box | Chưa có | Ghi từng lượt xem và kết quả xác minh, phối hợp sửa nếu có đủ bằng chứng |
| Vòng 3 · lo5 | Chưa xác minh sau sửa | Chưa có | Xem ít nhất 2 box khác trên bản cuối nếu có phép sửa |
| Một cảnh báo script có thể nhầm | Chưa xác minh ca Day25 | Day24 từng có cờ nền nhầm; chưa suy rộng sang Day25 | Ghi đúng frame/box, số đo và view sau khi kiểm |
| Một box định giữ nhưng phải sửa | Chưa có ca được P1 xác minh trong Day25 | Chưa có | P1 tự ghi sau thao tác thật |

Một quyết định P1 đã đổi sau khi mở box: chưa có; bổ sung trước khi làm slide 4. Không dùng kinh nghiệm Day24 thay cho một quyết định đã đổi trong Day25.

## Exit ticket — bản nháp để P1 kiểm lại trước nộp

1. **Lỗi hàng loạt khác lỗi một box thế nào?** Lỗi hàng loạt có dấu hiệu lặp trên một phạm vi đủ mẫu, thay vì chỉ một box sai. Ví dụ đang cần xác minh là lo6 L-Z: báo cáo P2 đo 128 Car, trung vị đáy−nền +0,518 m, vượt ngưỡng 0,30 m. Đây là cảnh báo chưa xác nhận. Để kết luận, tôi cần kiểm ít nhất 2 box ở 2 frame, đối chiếu nền sát vật và camera, đồng thời so với lô đối chứng. Nền do script ước lượng có thể lẫn mặt đường khác; một số đo trung vị chưa thay cho kiểm bằng mắt. Nguồn số: batch_report.json, evidence của lo6.

2. **Sau sửa, giữ hay hoàn tác dựa vào gì?** Tôi chỉ giữ khi đo lại cùng chỉ số trên cùng phạm vi cho kết quả tốt hơn, camera/nền phù hợp và ít nhất 2 box khác xác minh không phát sinh lỗi mới; nếu sai nền, làm hỏng box khác hoặc bằng chứng mâu thuẫn thì hoàn tác/chưa giữ phép sửa. Với nghi vấn lo6, số trước sửa đang có là trung vị đáy−nền Car +0,518 m. **Chưa có phép sửa T4 được ghi, chưa có số sau sửa hoặc box xác minh**, nên câu này chưa đủ bằng chứng thực nghiệm để chốt. Không dùng mức giảm cost T1 8,1 → 6,0 thay cho kiểm chứng phép sửa lo6.

3. **Nếu sau sửa chỉ còn 7 box đủ điều kiện QC?** Chọn **Hold**, xem hết 7 box, ghi số thực tế và lý do trong decision.md; trong diagnosis.json ghi verdict=Hold, qc_shortfall nêu còn 7 box trong bán kính 50 m và root_cause phù hợp bằng chứng. Giữ Hold đến lúc nộp, không bù box từ lô khác để coi lô này đã đạt 8 box; việc bù chỉ giúp mẫu toàn nhóm đủ 60 khi còn đủ box. Đây là câu trả lời theo quy định T6, chưa phải tình huống đã xảy ra với lô nào của nhóm.

## Bằng chứng

- [Kế hoạch kiểm định](../../ket-qua/audit_plan.md)
- [Báo cáo T1 đang làm](../../ket-qua/prelabel_report.md)
- Sau khi có dữ liệu: bổ sung dòng audit/fix, ticket do P1 viết và số slide liên quan.
