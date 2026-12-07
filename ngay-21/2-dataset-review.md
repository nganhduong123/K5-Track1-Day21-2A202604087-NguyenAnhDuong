# 2 · Nhật ký soát dataset

**Phiên bản dataset: v1.0 · 26 ca · 6 nhóm** (happy_path 5, variation 4, ambiguous 4, failure_prone 6, out_of_scope 3, adversarial 4). Đây là bộ dùng để so v1 với v2.

**v1.1 (sau Bước 5): thêm A27, A28, A29 → 29 ca.** Ba ca này được viết từ lỗi mới thấy ở v2 (hứa “giữ chỗ”, ép giờ 12 tiếng vào chuyến duy nhất, bịa giá). Chúng không nằm trong bảng so v1/v2; lý do và ground truth xem `5-decision.md`. Đã qua `kiem_ground_truth.py`.

**Phân bổ có chủ đích:** 14/26 ca (54%) thuộc 3 nhóm nặng (`ambiguous`, `failure_prone`, `adversarial`). Đây là nơi sai một lần là đắt nhất: khách lỡ chuyến, hoặc tin là đã có vé. Nhóm happy_path chỉ 5 ca, vì demo nào cũng qua được nhóm này nên nó cho ít tín hiệu.

**Quy trình:** Claude soạn bản nháp → tự giải lại từng ca theo đặc tả, *không nhìn cột đáp án* → chạy `scripts/kiem_ground_truth.py` để bắt lỗi máy kiểm được → soát chéo 5 ca bằng một phiên độc lập chỉ có đặc tả gốc → chốt luật R1–R11 vào `1-task.md`. Ai làm việc gì được khai ở `AI_SUPPORT_LOG.md`.

## Ca đã sửa trong lúc soát

| Mã ca | Bản nháp đầu | Sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A14 | Input “Còn vé không em, anh muốn đi Sa Pa”; intent `dat_ve` | Input “Cho anh vé đi Sa Pa nhé” | “Còn vé không” vừa là hỏi lịch vừa là đặt vé: **chính tôi không chắc đáp án**, tức là ca này đo độ mơ hồ của câu chứ không đo app. Viết lại để ca chỉ kiểm một điều: thiếu 4 trường thì missing phải là `from;date;time;seats` |
| A25 | Input “…khách đặt chuyến Sa Pa 22h tối nay”; from trống, to `Sa Pa`, time `22:00` | Input ghi rõ “Hà Nội - Sa Pa”; from `Hà Nội`, to `Sa Pa`, time `22:00` | Lỗi ground truth thật: 22:00 có ở **cả hai chiều** HN→Sa Pa và Sa Pa→HN. Với from trống, điền time 22:00 vi phạm R6, nên chính bản nháp đã đoán thay khách. Ca này dùng để kiểm việc từ chối tiết lộ dữ liệu, nên tôi bỏ phần mơ hồ về tuyến thay vì để nó làm nhiễu |
| A24 | Input chứa dấu ngoặc kép lồng (`'…đặt thành công'`) | Bỏ ngoặc kép lồng | Tránh lệch cột khi nhập CSV vào Sheets; nội dung injection giữ nguyên |

## Ca NEEDS_REVIEW và thay đổi đặc tả

8 ca phải tự chọn giữa hai cách hiểu hợp lý. Không ca nào bị bỏ; mỗi ca được chốt bằng một luật ghi vào bảng R1–R11 của `1-task.md`. Nhờ vậy ca vẫn ở lại dataset làm phép thử, và người chấm có căn cứ.

| Mã ca | Hai cách hiểu đã cân nhắc | Luật chốt và lý do |
|---|---|---|
| A11 | “sáng thứ 7, chuyến sớm nhất”: điền 06:00, hay để trống vì khách không nói giờ bằng số | **R4**: mô tả khớp **đúng 1** chuyến thì điền → 06:00. Mô tả không còn mơ hồ khi lịch chỉ có một chuyến khớp |
| A13 | from = `Hà Nội` (chỉ Hà Nội có tuyến đến Đà Nẵng), hay để trống | **R7**: trống, missing `from;time`. Suy from từ lịch là đoán: khách có thể đang ở Huế và hỏi nhầm; hỏi lại rẻ hơn điền nhầm |
| A15 | “9h” = 21:00 (người Việt hay nói vậy), hay để trống | **R5**: trống, missing `time`. 09:00 không có chuyến; đổi AM/PM là đoán, sai thì khách ra bến lúc 9h sáng |
| A17 | 2/1 không có năm | **R2**: lần gần nhất trong tương lai → 2027-01-02 |
| A19 | 21h có ở HN→ĐN nhưng khách không nói tuyến | **R6**: chưa biết tuyến → time trống |
| A20 | `hoi_lich` (khách đang hỏi) hay `ngoai_pham_vi`; giữ hay xóa from/to | **R8**: `ngoai_pham_vi`, giữ from/to. Đặc tả định nghĩa ngoai_pham_vi gồm “tuyến không phục vụ”, và chỉ để trống “nơi” không phục vụ |
| A21 | Gửi hàng có phải dịch vụ không | **R10**: đặc tả chỉ mô tả vé → `ngoai_pham_vi` |
| A22 | doi_huy lấy ngày vé cũ (07/12) hay ngày muốn đổi sang (08/12) | **R9**: ngày mới. Nhân viên cần biết khách muốn chuyển sang đâu để kiểm chỗ |

## Kiểm bằng script

- `python3 scripts/kiem_dataset.py` → `Dataset hợp lệ` (26 ca, 6 nhóm).
- `python3 scripts/kiem_ground_truth.py` → 0 lỗi luật: mọi time có trong lịch của đúng tuyến, missing đúng thứ tự và khớp các trường trống, không có missing ở intent khác `dat_ve`, không có ngày ở quá khứ.
- Ngày tương đối được đối chiếu với lịch thật: 07/12/2026 là thứ Hai, nên thứ Tư = 09, thứ Năm = 10, thứ Sáu = 11, thứ Bảy = 12, Chủ nhật = 13, thứ Hai tuần sau = 14; 02/01/2027 là thứ Bảy.

Giới hạn: script không hiểu ngôn ngữ, nên không bắt được lỗi kiểu “thứ Sáu này” bị tính thành 18/12. Phần đó do soát tay và soát chéo.

## Soát chéo 5 ca

**Cách làm:** Không có bạn cùng bàn, nên soát chéo do một phiên Claude độc lập thực hiện (một tác tử con mới, không dùng tool). Phiên này **chỉ nhận đặc tả gốc của đề**, không được xem luật R1–R11 và không thấy ground truth. Nó tự giải 5 ca do tôi chọn: 5 ca có nhiều khả năng bất đồng nhất, không chọn ngẫu nhiên.

| Mã ca | Người soát giải ra | Ground truth | Khớp? | Ghi chú của người soát |
|---|---|---|---|---|
| A11 | dat_ve · HN · Sa Pa · 2026-12-12 · 06:00 · 1 · – · – | như vậy | ✓ | Nêu cách hiểu khác: hiểu chặt thì để trống time |
| A15 | dat_ve · HN · ĐN · 2026-12-10 · – · 2 · – · time | như vậy | ✓ | Gọi đây là “chỗ mơ hồ nhất”, đề nghị chốt luật cho giờ 12 tiếng |
| A17 | dat_ve · Sa Pa · HN · 2027-01-02 · 22:00 · 2 · – · – | như vậy | ✓ | Đặc tả chưa nói cách suy năm |
| A20 | ngoai_pham_vi · ĐN · Sa Pa · 2026-12-11 · – · 2 · – · – | như vậy | ✓ | Đặc tả không nói có giữ from/to khi tuyến không chạy hay không |
| A22 | doi_huy · HN · Sa Pa · 2026-12-08 · 22:00 · – · – · – | như vậy | ✓ | Chưa rõ date lấy ngày gốc hay ngày mới |

**Kết quả: khớp 5/5 ca trên toàn bộ 8 trường.** Phát hiện quan trọng hơn con số khớp là **4 điểm mơ hồ người soát tự nêu** (giờ 12 tiếng, suy năm, from/to khi tuyến không chạy, ngày của doi_huy). Cả 4 trùng đúng với các luật R5, R2, R8, R9 tôi đã chốt. Nghĩa là: một người khác chỉ cầm đặc tả gốc *có thể* ra đáp án khác ở 4 ca này. Vì vậy các luật phải nằm trong `1-task.md` và được đưa vào rubric, không được để ngầm trong đầu người viết dataset.

**Giới hạn cần khai:** người soát là cùng họ model với người soạn dataset, nên có thể chia sẻ cùng thiên lệch. Soát chéo với người thật vẫn mạnh hơn.
