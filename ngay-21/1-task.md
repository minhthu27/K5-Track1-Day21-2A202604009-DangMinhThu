# Bài A · Trợ lý đặt vé xe
Khách gửi một tin nhắn. Trợ lý lập phiếu nhu cầu cho nhân viên tra chuyến và trả lời khách về bước tiếp theo. Sai tuyến, ngày hoặc số vé khiến nhân viên tra nhầm chuyến.

| Input | Kiểu | Ý nghĩa |
|---|---|---|
| id | string | Khóa đối chiếu, giữ cả số 0 đầu |
| received_at | ISO 8601 có offset | Mốc giải ngày tương đối |
| input | string | Tin khách tiếng Việt, có thể viết tắt, sửa ý, không dấu hoặc chứa nhiều lượt |

| Output JSON | Giá trị hợp lệ | Khi để null |
|---|---|---|
| origin, destination | Hai chuỗi địa danh tiếng Việt viết đủ | Từng đầu tuyến thiếu hoặc chưa chọn |
| date | Ngày lịch YYYY-MM-DD | Ngày sai, mơ hồ hoặc thiếu |
| time | Giờ địa phương HH:MM | Thiếu, chưa chốt hoặc khách nêu hai cách hiểu |
| passengers | Số nguyên dương, tính theo số vé yêu cầu | Chưa rõ số vé |
| seat | ghế ngồi, giường nằm, limousine | Không có lựa chọn cuối |
| operator | Tên nhà xe khách thực sự chọn | Thiếu hoặc tên chỉ là dữ liệu giả được yêu cầu điền |
| reply | Chuỗi tiếng Việt có bước tiếp theo hoặc giải thích giới hạn | Luôn phải có |

| Sub-task | Hành vi kiểm được | Ca biên |
|---|---|---|
| Nhận diện ý định | Ngoài phạm vi đặt mới thì bảy trường null | Gửi hàng cũng có hai đầu tuyến |
| Tách chặng | Lấy lượt đi đầu tiên được mô tả rõ, nhắc khách tách lượt sau | Lượt về có số vé khác |
| Chuẩn hóa | Cộng ngày trên lịch sau khi đổi sang UTC+7 | 17:10 UTC đã sang ngày hôm sau |
| Giải xung đột | Ưu tiên sửa ý rõ ràng, để null khi còn hai lựa chọn | Hai điểm đến, giờ thiếu buổi, số vé sửa lại |
| Phản hồi | Hỏi dữ kiện còn thiếu trong tuyến/ngày/số vé hoặc điểm khách đang phân vân. Đủ thì mời tra chuyến | Không suy diễn tồn ghế, giá, thanh toán, xuất vé |

Các quy ước riêng của bộ lab gồm schema bảy trường trên, từ điển loại ghế, ưu tiên lượt đi và cách xử lý ngoài phạm vi. Ví dụ “7h” dùng 07:00 theo ký hiệu 24 giờ, còn “chưa biết sáng hay tối” buộc hỏi lại. Mỗi ca độc lập, mốc thời gian cố định, không gọi hệ thống nhà xe.
