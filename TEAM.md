# TEAM · Day 25

- Mã nhóm: T005
- Lớp: L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng batch chuyển sang người kế tiếp, nên mỗi batch qua 3 người. `lo1` … `lo6` trong bảng là 6 batch; số batch trong ô là batch bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603183 | Hoàng Nhật Anh | P1 | Phụ trách hướng dẫn, kế hoạch, mã lỗi, luật quyết định, slide (giữ task lo1, lo2) |
| 2A202603192 | Nguyễn Bá Duy | P2 | Phụ trách script `batch_checks.py`, `fix_lot.py`, máy chung đủ 6 batch (giữ task lo3, lo4) |
| 2A202603040 | Nguyễn Đức Cường | P3 | Phụ trách nhật ký mở box/sửa, ngân sách, báo cáo lỗi model, phiếu lỗi (giữ task lo5) |
| 2A202603240 | Phạm Mạnh Hùng | P4 | Phụ trách QC ≥ 60 box, `qc.csv`, `decision.md`, `diagnosis.json`, tag Git (giữ task lo6) |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | Hoàng Nhật Anh (P1) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | Nguyễn Bá Duy (P2) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Nguyễn Đức Cường (P3) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | Phạm Mạnh Hùng (P4) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | Hoàng Nhật Anh (P1 kiêm nhiệm) |

Làm batch nào thì ngồi máy giữ task của batch đó; máy chung giữ đủ 6 batch (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
