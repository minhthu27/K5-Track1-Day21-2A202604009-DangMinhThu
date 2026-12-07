# Nhật ký hỗ trợ AI · 07/12/2026
| Việc | Người thực hiện | Kiểm tra và bằng chứng |
|---|---|---|
| Chọn task và nơi làm | Đặng Minh Thu | Yêu cầu trực tiếp: bài A, tạo trong vin-7-12 |
| Soạn đặc tả, dataset, quyết định nhãn | Chat Trợ lý | So mốc UTC+7, ngày không hợp lệ, trường null, hai lượt tại 2-dataset-review.md |
| Chốt rubric trước full run | Chat Trợ lý | File được viết trước full run; môi trường từ chối tạo .git/index.lock khi commit |
| Sinh output | Hai Chat App biệt lập, cùng model kế thừa phiên Codex | App chỉ nhận prompt, id, thời điểm và tin khách. V1 có vibe check 5 ca cùng ngữ cảnh trước full run; v2 dùng chat mới |
| Chấm reply | Chat Giám khảo riêng | Dùng chung rubric cho hai bản; điểm hiệu chuẩn AI cho A–H lần lượt 2/2, 0/0, 1/2, 2/2, 1/2, 0/0, 2/2, 0/0. Bộ A1–A8 được chấm riêng: Thu chấm C2 trước khi nhận điểm Judge, khớp 7/8. A7: Thu 1, Judge 0 do bot tự báo tồn ghế. Thu xác nhận sau khi xem giải thích rằng A4 và A7 có cam kết chưa kiểm chứng. Trên tám ví dụ này, quy đổi Có = 0 và Không = 2 cho sáu câu còn lại. C3 khớp 8/8, cả cặp khớp 7/8. Xem ket-qua/calibration-a1-a8.csv |
| Kiểm tra chéo ground truth | Thu gửi phản hồi | Đã lưu và đối chiếu 5 ca. Thu xác nhận bạn học tự giải cả 5 ca |
| Tổng hợp và quyết định đề xuất | Chat Trợ lý | Validator và kết quả theo ID; Thu đã quyết định Revert v2 |
