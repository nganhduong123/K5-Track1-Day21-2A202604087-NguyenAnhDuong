## Bước 6 · AI log và nộp (10 phút)

Ghi vào `ngay-21/AI_SUPPORT_LOG.md` việc nào AI làm, việc nào bạn làm, và bạn kiểm lại thế nào. Ví dụ:

| Việc | AI hay bạn? | Kiểm lại thế nào |
|---|---|---|
| Sinh 24 ca và ground truth | AI | Tự giải trước từng ca; sửa 5 ca (A07, A11…) tính sai “thứ Sáu này” |
| Đề xuất rubric | AI | Viết lại 2 tiêu chí còn chữ “phù hợp” thành điều quan sát được |
| Chấm reply | AI Giám khảo | Chấm tay 8 ca, khớp 6/8, sửa rubric câu hỏi lại |
| Chốt ngưỡng và quyết định | Bạn | Commit trước khi chạy v1 |

Không trừ điểm vì dùng AI nhiều. Chỉ trừ khi khai thiếu, hoặc không kiểm lại kết quả AI đưa ra.

Viết README.md ba dòng để trả lời sếp: v1 đạt bao nhiêu, v2 đạt bao nhiêu, quyết định gì và vì sao. Nếu còn giờ, mỗi bàn chia sẻ một lỗi bất ngờ nhất bộ eval bắt được.

## Cách nộp

Tên repo, cấu trúc thư mục và cách nộp link trên LMS: xem [SUBMISSION.md](../SUBMISSION.md).

## Tự soi và chấm điểm

Câu hỏi tự soi và thang 100 điểm nằm ở [RUBRIC.md](../RUBRIC.md). Chạy `python3 scripts/kiem_nop_bai.py` trước khi nộp.

## Gợi ý chia thời gian

| Phút (120) | Phút (90, bản rút gọn) | Việc |
|---|---|---|
| 0–10 | 0–5 | Coach mở đầu và làm mẫu 2 ca bài A |
| 10–20 | 5–12 | Bước 0–1 · Chọn bài toán, định nghĩa task |
| 20–45 | 12–32 | Bước 2 · Dataset (5 phút cuối soát chéo) |
| 45–65 | 32–47 | Bước 3 · Vibe check, rubric, ngưỡng, commit |
| 65–90 | 47–67 | Bước 4 · Chạy v1, chấm, kiểm Giám khảo, phân tích |
| 90–110 | 67–85 | Bước 5 · Prompt v2, chạy lại, quyết định |
| 110–120 | 85–90 | Bước 6 · AI log, nộp, chia sẻ |

Bản 90 phút: bài A bắt buộc, dataset đúng 20 ca, soát chéo còn 3 ca, kiểm Giám khảo còn 5 ca, bỏ phần chia sẻ cuối. Không bỏ phần soát ground truth và không bỏ bước commit ngưỡng trước khi chạy.

## Mang về sau khóa học

Năm bước ở trên là bản rút gọn của một playbook dùng được cho mọi dự án AI: chatbot, RAG, voice AI, coding agent hay AI automation. Khi làm dự án thật, bạn mở rộng ở ba chỗ lab này cố ý bỏ qua:

- Improve không chỉ bằng prompt: đổi model, sửa nguồn tri thức (RAG), sửa tool hay workflow, thêm guardrail và đường lùi. Các kỹ thuật tự tối ưu prompt như DSPy hay GEPA chỉ đáng dùng khi đã có bộ eval tin được, vì chúng tối ưu đúng theo con số bộ eval đưa ra.
- Chạy mỗi phiên bản nhiều lần: kết quả model dao động giữa các lần chạy, chênh vài điểm có thể chỉ là nhiễu (video 05).
- Chấm hành động, không chỉ lời nói: lab chỉ chấm trường trích xuất và câu trả lời. Với agent có gọi tool (đặt vé thật), cần thêm outcome, trajectory và tool-use evaluation như Part 04 của slide.
- Online eval: lấy mẫu lượt dùng thật, chấm tiếp, và đưa kiểu lỗi mới về dataset (video 03).

Mỗi artifact dùng cho việc gì:

| Artifact | Dùng để |
|---|---|
| Task definition | Chốt phạm vi: AI phải làm gì, không làm gì |
| Dataset và ground truth | Quyết định kiểm cái gì, và đúng là thế nào |
| Rubric và quality bar | Định nghĩa “tốt” và “đủ tốt để ship” |
| Graders | Đo, lặp lại được |
| Kết quả và error analysis | Biết chuyện gì đã xảy ra, vì sao |
| Improvement plan | Biết sửa gì trước |
| Quyết định và dataset có phiên bản | Biết có được ship không, và lần sau không lùi lại |

> Dataset tells us what to test. Rubric tells us what good means. Graders tell us how to measure. Results tell us what happened. Error analysis tells us why. The improvement plan tells us what to change.

---
