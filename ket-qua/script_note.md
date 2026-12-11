# Ghi chú script · Nhóm T005

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - **Thống nhất ngưỡng mẫu tối thiểu `n >= 15`** (mỗi lô gồm 6 frame): chọn `n >= 15` thay vì `n >= 5` hay `n >= 20` vì trong 6 lô, `Car` có `61–141` box và `Cyclist` có `30–69` box (đều thỏa), trong khi `Pedestrian` (`5–14` box), `Truck` (`8` box), `Bus` (`2` box) có cỡ mẫu quá nhỏ, dễ gây nhiễu khi kết luận cấp batch. Ngoài ra, mọi lô `L-NONE` đều ghi đầy đủ `evidence` của cả 4 rule (`z`, `size`, `xy`, `yaw`) để đối chiếu chéo.
   - `batch_rule_base` (`L-Z`): trung vị `base(box) - ctx.ground_z(box)` với `n >= 15`, ngưỡng `|median_dz_ground| > 0.30 m`. Đang phát **cảnh báo chưa xác minh** tại **`lo6`** (`Car +0.518 m`, `Cyclist +0.555 m`; trong khi 5 lô còn lại chỉ `0.026–0.213 m`).
   - `batch_rule_size` (`L-SIZE`): trung vị `(l, w, h)` và tỉ lệ nằm trong Bảng 4.3 với `n >= 15`, ngưỡng `in_table_4_3 < 0.35` hoặc trung vị vượt Bảng 4.3. Đang phát **cảnh báo chưa xác minh** tại **`lo4`** (`Car`, `n=135`, trung vị `3.54 × 1.49 × 1.27 m`, `in_table_4_3 = 0.0`; 5 lô còn lại `0.51–0.69`).
   - `batch_rule_xy` (`L-XY`): trung vị độ lệch `(dx, dy)` giữa tâm điểm LiDAR trong box (`>= 5` điểm) và tâm box với `n >= 15`, ngưỡng `shift_xy > 0.40 m`. Đang phát **cảnh báo chưa xác minh** tại **`lo2`** (`Car`, `n=61`, `med_dx = -0.554 m`, `med_dy = -0.042 m`, `shift_xy = 0.556 m`; 5 lô còn lại `<= 0.372 m`).
   - `batch_rule_yaw` (`L-YAW`): tỉ lệ `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong 8 m (`ctx.neighbors`), ngưỡng `pairs >= 5` và `ratio >= 0.50`. Chưa có lô nào vượt ngưỡng (`lo1`: `9/35 = 0.257`, `lo3`: `7/17 = 0.412`, `lo5`: `3/23 = 0.130`).

2. **Cảnh báo dễ nhiễu đã điều chỉnh khi tinh chỉnh ngưỡng (trước khi mở CVAT):**
   - Ở bản nháp đầu (`n >= 5`, so `REF_BASE` cố định `> 0.25 m`, `shift_xy > 0.30 m`), script phát nhiều cảnh báo trên các nhóm cỡ mẫu nhỏ (`Pedestrian` `n=5–10` ở `lo3, lo5, lo6`) và trên độ lệch tâm LiDAR tự nhiên một mặt thân xe (`0.26–0.37 m` ở `lo1, lo6`).
   - Sau khi siết `n >= 15`, chuyển `L-Z` sang so mặt đất cục bộ `ctx.ground_z` (`> 0.30 m`) và nâng `L-XY` lên `> 0.40 m`, script chỉ còn 3 **cảnh báo chưa xác minh** nổi bật hơn hẳn các lô còn lại (`lo2:L-XY`, `lo4:L-SIZE`, `lo6:L-Z`) để tập trung ngân sách mở box ở T4.

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - **Ngược hướng đầu–đuôi (`L-YAW` / `E1`)** trên `Car`, `Truck`, `Bus` hoặc `Cyclist` không có `Car` trong bán kính 8 m (đặc biệt cần kiểm tra `lo3` có `ratio = 0.412` sát ngưỡng): LiDAR khó phân biệt đầu–đuôi xe. Nhóm bù bằng cách mở box trên CVAT và đối chiếu ảnh camera ở T4.
   - **Sai class (`E4`), thiếu box (`E5`), box ma (`E6`) và đánh dấu bị che (`E8`)**: quy tắc `len(points_in) < 5` dễ nhầm vật ở xa/bị che với box ma và không phát hiện được vật thật bị thiếu. Nhóm bù bằng cách mở kiểm tra trực tiếp trên CVAT (view 3D + 7 ảnh camera) theo ngân sách 40 lượt đã thống nhất (`24 vòng 2 + 12 vòng 3 + 4 dự phòng`).
