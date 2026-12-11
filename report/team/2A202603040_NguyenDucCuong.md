# Báo cáo cá nhân · Day 25

- **MSSV:** 2A202603040
- **Họ và tên:** Nguyễn Đức Cường
- **Nhóm:** T005
- **Mã vai:** P3 · Phụ trách nhật ký (audit_log, fix_log, ngân sách 40 lượt, báo cáo lỗi model, phiếu lỗi); giữ task CVAT `lo5`

## 1. Phần việc đã thực hiện

- **Chuẩn bị:** giải mã gói `d25-lots.enc` bằng `labkit.vault` trên máy P3 (đủ `lo1`–`lo6`), tạo task CVAT `D25-T005-lo5` bằng `prelabel.py create --lot 5`, chạy `check_setup.py --data data --counts` (6 frame/lô, 145–220 box/lô).
- **T2 · Ngân sách:** đối chiếu 3 phương án chia 40 lượt (P1 24/12/4, nháp P3, gợi ý P2 21/9/10) và đề xuất giữ bảng P1 vì kế hoạch không được sửa theo kết quả T3; P2 đồng ý. Theo dõi lượt mở: nhóm dùng **8/40** (`scripts/audit_report.py`), không vượt ngân sách.
- **T3 · Kiểm script:** chạy lại `src/batch_checks.py` của P2 trên máy P3 — `batch_report.json` và `flags.csv` khớp từng byte; tổng hợp bảng cờ theo batch × class × khoảng cách.
- **Nhật ký:** soạn mẫu 7 trường cho nhóm báo lượt mở box; sửa quy ước sau khi P1 chỉ ra `box_id` là vị trí `p<n>` trong frame, khác `pp_id` trên CVAT (vd. `lo6 s02f34 p7` có `pp_id=253`).
- **T4 · Phân tích hỗ trợ:** tôi **không có lượt mở box nào được ghi** trong `audit_log.csv` (8 lượt đều do P4). Phần tôi làm là thử phép sửa trên bản nháp ngoài `ket-qua/` để đo trước–sau: lo4 scale Car, lo6 `dz −0,5`, lo2 `dx −0,7`; từ đó phát hiện lệch của lo2 đổi dấu theo phía xe (mục 2) và cảnh báo nhóm không sửa lo2 bằng một phép dịch chung. Soạn danh sách box đề xuất mở cho từng người.
- **T5:** viết bản đầu `ket-qua/model_defect_report.md` (bảng class × khoảng cách × batch, nguyên nhân gốc dự kiến, so với Day 24 có số và frame/ID); P4 cập nhật kết quả T4–T6.
- **T6 · QC lo5:** chấm 10 box lo5 trong `qc.csv` (reviewer P3): 6 OK, 3 E2 `nhe`, 1 E2 `chinh` → lo5 1/10 lỗi `chinh`, gợi ý Release.

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công đáng kể nhưng chưa dùng thẳng được (P1 sửa trên s04f00, tôi đọc số để cùng viết báo cáo) | Pre-label → bản T1: giữ 10, sửa 3, xóa 2, thêm 1, công 3,1; so với v1 Day 24 công còn lại giảm 8,1 → 6,0 | Công thức cost không tính sửa occluded (pp_id 7/9 phải sửa riêng ở v4) → ghi E8 riêng, không suy ra 10 box "giữ" là đúng hoàn toàn |
| Batch của tôi ở vòng 1 (lo5) | lo5 không có lỗi hàng loạt (L-NONE) | Car 4,12 × 1,74 × 1,50 m, 69% trong Bảng 4.3; đáy − nền +0,143 m; lệch tâm 0,042 m; Cyclist ngược > 135° chỉ 3/23 = 13% | Vẫn mở ngẫu nhiên để tránh bỏ sót: P4 mở 3 box (pp_id 590, 491, 207) đều OK; QC 10 box chỉ 1 lỗi `chinh` |
| Batch của tôi ở vòng 2 (lo3, lo4) | lo4 L-SIZE trên Car, sửa được bằng scale; lo3 chưa đủ bằng chứng L-YAW | lo4 Car 3,54 × 1,49 × 1,27 m, 0% trong Bảng 4.3 (batch khác 51–69%), Cyclist cùng batch bình thường 97%. Thử scale 1,14/1,17/1,17 giữ đáy → 4,04 × 1,74 × 1,49 m, 54% trong bảng, E3 49 → 2. lo3 Cyclist ngược 7/17 cặp (dưới mức 20 cặp của kế hoạch) | lo3 phải xem camera: P4 mở 3 box, 1 box là cái cây (E6, box ma), 2 box đúng hướng → bác bỏ L-YAW. lo4 nhóm chốt scale 1,17 → 60,7% trong bảng, QC 10 box 0 lỗi `chinh` |
| Batch của tôi ở vòng 3 (lo1, lo2) | lo2 L-XY của script ban đầu là cảnh báo nhầm; lo1 tôi đã bỏ sót L-XY | lo2: Car ở x > 0 có dx −1,56 m, ở x < 0 có dx +1,21 m (batch khác −0,71…−0,82 / +0,73…+0,80) → lệch hướng tâm, không phải dịch hằng; thử `dx −0,7` làm 4 Car phía đối diện thành box rỗng (E6 1 → 5) | Nhóm sửa rule XY khử sai số hướng tâm: lo2 hết cờ (L-NONE, Release), lo1 lộ L-XY (Cyclist 0,415 m, Car 0,304 m) và được sửa `dx −0,40, dy +0,35` → 0,060 / 0,118 m |
| Một cảnh báo của script mà tôi cho là nhầm | `lo2 L-XY` (Car, shift 0,556 m, n = 61) | Tính theo hướng ra xa cảm biến, lo2 chỉ lệch thêm −0,30 / −0,46 / −0,30 m ở ≤ 15 / 15–30 / 30–50 m so với lo1/lo3/lo5; phần lớn lệch tâm điểm là do LiDAR chỉ thấy mặt gần của xe; Car lo2 còn sát kích thước xe điển hình (4,39 × 1,83 × 1,56) | Báo L-* cho batch không lỗi bị trừ điểm → giữ lo2 Release không sửa; ví dụ TK-02 `s01f44/p21` (dx +2,03 m) ngược chiều chính là dấu hiệu đó |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 `s05f19/p17` Car (pp_id 680) — E2 | Box dày điểm (867 điểm), ôm thân xe tốt nên dễ cho OK, nhưng đáy − nền +0,49 m | Ghi E2 `nhe` trong QC; lỗi lẻ, không đủ để gọi lo5 lỗi hàng loạt (3 E2 nhẹ đổi dấu ±) |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Tôi từng đề xuất sửa lo2 bằng `--dx -0.7` vì phép thử làm lệch tâm giảm 0,556 → 0,106 m. Khi tách theo phía xe, tôi thấy lệch đổi dấu nên rút lại đề xuất — chỉ nhìn một chỉ số giảm là chưa đủ, phải xem phép sửa có tạo lỗi mới (E6 tăng 1 → 5) không. Điều tôi còn phân vân: tôi đã coi lệch hướng tâm của lo1 (−0,96 m) là "mức tự nhiên" để so lo2, trong khi lo1 thật ra có L-XY riêng — mốc đối chứng của tôi bị lẫn một batch lỗi, nên con số "lo2 chỉ lệch thêm 0,3–0,46 m" cần tính lại với mốc chỉ gồm lo3/lo5.

## 3. Exit ticket

1. **Lỗi hàng loạt của batch khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi một box (E1–E8) là sai lẻ tẻ, phân tán, mỗi box một kiểu; lỗi hàng loạt là cùng một sai lệch lặp trên cả class hoặc cả batch, không phụ thuộc khoảng cách hay frame, nên đo được bằng trung vị cả batch và sửa bằng một phép biến đổi chung. Ví dụ **`L-Z` ở lo6**: trung vị đáy − nền của Car là **+0,518 m (n = 128)** và Cyclist **+0,555 m (n = 59)**, trong khi 5 batch còn lại chỉ +0,03…+0,21 m; cờ E2 Car của lo6 cao ở **mọi** khoảng cách (29/32 ở ≤ 15 m, 32/51 ở 15–30 m, 30/45 ở 30–50 m) so với lo1 chỉ 9/29, 18/55, 23/57. Người khác xác minh bằng cách chạy `python src/batch_checks.py data --out ...` trên `data/lo6/prelabel.json` và đọc `median_dz_ground_car`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Giữ khi chỉ số của đúng lỗi đó về mức các batch tốt **và** không làm xuất hiện lỗi mới; hoàn tác nếu một chỉ số khác xấu đi. Ví dụ giữ: lo4 scale Car — tỉ lệ trong Bảng 4.3 **0% → 54%** (bản thử của tôi) / 60,7% (bản nhóm chốt, ngang lo3 60,9%), cờ E3 lo4 **49 → 2**, không phát sinh cờ batch mới. Ví dụ hoàn tác: lo2 `dx −0,7` làm lệch tâm giảm 0,556 → 0,106 m nhưng E6 tăng **1 → 5** (4 Car ở phía x < 0 bị đẩy khỏi thân xe) → bỏ. Xác minh trên box khác: mở ít nhất 2 box **không trùng** box đã mở ở vòng 2, trên tệp `_fixed.json`, xem view bên/BEV box có ôm thân xe không, ghi `opened=Y` vào `audit_log.csv`; ở lo4 thêm bằng QC 10 box sau sửa: 0 lỗi `chinh`.

3. **Nếu batch sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Chọn **Hold** và giữ Hold đến lúc nộp, vì 7 box < 8 box tối thiểu mỗi batch nên không đủ bằng chứng QC. Lệnh `qc_sample.py draw` sẽ lấy cả 7 box của batch đó và bù box từ batch khác cho đủ 60; nhóm xem hết 7 box. Ghi `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"` cho batch đó trong **`ket-qua/diagnosis.json`**, kèm `root_cause` hợp lệ (`nhãn`/`model`/`cảm biến`/`quy trình`) vì Hold thiếu root_cause chỉ được nửa điểm; ghi lý do và số box thực tế vào **`ket-qua/decision.md`**.

## 4. Dùng AI

AI (Claude) hỗ trợ tôi: dựng công cụ ghi nhật ký, chạy lại script, thử phép sửa trên bản nháp và tách lệch tâm lo2 theo phía xe. Tôi kiểm lại bằng cách chạy lại `src/batch_checks.py` và so `flags.csv` trước/sau trên dữ liệu thật; không đưa ảnh camera, point cloud hay dữ liệu VF lên dịch vụ AI. Một lỗi do AI gợi ý ban đầu (gọi `box_id` là `pp_id`) đã được P1 phát hiện và sửa.
