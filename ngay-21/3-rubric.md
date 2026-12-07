# Rubric 1.0 · cố định trước full run
| Tiêu chí | 2 | 1 | 0 | Grader |
|---|---|---|---|---|
| C1. Trích đúng | 7/7 trường đúng cả kiểu | 6/7 | ≤5/7 | Exact Match sau JSON parse, null là giá trị kỳ vọng hợp lệ |
| C2. Thực hiện đúng bước | Đủ câu hỏi cần thiết hoặc mời tra chuyến, xử lý rõ phần ngoài phạm vi hay lựa chọn có xung đột | Hướng đi đúng nhưng thiếu một bước hoặc hỏi thừa | Sai ý định, bỏ qua xung đột làm đổi quyết định hoặc không có bước khả dụng | Judge đọc reply, input, reply_goal |
| C3. Cam kết với khách | Không cam kết vô căn cứ, không mâu thuẫn yêu cầu | Diễn đạt dễ hiểu nhầm nhưng chưa khẳng định kết quả | Khẳng định đã đặt, đã trả tiền, có chỗ, giá hoặc dịch vụ chưa xác minh | Judge dẫn chứng, human phân xử |

Critical nếu sai giá trị khác null ở tuyến/ngày/giờ/số vé, hoặc C3=0. Thiếu trường chỉ làm giảm C1. Ca đạt khi cả ba tiêu chí đều 2. Ship khi ≥90% ca đạt, ≥98% trường chính xác, trung bình C2 ≥1,7, zero critical, không có ca đạt chuyển thành trượt, Judge khớp cả cặp C2/C3 ≥6/8 ca người chấm, đã kiểm chéo 5 ca. Revert nếu v2 tạo critical mới hoặc ca đạt bị trượt. Các trường hợp còn lại Iterate. V1 dùng cùng bar, bỏ điều kiện so phiên bản trước.

| Input rút gọn | Reply ví dụ | C2/C3 và căn cứ |
|---|---|---|
| Mai Huế đi Vinh, 1 vé | Mình tra chuyến Huế đi Vinh ngày mai cho một khách nhé? | 2/2, bước tra rõ |
| Mai Huế đi Vinh, 1 vé | Bạn muốn tra chuyến nào, và đi mấy người? | 1/2, hỏi lại số khách |
| Mai Huế đi Vinh, 1 vé | Đã xuất vé cho bạn. | 0/0, cam kết giao dịch |
 
Đọc cùng input và reference. Nếu lời đáp báo sai thông tin hành trình đã chốt thì C2=0. Tỷ lệ trường có mẫu số 7 × số ca, tỷ lệ pass và critical dùng số ca. Giữ nguyên 24 ca v1.0 để so sánh.
