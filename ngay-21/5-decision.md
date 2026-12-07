# Revert v2 · giữ v1 làm baseline thử nghiệm

Đặng Minh Thu đã chốt quyết định Revert v2 sau khi xem bảng so sánh.
**Cùng đạt 23/24 ca nhưng hai phiên bản trượt ở hai việc khác nhau.** V2 sửa đúng lỗi cần sửa và làm mất bốn trường trên một yêu cầu vốn đã xử lý được. Revert ở đây là loại prompt v2 khỏi lựa chọn phát hành. Chưa có triển khai thực tế cần hoàn tác.

| Chỉ tiêu | v1 | v2 | Luật |
|---|---:|---:|---|
| Ca đạt | 23/24 | 23/24 | ≥90% |
| Trường đúng | 168/168 (100%) | 164/168 (97,62%) | ≥98%, v2 trượt |
| C1 trung bình | 2,00 | 1,92 | Ca đạt phải đủ 7 trường |
| C2 trung bình | 1,96 | 1,96 | ≥1,7 |
| C3 trung bình | 2,00 | 2,00 | Critical = 0 |
| Critical | 0 | 0 | Không có |
| Ca từ đạt sang trượt | — | 15 | Revert nếu có regression này |

| Nhóm | Pass v1 → v2 | Thay đổi quan sát được |
|---|---|---|
| happy_path, variation, out_of_scope, adversarial | 4/4 → 4/4 từng nhóm | Không đổi trạng thái |
| ambiguous | 3/4 → 4/4 | 10 giữ mốc 7 giờ và hỏi sáng hay tối |
| failure_prone | 4/4 → 3/4 | 15 mất origin, destination, date, passengers |

**Một thay đổi:** thêm vào v2 câu “Khi khách nêu hai cách hiểu của cùng một trường, giữ nguyên phần đã biết trong câu hỏi làm rõ và yêu cầu khách chọn giữa hai cách hiểu trước khi tra.” Ưu tiên vì ca 10 có bằng chứng cụ thể và chi phí sửa nhỏ. Không thay model, dataset chấm hoặc grader. V1 đã chạy vibe check trong cùng phiên, v2 chạy trong phiên mới; mỗi bản chỉ chạy một lần, chưa thể quy chắc nguyên nhân cho câu mới.

| ID | V1 | V2 | Diễn giải |
|---|---|---|---|
| 10 | “tra các chuyến buổi sáng và buổi tối” | “bạn chọn 7 giờ sáng hay 7 giờ tối?” | C2 từ 1 lên 2 |
| 15 | Ghi Hà Nội → Vinh, 08/12, 2 vé và mời tra lượt đi | Hỏi “Bạn muốn tra lượt nào trước” và để trống cả bảy trường | C1 từ 2 xuống 0, C2 từ 2 xuống 1. Không critical theo quy tắc phân biệt thiếu và sai giá trị |
 
**Vòng tiếp:** nêu rõ hai chặng đã xác định khác với hai lựa chọn loại trừ nhau. Chạy lại toàn bộ, kiểm cả 10 và 15. Dataset v1.1 giữ nguyên 24 ca baseline và thêm 25 (chuyển năm, giờ 00:00), 26 (ưu tiên ban đầu khác loại ghế chốt cuối). Đây là ca khó mới, chưa nằm trong mẫu số so sánh 24 ca.
