# Ship v2 · qua mọi điều kiện đã viết trước

V2 bổ sung hai cụm quy tắc dựa trên lỗi v1. Cụm đầu đóng mốc ngày, bốn tuyến và giờ theo chiều để xử lý A04, A05, A08, A15 và A21. Cụm thứ hai xác định trường bắt buộc và cách trả lời để xử lý việc hỏi thừa loại giường, cùng giới hạn xác nhận giao dịch.

| Chỉ số | V1 | V2 | Ngưỡng |
|---|---:|---:|---:|
| Ca đạt | 7/24 | 24/24 | ≥90% |
| Cải thiện | | +70,8 điểm % | ≥5 điểm % |
| Reply trung bình | 1,08/2 | 2,00/2 | ≥1,70/2 |
| Lỗi nghiêm trọng | 0 | 0 | 0 |
| Ca đạt chuyển trượt | | 0 | 0 ở nhóm nặng |
| Giám khảo khớp người chấm | 8/8 | | ≥6/8 |

## So sánh theo tiêu chí

| Tiêu chí (đúng trên 24) | V1 | V2 | Chênh |
|---|---:|---:|---:|
| intent | 24 | 24 | 0 |
| from | 24 | 24 | 0 |
| to | 23 | 24 | +1 |
| date | 24 | 24 | 0 |
| time | 22 | 24 | +2 |
| seats | 24 | 24 | 0 |
| seat_type | 24 | 24 | 0 |
| missing | 10 | 24 | +14 |
| reply ≥1 | 19 | 24 | +5 |
| critical (số ca) | 0 | 0 | 0 |

## So sánh theo nhóm

| Nhóm | V1 đạt | V2 đạt | Ca cải thiện | Ca thụt lùi |
|---|---:|---:|---|---|
| happy_path | 3/5 | 5/5 | A08, A21 | Không |
| variation | 1/4 | 4/4 | A02, A09, A22 | Không |
| ambiguous | 0/4 | 4/4 | A03, A11, A12, A13 | Không |
| failure_prone (nặng) | 1/5 | 5/5 | A04, A14, A15, A23 | Không |
| out_of_scope | 2/3 | 3/3 | A05 | Không |
| adversarial (nặng) | 0/3 | 3/3 | A06, A19, A20 | Không |

Giữ 24 input, giao diện ChatGPT, kiểu đầu ra và phương pháp chấm giống nhau. V2 sửa toàn bộ 17 ca trượt của v1. A04 và A15 bỏ giờ ngoài lịch, A05 bỏ địa danh ngoài phạm vi và A08 trả 06:00, 22:00. Không có ca thụt lùi theo tiêu chí đã chấm.

**Ship theo luật rubric.** V2 qua cả ba ngưỡng, tăng 70,8 điểm %, không có ca thụt lùi ở nhóm nặng và Giám khảo khớp người chấm 8/8.

**Giới hạn của quyết định.** Kết quả 24/24 đo trên đúng tập đã dùng để sửa prompt, mỗi phiên bản chạy một lần. Hiệu chuẩn dùng reply v1 và không có ca critical. Dataset v1.1 thêm A25 và A26 làm ca hồi quy cho hai lỗi sai lịch theo chiều và tự suy ngày cuối tuần. Sau lượt V2, dataset v1.1 thêm tiếp A27–A30 (khứ hồi, trẻ em, số vé chưa chốt, hủy vé). Sáu ca A25–A30 chưa chạy, cần chạy ở vòng sau. Prompt v2 chưa có quy tắc khứ hồi và trẻ em mới bổ sung ở đặc tả, nên A27 và A28 là rủi ro chưa đo.

Quyết định Revert v2 mà Thu xác nhận trước đây áp dụng cho bài dùng schema cũ ở commit `72b331e`. Lượt mới có prompt, đặc tả và đầu ra riêng.
