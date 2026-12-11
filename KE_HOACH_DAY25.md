# Kế hoạch thực hiện Lab Day 25 (Nhóm 4 thành viên)

- **Chủ đề:** Tìm lỗi hàng loạt trong pre-label (6 batch `lo1`–`lo6`, ngân sách 40 lượt mở box, 240 phút)
- **Tài liệu gốc:** [README.md](README.md) · [TEAM.md](TEAM.md) · [CHECKPOINTS.md](CHECKPOINTS.md) · [RUBRIC.md](RUBRIC.md) · [SUBMISSION.md](SUBMISSION.md) · [RULES.md](RULES.md)

---

## 1. Phân vai & Chia máy

*(Có thể hoán đổi mã vai `P1`–`P4` tùy thế mạnh của nhóm — thành viên quen code Python nhất nên nhận **P2**.)*

| Mã vai | Họ và tên | MSSV | Vai trò chính (theo `TEAM.md`) | Task CVAT giữ trên máy |
| :---: | --- | --- | --- | --- |
| **P1** | Hoàng Nhật Anh | `2A202603183` | **Phụ trách hướng dẫn**: `audit_plan.md`, chuẩn hóa mã lỗi (`E1–E8`, `L-*`), luật quyết định, nguyên nhân gốc + nhắc giờ/đổi vòng & làm slide | `lo1`, `lo2` |
| **P2** | Nguyễn Bá Duy | `2A202603192` | **Phụ trách script**: viết `src/batch_checks.py`, chạy `fix_lot.py`, xuất `batch_report.json` & `script_note.md` (**Máy chung** giữ đủ 6 batch) | `lo3`, `lo4` *(+ đủ 6 batch trong `data/`)* |
| **P3** | Nguyễn Đức Cường | `2A202603040` | **Phụ trách nhật ký**: quản lý `audit_log.csv`, `fix_log.csv`, kiểm soát ngân sách ≤ 40 lượt mở box, `model_defect_report.md` & `tickets/TK-*.md` | `lo5` |
| **P4** | Phạm Mạnh Hùng | `2A202603240` | **Phụ trách QC & Git**: chạy QC ≥ 60 box (≥ 8/batch), `qc.csv`, `decision.md`, `diagnosis.json`, chạy `labkit` & đẩy các tag Git | `lo6` |

### Bảng xoay vòng chặng T4 (bắt buộc để mỗi batch qua 3 người)

| Vòng T4 | P1 (Nhật Anh) | P2 (Bá Duy) | P3 (Đức Cường) | P4 (Mạnh Hùng) |
| --- | :---: | :---: | :---: | :---: |
| **Vòng 1 · Đọc báo cáo script** | `lo1, lo2` | `lo3, lo4` | `lo5` | `lo6` |
| **Vòng 2 · Mở box và sửa** | `lo6` | `lo1, lo2` | `lo3, lo4` | `lo5` |
| **Vòng 3 · Xác minh sau sửa** | `lo5` | `lo6` | `lo1, lo2` | `lo3, lo4` |

---

## 2. Lộ trình thực hiện chi tiết (240 phút: 14:00–18:00)

### Trước giờ lab · Chuẩn bị môi trường
- [ ] **P4**: Fork public repo theo tên `K5-<Level>-DAY25-<TenNhom>-Batch-Audit`, mời P1, P2, P3 làm collaborator.
- [ ] **Cả nhóm**: Clone repo, tạo `.venv`, cài `requirements.txt`, chạy `python check_setup.py`, bật CVAT (`http://localhost:8080`).
- [ ] Giải nén file zip Coach gửi vào `data/lo1` … `data/lo6` (**P2** giải nén đủ 6 batch làm máy chung).
- [ ] Mỗi máy tạo task CVAT `D25-<NHOM>-lo<n>` (dán `templates/cvat_labels.json`, tải `data/lo<n>/cvat.zip`) và đẩy pre-label bằng `scripts/prelabel.py push`.

### 14:00–14:10 · Nhận batch & Khởi động
- [ ] **P1**: Điền đầy đủ thông tin nhóm, MSSV, mã vai vào `TEAM.md`.
- [ ] **Cả nhóm**: Chạy `python check_setup.py --data data --cvat-url http://localhost:8080` (thêm `--lots` nếu máy chỉ giữ một phần).

### 14:10–14:40 · T1: Đo mốc đối chiếu
- [ ] **P2**: Chạy `prelabel.py cost` để lấy số liệu giữ / sửa / xóa / thêm và công sửa.
- [ ] **P1 + P3**: Tổng hợp và viết `ket-qua/prelabel_report.md` kèm ví dụ cụ thể.
- **Lưu ý**: Tránh mở box thuộc 6 batch trong T1 vì sẽ bị tính vào ngân sách 40 lượt.

### 14:40–15:00 · T2: Lập kế hoạch & Ngân sách — HẠN GIT #1 (15:00)
- [ ] **P1** (chủ trì) + **P3** (chia ngân sách): Viết `ket-qua/audit_plan.md` gồm giả thuyết bác bỏ được cho từng kiểu lỗi (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`) và phân bổ đúng **40 lượt mở box** (gợi ý: ~24–28 lượt cho Vòng 2 kiểm chứng cảnh báo, ~12–16 lượt dự phòng cho Vòng 3 xác minh sau sửa).
- [ ] **P4**: Chạy `python -m labkit --checkpoint plan` và **push lên GitHub trước 15:00**.
- **Lưu ý**: Coach lấy giờ push trên GitHub. Sau 15:00 giữ nguyên kế hoạch gốc; mọi điều chỉnh ghi ở mục `"thay đổi"` cuối file kèm giờ và lý do.

### 15:00–15:50 · T3: Viết script đo cả batch
- [ ] **P2** (chủ trì): Hoàn thiện `src/batch_checks.py` dựa trên Bảng 4.3 (kích thước hợp lý), độ cao đáy box tham chiếu (`z - h/2`), phân bố yaw và độ lệch vị trí; chạy trên cả 6 batch để xuất `ket-qua/batch_report.json`.
- [ ] **P1 + P3 + P4**: Hỗ trợ kiểm tra ngưỡng, đối chiếu chéo giữa các batch, cùng P2 viết `ket-qua/script_note.md` (chỉ rõ chỗ script có thể bỏ sót và cảnh báo nhầm).
- [ ] **P4**: Chạy `python -m labkit --checkpoint script`.

### 15:50–16:45 · T4: Mở box, Sửa & Xác minh (3 vòng luân phiên)
- [ ] **Vòng 1 (15:50–16:05)**: Mỗi người đọc `batch_report.json` của batch được giao ở Vòng 1, chọn danh sách box đáng ngờ nhất cần mở.
- [ ] **Vòng 2 (16:05–16:30)**: Đổi batch theo bảng xoay vòng. Mở box trên CVAT (xem view bên và camera khi cần), ghi ngay vào `ket-qua/audit_log.csv` (`opened=Y`, cột `reviewer` ghi mã `P1`–`P4`). Nếu xác nhận lỗi hàng loạt, chạy `scripts/fix_lot.py` để sửa, xuất `ket-qua/lo<n>_fixed.json` và ghi lý do/phạm vi/số trước–sau vào `ket-qua/fix_log.csv`.
- [ ] **Vòng 3 (16:30–16:45)**: Đổi batch lần 2. **P2** chạy lại script trên các file đã sửa ra `ket-qua/batch_report_sau_sua.json`. Mỗi người mở box xác minh lại (giữ tổng `opened=Y` ≤ 40).
- [ ] **P3 + P4**: Chạy `python scripts/audit_report.py ket-qua/audit_log.csv` và `python -m labkit --checkpoint audit`.

### 16:45–17:10 · T5: Báo cáo lỗi model & Phiếu lỗi
- [ ] **P3** (chủ trì): Viết `ket-qua/model_defect_report.md` (bảng `class × khoảng cách × batch` có số liệu, đối chiếu ≥ 2 điểm yếu của nhóm ở Day 24, nêu nguyên nhân gốc).
- [ ] **P1, P2, P4**: Mỗi người viết ít nhất 1 phiếu lỗi (`ket-qua/tickets/TK-01.md`, `TK-02.md`, `TK-03.md`...) có đủ trường, số liệu và đúng `frame/box`.

### 17:10–17:25 · T6: QC, Quyết định & Khóa bài — HẠN GIT #2 (17:25)
- [ ] **P4** (chủ trì) + **Cả nhóm hỗ trợ xem box**: Rút mẫu QC (≥ 60 box hợp lệ, không trùng, ≥ 8 box/batch, thuộc tệp cuối — không tính vào ngân sách 40), ghi `seed` vào `decision.md`, điền `ket-qua/qc.csv`.
- [ ] **P1 + P4**: Chốt `ket-qua/decision.md` và `ket-qua/diagnosis.json` (quyết định `Release / Hold / Rework` áp cho bản **sau khi sửa**; bắt buộc ghi `root_cause` cho mọi batch `Hold` hoặc `Rework`).
- [ ] **P4** (chậm nhất 17:25):
  ```sh
  git add TEAM.md src ket-qua
  python -m labkit --checkpoint lock
  git commit -m "Lock Day 25 audit"
  git tag lock-d25
  git push --atomic origin HEAD refs/tags/lock-d25
  ```

### 17:25–18:00 · T7–T8: Công bố đáp án, Phản biện & Nộp bài — HẠN GIT #3
- [ ] **P1** (chủ trì): Hoàn thiện 5 slide `ket-qua/present.pdf` (chỉ dùng bảng/biểu đồ/sơ đồ; **không** chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV). Slide 4 ghi 1 quyết định mỗi người đã đổi sau khi mở box.
- [ ] **P3**: Tổng hợp `report/team/group_report.md`.
- [ ] **Cả 4 thành viên**: Tự viết báo cáo cá nhân + 3 câu exit ticket (theo `ngay-25/phieu-ca-nhan.md`):
  - `report/team/2A202603183_HoangNhatAnh.md`
  - `report/team/2A202603192_NguyenBaDuy.md`
  - `report/team/2A202603040_NguyenDucCuong.md`
  - `report/team/2A202603240_PhamManhHung.md`
- [ ] Nếu đổi quyết định sau phản biện, thêm `ket-qua/verdict_revised.json` (**không sửa các tệp đã khóa ở `lock-d25`**).
- [ ] **P4**:
  ```sh
  git add ket-qua report/team
  python -m labkit --checkpoint submit
  git commit -m "Submit Day 25"
  git tag submit-d25
  git push --atomic origin HEAD refs/tags/submit-d25
  ```
- [ ] **Cả 4 thành viên**: Tự nộp URL fork public lên LMS đúng hạn.

---

## 3. Checklist chống mất điểm (theo `RUBRIC.md` & `RULES.md`)

1. **Không báo nhầm lỗi hàng loạt**: Báo `L-*` cho một batch không có lỗi → 0 điểm chẩn đoán batch đó và trừ thêm 1 điểm. Mọi cảnh báo cần số liệu đối chiếu với batch khác hoặc Bảng 4.3.
2. **Ngân sách 40 lượt mở box**: Tổng `opened=Y` trong `audit_log.csv` ≤ 40 (vượt mỗi 5 lượt trừ 1 điểm).
3. **Bảo mật dữ liệu VF**: Không commit `.bin`/`.pcd`, ảnh camera, ảnh BEV, file zip dữ liệu, hay mật khẩu CVAT lên fork public.
4. **Quyết định & `root_cause`**: Batch đã sửa tốt thì chọn `Release` (chọn `Rework` bị 0 điểm). `Hold` hoặc `Rework` thiếu/sai `root_cause` bị chia đôi điểm.
