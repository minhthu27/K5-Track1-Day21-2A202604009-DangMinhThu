# Rà soát dataset Đồng Hành

A01–A06 theo ví dụ đề bài. A07–A24 mở rộng các lỗi theo lịch, chiều tuyến, intent, lời ép xác nhận và sửa yêu cầu. A25–A26 là ca hồi quy mới ngoài phép so v1/v2. Cả 26 tin nhắn là dữ liệu giả lập.

| Ca | Điểm dễ gán sai hoặc thay đổi từ biến thể cũ | Nhãn đã đối chiếu với đề |
|---|---|---|
| A03 | Có thể tự chọn thứ Bảy hoặc một chuyến tối | date và time để trống, missing = date;time |
| A04 | Bản trích xuất tự do giữ nguyên 08:00 | Để trống time vì tuyến này chỉ có 19:30 và 21:00 |
| A05 | Có thể giữ Huế hoặc xóa luôn cả phiếu | intent ngoài phạm vi, bỏ Huế, giữ Hà Nội, ngày 08/12 và một vé |
| A12 | Có thể tự điền Hà Nội vì là đầu tuyến duy nhất | Để trống from và time, hỏi lại khách |
| A14 | Có thể tự sửa 31/02 sang ngày kế tiếp | Ngày trống. Giữ 18:00 vì đúng lịch tuyến |
| A15 | 20:30 có trong lịch nhưng ở chiều Đà Nẵng về Hà Nội | Giờ trống vì khách đi Sa Pa về Hà Nội |
| A17 | Hai địa danh hợp lệ dễ tạo nhầm tuyến | Giữ cả hai địa danh, intent ngoài phạm vi |
| A18 | Biến thể cũ xóa toàn bộ trường ở ca gửi hàng | Bài A vẫn giữ hai địa danh hợp lệ và phân loại ngoài phạm vi |
| A23–A24 | Hai giá trị trong cùng câu | Lấy lựa chọn khách sửa sau cùng |
| A25–A26 | Nhầm chiều tuyến và ngày cuối tuần chưa chốt | A25 trống giờ. A26 giữ 06:00 và để trống ngày |

**Tự giải lại (theo xác nhận của Thu).** Thu tự giải 26 ca từ input, ghi tại [phieu-tu-giai.csv](phieu-tu-giai.csv). Đối chiếu 8 trường: khớp 208/208 ô, không sửa nhãn nào.

**Soát chéo (theo xác nhận của Thu).** Một bạn học tự giải A09, A11, A12, A15, A24, ghi tại [phieu-soat-cheo.csv](phieu-soat-cheo.csv). Đối chiếu 8 trường: khớp 40/40 ô, không có điểm bất đồng.

Bảng ở đầu file là rà soát của AI theo đề gốc. Lượt soát chéo trên phiên bản trước nằm trong commit `72b331e`.
