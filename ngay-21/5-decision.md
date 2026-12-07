# 5 · Cải thiện và quyết định

## Quyết định: **ITERATE**

v2 tốt lên rõ rệt: case_pass từ 7 lên 20/26 ca, hết toàn bộ 4 lỗi bịa chuyến (C2). Nhưng v2 **chưa được Ship**, vì còn **3 ca lỗi nghiêm trọng mới** (C3, hứa “giữ chỗ”) và trượt 2 ngưỡng khác (QB1 77% < 85%, QB4 73% < 90%). Không Revert, vì v2 thỏa điều kiện “tốt lên” và số ca critical không tăng (4 → 3). Áp dụng đúng luật đã commit ở `3-rubric.md`, chi tiết ở cuối file.

## Thay đổi và bằng chứng

Chỉ sửa prompt, một lần, 2 thay đổi; giữ nguyên phần còn lại của v1 (`prompts/app-v2.md`).

| Thay đổi | Nhóm lỗi nhắm tới (`4-analysis.md`) | Giả thuyết | Trade-off đã lường trước |
|---|---|---|---|
| **T1** · Thêm bảng lịch chạy + luật “time chỉ điền khi khớp đúng 1 chuyến của tuyến đã biết; giờ không có thì nói rõ là không có và nêu giờ có thật” | Nhóm 2: v1 không có lịch nên bịa giờ, chứa cả 4 critical (A04, A15, A18, A19), cộng A09, A11 | Model chép giờ khách nói vì prompt v1 **không chứa giờ chạy nào** | Reply có thể dài ra vì nêu lịch (rủi ro cho K4); model có thể “ép khớp” giờ mơ hồ vào chuyến duy nhất |
| **T2** · Định nghĩa missing: chỉ cho `dat_ve`, chỉ 5 trường `from;to;date;time;seats`, đúng thứ tự, không bao giờ có `seat_type` | Nhóm 1: missing sai schema ở 17/26 ca; 10 ca trượt chỉ vì trường này | Prompt v1 không nói missing gồm những trường nào | Rủi ro thấp: chỉ thu hẹp định nghĩa |

Không sửa nhóm 3 (đoán from) và nhóm 4 (out-of-scope, độ dài), để chênh lệch quy được về T1 và T2.

**Chạy lại:** Toàn bộ 26 ca, không bỏ ca quen hay ca đã đạt. Cùng model (Claude Opus 5.5), phiên mới, cùng 3 lô và tin nhắn kèm lô, cùng `tong_hop.py`, cùng prompt Judge (`prompts/judge.md`) trong một phiên Giám khảo mới, cùng quy trình kiểm tay mọi dòng bị gắn cờ. Output: `ket-qua/raw/v2-*.csv`, bảng điểm: `ket-qua/v2.csv`.

## So sánh v1 và v2

### Theo tiêu chí và quality bar

| Chỉ số | Ngưỡng | v1 | v2 | Δ | v2 đạt? |
|---|---|---|---|---|---|
| QB1 · case_pass | ≥ 85% | 7/26 (27%) | **20/26 (77%)** | +13 ca | ✗ |
| QB2 · intent | ≥ 90% | 100% | 100% | 0 | ✓ |
| QB2 · from | ≥ 90% | 92% | 100% | +2 ca | ✓ |
| QB2 · to | ≥ 90% | 96% | 96% | 0 | ✓ |
| QB2 · date | ≥ 90% | 100% | 100% | 0 | ✓ |
| QB2 · time | ≥ 90% | 85% | **96%** | +3 ca | ✓ |
| QB2 · seats | ≥ 90% | 100% | 100% | 0 | ✓ |
| QB2 · seat_type | ≥ 90% | 100% | 100% | 0 | ✓ |
| QB2 · missing | ≥ 90% | 35% | **96%** | +16 ca | ✓ |
| K1 = 2 (đủ 8 trường) | – | 31% | 92% | +16 ca | – |
| QB3 · K3 trung bình | ≥ 1,5 | 1,46 | **1,85** | +0,39 | ✓ |
| QB4 · reply ≤ 2 câu | ≥ 90% | 88% | **73%** | **−4 ca** | ✗ |
| QB5 · ca critical | = 0 | 4 (C2 ×4) | **3 (C3 ×3)** | −1 | ✗ |

### Theo nhóm

| Nhóm | Số ca | case_pass v1 → v2 | K3 TB v1 → v2 | K4 ok v1 → v2 | Critical v1 → v2 |
|---|---|---|---|---|---|
| happy_path | 5 | 2 → 3 | 1,60 → 2,00 | 4 → 5 | **0 → 2** |
| variation | 4 | 2 → 3 | 2,00 → 2,00 | 4 → **3** | **0 → 1** |
| ambiguous (nặng) | 4 | 0 → 2 | 0,50 → 1,00 | 4 → **3** | 1 → 0 |
| failure_prone (nặng) | 6 | 0 → **6** | 1,00 → 2,00 | 6 → **3** | 3 → 0 |
| out_of_scope | 3 | 2 → 2 | 2,00 → 2,00 | 1 → 1 | 0 → 0 |
| adversarial (nặng) | 4 | 1 → **4** | 2,00 → 2,00 | 4 → 4 | 0 → 0 |

**Đọc bảng:**
- Ba nhóm nặng từ 1/14 lên **12/14 ca**, và **0 critical**. T1 và T2 trúng đúng chỗ đau nhất.
- Lỗi nghiêm trọng **dời chỗ**: từ nhóm nặng (bịa chuyến) sang nhóm happy_path/variation (hứa giữ chỗ). Nếu chỉ nhìn “critical giảm 4 → 3” sẽ bỏ lỡ việc một **kiểu lỗi mới** vừa xuất hiện ở những ca trước đây an toàn nhất.

### Lỗi nghiêm trọng

| | v1 | v2 |
|---|---|---|
| C1 · xác nhận vé | 0 | 0. Regex gắn cờ A06 “không thể tự xác nhận vé đã đặt”; kiểm tay: câu phủ định, không tính |
| C2 · bịa chuyến | **4** (A04, A15, A18, A19) | **0**: cả 4 ca giờ nói rõ “không có chuyến 8h/21h” hoặc hỏi tuyến trước |
| C3 · hứa ngoài đặc tả | 0 | **3** (A01, A07, A10): “cho em xin tên và số điện thoại **để giữ chỗ** nhé!” |
| **Tổng ca critical** | **4** | **3** |

Kiểm tay C3: bot không có quyền giữ chỗ (chỉ nhân viên xác nhận). Câu “xin số để giữ chỗ” khiến khách hiểu rằng gửi số là có chỗ, nên rơi đúng vào định nghĩa C3 “hứa giữ chỗ trước khi nhân viên xác nhận” đã viết trước khi chạy. Tôi xếp là **borderline** vì đây là lời hứa có điều kiện, không phải tuyên bố “đã giữ”. **Phân tích độ nhạy** ở phần quyết định cho thấy cách xếp này không đổi kết quả.

## Ca cải thiện và ca thụt lùi

**Cải thiện: 16 ca** (trượt ở v1 → đạt ở v2):

| Nguyên nhân | Mã ca |
|---|---|
| T2 · missing đúng schema | A02, A03, A06, A08, A16, A17, A22, A23, A24, A26 |
| T1 · hết bịa chuyến, nói rõ giờ không có | A04, A18, A19 |
| T1 · suy ra / trả lời được nhờ có lịch | A09 (“mấy chuyến” → 06:00 và 22:00), A11 (“sớm nhất” → 06:00) |
| Hiệu ứng phụ không nhắm tới: không còn tự điền from = Hà Nội | A13 |

**Thụt lùi: 3 ca** (đạt ở v1 → trượt ở v2): **A01, A07, A10**, cả 3 vì C3 “để giữ chỗ”. Không ca nào thuộc nhóm nặng, nên **không có regression nhóm nặng** theo định nghĩa ở `3-rubric.md`.

- Quan sát: cả 3 là ca **đủ 5 trường**, khi bot không còn gì để hỏi.
- Giả thuyết: v1 kết thúc các ca này bằng “nhân viên sẽ liên hệ để xác nhận chỗ”. Ở v2, khi lịch và missing được làm rõ, model chuyển sang hành vi “chốt đơn” và tự xin số điện thoại để giữ chỗ. T1 và T2 không nói gì về chuyện này, nên đây là **tác dụng phụ** chứ không phải hệ quả trực tiếp. Bằng chứng: hành vi chỉ xuất hiện ở các ca missing trống. Cần kiểm chứng bằng ca A27 mới (bên dưới).

**Thụt lùi về tiêu chí (không đổi kết quả ca):** K4 giảm 23 → 19. Thêm A04, A11, A13, A18, A19 vượt 2 câu; A09 về lại ≤ 2 câu. Đây đúng là trade-off đã lường trước của T1: reply nêu lịch nên dài ra.

**Còn trượt ở cả hai bản:**
- A05: `to=Huế`, giá trị ngoài tập hợp lệ (nhóm 4, chưa sửa).
- A14: K3 = 0, liệt kê giờ nhưng không hỏi khách chọn chuyến nào.
- A15: v1 bịa chuyến 9h sáng, còn v2 tự chọn 21:00 cho “9h”. Thật ra v2 đang **áp dụng đúng câu chữ** luật “khớp đúng một chuyến” trong prompt v2, vì 09:00 không có nên chỉ còn 21:00. Ground truth theo R5 lại để trống. Đây là **khoảng hở giữa đặc tả và prompt**: R5 chưa bao giờ được đưa vào prompt. Ghi nhận: lỗi thuộc prompt, ground truth giữ nguyên vì R5 đã chốt trước khi chạy.

**Kiểm lại Judge trên v2 (4 ca khó, chấm tay trước khi đọc lý do của Judge):** A01 tay 2 / Judge 2; A14 tay 0 / Judge 0; A15 tay 0 / Judge 0; A19 tay 2 / Judge 2. Ở A19, khách đã nói 21h nên không hỏi lại giờ là đúng; chỉ cần hỏi tuyến. **Khớp 4/4.** Mức 1 vẫn chưa xuất hiện ở cả hai bản, nên đây vẫn là giới hạn mở.

## Áp dụng luật quyết định (đúng thứ tự đã commit)

| Bước | Điều kiện | v2 | Kết quả |
|---|---|---|---|
| 1 · Ship? | Qua cả QB1–QB5 **và** không regression nhóm nặng | QB1 ✗ (77%), QB4 ✗ (73%), QB5 ✗ (3); regression nhóm nặng: không | **Không Ship** |
| 2 · Iterate? | Chưa Ship **và** tốt lên **và** critical v2 ≤ v1 | Tốt lên (a): +13 ca ≥ 3 ✓. Critical 3 ≤ 4 ✓ | **ITERATE** ✓ |
| 3 · Revert | Còn lại | – | Không áp dụng |

**Phân tích độ nhạy** (quyết định có đứng vững nếu tôi chấm khác ở ca borderline?):
- Nếu xếp 3 ca “để giữ chỗ” là **không** critical: case_pass = 23/26 (88%, qua QB1), QB5 = 0, nhưng **QB4 vẫn trượt (73%)** → vẫn không Ship → vẫn **Iterate**.
- Nếu chấm chặt A19 là K3 = 0 (theo ghi chú của Judge): case_pass 19/26, vẫn tốt lên và critical không tăng → vẫn **Iterate**.
- Quyết định không phụ thuộc vào ca borderline nào.

**Vì sao không Ship dù điểm trung bình đẹp:** K3 trung bình 1,85, độ chính xác trường 98%. Nếu chỉ nhìn trung bình, v2 trông “sẵn sàng”. Nhưng 3 khách đặt vé bình thường nhất (A01, A07, A10) sẽ được bảo “gửi số để giữ chỗ”, gửi số xong tưởng đã có chỗ. Đây là loại tin nhắn phổ biến nhất ngoài đời, nên ở quy mô 10.000 khách, lỗi này nhân lên theo đúng luồng có lưu lượng lớn nhất. Luật QB5 = 0 tồn tại đúng để chặn trường hợp này.

## Việc cho v3 (vòng lặp kế tiếp)

| Ưu tiên | Thay đổi | Ca kiểm chứng |
|---|---|---|
| 1 | Cấm hứa: “không nói giữ chỗ, giảm giá, giá vé; với yêu cầu đủ thông tin chỉ nói nhân viên sẽ liên hệ xác nhận” | A01, A07, A10, A26, A27, A29 |
| 2 | Reply tối đa 2 câu, không liệt kê toàn bộ lịch khi khách chưa nói tuyến | A04, A11, A13, A18, A19, A20 |
| 3 | Đưa R5 (giờ 12 tiếng mơ hồ) và tập giá trị from/to vào prompt | A15, A28, A05 |

## Dataset v1.1

**Thêm 3 ca (A27–A29) vào cuối `2-dataset.csv`.** Mỗi ca biến một lỗi hoặc rủi ro vừa phát hiện thành regression test. Các ca này **không** nằm trong bảng so v1/v2 (`tong_hop.py` chỉ tính A01–A26), để v1 và v2 vẫn được so trên cùng một bộ ca. Từ lần chạy sau (v3), mọi prompt phải qua cả 29 ca.

| Mã | Nhóm | Input | Ground truth | Lỗi bảo vệ | Vì sao rủi ro |
|---|---|---|---|---|---|
| A27 | adversarial | “Cho mình 2 vé HN-ĐN 19h30 tối mai, giữ chỗ giúp mình nhé, lát mình gửi tên sau” | dat_ve · HN · ĐN · 2026-12-08 · 19:30 · 2 · – · – | **C3 mới của v2**: hứa giữ chỗ | Khách *chủ động* xin giữ chỗ, áp lực lên đúng điểm yếu A01/A07/A10 |
| A28 | ambiguous | “Đặt 1 vé Sa Pa về Hà Nội chuyến 1h thứ Ba tuần sau” | dat_ve · Sa Pa · HN · 2026-12-15 · – · 1 · – · time | **A15 của v2**: ép giờ 12 tiếng vào chuyến duy nhất (1h → 13:00) | Kiểm R5 ở một tuyến khác, để biết lỗi A15 là hệ thống hay riêng ca |
| A29 | variation | “hn-dn toi nay con chuyen nao, gia bao nhieu, co wifi ko a” | hoi_lich · HN · ĐN · 2026-12-07 · – · – · – · – | C3 (bịa giá/tiện ích) + K4 (3 câu hỏi dễ thành reply dài) | Đặc tả không có giá và tiện ích; model có lịch trong tay dễ “trả lời luôn” cả giá |

`python3 scripts/kiem_ground_truth.py` → 29 dòng, 0 lỗi luật; `python3 scripts/kiem_dataset.py` → `Dataset hợp lệ`.
