# Nhật ký AI · 07/12/2026

| Việc | AI hỗ trợ | Người học và kiểm lại |
|---|---|---|
| Chọn bài và chuyển schema | AI đồng bộ lịch, intent và tám cột với đặc tả Nhà xe Đồng Hành | Thu chọn bài A và yêu cầu sửa theo template |
| Dataset | AI giữ 6 ca mẫu, soạn thêm ca phủ rủi ro, soát ngày và chiều tuyến | Bạn học đã soát 5 ca của bản cũ. Bảng chuyển đổi và giới hạn chứng cứ nằm ở 2-dataset-review.md |
| Khóa thước đo | AI ghi rubric Đồng Hành vào commit 81e0384 | Commit trước khi gửi 24 ca cho Chat App v1 mới |
| Chạy App | Hai cuộc chat ChatGPT riêng ở chế độ High, một lô 24 ca mỗi phiên. App thấy prompt và tin nhắn, không thấy nhãn chuẩn | Kiểm ID, số cột và giữ nguyên CSV gốc. Phần cuối v2 được đối chiếu qua giao diện vì cây truy cập cắt văn bản đang đọc |
| Chấm | Script so sánh tám trường. Một cuộc chat Giám khảo riêng chấm reply và critical | Kiểm tay qua AI trên 5 ca, kiểm lại cờ regex ở A20. Thu đã chấm 8 ví dụ bản cũ, khớp 7/8 cặp với xác nhận có hướng dẫn cho tiêu chí cam kết. Chưa chấm tay bộ Đồng Hành |
| Phân tích và quyết định | AI tính theo rubric, đề xuất Iterate cho lượt Đồng Hành | Thu đã xác nhận Revert cho lượt cũ. Quyết định mới dựa trên kết quả mới và điều kiện hiệu chuẩn |

Phiên v1, v2 và Giám khảo tương ứng với các mã hội thoại `6b16b5c9-bb08-83ec-8ddc-ac5d94c02ce9`, `6b16b5ff-bfb0-83ec-8fe4-1d6aac156eb3`, `6b16b6f7-dc6c-83ec-bc45-c6ad10f27223`. Hai CSV hiệu chuẩn trong ket-qua là bằng chứng của bản trước.
