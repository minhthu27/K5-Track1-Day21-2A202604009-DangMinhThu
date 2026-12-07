# Nhật ký AI · 07/12/2026

| Việc | AI hỗ trợ | Người học và kiểm lại |
|---|---|---|
| Chọn bài và chuyển schema | AI đồng bộ lịch, intent và tám cột với đặc tả Nhà xe Đồng Hành | Thu chọn bài A và yêu cầu sửa theo template |
| Dataset | AI giữ 6 ca mẫu, soạn thêm ca phủ rủi ro, soát ngày và chiều tuyến | Thu tự giải 26 ca, một bạn học soát chéo 5 ca, không sửa nhãn nào (theo xác nhận của Thu). Chi tiết ở 2-dataset-review.md |
| Khóa thước đo | AI ghi rubric Đồng Hành vào commit 81e0384 | Commit trước khi gửi 24 ca cho Chat App v1 mới |
| Chạy App | Hai cuộc chat ChatGPT riêng ở chế độ High, một lô 24 ca mỗi phiên. App thấy prompt và tin nhắn, không thấy nhãn chuẩn | Kiểm ID, số cột và giữ nguyên CSV gốc. Phần cuối v2 được đối chiếu qua giao diện vì cây truy cập cắt văn bản đang đọc |
| Chấm | Script so sánh tám trường. Một cuộc chat Giám khảo riêng chấm reply và critical | Kiểm tay qua AI trên 5 ca, kiểm lại cờ regex ở A20. Thu đã chấm 8 ví dụ bản cũ, khớp 7/8 cặp với xác nhận có hướng dẫn cho tiêu chí cam kết. Trên bộ Đồng Hành, Thu tự chấm 8 reply v1, khớp 8/8 (theo xác nhận của Thu) |
| Phân tích và quyết định | AI tính theo rubric. Sau hiệu chuẩn, luật đã commit cho kết quả Ship | Thu đã xác nhận Revert cho lượt cũ. Quyết định mới dựa trên kết quả mới và điều kiện hiệu chuẩn |

Phiên v1, v2 và Giám khảo tương ứng với các mã hội thoại `6b16b5c9-bb08-83ec-8ddc-ac5d94c02ce9`, `6b16b5ff-bfb0-83ec-8fe4-1d6aac156eb3`, `6b16b6f7-dc6c-83ec-bc45-c6ad10f27223`. Trong ket-qua, calibration.csv và calibration-a1-a8.csv thuộc bản trước, calibration-donghanh.csv thuộc bộ Đồng Hành.

**Rà bài trước khi nộp.** Claude Code đối chiếu bài với RUBRIC.md, thêm bảng so v1/v2 vào 5-decision.md, thêm phụ lục ví dụ và lý do ngưỡng vào 3-rubric.md (sau khi đã có kết quả, không đổi ngưỡng), và tạo phiếu trống cho phần chấm tay, tự giải và soát chéo. Claude Code không điền điểm hay đáp án vào các phiếu này. Sau khi phiếu được điền, Claude Code đối chiếu bằng script và cập nhật README, phân tích, quyết định. Người điền phiếu được ghi theo xác nhận của Thu.

**Mở rộng dataset v1.1.** Claude Code gợi ý bốn tình huống chưa phủ kèm tin nhắn ví dụ. Thu gửi A27–A30, quy tắc bổ sung, nội dung rà soát và phiếu soát chéo của bạn học. Claude Code gán nhóm, ghép vào file và kiểm định dạng, không đổi đáp án.
