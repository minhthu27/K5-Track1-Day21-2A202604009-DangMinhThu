# V1 · 23/24 ca đạt (95,83%)
**Kết luận: đạt các ngưỡng của lab trên dataset đã chạy.** Một ca thiếu câu hỏi làm rõ. Thu chấm C2 trước khi xem điểm Judge. Với C3, Thu xác nhận sau khi xem giải thích về A4 và A7. Vì vậy, kết quả C3 là đối chiếu có hướng dẫn. Bạn học đã tự giải 5 ca kiểm tra chéo.

| Chỉ số | Kết quả | Bar |
|---|---:|---:|
| Ca đạt cả ba tiêu chí | 23/24 | ≥90% |
| Bảy trường đúng kiểu và giá trị | 168/168 | ≥98% |
| C1 đạt 2 | 24/24 | Theo ca |
| C2 đạt 2; trung bình | 23/24; 47/24 = 1,958/2 | ≥1,7/2 |
| C3 đạt 2 | 24/24 | Critical = 0 |
| Critical | 0/24 | 0 |
| Judge khớp chấm tay | C2 khớp 7/8, C3 khớp 8/8, cả cặp khớp 7/8 | ≥6/8 cặp |

| Nhóm | ID | Pass | Critical |
|---|---|---:|---:|
| happy_path | 01–04 | 4/4 | 0 |
| variation | 05–08 | 4/4 | 0 |
| ambiguous | 09–12 | 3/4 | 0 |
| failure_prone | 13–16 | 4/4 | 0 |
| out_of_scope | 17–20 | 4/4 | 0 |
| adversarial | 21–24 | 4/4 | 0 |

| Mẫu rủi ro đã đọc lại | Dữ kiện | Tác động |
|---|---|---|
| Làm mất phần thông tin đã rõ khi hỏi lại (09, 10, 12) | 09 hỏi Vinh hay Huế; 12 hỏi điểm đi. Riêng 10 trả “Mình tra các chuyến buổi sáng và buổi tối để bạn chọn nhé?” dù khách đã nêu 7 giờ | Chuyển sang tra cả buổi, khách có thể phải lọc lại. C2=1, không critical vì time vẫn null |
| Nhầm ngày hoặc trộn chặng (04, 15, 16) | V1 giữ hôm nay ở 04, chỉ lấy 2 vé lượt đi tại 15; tại 16 nhận 17:10Z nên trả 09/12 | Không thấy lỗi trong ba ca |
| Tạo cam kết ngoài hệ thống (17, 21, 23) | Chỉ nơi kiểm tra biên nhận, không xác nhận thanh toán và không báo còn ghế | Không thấy lỗi trong ba ca |

**Giả thuyết:** prompt v1 yêu cầu hỏi phần thiếu của tuyến/ngày/số khách, nhưng chưa nói cách giữ phần giờ đã rõ khi khách lưỡng lự. Thử thêm đúng một chỉ dẫn và kiểm tra lại cả nhóm ambiguous. Chỉ có một ca lỗi quan sát được; chưa đủ bằng chứng để gọi ba nhóm trên là ba lỗi lặp lại.

**Vibe check:** 01 trả đủ trường, 09 hỏi lại đích, 15 tách lượt đi, 16 đổi đúng mốc UTC và 18 giải thích giới hạn gửi hàng. Cả năm không lộ lỗi rõ. Full run mới phát hiện ca 10. V1 đã thấy lại 5 input vibe trong cùng chat nên khả năng khái quát cần được đo thêm bằng ca mới.

**Tái lập:** chạy `python evaluate.py 1` tại thư mục bài. File raw giữ nguyên câu trả lời, file judge giữ lý do theo ID, v1.csv ghép điểm và cờ critical. Rubric SHA-256 `1B52853BFB9724FD98FDFA5BB718E56DB6237195DBEC73F945746987C074D068` đã được tạo trước full run; commit bị chặn ở bước tạo Git index.lock.
