# Ghi chú script · Nhóm T005

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - `batch_rule_base` (`L-Z`): tính trung vị đáy box `z - h/2` so với `REF_BASE` và trung vị `base - ground_z` theo từng class có $n \ge 10$; cảnh báo khi cả hai độ lệch đều `> 0,35 m`. Bắt được **`lo6: L-Z`** (`Car`: đáy `-1,23 m` so với `-1,74 m`, cao hơn mặt đất `+0,518 m`, $n=128$; `Cyclist`: đáy `-0,89 m`, cao hơn mặt đất `+0,555 m`, $n=59$).
   - `batch_rule_size` (`L-SIZE`): tính trung vị `l, w, h` và tỉ lệ nằm trong Bảng 4.3 cho class có $n \ge 15$; cảnh báo khi trung vị vượt ngoài Bảng 4.3 và tỉ lệ trong bảng `< 0,25`. Bắt được **`lo4: L-SIZE`** (`Car`: trung vị `3,54 × 1,49 × 1,27 m`, tỉ lệ trong Bảng 4.3 là `0,0%`, $n=135$, nhỏ hơn ~15% so với các lô khác).
   - `batch_rule_xy` (`L-XY`): đo độ lệch ngang giữa tâm box và tâm cụm điểm LiDAR lân cận, có khử sai số hướng tâm (trung bình độ lệch giữa nửa `x ≥ 0` với `x < 0`, và `y ≥ 0` với `y < 0`) trên `Car` và `Cyclist` ($n \ge 10$); cảnh báo khi `world_shift_xy > 0,30 m`. Bắt được **`lo1: L-XY`** (`Cyclist`: `bias_dx_dy = [-0,141, +0,390]`, `world_shift = 0,415 m`; `Car`: `world_shift = 0,304 m`).
   - `batch_rule_yaw` (`L-YAW`): đo tỉ lệ `Cyclist` quay ngược (`Δyaw > 135°`) so với `Car` gần nhất trong `8 m` (cảnh báo khi $> 50\%$, $n \ge 5$). Chưa batch nào vượt ngưỡng (cao nhất là `lo3` với `41,2%`).

2. **Cảnh báo nhầm đã thấy (batch nào, vì sao):**
   - Ở lần chạy ngưỡng thô ban đầu:
     - **`lo2` và `lo6` bị cảnh báo nhầm `L-XY`** khi đo trung bình thô `points_in - box`: với `Car` kích thước lớn, tia LiDAR chỉ chạm mặt gần xe thu dữ liệu nên tâm điểm bị lệch tự nhiên về phía xe thu (sai số hướng tâm); còn ở `lo6`, box bay cao `+0,5 m` khiến chỉ phần nóc xe lọt vào box. Sau khi tách hai nửa `x ≥ 0 / x < 0` và `y ≥ 0 / y < 0` để khử sai số hướng tâm, cảnh báo nhầm trên `lo2` và `lo6` đã hết.
     - **`lo5` bị cảnh báo nhầm `L-SIZE` trên `Pedestrian`** ($n=10$, `l = 0,98 m` vượt nhẹ biên `0,90 m` của Bảng 4.3) — đây là đặc trưng dự đoán hơi rộng của PointPillars trên người đi bộ (thấy cả ở `lo1, lo3, lo5, lo6`), không phải lỗi hàng loạt cài riêng cho `lo5`.
     - **`lo1, lo3, lo4, lo5` bị cảnh báo nhầm `L-Z`** khi chỉ so một phía với `REF_BASE` hoặc mẫu nhỏ `Pedestrian` ($n=5\text{–}10$) do độ dốc mặt đường; khi yêu cầu khớp cả `REF_BASE` lẫn `ground_z` cục bộ với $n \ge 10$ thì chỉ còn đúng `lo6`.

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - **Ngược hướng (`L-YAW`) ở tình huống hai chiều hoặc ít cặp `Cyclist–Car`:** nếu toàn bộ xe/người đi xe đạp trong lô đều quay ngược cùng nhau (hoặc `lo2` chỉ có 3 cặp `Cyclist–Car`), phép so hướng tương đối với `Car` lân cận sẽ không phát hiện được. Nhóm bù bằng cách mở tối thiểu 2–3 box mỗi lô ở Vòng 2 (đặc biệt kiểm tra ảnh camera xem đầu xe/người lái xe đạp) để xác nhận hướng thật.
   - **Box ma (`E6`), thiếu box (`E5`) và sai class (`E4`):** quy tắc `points_in < 5` chỉ lọc được một phần box ma và có thể báo nhầm vật ở xa/bị che khuất; script không phát hiện được vật bị bỏ sót. Nhóm bù bằng mở trực tiếp trên CVAT (xem cả point cloud và 7 ảnh camera) trong Vòng 2 và bước QC ≥ 60 box.
