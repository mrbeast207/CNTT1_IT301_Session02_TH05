# Phân tích và thiết kế: Viettel Tower Access Log CLI

## 1. Input / Output

- Chức năng 1 (Xem các lượt quẹt gần nhất): nhập `k` (`str`, kỳ vọng số nguyên dương). Hợp lệ thì in tối đa `k` lượt mới nhất trước dạng `<i>. <HH:MM> | <mã thẻ>` (nếu `k` lớn hơn số lượt thì in hết). `k` sai (`0`, âm, chữ, rỗng) báo `Lỗi: Số lượt phải là số nguyên dương`.
- Chức năng 2 (Ghi lượt quẹt mới): nhập mã thẻ (`str`) và giờ `HH:MM` (`str`). Hợp lệ thì ghi vào cuối `logs` và in `Đã ghi lượt <MÃ> lúc <HH:MM>. Tổng <tổng> lượt.` (bằng giờ lượt cuối vẫn hợp lệ). Bẫy lỗi (nhật ký giữ nguyên): mã không đúng dạng `VT` + 4 chữ số báo `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`; giờ sai định dạng hoặc ngoài `00:00-23:59` báo `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`; giờ nhỏ hơn lượt cuối báo `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`.
- Chức năng 3 (Tra cứu): menu phụ `1` nhập mã thẻ -> in `Thẻ <MÃ> quẹt <số> lượt.` (không phân biệt hoa/thường); menu phụ `2` tìm giờ đông nhất (`00-23`, bằng nhau lấy giờ sớm hơn) -> in `Giờ đông nhất: <HH>:00-<HH>:59 với <số> lượt.`. Menu phụ nhập sai báo `Lựa chọn không hợp lệ.`.
- Chức năng 4 (Đo hiệu năng): chạy `benchmark((20000, 40000, 80000))` bằng `timeit` và in bảng thời gian (ms) cùng tỉ lệ tăng so với `n` trước đó.
- Chức năng 5 & Menu chính: chọn `5` in `Đã lưu nhật ký. Tạm biệt!` và thoát. Nhập menu chính sai báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

## 2. Luồng chương trình

Khởi tạo `logs = make_logs()`, lặp `while True`: in menu chính -> đọc lựa chọn -> gọi hàm xử lý tương ứng (`latest_menu`, `add_menu`, `search_menu`, `benchmark_menu`), bắt `ValueError` khi có dữ liệu sai để in `Lỗi: ...` mà không dừng chương trình -> chọn `5` thì in thông báo rồi `break` -> chọn khác thì in lỗi menu chính và lặp lại.

## 3. Big-O thời gian và bộ nhớ phụ (theo n và k)

- Xem `k` lượt gần nhất (`latest`): thời gian $O(k)$ (cắt lát cuối và đảo ngược `k` phần tử), bộ nhớ phụ $O(k)$ cho danh sách kết quả trả về.
- Ghi lượt quẹt (`add_swipe`): thời gian $O(1)$ (kiểm tra chuỗi độ dài cố định, so sánh phần tử cuối và `append`), bộ nhớ phụ $O(1)$ (chỉ tạo thêm một phần tử `[mã, phút]`).
- Đếm theo thẻ (`count_card`): thời gian $O(n)$ (duyệt qua toàn bộ `n` lượt), bộ nhớ phụ $O(1)$.
- Giờ đông nhất (`busiest_hour`): thời gian $O(n)$ (một vòng lặp qua `n` lượt cộng vào mảng 24 giờ, sau đó duyệt 24 phần tử), bộ nhớ phụ $O(1)$ cố định vì chỉ dùng list 24 bộ đếm, không tăng theo `n`.

## 4. Đo hiệu năng & Giải thích

- Phiên bản Python sử dụng: cập nhật theo môi trường chạy thực tế trên máy của bạn (ví dụ Python 3.11 / 3.12 / 3.13) và chạy trực tiếp chức năng `4` (hoặc `python kiem_tra.py`) để ghi lại số đo thực tế của máy.
- Khi `n` tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), cả hai thao tác đếm theo thẻ và tìm giờ đông nhất đều là $O(n)$ nên thời gian tăng khoảng ~`x2.0` lần, khớp với phân tích Big-O tuyến tính.
- Không kết luận từ một lần chạy vì kết quả đơn lẻ dễ bị nhiễu bởi tải nền của hệ điều hành, cache CPU, bộ nhớ tạm hoặc biến động lập lịch tiến trình; đo nhiều lần qua `timeit` giúp số liệu ổn định và đáng tin cậy hơn.