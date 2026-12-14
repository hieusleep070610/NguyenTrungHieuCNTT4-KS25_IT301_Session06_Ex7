# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |id người dùng |Thêm mã người dùng vào turns |mã để trống |
|2 |Lựa chọn giải pháp 1-2 |In tổng số người chơi và tối đa 10 mã đầu tiên, giữ thứ tự lượt đầu |Chọn ngoài 1-2 |
|3 |mã người dùng |In số lần mã người dùng xuất hiện trong turns |Mã không hợp lệ |
|4 |n = 2000, 4000, 8000 |In thời gian chạy của hai giải pháp (ms) |Danh sách rỗng |
|5 |Lựa chọn 5 |Kết thúc chương trình |Nhập ngoài lựa chọn 1-5 |

## 2. Luồng chương trình
Chức năng 1:
    - Nhập mã người dùng.
    - Kiểm tra mã có phải số nguyên từ 0 đến 999999 hay không.
    - Nếu hợp lệ, thêm mã vào cuối danh sách turns.
    - Thông báo đã ghi lượt và tổng số lượt hiện tại.
Chức năng 2:
    - Hiển thị menu phụ gồm hai giải pháp.
    - Nếu chọn 1, gọi unique_v1(turns).
    - Nếu chọn 2, gọi unique_v2(turns).
    - Nhận danh sách người chơi không trùng.
    - In tổng số người chơi và tối đa 10 mã đầu tiên.
Chức năng 3:
    - Nhập mã người dùng.
    - Kiểm tra dữ liệu hợp lệ.
    - Duyệt danh sách turns và đếm số lần mã xuất hiện.
    - In số lượt tham gia của người dùng.
Chức năng 4:
    - Tạo dữ liệu kiểm thử với n = 2000, 4000, 8000.
    - Đo thời gian thực thi của unique_v1() và unique_v2().
    - In bảng so sánh thời gian chạy.
Chức năng 5:
    - Thông báo thoát chương trình.
    - Kết thúc vòng lặp.

## 3. Hai giải pháp

### Giải pháp 1

Linear Search

### Giải pháp 2

Mảng đánh dấu bằng bit (Tham khảo trên mạng)

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) |O(n²) với th xấu nhất |O(n) |
| Bộ nhớ phụ (getsizeof) |O(n) |O(n) |
| Độ dễ đọc |Dễ hiểu |Khó hiểu |
| Dễ bảo trì |Dễ sửa |Vì nó khó hiểu nên khó sửa :< |
| Phù hợp đợt 12.12 |Không |Phù hợp, xử lý nhanh và tiết kiệm bộ nhớ |

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | | |
| 4.000 | | |
| 8.000 | | |

Lựa chọn và lý do:
- Giải pháp 1 có thời gian tăng nhanh khi số lượt tăng do phải tìm kiếm trong danh sách kết quả.
- Khi số lượt tăng gấp đôi, trường hợp xấu nhất của giải pháp 1 có thể tăng thời gian khoảng 4 lần.
- Giải pháp 2 chỉ cần truy cập byte và thao tác bit với mỗi lượt.
