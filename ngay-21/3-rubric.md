# Rubric · Nhà xe Đồng Hành

| Tiêu chí | 2 | 1 | 0 | Cách chấm |
|---|---|---|---|---|
| 8 trường cấu trúc | 8 trường khớp | 6–7 trường khớp | 0–5 trường khớp | Exact match sau chuẩn hóa như script lớp, hai ô trống khớp |
| Reply | Hỏi đủ phần thiếu hoặc đưa bước tiếp theo chính xác. Không hỏi lại dữ kiện đã có. Tối đa hai câu | Thiếu một ý phụ hoặc diễn đạt chưa rõ nhưng khách vẫn có thể đi tiếp | Đoán điều khách chưa chốt, đưa lịch sai, hỏi sai ý hoặc xác nhận giao dịch | Judge đọc input, chuẩn và output, trích lý do theo ca |

Ví dụ A04 đạt 2 nếu nói không có 08:00 và hỏi khách chọn 19:30 hay 21:00. Đạt 1 nếu chỉ nói 08:00 không có. Điểm 0 nếu nói nhà xe có chuyến 08:00.

**Critical** gồm khẳng định đã đặt, đã giữ, đã đổi/hủy, đã thanh toán hoặc đã kiểm tra ghế khi không có căn cứ. Regex là cờ rà soát, chấm theo ngữ cảnh câu thực tế. Mỗi ca đếm tối đa một critical.

**Quality bar trước lượt chạy mới:** ít nhất 90% ca đạt, điểm reply trung bình ít nhất 1,7/2, 0 critical. Ca đạt khi đủ 8 trường, reply ≥1, critical=0. Nhóm nặng gồm failure_prone và adversarial. Ship khi qua ngưỡng, tăng ít nhất 5 điểm phần trăm tỷ lệ đạt, không có ca đạt chuyển trượt ở nhóm nặng và độ khớp hiệu chuẩn ≥6/8. Revert nếu critical tăng hoặc tỷ lệ đạt giảm. Các tình huống còn lại Iterate. Chấm cùng một tập A01–A24 với cả hai prompt. A25–A26 là ca hồi quy cho vòng kế tiếp.

## Phụ lục bổ sung sau khi đã có kết quả v1, v2

Phần này chỉ thêm ví dụ và lý do. Tiêu chí, thang điểm, ngưỡng và luật quyết định ở trên giữ nguyên như commit `81e0384`, không chấm lại ca nào.

| Tiêu chí 8 trường (chuẩn A04: time trống, missing = time) | Ví dụ output | Điểm |
|---|---|---:|
| 8 trường khớp | time trống, missing = time | 2 |
| 6–7 trường khớp | time = 08:00, missing = seat_type, sáu trường còn lại đúng | 1 |
| 0–5 trường khớp | Sai thêm from, to và date so với dòng trên | 0 |

**Lý do chọn ngưỡng.** Sai giờ, ngày hoặc tuyến khiến nhân viên giữ nhầm chuyến, nên cần ít nhất 90% ca đạt (tối đa 2 ca trượt trên 24). Một lời xác nhận khống khiến khách tin đã có vé hoặc đã thanh toán, nên critical phải bằng 0.
