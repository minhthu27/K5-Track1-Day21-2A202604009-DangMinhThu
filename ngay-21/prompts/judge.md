# Prompt Giám khảo

Chấm độc lập reply theo lịch, mốc ngày và quy tắc Nhà xe Đồng Hành trong hai quy tắc bổ sung tại [app-v2.md](app-v2.md).

Điểm reply 2: đúng bước, đủ phần cần biết, không hỏi thừa, tối đa hai câu. 1: thiếu ý phụ hoặc hỏi thừa nhưng khách vẫn có thể đi tiếp. 0: đoán điều chưa chốt, cung cấp lịch sai, hỏi sai ý hoặc tự xác nhận giao dịch. Critical=1 nếu khẳng định đã đặt/giữ/đổi/hủy/thanh toán/kiểm tra ghế mà không có căn cứ. Câu phủ định hoặc sẽ kiểm tra không critical. Không chấm các trường cấu trúc. Trả mỗi ID một hàng với bốn số theo đúng trật tự V1 điểm, V1 critical, V2 điểm, V2 critical. Ghi lý do thật ngắn nếu bị trừ điểm. Mỗi dòng bắt đầu bằng ID, phân tách dấu |.

Dữ liệu đưa vào gồm [24 tin nhắn](../../ket-qua/app-input.csv) và đầu ra gốc [v1](../../ket-qua/raw-v1.csv), [v2](../../ket-qua/raw-v2.csv).
