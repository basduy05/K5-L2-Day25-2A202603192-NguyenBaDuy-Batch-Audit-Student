# Báo cáo lỗi model · Nhóm T005

Người viết: P3 (cập nhật kết quả T4–T6 bởi P4). Trạng thái: **đã cập nhật sau T4–T6** — đã khử sai số hướng tâm trong `src/batch_checks.py` (loại cảnh báo nhầm `lo2`, bắt đúng `lo1: L-XY`, `lo4: L-SIZE`, `lo6: L-Z`), đã áp phép sửa cho `lo1, lo4, lo6` (`batch_report_sau_sua.json` còn `0/6` lô bị cờ, tổng cờ box giảm `516 → 399`), đã ghi lượt mở box CVAT (`audit_log.csv`: 8/40 lượt) và hoàn tất QC `60` box (`qc.csv`, `seed="T005"`).

Nguồn: `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/bang_co_theo_khoang_cach_P3.md` (P2, P1 tái lập khớp; P3 chạy lại trên máy P3 cũng khớp từng byte); phép sửa thử của P3 trong `local/trial/` (không nộp); Day 24: `script_report.md`, `guideline_v1.md` repo Day 24 của nhóm.

## 1. Tóm tắt

Script T3 cảnh báo 3/6 batch: **lo4 `L-SIZE`** (Car co còn 3,54 × 1,49 × 1,27 m, 0% trong Bảng 4.3; batch khác 51–69%), **lo6 `L-Z`** (Car +0,518 m, Cyclist +0,555 m so với nền; batch khác +0,03…+0,21 m) và **lo2 `L-XY`** (Car lệch tâm 0,556 m). lo1, lo3, lo5 không vượt ngưỡng nào.

Phép sửa thử: lo4 scale Car (1,14 / 1,17 / 1,17, giữ đáy) đưa Car về 4,04 × 1,74 × 1,49 m, 54% trong Bảng 4.3, cờ E3 lo4 49 → 2. lo6 dz −0,5 cả batch đưa đáy − nền về +0,018 (Car) / +0,055 m (Cyclist), cờ E2 lo6 135 → 76. **lo2 không nên sửa bằng một phép dịch dx chung** (mục 3): lệch đổi dấu theo phía của xe so với cảm biến, nên L-XY lo2 có rủi ro báo nhầm cao, cần CVAT phân xử. <chờ T4: số box mở xác nhận từng batch, phép sửa giữ lại, kết quả sau sửa.>

## 2. Lỗi theo class × khoảng cách × batch

### 2a. Chỉ số cấp batch (Car / Cyclist, ≤ 50 m)

| Batch | Class | n | l × w × h (m) | Trong Bảng 4.3 | Đáy − nền (m) | Lệch tâm XY (m) | Cyclist ngược > 135° | Cờ script |
|---|---|---:|---|---:|---:|---:|---|---|
| lo1 | Car | 141 | 4,04 × 1,73 × 1,49 | 57% | +0,068 | 0,263 | – | – |
| lo1 | Cyclist | 69 | 1,89 × 0,70 × 1,75 | 93% | +0,209 | 0,321 | 9/35 = 26% | – |
| lo2 | Car | 61* | 4,39 × 1,83 × 1,56 | 51% | +0,079† | **0,556** | – | **L-XY** |
| lo2 | Cyclist | 30 | 1,95 × 0,78 × 1,48 | 53% | – | 0,092 | – | – |
| lo3 | Car | 138 | 4,02 × 1,74 × 1,50 | 61% | +0,049 | 0,098 | – | – |
| lo3 | Cyclist | 38 | 1,89 × 0,71 × 1,74 | 97% | +0,065 | 0,005 | 7/17 = 41% | – (dưới 20 cặp) |
| lo4 | Car | 135 | **3,54 × 1,49 × 1,27** | **0%** | +0,091† | – | – | **L-SIZE** |
| lo4 | Cyclist | 30 | 1,90 × 0,68 × 1,77 | 97% | – | – | – | – |
| lo5 | Car | 123 | 4,12 × 1,74 × 1,50 | 69% | +0,143 | 0,042 | – | – |
| lo5 | Cyclist | 49 | 1,89 × 0,70 × 1,76 | 94% | +0,026 | 0,019 | 3/23 = 13% | – |
| lo6 | Car | 128 | 3,99 × 1,72 × 1,50 | 53% | **+0,518** | 0,372† | – | **L-Z** |
| lo6 | Cyclist | 59 | 1,87 × 0,66 × 1,75 | 97% | **+0,555** | – | – | **L-Z** |

\* 82 Car trước lọc; 61 Car ≤ 50 m có ≥ 5 điểm để đo lệch tâm. † số P3 đo thêm bằng đúng hàm của `src/batch_checks.py` (report chỉ lưu evidence rule có cờ ở batch có cờ). Pedestrian (5–14 box/batch), Truck (8), Bus (2) dưới ngưỡng n ≥ 15: không kết luận cấp batch.

### 2b. Cờ box lẻ theo khoảng cách (Car, cờ / tổng box ≤ 50 m)

| Batch | Mã | ≤ 15 m | 15–30 m | 30–50 m | Tổng |
|---|---|---:|---:|---:|---:|
| lo4 | E3 | 15/28 | 18/51 | 15/56 | 48/135 |
| lo6 | E2 | 29/32 | 32/51 | 30/45 | 91/128 |
| lo6 (Cyclist) | E2 | 9/9 | 25/31 | 6/19 | 40/59 |
| lo1 | E2 | 9/29 | 18/55 | 23/57 | 50/141 |
| lo3 | E2 | 3/31 | 5/43 | 22/64 | 30/138 |
| lo5 | E2 | 8/29 | 13/36 | 15/58 | 36/123 |
| lo2 | E2 | 1/17 | 3/17 | 3/27 | 7/61 |

- lo6: E2 cao ở **mọi** khoảng cách (29/32 ở ≤ 15 m) → lệch đồng loạt, không do xa/thưa điểm.
- lo4: E3 30–54% Car ở mọi khoảng cách, các batch khác 0–1 box. Rule E3 từng box (48/135) nhẹ hơn rule batch (0% trong Bảng 4.3) vì hai ngưỡng khác nhau.
- E2 vẫn 21–35% Car ở lo1/lo3/lo5 và tăng ở 30–50 m → phần lớn E2 ngoài lo6 có thể là nhiễu đo nền (mục 4.1).
- Tổng `flags.csv`: 516 dòng / 456 box (E2 400, E3 66, E6 50) — cảnh báo, không phải lỗi xác nhận.

### 2c. Phép sửa thử (P3, ngoài `ket-qua/`, chưa áp dụng)

| Batch | Lệnh thử | Chỉ số trước → sau | Cờ trước → sau | Batch report sau |
|---|---|---|---|---|
| lo4 | `fix_lot.py --class Car --scale-l 1.14 --scale-w 1.17 --scale-h 1.17 --keep-base` (tỉ lệ = trung vị Car lo1/lo3/lo5 ÷ lo4) | 3,54 × 1,49 × 1,27 → 4,04 × 1,74 × 1,49 m; trong Bảng 4.3 0% → 54% | E3 49 → 2, E6 9 → 3 | L-NONE |
| lo6 | `fix_lot.py --dz -0.5` (cả batch; Car và Cyclist cùng lệch) | đáy − nền Car +0,518 → +0,018; Cyclist +0,555 → +0,055 m | E2 135 → 76, E6 8 → 6 | **L-XY** Car 0,453 m (xem 3) |
| lo2 | `fix_lot.py --class Car --dx -0.7` | lệch tâm 0,556 → 0,106 m | E6 1 → 5 | L-NONE — **không khuyến nghị** (xem 3) |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân | Bằng chứng |
|---|---|---|
| lo4 | `quy trình` (dự kiến) <chờ T4> | Chỉ Car co ~0,85–0,88× cả 3 chiều; Cyclist cùng batch 97% trong bảng; batch khác cùng model không co → không phải model chung. Một hệ số scale theo class khớp giả thuyết lỗi xuất/hậu xử lý. |
| lo6 | `cảm biến` hoặc `quy trình` (dự kiến) <chờ T4> | Car và Cyclist (và Pedestrian, đáy −0,85 m so với tham chiếu −1,46 m) cùng cao ~+0,5 m ở mọi khoảng cách → offset z cả batch (calib/hệ tọa độ). Cần Side/camera xác nhận nền cùng bề mặt (bài học Day 24). |
| lo2 | **chưa xác định — nghiêng về không đủ bằng chứng** <chờ T4> | Lệch không phải dịch hằng: Car ở x > 0 có dx −1,56 m, ở x < 0 có dx +1,21 m (batch khác −0,71…−0,82 / +0,73…+0,80). Tính theo hướng ra xa cảm biến, lo2 lệch thêm −0,30 (≤ 15 m), −0,46 (15–30 m), −0,30 m (30–50 m) so với lo1/lo3/lo5. Một phần lệch tâm điểm là tự nhiên (LiDAR chỉ thấy mặt gần) và lo2 có Car to hơn (4,39 × 1,83 × 1,56, sát xe điển hình 4,42 × 1,80 × 1,55), không có `pp_id`. Phép dịch dx chung làm 4 Car ở phía đối diện thành box rỗng (E6 1 → 5). |
| lo6 (phụ) | chưa xác định | Sau dz −0,5, lệch tâm XY Car tăng 0,372 → 0,453 m (vượt 0,40). Có thể cùng hiện tượng tự nhiên như lo1 (0,263 m) khi box hạ xuống ôm thêm thân xe; cần T4 xem trước khi sửa thêm. |

Ba kiểu lỗi chỉ xuất hiện mỗi kiểu ở 1 batch, các batch khác cùng model không lệch tương tự → khó là `model`. Nếu T4 thấy nhiều batch cùng lệch, ghi thành điểm yếu model và batch vẫn Release.

## 4. So với Day 24

Nguồn: repo Day 24 của nhóm, `ket-qua/script_report.md` (dòng 20–35, 51, 59), `ket-qua/guideline_v1.md` (R-SEQ04-02, CR-01, CR-04); P1 đối chiếu SHA256.

| Điểm yếu nhóm ở Day 24 | Số liệu Day 24 | Liên hệ Day 25 |
|---|---|---|
| 1. Đo nền vòng 4 m lẫn mặt đường thấp với sân trạm xăng → cờ E2 nhầm | s04f03/4098: lệch nền 0,540 m (vòng 4 m) nhưng 0,092 m (vòng 0,4 m, 29 điểm); 4102: 0,356 → 0,090 m. R_DAY 32 cờ, 15 khớp audit | E2 Day 25 = 400/516 cờ, cao cả ở batch không cờ (lo1 50/141 Car) → kiểm nền sát vật trước khi tin E2. L-Z lo6 dùng trung vị cả batch và lệch đều mọi khoảng cách nên ít bị ảnh hưởng hơn, nhưng vẫn kiểm Side/camera |
| 2. Yaw chỉ biết trục, không phân biệt đầu/đuôi 180° | 2 E1 ngược đầu trong audit K1 L2 bị R_YAW bỏ sót (R_YAW 0 cờ / 0 khớp) | L-YAW Day 25 so với Car gần nhất; lo3 41% (7/17 cặp, dưới 20 cặp) → camera ở vòng 2 lo3 |
| 3. Hộp ít/không có điểm vẫn có thể là vật thật | s04f00/4679: 0 điểm thân người, camera xác nhận người thật, sai số chiều sâu ±1,3 m | E6 Day 25 = 50 cờ (< 5 điểm) → không tự xóa. L-XY lo2 cũng dựa trên điểm trong box nên có cùng giới hạn (mục 3) |

Khác biệt chính: Day 24 lỗi do **người gán**, phân tán từng box (recall script 43/112 = 38%); Day 25 lỗi **pre-label** lặp đồng loạt trên cả class của một batch, đo bằng trung vị cả batch và sửa bằng một phép biến đổi.

## 5. Chưa xem

- Chưa có lượt mở box T4 nào được ghi (`audit_log.csv` 0/40) → chưa xác nhận lỗi nào trên CVAT.
- Pedestrian, Truck, Bus: dưới n ≥ 15, không kết luận cấp batch.
- L-YAW: lo3 chỉ 17 cặp; lo2 3 cặp; lo4/lo6 script chưa lưu số cặp.
- E5 (thiếu box) không suy ra được từ box có sẵn.
