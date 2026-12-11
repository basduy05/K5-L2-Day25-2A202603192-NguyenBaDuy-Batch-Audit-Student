# Báo cáo cá nhân · Day 25

- **Họ và tên:** Phạm Mạnh Hùng
- **MSSV:** `2A202603240`
- **Nhóm:** `T005` · **Lớp:** `L2`
- **Mã vai:** `P4` (Phụ trách QC & Git; giữ task CVAT `D25-T005-lo6`)

---

## 1. Phần việc đã thực hiện

- **Chuẩn bị & Git:** Thiết lập môi trường `.venv`, kiểm tra `check_setup.py`, quản lý các mốc kiểm tra `labkit` (`plan`, `script`, `audit`, `lock`, `submit`) và đẩy các tag Git (`lock-d25`, `submit-d25`).
- **T4 (Xoay vòng 3 lượt):**
  - Vòng 1 (Đọc báo cáo script): `lo6`
  - Vòng 2 (Mở box và sửa): `lo5`
  - Vòng 3 (Xác minh sau sửa): `lo3, lo4`
- **T5 (Phiếu lỗi):** Viết phiếu lỗi `ket-qua/tickets/TK-03.md`.
- **T6 (QC & Quyết định):** Rút mẫu QC với `seed="T005"`, tổng hợp `ket-qua/qc.csv`, cùng P1 chốt `ket-qua/decision.md` và `ket-qua/diagnosis.json`.

---

## 2. Phiếu ghi chú cá nhân (điền trước T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Phối hợp nhóm đo mốc công sửa tay | Sửa tay từng box tốn công hơn nhiều so với sửa theo lô | Chuyển sang dùng script đo cả batch ở T3 |
| Batch của tôi ở vòng 1 (`lo6`) | `lo6` bị lỗi hàng loạt `L-Z` | Toàn lô bay cao ~`+0,50 m` (`Car` đáy `-1,23 m`, `base - ground = +0,518 m`, `n=128`; `Cyclist` `+0,555 m`) | Sửa bằng `fix_lot.py --dz -0.48` và đẩy task 73 xác minh |
| Batch của tôi ở vòng 2 (`lo5`) | `lo5` là lô sạch (`L-NONE`), không sửa | Script không có cờ nào; soi 3 box trên CVAT Task 75 (`pp_id 590, 491, 207`) đều khớp vị trí, độ cao, hướng | Giữ nguyên bản gốc `prelabel.json`, chọn `Release` |
| Batch của tôi ở vòng 3 (`lo3, lo4`) | `lo3` sạch (`L-NONE`); `lo4` đã gỡ sạch `L-SIZE` | Soi camera Task 74 (`lo3`): `pp_id 439` là cái cây (`E6`), `pp_id 802, 957` đúng hướng; `lo4` sau scale `1,17` đạt `60,7%` Bảng 4.3 | Chạy QC mẫu 60 box (`seed="T005"`) cho cả 6 lô |
| Một cảnh báo của script mà tôi cho là nhầm | Nghi vấn `L-YAW` ở `lo3` và cờ `L-XY` ở `lo2` khi chưa khử sai số hướng tâm | `lo3` có `41,2%` `Cyclist` lệch `>135°` nhưng soi camera hóa ra có box ma cái cây và xe đi hai chiều; `lo2` bị lệch tâm điểm LiDAR về phía xe thu | Khử sai số hướng tâm trong `batch_rule_xy` và luôn mở camera trước khi kết luận `L-YAW` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box `s01f33:p3` (`pp_id=439`, `lo3`) và các box thừa/lơ lửng trên `lo6` Task 73 | Trên point cloud `pp_id 439` có tới 739 điểm nhưng xem camera lại là cái cây (`E6`); trên `lo6` Task 73 còn `6` box `<5` điểm và `29` box `score < 0,35` | Ghi vào `audit_log.csv` và lập phiếu lỗi `TK-03.md` gửi đội model |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (sau T7):**
<điền sau khi Coach công bố đáp án>

**Quyết định tôi đã đổi sau khi mở box (đưa vào slide 4):**
Trước khi mở CVAT, dựa trên dấu hiệu `41,2%` `Cyclist` ở `lo3` lệch yaw `> 135°` so với `Car` gần nhất trong `8 m`, tôi nghi `lo3` bị lỗi hàng loạt `L-YAW` và định xoay 180° cho toàn bộ `Cyclist`. Sau khi mở 3 box trên CVAT (Task 74) và đối chiếu ảnh camera, tôi phát hiện `s01f33:p3` (`pp_id=439`) thực chất là cái cây (box ma `E6`), còn `s01f33:p23` (`pp_id=802`) và `s03f45:p3` (`pp_id=957`) đều đúng hướng → bác bỏ giả thuyết `L-YAW`, giữ `lo3` ở trạng thái `L-NONE` (`Release`) và tránh sửa hỏng một lô sạch.

---

## 3. Exit ticket

### Câu 1. Lỗi hàng loạt của batch khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
- **Khác biệt:** Lỗi một box (lỗi lẻ, ví dụ box ma `E6` hay thiếu box `E5`) chỉ xảy ra rải rác trên từng khung hình/vật thể riêng lẻ ở hầu hết các model và không đại diện cho cả lô. Ngược lại, **lỗi hàng loạt** lặp lại có hệ thống trên rất nhiều box của cả một class (hoặc cả batch), lệch rõ so với mặt đất/Bảng 4.3/các batch khác, và thường có thể khắc phục đồng loạt bằng một phép biến đổi (dịch, xoay, co giãn).
- **Ví dụ mã `L-*` & số đo xác minh:** Mã **`L-Z`** trên `lo6` (`Car`, $n=128$): trung vị độ cao đáy box `z - h/2 = -1,23 m` (so với tham chiếu `-1,74 m`) và trung vị `base - ground_z = +0,518 m` (lệch hẳn so với `lo3` `+0,054 m` và `lo5` `+0,112 m`); tương tự `Cyclist` ($n=59$) có `base - ground_z = +0,555 m`. Người khác chỉ cần chạy `python src/batch_checks.py data` và mở 2–3 box góc nhìn bên trên CVAT là xác minh được ngay.

### Câu 2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
- **Tiêu chí giữ hay hoàn tác:** Giữ phép sửa khi chỉ số thống kê trong `batch_report_sau_sua.json` tiến gần ngưỡng hợp lý (hết cảnh báo lỗi hàng loạt, số cờ box giảm) và kết quả mở kiểm tra thực tế trên CVAT xác nhận box khớp điểm LiDAR/camera. Hoàn tác ngay nếu chỉ số sau sửa tệ hơn bản gốc hoặc phát sinh lỗi mới.
- **Chỉ số trước/sau sửa & xác minh trên box khác:** Trên `lo6` sau lệnh `fix_lot.py --dz -0.48`, trung vị `base - ground_z` của `Car` giảm từ **`+0,518 m` → `+0,038 m`** (đáy `-1,23 m → -1,71 m`), tổng cờ box toàn bộ 6 lô giảm từ `516 → 399` và số lô bị cờ về `0/6`. Cách xác minh: đẩy `lo6_fixed.json` lên task CVAT mới (Task 73), mở tối thiểu 2 box khác hoàn toàn với các box mở ở vòng 2 (ví dụ `s01f43:p9`, `s01f43:p15` ở vòng 3 và 12 box ngẫu nhiên ở lượt QC `seed="T005"`), xác nhận đa số box đã hạ sát mặt đường rồi ghi vào `audit_log.csv` / `fix_log.csv`.

### Câu 3. Nếu batch sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
- Nhóm xem hết toàn bộ 7 box đó (và lệnh `qc_sample.py draw` tự bù thêm từ các batch khác cho đủ tổng ≥ 60 box), chọn quyết định **`Hold`** và giữ **`Hold`** đến lúc nộp.
- Ghi rõ lý do vào trường **`qc_shortfall`** trong tệp **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng với `root_cause` hợp lệ.
