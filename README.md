# MinMin Aff · Duyệt giao diện 0.2

Một ứng dụng Windows dự kiến có hai khu vực **AutoVid** và **King Muse**, dùng chung thư viện, tài khoản, lịch đăng và báo cáo. Tên khu vực bám theo ảnh và hướng dẫn gốc.

[Đối chiếu 35 nhóm thao tác và mở danh mục 62 video](docs/doi-chieu.md) · [Mã giao diện](preview/index.html) · [Kiểm thử](review_test.py)

**Mở trên Windows** · Vào [preview/index.html](preview/index.html), chọn Download raw file, mở tệp đã tải bằng Chrome hoặc Edge. Bản GitHub dùng hình vẽ. Nút **Chọn ảnh minh họa** cho phép xem với tối đa 12 ảnh tại máy. Bản mẫu không cần máy chủ và không yêu cầu đăng nhập. Tải lại trang sẽ đặt lại dữ liệu.

## Thử các luồng chính

1. Vào AutoVid → Thư viện video. Giữ hai video đã chọn, vào Ghép sản phẩm. Thử đổi vị trí khung nguồn, xem ảnh bình luận và chọn ảnh khác. Duyệt sản phẩm mẫu, chuyển video tiếp và duyệt lần nữa.
2. Sang render → Bán tự động → Mô phỏng render. Sửa và duyệt bản nháp phụ đề của từng video, bấm lại Mô phỏng render sau mỗi lần duyệt. Kiểm tra số nguồn, số ngôn ngữ và số đầu ra. Mở Sang quản lý đăng.
3. Thêm một kênh, chọn video rồi Lập kế hoạch. Duyệt nơi đăng, thời gian, nội dung và xác nhận. Giữ chỗ {link} nếu có bình luận. Khi sản phẩm thiếu hoặc sai, quay lại chọn hoặc tắt bình luận. Lưu lịch nháp.
4. Trong Quản lý đăng bài, bấm **Thử chia 58 video**. Xem số lượng, thời gian và kết quả nếu chạy lại. Lô này độc lập với lịch đang soạn.
5. Chuyển King Muse → Video to Video. Thử đổi tên tab, dời điểm cắt, thay người nói, sửa lời, đổi nhân vật và chọn tủ đồ. Duyệt đủ ba cảnh và chuyển sang render. Nguồn đã xuất trong phiên sẽ được bỏ qua khi xuất theo lô.
6. Mở Tài khoản AI để chọn Muse hoặc Google Flow mẫu. Trong Cổng trình duyệt, xem phương án MCP và tiện ích Chrome. Trong Đối chiếu gốc, bấm mốc để xem YouTube hoặc tên hạng mục để tới màn hình liên quan.

## Giới hạn cần biết

Đây là bản duyệt giao diện, chưa có trình cài hoặc dịch vụ nền. Chưa có tải nguồn, ghép sản phẩm thật, tạo ảnh, xuất MP4, chạy MCP, đăng, bình luận hay đối soát hoa hồng thật. Chỉ dùng dữ liệu mẫu. Không nhập mật khẩu, khóa hay thông tin riêng. Một số biểu mẫu chỉ minh họa bố cục. Thống kê và lịch nháp độc lập. Lịch hiện dùng mã video nguồn, chưa lập được lịch riêng cho từng bản ngôn ngữ.

Sau khi duyệt, ưu tiên một quy trình từ tệp có quyền sử dụng đến bản nháp, kiểm tra lưu và khôi phục, dừng và chống gửi trùng. Muse dùng API dự án. Flow cần hồ sơ được cấp quyền và kiểm tra đủ ảnh thực sự gắn vào ô lệnh. Chọn dịch vụ rõ ràng, giữ khóa ngoài kho mã. Mọi thao tác có phí hoặc gửi lên nền tảng phải có cơ chế đối chiếu kết quả.

## Kiểm tra bản mẫu

Cần Python, Playwright cho Python và Chrome trên máy thử. Từ thư mục gốc chạy `python review_test.py`. Bộ thử mở HTML tại máy, đi qua các luồng trên, kiểm tra 19 màn hình ở chiều rộng 390, 1366 và 1920 pixel, lịch qua năm, giờ nghỉ qua đêm, giờ trùng, chỉnh cảnh và chống lặp trong phiên. Không kiểm tra API hoặc nền tảng thật.

## Tham khảo quy trình phát triển

[Superpowers](https://github.com/obra/superpowers) · [Anthropic skills](https://github.com/anthropics/skills) · [Matt Pocock](https://github.com/mattpocock/skills) · [Addy Osmani](https://github.com/addyosmani/agent-skills). Không kèm mã, khóa hoặc tiện ích bên thứ ba trong bản duyệt.
