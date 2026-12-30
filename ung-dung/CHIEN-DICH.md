# Chiến dịch Affiliate trên Windows · 0.9

Mở **MinMin Affiliate.cmd** trong thư mục Affiliate, rồi vào **Chiến dịch**. Nếu MinMin đang chạy, đợi xử lý xong công việc hiện tại rồi đóng và mở lại. Không mở hai bộ điều phối cùng lúc.

## Từ một câu lệnh đến lịch nháp

1. Chọn **Tạo mới**. Nhập ví dụ “6 Page, mỗi ngày 2 bài trong 7 ngày”. Bấm **Điền từ lệnh**. Kiểm tra mục tiêu 84 bài, ngày bắt đầu và giờ Việt Nam. Trình đọc lệnh lấy ba thông số số kênh, số bài và số ngày. Các câu phức tạp cần đối chiếu lại với biểu mẫu.
2. Chọn kênh thật có trong kho. Tên và ID từng Page phải có trong cấu hình riêng trên máy. Có thể giới hạn theo từ khóa, mã, mức hoa hồng hoặc tỷ lệ tối thiểu. Nếu chưa có dữ liệu về mức hoa hồng, món đó không qua bộ lọc tương ứng khi có đặt ngưỡng.
3. **Lập phương án** lưu một bản xem trước trên máy. Kiểm tra số bài xếp được, số kênh còn thiếu và lượng video theo kênh. Mở từng dòng để đọc nội dung, hashtag, link thẻ, bình luận và Sub-ID. Có thể xuất lịch CSV. Đây chưa phải lịch có hiệu lực.
4. **Tạo phiếu nháp** kiểm tra lại nguồn, mã, giờ, nội dung, liên kết và tệp trước khi giữ chỗ. Nếu một dòng xung đột, cả lô giữ nguyên. Lưu lại cùng phương án không tạo thêm phiếu. Sau khi gỡ một phiếu, lập phương án mới nếu muốn dùng lại giờ trống.
5. **Mở phiếu** đưa đến đúng video trong Bàn duyệt. Xem và nghe bản gốc, so lại thẻ sản phẩm, nội dung và quyền đăng. Nếu thay tệp hoặc sửa nội dung thì phải duyệt lại. Không đánh dấu đạt hàng loạt bằng lệnh tạo kế hoạch.
6. Đến ngày đăng, **Cập nhật** để đọc trạng thái mới. Nhóm Facebook đã duyệt, còn giờ và có ID Page được phép mới có thể bật lịch. Kiểm tra từng sản phẩm, đối tượng, lịch nền tảng và xác nhận trước khi bật. Giữ ứng dụng mở khi chạy. Có thể bỏ nhóm lịch Facebook đang chờ. Thao tác này không gỡ bài đã gửi.
7. **Lịch đăng → Nhật ký đăng** cho biết thao tác đang chờ, đã có URL, đã kiểm tra bình luận hoặc cần đối chiếu. Sau khi có URL, app đợi hai phút rồi đọc lại bài. Khi chưa rõ kết quả, kiểm tra URL và nhật ký trước. Không gửi lại khi có khả năng nền tảng đã nhận.
8. Vào **Hoa hồng** để nhập báo cáo hoặc đồng bộ tài khoản đã cấu hình. Mở lại chiến dịch để xem số liệu khớp đúng mã theo dõi của bài đã ghi URL. Xem [Kết nối và đối soát](KET-NOI.md).

## Tạo thêm video

Trong **Tìm sản phẩm**, chọn một dòng từ kho Shopee có ảnh tham chiếu. **Lập chiến dịch** điền mã vào bộ lọc. **Soạn cho Muse** đối chiếu mã, ảnh, biến thể và sổ đã quay, rồi gợi ý nội dung theo mẫu. Biến thể không tự động bảo đảm khác cảnh hay đủ chất lượng. Cần kiểm tra đúng sản phẩm, ba mốc cảnh và câu thoại. **Kiểm tra trước khi quay** chuẩn bị bản kiểm trên máy. Chỉ gửi việc đã duyệt qua bộ điều phối Muse của dự án. Chưa tính là có video hoàn tất đến khi có kết quả hợp lệ trong kho.

## Giới hạn cần biết

- Bộ lập lịch dùng giờ Việt Nam. Tránh trùng giờ trên cùng kênh, cách ít nhất hai phút giữa các giờ đăng Facebook trên cùng hồ sơ, có thể dời tối đa 59 phút trong khung. Mỗi ngày tối đa một lần cùng mã trên một kênh. Giữ nguyên các phiếu cũ. Loại tệp trùng byte khi so các ứng viên với nhau và với lịch cũ. Không nhận diện mọi video chỉnh sửa lại từ cùng nguồn.
- Số kênh mục tiêu là chỉ tiêu. Phần mềm chỉ phân bổ vào kênh có thật đã chọn, không tự tạo tài khoản. Kiểm thử dữ liệu giả đủ 50 kênh, 5 bài mỗi ngày trong 10 ngày tạo được 2.500 dòng kế hoạch. Kết quả này không chứng minh khả năng đăng 2.500 bài lên nền tảng.
- **Kiểm tra Cổng Trình Duyệt AI** đọc danh sách hồ sơ và kịch bản được cấp qua MCP. **Kiểm tra Facebook / TikTok** dùng hồ sơ GPM đã bàn giao. Đây là hai kết nối độc lập. Đọc được tên hồ sơ chưa xác nhận đăng nhập hoặc quyền đăng. Không tự thay đổi quyền ứng dụng.
- Lịch đăng Facebook dùng danh sách Page đã ánh xạ ID. TikTok dùng từng phiếu ở **Lịch đăng** và cần xác nhận mã giỏ, tên, giá, tồn, hoa hồng của đúng sản phẩm trên TikTok. Shopee Video vẫn cần hoàn tất trong ứng dụng của sàn. Chưa có cơ chế tự cấp OAuth hay tự thêm quyền cho tài khoản.
- Các kiểm thử đăng sử dụng nền tảng mô phỏng, không đăng công khai. Xác nhận kết quả thật cần có URL công khai, đúng tài khoản, thẻ sản phẩm, bình luận hiển thị và giao dịch do sàn báo cáo.

## Cài bản cập nhật và kiểm thử

Máy đã có bản 0.9 không cần chạy lại. Với máy có bản nền 0.8 hoặc 0.8.1, sao lưu ứng dụng và dữ liệu khi ứng dụng đã đóng. Chép các tệp trong thư mục này vào `minmin-aff\ung-dung` của máy đó. Dùng đúng Python 3.11 hoặc mới hơn của MinMin chạy `python -B install_campaign.py`. Trình cài kiểm tra các điểm kết nối có sẵn, cài phần đối soát và thêm mục Chiến dịch. Mã công khai không bao gồm bản nền chứa cấu hình doanh nghiệp, ảnh, lịch và kho video riêng.

| Lệnh trong thư mục ứng dụng | Phạm vi |
|---|---|
| `python -B test_plan9.py` | Kiểm thử lập phương án, số kênh thiếu, tệp trùng và giới hạn dữ liệu |
| `python -B test_commerce.py` | Báo cáo CSV, API mô phỏng, phân trang, đối soát và bảo vệ cấu hình trên Windows |
| `python -B check_campaign_ui.py` | Bản sao kho Windows, Chrome và Cốc Cốc, xuất CSV, điều hướng và chuẩn bị kịch bản chưa gửi |
| `python -B check_campaign_flow.py` | Kiểm tra từ nháp đến đối soát trên bản sao với trình đăng giả lập, gồm lỗi giữa lô |
| `python -B check_publish8.py` | Biểu mẫu giả lập Facebook và TikTok, thiếu thẻ, mất kết nối và chặn gửi trùng |
| `python -B check_muse8.py` | Kiểm tra điều phối trên bản sao tách riêng |
