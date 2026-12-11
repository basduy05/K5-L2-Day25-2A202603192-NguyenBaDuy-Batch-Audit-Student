# Pre-label có tiết kiệm công không · Nhóm T005

**Trạng thái: đã xuất bản sửa T1 và đo đủ ba phép cost; còn điểm cần kiểm trước khi chốt.** P1 thông báo đã sửa, sau đó sửa thêm. Bản bàn giao mới nhất được xuất từ task58/job58 thành `local/t1_final_v3.csv` và `local/t1_final_v3.json`, gồm 14 cuboid trong frame s04f00, nội dung trùng v2. Giữ nguyên các bản xuất trước và pre-label gốc. Bản v3 vẫn chưa bật occluded ở pp_id7/9 như quan sát P1 đã báo.

Kiểm tra lại khi chuẩn bị bàn giao: đã xuất thêm `local/t1_final_v3.csv/json`; CSV khớp byte với v2 (SHA256 `b3949c89fbfaa8f78cc2cb4e69fafe1cc52bee4476590aafa5ee45c79a33ffbd`). Chạy lại ba cost trên v3 cho cùng kết quả 3,1 / 8,1 / 6,0. Bảng dưới vẫn đúng cho cả v2/v3. pp_id7/9 vẫn occluded=false ở lần xuất này. Khi bàn giao dùng v3; không nhầm với `local/t1_final.csv` là bản xuất đầu.

Frame đề xuất: **s04f00**, frame đầu của L1 do P1 phụ trách ở Day24. Frame này không thuộc 36 frame Day25. Pre-label được tái dùng nguyên các box của frame trong `local/pp_L1.json` thuộc repo Day24, chưa chạy inference mới cho Day25.

## Nguồn đối chiếu

- Repo Day24 đã đọc: `D:\K5-L2-Day24-2A202603192-NguyenBaDuy-Cuboid-Chain-Student`.
- Bản v1 ứng viên: `ket-qua/snapshots/r2_L1_K2.csv`, được liệt kê là bản v1 khóa trong `ket-qua/decision.md` của Day24. SHA256 kiểm lại khớp: `370ec136fb00c87792749b170df485fbf0b846a66c91d082a9f98a6812826895`.
- Bản sao nguyên tệp ở `local/day24_v1.csv`; pre-label một frame ở `local/t1_pp.json`, CSV chuyển đổi ở `local/t1_pre.csv`. Nguồn, hash và cách chọn frame lưu trong `local/t1_provenance.json`. Số đo và thay đổi của bản mới ở `local/t1_saved_analysis_v2.json`; đã kiểm hash pre-label, CSV v1 và bản xuất trước không đổi. Dữ liệu local không đưa lên fork public.
- **Chưa có xác nhận đây là CSV Coach chỉ định cho T1 Day25.** Kết quả dưới là đối chiếu với bộ v1 tìm được, cần xác nhận nguồn trước khi chốt báo cáo. V1 Day24 không được coi là Gold hoặc nhãn hoàn hảo; hồ sơ Day24 vẫn ghi các ca chờ và quyết định Rework toàn lô.

## Công sửa đã đo

Lệnh đã chạy:

```powershell
python -X utf8 scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s04f00
python -X utf8 scripts/prelabel.py cost local/t1_pre.csv local/t1_final_v2.csv --frame s04f00
python -X utf8 scripts/prelabel.py cost local/t1_final_v2.csv local/day24_v1.csv --frame s04f00
```

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| --- | ---: | ---: | ---: | ---: | --- |
| pre-label → bản sửa T1 v2 | 10 | 3 | 2 | 1 | 3,1 |
| pre-label → v1 Day24 tìm được | 10 | 3 | 2 | 6 | 8,1 |
| bản sửa T1 v2 → v1 Day24 | 12 | 2 | 0 | 5 | 6,0 |

Ở phép so sánh đã đo: 15 box pre-label, 19 box v1 trong frame; công vẽ mới theo bộ v1 là 19. Công đối chiếu 8,1 tương ứng tiết kiệm `1 − 8,1/19 ≈ 57,4%`. Đây là số đo so với bản v1 ứng viên, chưa phải công thao tác thực tế của lượt T1 và không phải accuracy.

Trong phép tính này, “giữ nguyên” nghĩa là không vượt ngưỡng sửa về class/tâm/yaw/kích thước của bộ đo; hai box vẫn có thể khác nhẹ. Công thức không tính sửa occluded, nên cần ghi E8 riêng trong quan sát và không suy ra 10 box đó hoàn toàn đúng.

Sau lượt sửa, công còn lại so với cùng bộ v1 ứng viên giảm từ 8,1 xuống 6,0, giảm 2,1 đơn vị. Công đối chiếu pre-label → T1 v2 là 3,1; so với vẽ mới 14 box của chính bản này, tỷ lệ tiết kiệm do lệnh cost trả là 77,9%. Đây là chỉ số công sửa quy ước, không phải thời gian thao tác đo bằng đồng hồ hoặc accuracy. Không kết luận v1 đúng hoàn toàn từ mức giảm này.

## Thay đổi thực tế đã lưu trên CVAT

Đối chiếu theo pp_id, bản v2 có thay đổi hình học ở **10 box**: 0, 1, 3, 4, 6, 7, 10, 11, 12, 14; xóa **1 box pp_id13**; không thêm box mới. pp_id14 đổi class từ Cyclist sang Pedestrian ở lần lưu bổ sung, hình học giữ như bản xuất trước. Phạm vi thao tác thực tế đã rộng hơn mẫu 10 box pp_id0–9; không ghi toàn bộ kết quả này là chỉ sửa đúng 10 box đầu.

Các số “xóa 2, thêm 1” trong bảng cost khác số thao tác thật vì bộ đo ghép theo BEV-IoU ≥0,5: box pp_id13 bị xóa thật; pp_id14 thu ngắn từ 1,9577 m xuống 0,6364 m nên không còn ghép với box gốc, được tính thành một xóa và một thêm. Không diễn giải thành P1 đã xóa 2 box và vẽ mới 1 box. Ba cặp ghép bị tính sửa là pp_id10/11/12; nhiều chỉnh nhỏ khác nằm dưới ngưỡng công sửa.

| pp_id | Thay đổi lưu được | Giới hạn kết luận |
| --- | --- | --- |
| 3 | Đáy từ −2,054900 xuống −2,168492 m; h tăng khoảng 0,103266 m | Đã lưu chỉnh hình học; đây là độ dịch đáy, chưa phải số đo sai lệch với nền thật |
| 7 | Đáy từ −1,619050 xuống −1,783781 m; h tăng khoảng 0,098839 m | Đã lưu chỉnh hình học; occluded vẫn false |
| 9 | Hình học giữ nguyên; occluded vẫn false | Thuộc tính che khuất P1 mô tả chưa được lưu thành true |
| 14 | Cyclist → Pedestrian; kích thước bản v2 khoảng 0,6364 × 0,7144 × 1,8129 m | Không còn cờ E3 theo khoảng Pedestrian; chưa được trợ lý kiểm lại bằng ảnh |

Các tệp xuất chỉ đọc bản đã Save từ CVAT; trợ lý không thay đổi annotation hoặc khôi phục box đã xóa.

Ba cặp có sai khác vượt ngưỡng công sửa trong phép ghép BEV-IoU ≥0,5:

| ID pre-label trong CSV | ID v1 | Lớp | Chênh tâm 3D | Chênh cạnh dài/rộng/cao |
| --- | --- | --- | ---: | --- |
| p9 | 4086 | Car | 0,058 m | 0,286 / 0,159 / 0,028 m |
| p12 | 4089 | Car | 0,149 m | 0,156 / 0 / 0,240 m |
| p13 | 4090 | Car | 0,301 m | 0,397 / 0,246 / 0,311 m |

Các số này là chênh giữa hai tệp; chưa xác nhận bằng lượt xem T1. ID `p<n>` trong CSV là chỉ số box từ 1, khác `pp_id` gốc bắt đầu từ 0. Khi làm T1 phải tìm **pp_id 0–9**, không nhầm thành p1–p9.

## Chạy checks.py và giới hạn

Đã chạy `ket-qua/checks.py` của Day24 trên `local/t1_pre.csv`, với Data-VF sequence_04 gốc. Kết quả: 15 box, 9 dòng cờ (4 E2 và 5 E8), thuộc 7 box khác nhau. Lưu chi tiết trong `local/t1_flags.csv`. P1 đã cung cấp một số quan sát bên dưới; chưa xác minh toàn bộ cờ nên chưa gọi là 9 lỗi.

Một ca trong frame để kiểm tiếp: p13 có cờ E2, đồng thời hình học khác v1 quá ngưỡng; cần xem nền sát vật. p9 có cạnh dài khác v1 0,286 m nhưng không có cờ trong lần chạy này; đây là sai khác tệp mà script không gắn cờ, chưa đủ để kết luận v1 đúng hoặc pre-label sai.

Chạy lại cùng checks.py trên bản T1 v2: 14 box, **4 cờ E8**, không còn cờ E2/E3/E6. Các cờ E8 nằm ở ID server 5248/5252/5254/5259, tương ứng pp_id3/7/9/14. Bản xuất trước còn cờ E3 ở pp_id14 khi nhãn là Cyclist; cờ đó hết sau khi P1 đổi sang Pedestrian. Từ 9 xuống 4 là giảm số cờ, không chứng minh mọi box đã đúng. P1 đã báo bị che ở pp_id7/9; pp_id3/14 còn là cờ cần xem, không tự bật cho cả 4 box.

Kinh nghiệm Day24 có bằng chứng trong script_report.md: nền vòng 4 m từng báo nhầm ở s04f03/4098 và 4102; luật yaw theo trục không phân biệt đầu/đuôi 180°. Không chuyển các ca lịch sử này thành quan sát mới của T1 s04f00.

## Quan sát T1 do P1 cung cấp

Task riêng đã tạo: `D25-T005-T1-s04f00`, task58/job58. Đã đọc lại API ngay sau upload: 15 cuboid khớp nguồn về class, hình học, thuộc tính; pp_id=0 được giữ. Đây là kiểm upload, chưa chứng minh nhãn đúng.

P1 ban đầu báo: pp_id3 cần căn lại đáy; pp_id7 cũng cần căn lại đáy và bị pp_id10 che; pp_id9 bị pp_id3 che. Các ID được ghi theo pp_id trong trao đổi, không phải số thứ tự UI. Sau đó P1 báo đã sửa và sửa thêm; bản v2 xác nhận các thay đổi lưu được như bảng trên. Vẫn chưa có số đo lỗi với nền thật hoặc view/camera cụ thể. Nhật ký riêng ở `local/t1_manual_observations.csv`; không cộng vào nhật ký mở 6 lô Day25.

P1 bổ sung rằng thấy đa số box 3D bị lệch nền, được hiểu trong ngữ cảnh Job58 T1 đang kiểm. Đây là nhận xét tổng quát, chưa có số box đã kiểm/bị lệch, chiều lệch hoặc số đo. Cần kiểm Side và nền sát từng vật, tách lỗi dịch Z khỏi sai chiều cao; chưa suy ra cùng một tham số sửa hoặc lỗi hàng loạt ở 6 batch Day25.

| Frame | pp_id | ID server CVAT | Class | pp_score | Lý do P1 chưa tin pre-label |
| --- | ---: | ---: | --- | ---: | --- |
| s04f00 | 3 | 5248 | Car | 0,94 | Đáy lệch nền, cần căn lại theo quan sát P1 |
| s04f00 | 7 | 5252 | Car | 0,89 | Đáy lệch nền; bị pp_id10 che |
| s04f00 | 9 | 5254 | Car | 0,86 | Bị pp_id3 che |

Đối chiếu cờ ở bản gốc: pp_id3 tương ứng CSV p4, có E2/E8; P1 xác nhận dấu hiệu lệch nền, chưa xác nhận E8 ở box3. pp_id7 tương ứng p8, chỉ có cờ E8; dấu hiệu lệch nền do P1 tìm thêm là ca nghi script bỏ sót E2, cần số đo lỗi nền ban đầu và so ngưỡng >0,30 m trước khi kết luận theo mã E2 của lab. Độ dịch đáy 0,164731 m khi sửa không tự cho biết lỗi nền ban đầu. pp_id9 tương ứng p10 có E8, phù hợp mô tả bị che của P1; tuy nhiên pp_id7/9 vẫn occluded=false trong bản v2.

**3 box P1 tin:** chưa có quan sát, chưa điền. Không suy ra các box không được nhắc tới đều đúng.

## Việc còn lại trước khi chốt T1

1. Xác nhận frame/bộ v1 dùng cho T1 với phân công Coach; nếu Coach cấp nguồn khác thì đo lại và giữ nguồn hiện tại trong local.
2. Task58/job58 đã có 15 pre-label từ gói một frame kiểm CRC và khớp byte nguồn Day24. Giữ ZIP/ảnh trong local, không đưa lên fork.
3. Kiểm lại occluded ở pp_id7 và 9 theo quan sát P1, Save nếu sửa; các cờ ở pp_id3/14 cần xem thêm trước khi quyết định.
4. P1 bổ sung 3 box tin được kèm lý do và tình trạng vật bị thiếu; chưa dùng kết quả khớp tệp làm bằng chứng đã quan sát đúng.
5. Nếu sửa thêm sau lần bàn giao này, xuất bản mới có hậu tố v4 trở đi, giữ các bản trước để đối chiếu, chạy lại ba phép cost và cập nhật số đo. Bản bàn giao hiện là v3, nội dung trùng v2 nên bảng số đo v2 ở trên vẫn áp dụng.
