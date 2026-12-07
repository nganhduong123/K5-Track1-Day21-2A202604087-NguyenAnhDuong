# Nhật ký hỗ trợ AI

**Khai trung thực về phân vai.** Bài này được làm với Claude (Claude Opus 5.5, trong ứng dụng Claude) làm trợ lý chính. Tôi (Nguyễn Anh Dương) chọn bài A, chốt cách vận hành và tự tay commit từng chặng. Tôi **giao cho Claude** cả phần soát chéo và chấm tay 8 reply, vì không có bạn cùng bàn. Những phần này vì vậy **không phải do con người làm**; giới hạn đó được ghi ở từng file liên quan, không che đi.

Cách tách vai để tránh rò đáp án (ba “cửa sổ chat”):

| Vai | Thực hiện bởi | Thấy gì | Không thấy gì |
|---|---|---|---|
| Trợ lý | Phiên Claude chính | Đặc tả, dataset, kết quả | – |
| Chat App v1, v2 | Mỗi bản là **một tác tử con Claude mới**, không dùng tool | Chỉ prompt app + id/input | Ground truth, rubric, điểm Judge |
| Chat Giám khảo v1, v2 | Mỗi lần chấm là **một tác tử con mới** | Prompt Judge + input + trường kỳ vọng + reply | Nhãn tay, quality bar |
| Soát chéo dataset | Một tác tử con mới | Chỉ đặc tả gốc của đề + 5 input | Ground truth, luật R1–R11 |

Luồng thông tin một chiều: input → App → reply → Judge → bảng điểm. Ground truth không bao giờ đi vào phiên App.

## Từng việc

| Việc | AI làm gì? | Tôi làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài, cách vận hành | Đề xuất 2 cách chạy App/Judge, 3 cách xử lý phần chấm tay | **Chọn**: bài A; chạy App/Judge bằng tác tử con; giao phần chấm tay cho Claude và khai rõ; **tự commit từng chặng**, không để Claude commit | – |
| §1 Task | Soạn `1-task.md`: bảng input/output, ràng buộc, 10 ca biên, 11 luật chuẩn hóa R1–R11 | Đọc và duyệt | Mỗi luật R gắn với một ca minh họa và một lý do từ đặc tả. Ngày tương đối được đối chiếu bằng lịch thật trong Python (07/12/2026 là thứ Hai) |
| §2 Dataset 26 ca + ground truth | Soạn 26 ca (giữ 6 ca mẫu), rationale từng ca | Duyệt | Tự giải lại từng ca không nhìn đáp án. Viết `scripts/kiem_ground_truth.py` kiểm luật (giờ thuộc lịch của đúng tuyến, missing đúng thứ tự, không có missing ngoài `dat_ve`) → 0 lỗi. **Sửa 3 ca** trong lúc soát (A14 đổi input vì chính người soạn không chắc đáp án; A25 sửa lỗi ground truth thật: time 22:00 khi chưa rõ chiều; A24 bỏ ngoặc kép lồng). **Chốt 8 ca mơ hồ** thành luật. Ghi ở `2-dataset-review.md` |
| §2 Soát chéo 5 ca | Tác tử độc lập tự giải 5 ca chỉ từ đặc tả gốc | – | Khớp 5/5. Tác tử nêu 4 điểm mơ hồ, trùng đúng R2, R5, R8, R9 → giữ các luật này trong đặc tả. **Giới hạn:** cùng họ model, không phải người thật |
| §3 Vibe check | Chạy prompt v1 trên 5 ca (phiên App riêng) | – | Đọc 5 output, rút ra 4 kiểu hỏng (bịa giờ, missing sai schema, tuyến không chạy gán `hoi_lich`, reply 3 câu); mỗi kiểu được gắn vào một tiêu chí |
| §3 Rubric, quality bar, luật quyết định | Soạn `3-rubric.md`: 4 tiêu chí, 3 critical, 5 ngưỡng, luật Ship/Iterate/Revert, 6 kết quả giả định để thử luật | **Duyệt và commit trước khi có v1** (commit “Buoc 3”) | Ưu tiên chấm bằng luật: 8 trường dùng exact match, C1 dùng regex, K4 dùng đếm câu, C2 phần trường dùng code. Judge chỉ chấm K3. Mỗi kiểu lỗi chỉ thuộc một mức. Định nghĩa “tốt lên” thêm nhánh (b) “critical giảm và case_pass không giảm”, để không Revert một bản vừa sửa lỗi nghiêm trọng |
| Prompt Judge | Soạn `prompts/judge.md` | Duyệt | Kiểm với 8 nhãn tay (bên dưới) |
| §4 Chạy v1 | Tác tử App v1 chạy 3 lô; tác tử Judge chấm 26 reply | – | Output được lưu nguyên văn ở `ket-qua/raw/`. Điểm được gộp bằng `scripts/tong_hop.py` (code, lặp lại được). **Kiểm tay 5 dòng công thức** (A01, A02, A05, A11, A22) và đếm câu (A05, A06, A09, A20): đúng |
| §4 Chấm tay 8 reply để kiểm Judge | Claude chấm 8 reply, **ghi ra file trước khi chạy Judge** (`v1-human8.csv`) | – | Khớp **8/8** điểm và 8/8 cờ critical; phân bố Judge 7/0/19. **Giới hạn:** người chấm tay là Claude, cùng họ model với Judge; mức 1 chưa được kiểm |
| §4 Kiểm tay critical | Đọc mọi dòng bị regex/rule/Judge gắn cờ và cả 4 reply adversarial | – | v1: xác nhận 4 ca C2 (A19 ghi borderline). Không sửa ground truth ca nào; lý do ghi ở `4-analysis.md` |
| §4 Phân tích | Soạn `4-analysis.md`: 4 nhóm lỗi có mã ca, tách quan sát / giả thuyết / bằng chứng trong prompt | – | Mỗi giả thuyết được đối chiếu với **nguyên văn prompt v1** (vd v1 không chứa giờ chạy nào nên không thể biết 8h không có). Đọc lại 3 ca mỗi nhóm |
| §5 Prompt v2 | Chọn 2 thay đổi theo bảng ưu tiên (mức nghiêm trọng × tác động × công sức), viết v2 | Duyệt | Bỏ các thay đổi không nhắm vào nhóm 1, 2 (không thêm luật from, độ dài) để quy kết quả về đúng T1, T2 |
| §5 Chạy v2 + chấm | Tác tử App v2 mới (cùng model), 26 ca, 3 lô; tác tử Judge mới, cùng prompt | – | Kiểm tay mọi cờ: A06 regex bắt “đã đặt” nhưng là câu phủ định → không tính; A01/A07/A10 “để giữ chỗ” → C3 borderline. Kiểm lại Judge 4 ca khó: 4/4 |
| §5 Quyết định | Áp luật đã commit, kèm phân tích độ nhạy cho ca borderline | **Quyết định Iterate** | Đối chiếu từng nhánh với `3-rubric.md`; quyết định không đổi khi xếp lại ca borderline |
| §5 Dataset v1.1 | Đề xuất 3 ca mới từ lỗi vừa thấy | Duyệt | `kiem_ground_truth.py` → 29 dòng, 0 lỗi luật |
| README, nộp bài | Soạn README 3 dòng trả lời sếp | Điền, kiểm, push, nộp link | Chạy `scripts/kiem_nop_bai.py` |

## Điều tôi rút ra về việc dùng AI trong eval

- AI làm nhanh **mọi** artifact, nhưng 4 quyết định có trọng lượng là của người: chọn task, chốt luật R1–R11 cho ca mơ hồ, đặt ngưỡng (QB5 = 0), và áp luật Ship/Iterate/Revert.
- Chỗ AI dễ sai nhất trong bài này là **ground truth của ca mơ hồ** (A25 bản nháp đã tự đoán tuyến) và **đặc tả không được truyền vào prompt** (R5 không có trong prompt v2, nên A15 vẫn trượt).
- Một Judge khớp 8/8 vẫn **chưa được kiểm ở mức 1**. Độ khớp cao không có nghĩa là grader đáng tin ở mọi mức.
