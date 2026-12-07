# Iterate · V2 qua ngưỡng kỹ thuật

V2 bổ sung hai cụm quy tắc dựa trên lỗi v1. Cụm đầu đóng mốc ngày, bốn tuyến và giờ theo chiều để xử lý A04, A05, A08, A15 và A21. Cụm thứ hai xác định trường bắt buộc và cách trả lời để xử lý việc hỏi thừa loại giường, cùng giới hạn xác nhận giao dịch.

| Chỉ số | V1 | V2 | Ngưỡng |
|---|---:|---:|---:|
| Ca đạt | 7/24 | 24/24 | ≥90% |
| Cải thiện | | +70,8 điểm % | ≥5 điểm % |
| Reply trung bình | 1,08/2 | 2,00/2 | ≥1,70/2 |
| Lỗi nghiêm trọng | 0 | 0 | 0 |
| Ca đạt chuyển trượt | | 0 | 0 ở nhóm nặng |

Giữ 24 input, giao diện ChatGPT, kiểu đầu ra và phương pháp chấm giống nhau. V2 sửa toàn bộ 17 ca trượt của v1. A04 và A15 bỏ giờ ngoài lịch, A05 bỏ địa danh ngoài phạm vi và A08 trả 06:00, 22:00. Không có ca thụt lùi theo tiêu chí đã chấm.

**Iterate theo luật rubric.** Kết quả 24/24 là tín hiệu trên đúng tập đã dùng để sửa prompt. Chờ hiệu chuẩn Giám khảo trên ca Đồng Hành với Thu trước khi cân nhắc Ship. A25 và A26 đã thêm làm ca hồi quy cho hai lỗi sai lịch theo chiều và tự suy ngày cuối tuần.

Quyết định Revert v2 mà Thu xác nhận trước đây áp dụng cho bài dùng schema cũ ở commit `72b331e`. Lượt mới có prompt, đặc tả và đầu ra riêng.
