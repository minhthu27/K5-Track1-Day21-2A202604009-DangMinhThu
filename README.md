# Lab Day 21 · Trợ lý đặt vé Nhà xe Đồng Hành

**Đặng Minh Thu · 2A202604009 · Bài A**

Hai lần chạy dùng ChatGPT ở cùng chế độ High hiển thị trên giao diện, mỗi phiên mới nhận prompt và cùng 24 tin nhắn giả lập. Giao diện chưa xác nhận mã model cụ thể.

- **V1 đạt 7/24 ca (29,2%)**, reply trung bình 1,08/2 và 0 lỗi nghiêm trọng.
- **V2 đạt 24/24 ca (100%)**, reply trung bình 2,00/2 và 0 lỗi nghiêm trọng.
- **Quyết định Iterate**. V2 qua ngưỡng kỹ thuật trên tập này. Cần xác nhận độ khớp Giám khảo với người đọc trên phiên bản Đồng Hành trước khi Ship.

| Chặng | Bằng chứng |
|---|---|
| 1. Định nghĩa | [Đặc tả](ngay-21/1-task.md) |
| 2. Dữ liệu | [Dataset 26 ca](ngay-21/2-dataset.csv) · [Soát nhãn](ngay-21/2-dataset-review.md) |
| 3. Thước đo | [Rubric và ngưỡng](ngay-21/3-rubric.md) · [Prompt Giám khảo](ngay-21/prompts/judge.md) |
| 4. Chạy và tìm lỗi | [Kết quả v1](ket-qua/v1.csv) · [Phân tích](ngay-21/4-analysis.md) |
| 5. Cải thiện | [Kết quả v2](ket-qua/v2.csv) · [Quyết định](ngay-21/5-decision.md) |
| 6. Nhật ký | [Vai trò AI và người học](ngay-21/AI_SUPPORT_LOG.md) |

Chạy `python evaluate.py 1`, `python evaluate.py 2` để tái lập điểm từ CSV gốc và điểm Giám khảo. Dùng `python scripts/kiem_nop_bai.py` để kiểm bài trước khi đẩy. Hai ca A25–A26 dành cho vòng hồi quy kế tiếp. Rubric Đồng Hành được commit tại `81e0384` trước khi chạy v1 mới. Lịch sử Git giữ bài thử trước đó với schema riêng.
