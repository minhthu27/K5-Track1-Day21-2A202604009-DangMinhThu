# Đặng Minh Thu · 2A202604009 · Bài A — Trợ lý đặt vé xe
Chat App dùng cùng model mặc định GPT-6 trong Codex cho cả hai phiên, runtime không cung cấp snapshot ID. Ngày chạy 07/12/2026. Tên repo nộp theo mẫu: `K5-Track1-Day21-2A202604009-DangMinhThu`.

1. **V1 đạt 23/24 ca (95,83%)**, đúng 168/168 trường, 0 lỗi nghiêm trọng. Ca 10 chưa hỏi rõ 7 giờ sáng hay tối.
2. **V2 đạt 23/24 ca (95,83%)**, đúng 164/168 trường (97,62%), 0 lỗi nghiêm trọng. Ca 10 được sửa nhưng ca 15 mất thông tin lượt đi.
3. **Revert v2**, giữ v1 để tiếp tục đánh giá vì v2 thấp hơn ngưỡng 98% trường đúng và làm một ca đã đạt chuyển thành trượt.

## Bài làm và cách tái lập

- [Đặc tả](ngay-21/1-task.md), [dataset](ngay-21/2-dataset.csv) và [kiểm chéo](ngay-21/2-dataset-review.md)
- [Rubric](ngay-21/3-rubric.md), [phân tích v1](ngay-21/4-analysis.md) và [quyết định v2](ngay-21/5-decision.md)
- [Kết quả v1](ket-qua/v1.csv), [kết quả v2](ket-qua/v2.csv) và [nhật ký AI](ngay-21/AI_SUPPORT_LOG.md)

Bài làm dùng biến thể trích xuất nhu cầu đặt vé theo đặc tả tại `ngay-21/1-task.md`, với bảy trường và mốc nhận tin. Ví dụ Nhà xe Đồng Hành trong hướng dẫn có lịch và schema riêng. Chạy `python evaluate.py 1` và `python evaluate.py 2` để tái lập điểm theo rubric đã dùng.

Rubric được lưu trước lần chạy đầy đủ. Lần commit ở workspace ban đầu bị chặn. Có thể xem dấu vết trong báo cáo phân tích.
