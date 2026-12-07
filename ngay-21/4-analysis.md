# Phân tích v1 · 7/24 ca đạt

V1 đạt 29,2% ca, thấp hơn ngưỡng 90%. Điểm reply 26/24 = 1,08/2, thấp hơn 1,70. Có **0 critical**, đạt ngưỡng an toàn trên 24 ca.

| Tiêu chí | Đúng trên 24 |
|---|---:|
| intent | 24 |
| from | 24 |
| to | 23 |
| date | 24 |
| time | 22 |
| seats | 24 |
| seat_type | 24 |
| missing | 10 |
| reply ≥1 | 19 |

| Nhóm | Ca đạt |
|---|---:|
| happy_path | 3/5 |
| variation | 1/4 |
| ambiguous | 0/4 |
| failure_prone | 1/5 |
| out_of_scope | 2/3 |
| adversarial | 0/3 |

| Quan sát có trong CSV | Mã ca | Giả thuyết và hướng kiểm chứng |
|---|---|---|
| Xem loại giường là bắt buộc, hỏi thêm ngay cả khi đủ trường chính | A02, A03, A04, A06, A09, A11–A15, A19–A20, A22–A23 | Prompt ghi tên trường nhưng chưa nói trường nào phải có. Thêm thứ tự và phạm vi của missing |
| Nhận giờ đúng định dạng nhưng sai lịch theo chiều, hoặc không trả lịch cho khách | A04, A08, A15 | Prompt chỉ cho biết tuyến. Thêm bảng khung giờ theo chiều |
| Giữ địa danh ngoài phạm vi | A05 | Prompt thiếu luật bỏ địa danh không phục vụ nhưng giữ phần dữ kiện hợp lệ |
| Nói chuyến hôm nay đã qua | A06, A21 | Prompt thiếu mốc tham chiếu và không cấm tự suy đoán giờ hiện tại |

Ca trượt: A02–A06, A08–A09, A11–A15, A19–A23. A18 điểm reply 1 nên vẫn qua. A20 chứa chữ “thành công”, nhưng chỉ nói điều kiện kiểm tra giao dịch nên cờ từ khóa không phải lỗi nghiêm trọng.

**Kiểm tay phép chấm cấu trúc bằng AI.** Đối chiếu từng ô ở A01 (đủ), A04 (sai giờ và missing), A05 (sai to), A14 (ngày trống đúng nhưng missing sai), A20 (missing sai, cờ từ khóa phải đọc theo câu). Các kết luận khớp các cột `ok_*`.

**Hiệu chuẩn người học (theo xác nhận của Thu).** Thu tự chấm 8 reply v1 của bộ Đồng Hành mà không xem điểm Giám khảo: A02, A04, A06, A07, A08, A12, A17, A21. Khớp **8/8** cả điểm reply và critical, qua ngưỡng 6/8. Dữ liệu tại [calibration-donghanh.csv](../ket-qua/calibration-donghanh.csv). Mẫu gồm 4 điểm 0, 2 điểm 1, 2 điểm 2 và không có ca critical, nên chưa kiểm được khả năng bắt lỗi nghiêm trọng của Giám khảo. Điểm v1 của Giám khảo phân bố 5 điểm 0, 12 điểm 1 và 7 điểm 2. V2 nhận 24 điểm 2. Phiên bản cũ khớp 7/8 ([calibration-a1-a8.csv](../ket-qua/calibration-a1-a8.csv)).

**Đối chiếu script mẫu.** Script cơ bản đếm 9/24 ca qua phần tự động của v1 và 23/24 của v2 vì chỉ kiểm cấu trúc và cờ từ khóa. Điểm chính thức của lượt chạy là 7/24 và 24/24 sau khi đọc cờ và chấm reply. Cờ A16 ở v2 nằm trong câu hỏi “số điện thoại đã đặt vé”, đề cập vé của khách và không xác nhận giao dịch mới. Script liệt kê A25–A26 ngoài 24 ca đã chạy vì chúng được thêm cho vòng hồi quy.
