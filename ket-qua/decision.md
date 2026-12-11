# Quyết định cho 6 batch · Nhóm T005

Seed QC: `random.seed("T005")` · lệnh: `python scripts/qc_sample.py draw data --group T005 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1: 8, lo2: 9, lo3: 11, lo4: 10, lo5: 10, lo6: 12)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | `L-XY` (đã sửa `lo1_fixed.json`) | 2 | 0 | quy trình | `world_shift` Cyclist `0,415 → 0,060 m`, Car `0,304 → 0,118 m`; QC 8 box: 2 E2 `chinh`, 0 `nang` |
| lo2 | Release | `L-NONE` | 1 | 0 | — | Car `4,39 × 1,83 × 1,56 m`, đáy `-1,75 m` (`base - ground = +0,079 m`); QC 9 box: 1 E3 `chinh`, 0 `nang` |
| lo3 | Release | `L-NONE` | 5 | 0 | — | Car `4,02 × 1,74 × 1,50 m`, đáy `-1,72 m` (`base - ground = +0,049 m`); soi camera bác bỏ `L-YAW`; QC 11 box: 4 E2 `chinh` hai chiều âm/dương + 1 E6 lẻ (lỗi nền chung của model, không phải lỗi hàng loạt) |
| lo4 | Release | `L-SIZE` (đã sửa `lo4_fixed.json`) | 0 | 0 | quy trình | Car `3,54 × 1,49 × 1,27 m` (`0,0%` Bảng 4.3) → `4,14 × 1,74 × 1,49 m` (`60,7%` Bảng 4.3); QC 10 box: 0 `chinh`, 0 `nang` |
| lo5 | Release | `L-NONE` | 1 | 0 | — | Car `4,12 × 1,74 × 1,50 m` (`69,1%` Bảng 4.3), `cyclist_opposite = 13%`; soi 3 box CVAT đều OK; QC 10 box: 1 E2 `chinh`, 0 `nang` |
| lo6 | Release | `L-Z` (đã sửa `lo6_fixed.json`) | 2 | 0 | quy trình | Car đáy `-1,23 → -1,71 m` (`base - ground` `+0,518 → +0,038 m`), QC 12 box: 5 OK, 5 E2 `nhe`, 2 E2 `chinh` hai chiều (ghi `TK-03`) |

Luật quyết định nhóm dùng: Giữ nguyên luật trong `README.md` (áp dụng cho tệp sau khi sửa `final_file`: hoàn tác nếu tệp sửa tệ hơn; `Hold` nếu bằng chứng mơ hồ/mẫu nhỏ hoặc < 8 box trong bán kính 50 m; lỗi chung của model ở mọi batch thì ghi vào báo cáo lỗi model/phiếu lỗi và vẫn `Release`; `Rework` nếu vẫn còn lỗi hàng loạt; còn lại `Release`).
