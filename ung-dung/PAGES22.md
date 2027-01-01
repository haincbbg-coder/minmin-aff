# Tài khoản & Page · Windows 2.2.0

Mở **Tài khoản & Page** ngay dưới **Chiến dịch**. Hồ sơ mặc định lấy từ cấu hình của bản Windows. Nếu cần, bấm **Thêm hồ sơ** và tìm tên trong GPM. Dò tên không mở trình duyệt. Chỉ thêm hồ sơ được giao quản lý.

1. Bấm **Quét Page** ở hồ sơ đang rảnh. Có thể quét lần lượt các hồ sơ đã thêm. Trong **Chiến dịch**, nút **Kiểm tra Facebook** mở màn hình này và bắt đầu quét khi chỉ có một hồ sơ.
2. Đối chiếu tên Page, ID, hồ sơ và lần đọc. Dùng **Kiểm tra quyền** để đọc trang chi tiết của đúng Page. MinMin không đổi danh tính hay thử đăng khi quét. Nút tạo bài hoặc gắn sản phẩm là dấu hiệu. Chỉ khi Facebook hiển thị thông tin rõ ràng, MinMin mới ghi nhận quyền hoặc mục Shopee tương ứng. Giỏ thật, sản phẩm, hoa hồng và quyền đăng thành công cần được đối chiếu riêng.
3. Chọn một hồ sơ cho mỗi ID. Page đã có kho dùng lại kho tương ứng. Với Page mới, chọn một kho Facebook làm nguồn. Bấm **Dùng cho chiến dịch**, kiểm tra lại giờ và bộ lọc rồi lập phương án. Phiếu mới giữ mã hồ sơ, tên Page, ID, nguồn video và Sub-ID. Khi lưu nháp hoặc chạy lịch, hệ thống đối chiếu lại thông tin gán Page. Các kênh khai báo sẵn từ trước giữ quy trình cũ.
4. **Tự quét mỗi ngày** là tùy chọn riêng từng hồ sơ, chạy sau 24 giờ khi ứng dụng mở. Gặp lỗi thì dừng hàng đợi và tắt tự quét hồ sơ lỗi. Khi hồ sơ bận, đợi phiên hiện tại kết thúc. Nếu quét thiếu, kiểm tra những dòng ghi kết quả cũ. Dòng cũ không xác nhận quyền hiện tại.

## Phạm vi

- Ứng dụng đọc giao diện tiếng Việt hoặc tiếng Anh của mục Page quản lý. Danh sách có thể thiếu khi Facebook thay bố cục, không công bố ID, không tải hết, yêu cầu xác minh hoặc hạn chế quyền. Ảnh đại diện có thể được thay bằng chữ cái đầu nếu trình duyệt không cho đọc.
- Dữ liệu quét lưu tại sổ SQLite trên máy. Không xuất cookie, mật khẩu hay thông tin proxy. Lịch đăng vẫn cần duyệt riêng. Việc lưu lựa chọn không tự gửi bài, bình luận hay thay đổi quyền.
- Mã công khai là phần nâng cấp cho **bản nền riêng 2.1.2**. Trên bản sao của bản nền dùng tệp nguồn UTF-8 với xuống dòng LF, đặt ba tệp pages22.py, pages22.js, fb_scan22.py và check_pages22.py vào ung-dung. Kiểm tra bằng `git apply --check ung-dung/windows-2.2.0.patch` rồi áp dụng bằng `git apply ung-dung/windows-2.2.0.patch` từ thư mục cha ung-dung. Người dùng Windows dùng bộ cài riêng. Không chép đè thư mục data.
- Chạy `runtime\python.exe -B check_pages22.py` từ thư mục ung-dung với môi trường kiểm thử bản nền. Các phép thử dùng dữ liệu giả lập, chặn truy cập web và dùng thư mục tạm. Cần bộ kiểm thử check_gateway12.py, Chrome và kho video cục bộ của bản nền để kiểm tra trọn luồng lập phiếu.
