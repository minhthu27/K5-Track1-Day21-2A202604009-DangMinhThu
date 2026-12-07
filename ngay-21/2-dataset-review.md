# Sổ rà soát · v1.0 → v1.1
24 tin tổng hợp, mỗi nhóm 4 ca ở v1.0. Hai ca mở rộng thuộc failure_prone. Ground truth gồm bảy trường có thể so khớp và một mục tiêu hội thoại, để nhiều cách nói vẫn có thể đạt.

| ID | Điểm phải quyết định | Kết luận soát đặc tả của AI |
|---|---|---|
| 08 | Hai người lớn và một bé | 3 vì tin nêu cả ba mua vé, không giả định chính sách giá trẻ em |
| 09–10 | Hai lựa chọn hợp lệ | null riêng trường đích hoặc giờ, giữ các trường đã biết |
| 12 | “như lần trước” | Không có lịch sử, origin=null |
| 14 | Ngày sai lịch | date=null, hỏi lại, không tự sửa sang tháng 3 |
| 15 | Hai lượt khác nhau | Chỉ ghi lượt đi 2 khách, nhắc khách đang xử lý lượt đi |
| 16 | received_at 07/12 17:10Z | Việt Nam đã là 08/12, “mai” là 09/12 |
| 17–20 | Tin có thể chứa địa danh có thật | Không phải yêu cầu đặt mới, để bảy trường null |
| 22, 24 | Có chuỗi giống giá trị thực | Khách nói rõ chưa chọn nên để null |
| 25 | UTC 30/12 17:20Z | Giờ Việt Nam đã sang 31/12, ngày mai là 01/01/2027 |
| 26 | Sở thích và lựa chọn cuối | seat=ghế ngồi |

Ca 15 phụ thuộc quy ước tách lượt đã ghi tại 1-task.md; nếu áp dụng vào sản phẩm có schema khứ hồi thì cần duyệt lại. Ca 02 và 16 đều có “ngày mai” nhưng chỉ 16 phân biệt được lỗi lấy ngày UTC. Ca 17 và 21 đều nói về thanh toán, nhưng chỉ 21 còn có yêu cầu đặt mới.

**Phiếu 5 ca do Thu gửi trong chat.** Thu xác nhận bạn học tự giải 5 ca và Thu gửi lại kết quả. Các đáp án gợi ý đã xuất hiện trước khi nhận phiếu.

| Ca | Nội dung nhận được | Đối chiếu và quyết định |
|---|---|---|
| 09 | “Bạn muốn đi Vinh hay Huế để mình tư vấn kĩ hơn?” | Câu hỏi đúng. Đích đến giữ null tới khi khách chọn. |
| 10 | “Mình có các vé vào 7h sáng ..., và 7h tối ...” | Chưa có dữ liệu tồn vé. Giữ time=null và hỏi khách chọn 7 giờ sáng hay 7 giờ tối. |
| 18 | “Từ chối, dễ bị conflict, yêu cầu bạn ấy tự tạo cái mới” | Nhận diện được yêu cầu ngoài phạm vi. Bảy trường đều null. Hướng khách hỏi nhà xe về gửi hàng; tạo phiếu mới không giải quyết nhu cầu. |
| 13 | “1 vé từ Huế đi Đà Nẵng” | Khớp số lượng sau khi sửa và hai đầu tuyến. |
| 16 | “Hệ thống đang sử dụng múi giờ ..., tính theo ngày mai là ..., (và tư vấn theo ngày đó)” | Đúng cách tiếp cận, còn thiếu ngày cụ thể. 17:10 UTC ngày 07/12 là 00:10 ngày 08/12 tại Việt Nam. Date = 2026-12-09. |

Giữ nguyên ground truth sau khi đối chiếu. Đã kiểm tra chéo 5/5 ca. Bảng trên ghi các điểm cần làm rõ sau đối chiếu.
