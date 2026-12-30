# MinMin Affiliate 0.8.1 · Tìm sản phẩm và đối soát

Bản cập nhật cho ứng dụng MinMin Affiliate 0.8 trên Windows. Mở **MinMin Affiliate.cmd** như trước. Nếu cửa sổ cũ đang mở, hãy đóng và mở lại sau khi các việc đang chạy kết thúc. Các lịch cục bộ cần ứng dụng đang mở.

## Dùng ngay trên máy

1. Mở **Tìm sản phẩm**. Chọn Shopee hoặc TikTok Shop, gõ tên có dấu hoặc không dấu, mã hàng hay shop. Đặt giá tối đa và mức hoa hồng tối thiểu. Sản phẩm thiếu số bán hoặc đánh giá sẽ ra khỏi kết quả khi đặt ngưỡng tương ứng.
2. Kiểm tra ngày lấy số liệu, phân loại hàng, nguồn và ghi chú. Cùng sản phẩm có thể có nhiều dòng do khác tài khoản. Dòng từ kho máy giữ nguyên thời điểm trong tệp nguồn. **Lưu** đánh dấu riêng từng dòng. **Duyệt video** mở bàn duyệt theo đúng mã nếu trong danh sách đã có video tương ứng. Các điều kiện duyệt và lệnh dừng vẫn có hiệu lực.
3. **Chép link SP** sao chép đường dẫn sản phẩm. **Chép link AFF** chỉ hiện khi nguồn có đường dẫn tiếp thị. Trước khi đăng hãy kiểm tra tài khoản thụ hưởng, điều kiện chiến dịch và mã theo dõi của đúng bài. Nút sao chép không gắn giỏ hoặc gửi bài.
4. Mở **Hoa hồng**. Chọn sàn, tài khoản, ngày, trạng thái hoặc tìm theo mã giao dịch, mã hàng, Sub-ID hay ID video. **Chưa ghép bài** lọc các giao dịch thiếu thông tin đối chiếu hoặc trùng mã bài. Dùng **Xuất kết quả** để lưu toàn bộ danh sách đã lọc vào thư mục xuất của bản Windows.
5. Nút **Danh mục kênh** và **Kế hoạch cũ** mở lại hai màn hình trước. Số liệu kế hoạch và các bảng tổng hợp cũ được giữ riêng.

## Kết nối và đọc tự động

Chọn **Kết nối API** trong một trong hai màn hình. Dùng một tên cố định, riêng cho từng tài khoản, ví dụ `shop01`. Dùng đúng tên này trong CSV. Cấu hình được lưu bằng Windows DPAPI của người dùng hiện tại trong `%LOCALAPPDATA%\MinMinAff\affiliate-v1.dat`. Không gửi khóa qua chat, không đưa vào Git. Đăng nhập nền tảng qua trình duyệt chưa cấp quyền đọc báo cáo qua API.

- Shopee cần App ID và App Secret của chương trình Affiliate. Dùng hai truy vấn đọc `productOfferV2` và `conversionReport`.
- TikTok Shop cần App Key, App Secret và Creator Access Token có quyền đọc sản phẩm hợp tác mở và đơn Affiliate. Khi token hết hạn, lưu lại cùng tên với thông tin đã cấp mới. Chưa tự làm mới OAuth.
- Chọn **Lưu** rồi **Đọc lại kho**. Chọn riêng một sàn và chọn tài khoản nếu sàn có nhiều cấu hình. **Tìm trên sàn** đọc tối đa ba trang mỗi lượt, lưu kết quả theo tài khoản và giữ kho cũ. Thu hẹp từ khóa khi còn trang. **Đồng bộ đơn** dùng ngày tạo giao dịch theo giờ Việt Nam, tối đa bảy ngày mỗi khoảng. Nếu số trang quá lớn, ứng dụng từ chối ghi một phần và yêu cầu chia nhỏ khoảng ngày.
- Chỉ khi bật **Tự đọc đơn** cho tài khoản, ứng dụng mới kiểm tra các đơn được tạo trong hôm nay và sáu ngày trước. Ứng dụng kiểm tra đến hạn mỗi mười phút, mỗi tài khoản đọc tối đa một lần mỗi giờ theo lịch này. Mở phần **Kết nối API** trong nội dung hướng dẫn của màn hình để xem lần đọc tự động gần nhất. Nếu token hết hạn hoặc giao dịch cũ hơn bảy ngày thay đổi trạng thái, đồng bộ lại khoảng ngày tạo đơn ban đầu. Tắt lựa chọn và lưu cùng tên để ngừng tự đọc. **Ngắt kết nối** xóa cấu hình tại máy và giữ sổ đã nhập.
- Các đầu đọc API được kiểm tra bằng dữ liệu mô phỏng. Chỉ khi đã đọc và đối chiếu được một báo cáo thật mới có thể xác nhận quyền, định dạng và độ khớp cho từng tài khoản. Không tự xác nhận số tiền về ngân hàng.

## Dùng CSV khi chưa có quyền API

Bấm **Tải mẫu** trên đúng màn hình rồi nhập dữ liệu từ báo cáo. Để cột mã ở dạng văn bản ngay từ khi nhập vào Excel để giữ số 0 đầu và ID 19 chữ số. Dùng CSV UTF-8, tối đa 9 MB, ngày YYYY-MM-DD, tiền bằng đồng không có dấu ngăn hàng nghìn, tỷ lệ 12.5 nghĩa là 12,5%. Cột sàn ghi `shopee` hoặc `tiktok`. Màn hình tìm hàng cũng nhận CSV chín cột Lấy link sản phẩm hàng loạt từ Shopee. Với báo cáo đơn, cần khớp cột của mẫu MinMin.

| Cột sổ hoa hồng | Quy ước |
|---|---|
| ma_giao_dich, ma_dong | Shopee dùng conversionId và CONV, mỗi chuyển đổi một dòng. TikTok dùng ID đơn và ID SKU, mỗi SKU một dòng. |
| ma_sp | Mã sản phẩm, để trống nếu một chuyển đổi gộp nhiều món. |
| sub_id_hoac_video | Shopee dùng đúng Sub-ID của thẻ hoặc bình luận. TikTok dùng ID video. Thiếu mã thì để trống. |
| trang_thai | pending chờ, confirmed đã chốt, paid đã nhận, cancelled hủy, refunded hoàn toàn bộ |
| gia_tri_vnd, hoan_vnd, ty_le_phan_tram | Chỉ phục vụ ước tính nếu thiếu hoa hồng dự kiến. Dùng giá trị đủ điều kiện trước phần hoàn, trừ hoàn rồi nhân tỷ lệ. |
| hh_du_kien_vnd | Số dự kiến từ sàn được ưu tiên. Khi thiếu cả giá trị và mức dự kiến thì hiện dấu gạch. |
| hh_chot_vnd | Bắt buộc với confirmed và paid, lấy đúng số báo cáo. Để trống khi chờ. Với hủy hoặc hoàn toàn bộ chỉ điền 0 hoặc để trống. |

Mỗi dòng được nhận diện bằng sàn, tài khoản, mã giao dịch và mã dòng. Cập nhật bằng đúng bốn trường đó. Thay đổi tên tài khoản sẽ tạo một nguồn dữ liệu khác. Một giao dịch chỉ thuộc một trạng thái tại mỗi thời điểm. Sổ không cộng gộp tiền chờ, tiền chốt và tiền đã nhận. Báo cáo chờ không hạ trạng thái đã chốt hoặc đã nhận. Nếu một dòng đã hủy hoặc hoàn toàn bộ, sổ giữ trạng thái loại và không tự mở lại. Tránh nhập tệp cũ hơn cho cùng trạng thái vì tệp mới nhập sẽ cập nhật giá trị.

Shopee ghi một khoản ròng cho cả chuyển đổi, kể cả khi có nhiều cửa hàng. Đơn hoàn tất vẫn để chờ đối soát cho đến khi nhập xác nhận. TikTok SETTLED ghi tiền sàn chốt. Ghi paid sau khi đối chiếu báo cáo thực trả. Sổ hiển thị theo ngày tạo giao dịch. Không dùng bảng này để suy ra lợi nhuận ròng hay số dư ngân hàng.

## Cài bản cập nhật từ mã nguồn

Máy đã cập nhật trực tiếp không cần cài lại. Với bản Windows 0.8 khác, sao lưu thư mục ứng dụng và dữ liệu khi không có việc đang chạy. Chép các tệp của thư mục này vào `minmin-aff\ung-dung` có sẵn. Dùng Python của MinMin có Playwright, Pillow, tkinter và pywin32. Chạy `python -B install_commerce.py` một lần rồi mở lại lối mở cũ. Trình cài thêm hai điểm kết nối vào minmin.py và ops6.py. Không thay index.html, sổ lịch hay tệp video. Bản cập nhật không kèm kho riêng hoặc bộ cài Windows nền 0.8.

- `python -B test_commerce.py` kiểm tra sổ, CSV, phân trang, phản hồi API mô phỏng và mã hóa Windows. Dùng thư mục tạm, không cần tài khoản.
- `python -B check_commerce_ui.py` kiểm tra bản Windows có sẵn trên trình duyệt chạy ẩn và bản sao cơ sở dữ liệu. Thêm `--local` cho bộ kiểm tra riêng của kho mẫu ngày 30/12/2026.
- Dữ liệu bổ sung nằm trong `data\commerce.sqlite`. Sao lưu cả thư mục data khi ứng dụng đã đóng. Giữ tệp dữ liệu và cấu hình ngoài GitHub.
