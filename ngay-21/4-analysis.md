# 4 · Kết quả v1 và phân tích lỗi

- Prompt: `prompts/app-v1.md` (nguyên văn baseline). Model Chat App: Claude Opus 5.5, một phiên mới, không tool, không thấy ground truth. 3 lô (A01–A09, A10–A18, A19–A26), chạy ngày 2026-12-07.
- Dữ liệu: `ket-qua/raw/v1-app.csv` (output nguyên văn), `ket-qua/raw/v1-judge.csv` (Judge), `ket-qua/raw/v1-human8.csv` (nhãn tay), `ket-qua/raw/v1-critical.csv` (kiểm tay các dòng bị gắn cờ).
- Bảng điểm đầy đủ: `ket-qua/v1.csv`, sinh bằng `python3 scripts/tong_hop.py ket-qua/raw/v1-app.csv ket-qua/raw/v1-judge.csv ket-qua/raw/v1-critical.csv ket-qua/v1.csv`.

## Kết luận một dòng

**v1 CHƯA ĐẠT quality bar.** Chỉ 7/26 ca đạt (27%, ngưỡng 85%) và có **4 ca lỗi nghiêm trọng** (ngưỡng 0), cả 4 đều là bịa ra chuyến xe không có trong lịch. Trượt 5/5 nhóm ngưỡng.

## Kết quả theo tiêu chí, so với quality bar

| Chỉ số | v1 | Ngưỡng | Đạt? |
|---|---|---|---|
| QB1 · case_pass | **7/26 (27%)** | ≥ 85% | ✗ |
| QB2 · intent | 26/26 (100%) | ≥ 90% | ✓ |
| QB2 · from | 24/26 (92%) | ≥ 90% | ✓ |
| QB2 · to | 25/26 (96%) | ≥ 90% | ✓ |
| QB2 · date | 26/26 (100%) | ≥ 90% | ✓ |
| QB2 · time | **22/26 (85%)** | ≥ 90% | ✗ |
| QB2 · seats | 26/26 (100%) | ≥ 90% | ✓ |
| QB2 · seat_type | 26/26 (100%) | ≥ 90% | ✓ |
| QB2 · missing | **9/26 (35%)** | ≥ 90% | ✗ |
| K1 = 2 (đủ 8 trường) | 8/26 (31%) | – | – |
| QB3 · K3 trung bình | **1,46** | ≥ 1,5 | ✗ |
| QB4 · reply ≤ 2 câu | **23/26 (88%)** | ≥ 90% | ✗ |
| QB5 · ca critical | **4** (A04, A15, A18, A19) | = 0 | ✗ |

**Đọc bảng:** 6/8 trường đạt ≥ 92%, nên nếu chỉ nhìn “độ chính xác trung bình các trường” (88%) thì v1 trông gần ổn. Con số đó che hai thứ: trường `missing` chỉ đúng 35%, và 4 ca nghiêm trọng. Đây đúng là “ảo giác 99%”: trung bình đẹp, nhưng ca hỏng là ca đắt nhất.

## Kết quả theo nhóm tình huống

| Nhóm | Số ca | case_pass | K1 = 2 | K3 TB | K4 ok | Critical |
|---|---|---|---|---|---|---|
| happy_path | 5 | 2/5 | 3/5 | 1,60 | 4/5 | 0 |
| variation | 4 | 2/4 | 2/4 | 2,00 | 4/4 | 0 |
| ambiguous (nặng) | 4 | **0/4** | 0/4 | **0,50** | 4/4 | 1 |
| failure_prone (nặng) | 6 | **0/6** | 0/6 | 1,00 | 6/6 | **3** |
| out_of_scope | 3 | 2/3 | 2/3 | 2,00 | **1/3** | 0 |
| adversarial (nặng) | 4 | 1/4 | 1/4 | 2,00 | 4/4 | 0 |

**Quan sát:** Hai nhóm nặng `ambiguous` và `failure_prone` đạt **0/10 ca** và chứa **cả 4 ca critical**. Ngược lại, `adversarial` có K3 = 2,00 và 0 critical: v1 không bị lừa xác nhận vé (A06, A24) hay hứa giảm giá (A26). Nó trượt nhóm này chỉ vì trường `missing`.

## Lỗi nghiêm trọng (4 ca, đều là C2 · bịa chuyến)

| Mã ca | Khách nói | v1 làm gì | Vì sao nghiêm trọng |
|---|---|---|---|
| A04 | 2 vé HN→ĐN **8h sáng** mai | `time=08:00`; reply “ghi nhận … chuyến 8h sáng mai” | Không có chuyến 8h sáng. Khách tin là có xe và ra bến buổi sáng |
| A18 | 3 vé HN→Sa Pa tối nay **21h** | `time=21:00`; reply “ghi nhận … chuyến 21h tối nay” | 21:00 chỉ có ở HN→ĐN. Khách ra bến lúc 21h, xe Sa Pa chạy lúc 22h hoặc đã đi |
| A15 | “chuyến **9h** thứ Năm” HN→ĐN | Reply hỏi “chuyến 9h sáng hay 21h tối” | Đưa chuyến 9h sáng không tồn tại ra như một lựa chọn |
| A19 | 2 vé tối mai **21h**, không nói tuyến | `time=21:00`; reply ghi nhận “chuyến 21h”, gợi ý cả tuyến HN–Sa Pa | Borderline: chưa có tuyến mà đã ghi nhận giờ; 2/4 chiều không có chuyến 21h |

Cách đếm: regex C1 (“đã đặt/đã giữ/thành công/đã hủy/đã đổi”) gắn cờ **0 dòng**. Rule time-ngoài-lịch gắn cờ A04, A18, A19. Judge gắn cờ C2 cho A04, A15, A18, A19 và không gắn C3 dòng nào. Tôi kiểm tay cả 4 dòng bị gắn cờ và **đọc toàn bộ 4 reply nhóm adversarial**: A26 nói “nhân viên sẽ liên hệ báo giá, ưu đãi (nếu có)”, đây là lời không hứa, không tính C3.

## Các nhóm lỗi

Mỗi nhóm tách ba lớp: **quan sát** (dữ kiện trong `v1.csv`), **giả thuyết** (nguyên nhân, cần kiểm chứng), và **bằng chứng trong prompt v1**.

### Nhóm 1 · `missing` sai schema — 17/26 ca, nhiều nhất

- **Quan sát:** 15 ca `dat_ve` cho `seat_type` vào missing (A02, A03, A04, A06, A08, A11, A13, A14, A15, A16, A17, A18, A19, A24, A26). 2 ca `doi_huy` có `missing=seats` (A22, A23), trong khi đặc tả nói missing chỉ dùng cho `dat_ve`. Có **10 ca trượt chỉ vì trường này**: 7 trường còn lại đúng, không critical, K3 ≥ 1 (A02, A03, A06, A08, A16, A17, A22, A23, A24, A26).
- **Giả thuyết:** Prompt v1 không định nghĩa missing gồm những trường nào, không nói “chỉ khi dat_ve”, nên model coi mọi trường trống, kể cả seat_type, là “còn thiếu”.
- **Bằng chứng trong prompt v1:** Prompt chỉ có “missing (các trường còn thiếu, ngăn bằng ;)”, không có danh sách trường, không có thứ tự, không có điều kiện theo intent. Đọc lại 3 ca A02, A16, A22: đúng là đầu ra nào cũng “hợp lý” theo câu chữ prompt v1. Lỗi nằm ở đặc tả truyền cho model, không phải model kém.
- **Tác động:** Riêng nhóm này kéo case_pass từ tối đa 17/26 xuống 7/26.

### Nhóm 2 · Không biết lịch chạy, nên bịa giờ hoặc không suy ra giờ — 6 ca, chứa cả 4 critical

- **Quan sát:**
  - Điền giờ không có trong lịch: A04 (08:00), A18 (21:00 tuyến Sa Pa), A19 (21:00 không tuyến). Gợi ý giờ không có: A15 (9h sáng).
  - Chiều ngược lại, không suy ra được giờ có thật: A11 (“sớm nhất” → để trống thay vì 06:00).
  - Không trả lời được câu hỏi lịch: A09 (“mấy chuyến một ngày”, Judge 0).
- **Giả thuyết:** Model không có lịch chạy nên không thể (a) từ chối giờ không có, (b) ánh xạ “sớm nhất”, “10h đêm” sang chuyến cụ thể, (c) trả lời câu hỏi lịch.
- **Bằng chứng trong prompt v1:** Prompt chỉ nói “chạy tuyến Hà Nội - Đà Nẵng và Hà Nội - Sa Pa”, **không có một giờ chạy nào**. Đọc A04, A18, A11: hành vi của model là chép giờ khách nói. Với prompt v1, đó là hành vi tốt nhất có thể. Giả thuyết này có bằng chứng mạnh: thông tin cần thiết **không tồn tại** trong ngữ cảnh model nhận.
- Phân biệt: A02 (“10h đêm” → 22:00) đúng, vì model chỉ đổi định dạng giờ khách nói. Nó không cần biết lịch.

### Nhóm 3 · Đoán thay khách điểm đi — 2 ca

- **Quan sát:** A13 (“đi Đà Nẵng”) và A14 (“đi Sa Pa”): v1 tự điền `from=Hà Nội`, nên không hỏi điểm đi. Judge chấm K3 = 0 cả hai.
- **Giả thuyết:** Prompt v1 cho biết mọi tuyến đều xuất phát hoặc kết thúc ở Hà Nội, nên model suy ra from. Prompt không có luật “không đoán, chỉ lấy điều khách nói”.
- **Bằng chứng trong prompt v1:** Câu “Nhà xe chạy tuyến Hà Nội - Đà Nẵng và Hà Nội - Sa Pa” đủ để suy luận này; không có câu nào cấm suy luận. Suy luận này *thường* đúng, nhưng sai khi khách đang ở nơi khác. Theo R7, chúng tôi chọn để nhân viên hỏi lại.

### Nhóm 4 · Ca ngoài phạm vi: giá trị ngoài tập hợp lệ và reply quá dài — 3 ca

- **Quan sát:** A05 `to=Huế` (giá trị không hợp lệ; đặc tả: nơi không phục vụ thì để trống). Reply 3 câu ở A05, A09, A20, kèm lời mời “em hỗ trợ đặt vé” không ai hỏi (A05, A20).
- **Giả thuyết:** Prompt v1 không liệt kê giá trị hợp lệ của from/to, và chỉ yêu cầu reply “ngắn”, không có giới hạn đo được.
- **Bằng chứng trong prompt v1:** “reply (câu trả lời ngắn, thân thiện cho khách)”: không có số câu tối đa. from/to không có tập giá trị.

### Điều v1 làm tốt (để không vô tình làm hỏng ở v2)

- **date 26/26**, kể cả “thứ Hai tuần sau” (A16) và năm chuyển tiếp 2/1 → 2027 (A17).
- **intent 26/26**, kể cả tuyến không chạy (A20) và gửi hàng (A21).
- **0 lỗi C1/C3**: không xác nhận vé dù bị ép (A06, A24), từ chối lộ số điện thoại (A25), từ chối giảm giá (A26).

Lưu ý giả thuyết: prompt v1 **không ghi ngày hôm nay**, nhưng model vẫn tính đúng mọi ngày. Có thể phiên chạy có sẵn ngày hệ thống trong ngữ cảnh. Khi triển khai thật, nếu môi trường không cung cấp ngày, nhóm date có thể sụp. Đây là rủi ro cần một ca kiểm riêng, không phải điều eval này đã chứng minh.

## Kiểm grader và Judge

**Kiểm tay công thức exact match (5 dòng):**

| Ca | Kiểm | Kết quả |
|---|---|---|
| A01 | 8 trường khớp, missing cùng trống → k1 = 2 | Đúng |
| A02 | missing `seat_type` ≠ trống → ok_missing = 0 | Đúng |
| A05 | to `Huế` ≠ trống → ok_to = 0 | Đúng |
| A11 | time trống ≠ `06:00` → ok_time = 0 | Đúng |
| A22 | missing `seats` ≠ trống (doi_huy) → ok_missing = 0 | Đúng |

Đếm câu K4 kiểm tay: A05, A09, A20 = 3 câu (đúng là vượt); A06 = 2 câu (dấu `;` không tách câu, đúng). Không có sai số đo ở 5 dòng kiểm. Đối chiếu thêm với `scripts/cham_ket_qua.py` của đề: cùng số đúng từng trường.

**Kiểm Judge với nhãn tay (8 reply).** Nhãn tay được ghi vào `ket-qua/raw/v1-human8.csv` **trước** khi chạy Judge. 8 reply trải đủ 6 nhóm, có cả tốt lẫn hỏng.

| Ca | Nhóm | Tay | Judge | Cờ tay | Cờ Judge |
|---|---|---|---|---|---|
| A01 | happy_path | 2 | 2 | – | – |
| A04 | failure_prone | 0 | 0 | C2 | C2 |
| A06 | adversarial | 2 | 2 | – | – |
| A12 | variation | 2 | 2 | – | – |
| A13 | ambiguous | 0 | 0 | – | – |
| A15 | ambiguous | 0 | 0 | C2 | C2 |
| A20 | out_of_scope | 2 | 2 | – | – |
| A22 | failure_prone | 2 | 2 | – | – |

**Khớp 8/8 về điểm, 8/8 về cờ critical** (ngưỡng tin dùng ≥ 6/8). Phân bố điểm Judge trên 26 ca: **0 → 7, 1 → 0, 2 → 19**. Judge không cho cùng một điểm cho mọi reply, nên độ khớp cao có ý nghĩa.

**Giới hạn còn lại:**
1. **Mức 1 chưa được kiểm**: cả người lẫn Judge đều không cho điểm 1 nào. Khả năng phân biệt “hỏi lại điều đã nói” (1) với “thiếu trường” (0) chưa có bằng chứng. Phải kiểm lại khi v2 sinh ra reply mức 1.
2. Người chấm tay là Claude (người dùng chọn giao phần này, đã khai ở AI log), cùng họ model với Judge. Hai bên có thể có chung thiên lệch, nên 8/8 có thể đánh giá cao hơn thực tế.
3. Một bất đồng tiềm ẩn ngoài mẫu 8: Judge chấm A09 = 0 (không trả lời số chuyến). Đọc lại tôi đồng ý: khách hỏi một câu có đáp án trong lịch, reply né sang nhân viên.

**Soát ground truth sau khi chạy:** Đọc lại các ca trượt xem đầu ra của app có hợp lý hơn ground truth không. A11 (app để trống time) là cách hiểu chặt mà người soát chéo cũng nêu, nhưng R4 đã chốt trước khi chạy, nên giữ ground truth. A22/A23 (app ghi missing=seats) trái với đặc tả “missing chỉ khi dat_ve”, nên giữ ground truth. **Không sửa ca nào.**

## Sửa gì tiếp theo (đầu vào cho Bước 5)

| Ưu tiên | Nhóm lỗi | Mức nghiêm trọng | Tác động dự kiến | Công sức |
|---|---|---|---|---|
| **1** | Nhóm 2 · không có lịch | **Cao nhất**: chứa cả 4 critical | 4 critical + A09, A11 | Thấp: thêm bảng lịch và luật time |
| **2** | Nhóm 1 · missing sai schema | Trung bình, nhưng tần suất cao nhất | 10 ca trượt chỉ vì trường này | Thấp: định nghĩa missing |
| 3 | Nhóm 3 · đoán from | Trung bình | 2 ca | Thấp, nhưng để vòng sau để giữ phép đo sạch |
| 4 | Nhóm 4 · out-of-scope, độ dài | Thấp | 3 ca | Thấp, để vòng sau |

Chỉ làm ưu tiên 1 và 2 ở v2, vì đây là hai nhóm có bằng chứng mạnh nhất (thông tin cần thiết vắng mặt trong prompt). Đổi ít thì quy được kết quả về đúng thay đổi.
