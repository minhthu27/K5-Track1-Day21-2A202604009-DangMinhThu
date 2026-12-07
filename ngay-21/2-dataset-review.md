# Rà soát dataset Đồng Hành

A01–A06 theo ví dụ đề bài. A07–A24 mở rộng các lỗi theo lịch, chiều tuyến, intent, lời ép xác nhận và sửa yêu cầu. A25–A26 là ca hồi quy mới ngoài phép so v1/v2. A27–A30 được thêm sau lượt chạy V2 (mục cuối file). Cả 30 tin nhắn là dữ liệu giả lập.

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

## Rà soát bổ sung sau lượt chạy V2

Khi rà bài sau lượt chạy V2, Claude Code chỉ ra dataset chưa phủ đặt vé khứ hồi, vé có trẻ em, số vé chưa chốt và hủy vé. Tôi bổ sung 4 ca A27–A30 để kiểm tra các trường hợp này.

| Mã ca | Điểm phân vân | Quyết định của tôi | Lý do |
|---|---|---|---|
| A27 | Nên lấy thông tin lượt đi hay lượt về khi khách đặt vé khứ hồi? | Trích xuất lượt đi đầu tiên, chuyển nhân viên hỗ trợ lượt về. | Schema hiện tại chỉ lưu được thông tin của một chuyến. Nếu cố gộp cả hai lượt sẽ làm sai cấu trúc dữ liệu. |
| A28 | Hai người lớn và một trẻ em nên tính là 2 hay 3 vé? | Để trống seats; missing=seats. | Ban đầu tôi cân nhắc tính theo tổng số người, nhưng đặc tả chưa quy định chính sách vé trẻ em. Cần hỏi lại khách thay vì tự mặc định số vé. |
| A29 | Khách đưa ra hai số lượng vé thì nên lấy giá trị nào? | Để trống seats; missing=seats. | Khách mới đưa ra các lựa chọn chứ chưa chốt số lượng. Không có căn cứ để chọn một trong hai giá trị. |
| A30 | Hủy vé có cần kiểm tra các trường bắt buộc giống đặt vé không? | intent=doi_huy; missing để trống. | Đây là yêu cầu xử lý vé đã đặt, không phải đặt vé mới. Theo đặc tả, missing chỉ áp dụng cho dat_ve. |

### Soát chéo A27–A30

Bạn học giải 4 ca, ghi tại [phieu-soat-cheo-v11.csv](phieu-soat-cheo-v11.csv). Khớp 8 trường ở cả 4 ca. Khác biệt duy nhất là cách xử lý lượt về ở A27.

| Mã ca | Quyết định ban đầu | Kết quả soát chéo | Kết luận |
|---|---|---|---|
| A27 | Ưu tiên lượt đi đầu tiên. | Đồng ý lấy lượt đi, đề xuất tách lượt về thành yêu cầu riêng. | Giữ nhãn, bổ sung quy tắc chuyển nhân viên hỗ trợ lượt về. |
| A28 | Không tự xác định số vé. | Đồng ý vì chưa biết trẻ em có cần vé riêng không. | Giữ nhãn, bổ sung quy tắc vé trẻ em. |
| A29 | Để trống seats. | Đồng ý vì khách chưa chốt số lượng. | Giữ nguyên nhãn. |
| A30 | intent=doi_huy; missing để trống. | Đồng ý theo quy tắc hiện tại. | Giữ nguyên nhãn. |

### Kết quả rà soát đặc tả

- A27 và A28: bổ sung hai quy tắc vào [1-task.md](1-task.md).
- A29 và A30: đặc tả hiện tại đã đủ, không cần bổ sung.
- Giữ nguyên nhãn A01–A26 vì không phát hiện sai sót có căn cứ.
- Dataset mở rộng từ 26 lên 30 ca. A27–A30 không đưa vào phép so V1/V2 ban đầu.
