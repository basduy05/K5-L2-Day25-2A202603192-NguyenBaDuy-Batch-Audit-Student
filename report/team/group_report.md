# Báo cáo nhóm · Day 25

- **Mã nhóm:** `T005` · **Lớp / Level:** `L2`
- **Phân công chi tiết:** xem [TEAM.md](../../TEAM.md)
  - `P1` Hoàng Nhật Anh (`2A202603183`): Phụ trách hướng dẫn, T1 (`prelabel_report.md`, cost `3,1 / 8,1 / 6,0`), kế hoạch, `TK-01.md`, slide; giữ `lo1, lo2`
  - `P2` Nguyễn Bá Duy (`2A202603192`): Phụ trách script (`batch_checks.py`, `fix_lot.py`), `TK-02.md`, QC `lo3–lo4`; giữ `lo3, lo4`
  - `P3` Nguyễn Đức Cường (`2A202603040`): Phụ trách nhật ký, `model_defect_report.md` (đối chiếu Day 24), tổng hợp; giữ `lo5`
  - `P4` Phạm Mạnh Hùng (`2A202603240`): Phụ trách QC 60 box (`qc.csv`), `decision.md`, `diagnosis.json`, `TK-03.md`, `labkit` & Git; giữ `lo6`

---

## 1. Tổng hợp kết quả 6 batch

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại (`scripts/fix_lot.py`) | Tệp cuối | Kết quả QC (`seed="T005"`, 60 box) | Quyết định |
| :---: | :---: | --- | --- | --- | :---: |
| **`lo1`** | **`L-XY`** (toàn lô lệch ngang ~`0,4 m`) | `--dx -0.40 --dy 0.35` (`220` box) | `lo1_fixed.json` | 8 box: `0` nặng, `2` chính (`25,0%`) | **Release** |
| **`lo2`** | **`L-NONE`** (sạch; đã khử sai số hướng tâm) | Không sửa | *(bản gốc)* | 9 box: `0` nặng, `1` chính (`11,1%`) | **Release** |
| **`lo3`** | **`L-NONE`** (sạch; bác bỏ `L-YAW` qua camera) | Không sửa | *(bản gốc)* | 11 box: `0` nặng, `5` chính (lỗi nền lẻ hai chiều + 1 E6) | **Release** |
| **`lo4`** | **`L-SIZE`** (`Car` thu nhỏ ~15%, `0,0%` Bảng 4.3) | `--class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` (`135` box) | `lo4_fixed.json` | 10 box: `0` nặng, `0` chính (`0,0%`) | **Release** |
| **`lo5`** | **`L-NONE`** (sạch; đã xác minh CVAT Task 75) | Không sửa | *(bản gốc)* | 10 box: `0` nặng, `1` chính (`10,0%`) | **Release** |
| **`lo6`** | **`L-Z`** (toàn lô bay cao ~`+0,50 m`) | `--dz -0.48` (`192` box) | `lo6_fixed.json` | 12 box: `0` nặng, `2` chính (`16,7%`) | **Release** |

- **Hiệu quả sửa toàn cục:** Số lô bị cảnh báo lỗi hàng loạt giảm từ **`3/6` → `0/6`**; tổng cờ từng box giảm từ **`516` → `399`** (`batch_report.json` so với `batch_report_sau_sua.json`). Ngân sách mở box T4: `8/40` lượt đã ghi trong `audit_log.csv` (trong giới hạn ≤ 40).

---

## 2. Dẫn chứng trong thư mục bài nộp

- T1 đo mốc đối chiếu: [prelabel_report.md](../../ket-qua/prelabel_report.md)
- T2 kế hoạch & ngân sách 40 lượt mở box: [audit_plan.md](../../ket-qua/audit_plan.md)
- T3 script đo cả batch & ghi chú điểm mù: [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [script_note.md](../../ket-qua/script_note.md)
- T4 nhật ký mở box, nhật ký sửa & tệp đã sửa: [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [lo1_fixed.json](../../ket-qua/lo1_fixed.json), [lo4_fixed.json](../../ket-qua/lo4_fixed.json), [lo6_fixed.json](../../ket-qua/lo6_fixed.json)
- T5 báo cáo lỗi model & 3 phiếu lỗi: [model_defect_report.md](../../ket-qua/model_defect_report.md), [TK-01.md](../../ket-qua/tickets/TK-01.md), [TK-02.md](../../ket-qua/tickets/TK-02.md), [TK-03.md](../../ket-qua/tickets/TK-03.md)
- T6 QC 60 box & quyết định: [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)
- Báo cáo cá nhân của 4 thành viên: [Hoàng Nhật Anh](2A202603183_HoangNhatAnh.md), [Nguyễn Bá Duy](2A202603192_NguyenBaDuy.md), [Nguyễn Đức Cường](2A202603040_NguyenDucCuong.md), [Phạm Mạnh Hùng](2A202603240_PhamManhHung.md)

---

## 3. Kết luận sau phản biện và điều nhóm bỏ sót

- **Điểm sáng trong kiểm định:** (1) Việc khử sai số hướng tâm LiDAR trong `batch_rule_xy` giúp loại bỏ cảnh báo nhầm `L-XY` ở `lo2` và phát hiện đúng `L-XY` toàn lô ở `lo1`; (2) Việc mở ảnh camera trực tiếp trên CVAT (Task 74) giúp bác bỏ kịp thời nghi vấn `L-YAW` ở `lo3` (`s01f33:p3` là cái cây bị nhận nhầm thành `Cyclist`, 2 `Cyclist` thật đều đúng hướng).
- **Điều nhóm ghi nhận thêm:** Trên các lô PointPillars (`lo1, lo3, lo4, lo5, lo6`), lỗi lẻ `E2` (phương sai độ cao hai chiều) và `E6` (box ma ở `score < 0,35`) vẫn xuất hiện phổ biến và cần xử lý ở tầng model (đã ghi trong `model_defect_report.md` và `TK-03.md`).
