# Báo cáo cá nhân · Day 25

- **Họ và tên:** Nguyễn Bá Duy
- **MSSV:** `2A202603192`
- **Nhóm:** `T005`
- **Mã vai:** `P2` (Phụ trách script `src/batch_checks.py`, `fix_lot.py`, máy chung đủ 6 lô; giữ task CVAT `lo3` Task 79 & `lo4` Task 80)

---

## 1. Phần việc đã thực hiện

- **Chuẩn bị & T2:** Giải mã gói dữ liệu `d25-lots.enc` bằng `labkit.vault` vào `data/lo1` … `data/lo6` trên máy chung; chạy `check_setup.py --data data --counts` cung cấp số liệu đếm box 6 lô cho P1 lập `audit_plan.md`; tạo task CVAT `lo3` (Task 79, 183 cuboid) và `lo4` (Task 80, 170 cuboid).
- **T3 (Script đo cả batch):** Viết đầy đủ 4 quy tắc cấp batch trong `src/batch_checks.py` (`batch_rule_base` cho `L-Z`, `batch_rule_size` cho `L-SIZE`, `batch_rule_xy` cho `L-XY`, `batch_rule_yaw` cho `L-YAW`), bổ sung xuất đầy đủ `evidence` ngay cả cho các lô `L-NONE` (`lo1`, `lo3`, `lo5`) để đối chiếu chéo. Chạy xuất `ket-qua/batch_report.json`, `ket-qua/flags.csv` (516 cờ box trên 456 box) và viết `ket-qua/script_note.md`.
- **T4–T5:** Hỗ trợ tách bảng cờ `E2/E3/E6` theo `Batch × Class × Khoảng cách (≤15 m / 15–30 m / 30–50 m)` cho P3 làm `model_defect_report.md`; soạn nháp phiếu lỗi `ket-qua/tickets/TK-02.md` (`lo2` `L-XY` trên `Car`).
- **T6 (QC):** Chấm QC cho 21 box thuộc `lo3` (11 box) và `lo4` (10 box) theo danh sách rút mẫu seed `T005`.

---

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Đã đo mốc đối chiếu công sửa pre-label trên frame Day 24 cùng nhóm | Pre-label tiết kiệm công vẽ lại từ đầu nhưng vẫn còn sai số kích thước/tâm/góc lẻ | Đối chiếu công sửa với 6 batch Day 25 |
| Batch của tôi ở vòng 1 (`lo3`, `lo4`) | `lo3`: `L-NONE` (nhưng `Cyclist` yaw > 135° là 7/17 = 41.2%); `lo4`: cảnh báo `L-SIZE` trên `Car` | `lo4` `Car` (`n=135`): trung vị `3.54 × 1.49 × 1.27 m`, `0%` trong Bảng 4.3 | Giao P3 mở box xác nhận `lo4` trên CVAT rồi scale `Car`; kiểm tra camera `lo3` |
| Batch của tôi ở vòng 2 (`lo1`, `lo2`) | `lo1`: `L-NONE`; `lo2`: cảnh báo `L-XY` trên `Car` | `lo2` `Car` (`n=61`): `med_dx = -0.554 m`, `shift_xy = 0.556 m` (ví dụ `s02f22/p4`) | Mở box `lo2` xác nhận lệch X, chạy `fix_lot.py` sửa và gửi log cho P3 |
| Batch của tôi ở vòng 3 (`lo6`) | `lo6`: cảnh báo `L-Z` toàn lô | `Car` `median_dz_ground = +0.518 m`, `Cyclist +0.555 m` (`base = -1.23 / -0.89`) | Xác minh trên `lo6_fixed.json` sau khi hạ `dz ≈ -0.5 m` xem đáy box đã chạm mặt đường chưa |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` / `L-SIZE` ở bản nháp đầu trên `Pedestrian` (`lo3`, `lo5`, `lo6`) và `L-XY` ở `lo1`, `lo6` | Cỡ mẫu `Pedestrian` chỉ `n = 5–10` box quá nhỏ; LiDAR quét 1 mặt xe tạo lệch tâm tự nhiên `0.26–0.37 m` | Nâng ngưỡng lên `n >= 15`, dùng `ctx.ground_z` (`> 0.30 m`) và `shift_xy > 0.40 m` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Một số box `Car` ở `lo4` nhìn qua vẫn ôm cụm điểm nhưng đo kích thước bị co nhỏ hơn Bảng 4.3 | `lwh` chỉ khoảng `3.54 × 1.49 × 1.27 m` (nhỏ hơn ngưỡng tối thiểu `3.8 × 1.7 × 1.4 m`) | Phải sửa kích thước hàng loạt bằng `fix_lot.py --scale` cho class `Car` |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:**  
Ban đầu tôi dùng ngưỡng `n >= 5` và so `base` với `REF_BASE` cố định khiến script báo nhầm nhiều lô; sau khi đối chiếu chéo 6 lô và góp ý của P1/P3, tôi đổi sang `n >= 15`, so mặt đất cục bộ `ctx.ground_z` và ghi đủ `evidence` cho cả lô `L-NONE`. Điểm tôi vẫn lưu ý cần kiểm kỹ bằng camera là tỉ lệ `Cyclist` ngược hướng `41.2%` (7/17 cặp) ở `lo3`.

---

## 3. Exit ticket

1. **Lỗi hàng loạt của batch khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**  
   - **Lỗi một box** (như `E1–E8`) chỉ xảy ra lẻ tẻ trên một vài vật thể do bị che khuất, ở xa hoặc sai số tự nhiên của model; không làm hỏng cả batch và chỉ cần ghi vào phiếu lỗi. Ngược lại, **lỗi hàng loạt** lặp lại có hệ thống theo cùng một quy luật trên phần lớn box của cả một class (hoặc cả batch) và thường khắc phục được bằng một phép biến đổi chung (`fix_lot.py`).  
   - **Ví dụ (`L-SIZE` ở `lo4`):** Trên class `Car` (`n = 135` box trong bán kính 50 m), trung vị kích thước là `3.54 × 1.49 × 1.27 m` và tỉ lệ box nằm trong Bảng 4.3 là **`0.0%`**, trong khi 5 lô còn lại có trung vị `3.99–4.39 × 1.72–1.83 × 1.49–1.56 m` và `51%–69%` nằm trong Bảng 4.3. Chỉ cần chạy lại `src/batch_checks.py` trên `data/lo4/prelabel.json` là xác minh được ngay.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**  
   - **Giữ phép sửa** khi chỉ số cấp batch của lỗi hàng loạt đó trở về ngưỡng bình thường (khớp với các batch tốt khác và không làm phát sinh cảnh báo mới), đồng thời khi mở kiểm tra lại bằng mắt trên CVAT các box khớp với point cloud/mặt đường. **Hoàn tác** ngay nếu chỉ số xấu đi, phát sinh cảnh báo mới, hoặc công sửa tăng vượt mức ban đầu.  
   - **Ví dụ (`L-Z` ở `lo6`):** Trước sửa `median_dz_ground_car = +0.518 m` (`base = -1.23 m`); sau khi hạ `dz = -0.5 m` vào `ket-qua/lo6_fixed.json` và chạy lại `src/batch_checks.py --fixed ket-qua`, kỳ vọng `|median_dz_ground_car| < 0.15 m` (gần `0 m`, `base ≈ -1.73 m`, cờ `L-Z` biến mất).  
   - **Cách xác minh trên box khác:** Mở ít nhất **2 box khác** (không trùng với các box đã mở ở Vòng 2) trên CVAT ở góc nhìn ngang (side view) để kiểm tra trực tiếp đáy box đã chạm mặt đất chưa và ghi dòng `opened=Y` vào `audit_log.csv`.

3. **Nếu batch sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**  
   - Chọn quyết định **`Hold`** (và giữ `Hold` đến lúc nộp bài), đồng thời rút hết 7 box của batch đó để xem QC và bù 1 box từ batch khác cho đủ tổng ≥ 60 box.  
   - Ghi rõ lý do thiếu mẫu QC vào trường **`qc_shortfall`** của batch đó trong file **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và ghi thêm `root_cause` + giải thích trong `ket-qua/decision.md`.
