# MinMin Aff · Windows 2.2.0

**[Tài khoản & Page](ung-dung/PAGES22.md)** · [Giao diện](ung-dung/pages22.js) · [Đọc Page quản lý](ung-dung/fb_scan22.py) · [Hồ sơ và phiếu](ung-dung/pages22.py) · [Kiểm thử](ung-dung/check_pages22.py)

Bản cập nhật cho Windows đã có MinMin 2.1.2. Quét từng hồ sơ Facebook được chọn trong GPM, xem dấu hiệu quyền và gắn sản phẩm, chọn Page theo ID và nguồn video, rồi chuyển tới Chiến dịch. Bộ cài, mã hồ sơ thật, danh mục và dữ liệu tài khoản ở máy dự án. Đã kiểm thử ngoại tuyến. Trạng thái từng Page cần đối chiếu bằng phiên Facebook thực.

## Chiến dịch Windows 0.9

**[Hướng dẫn dùng Chiến dịch](ung-dung/CHIEN-DICH.md)** · [Bộ lập lịch](ung-dung/plan9.py) · [Kiểm thử](ung-dung/test_plan9.py)

Lập phương án từ số kênh, số bài mỗi ngày và thời lượng chiến dịch. Đối chiếu lịch và tệp trước khi tạo nháp, chuẩn bị nội dung và link cho từng bài, chuyển đến bàn duyệt, bật nhóm lịch Facebook đã được xác nhận và theo dõi hoa hồng theo mã. Phần đăng, bình luận và gắn thẻ đã thử trên trang mô phỏng. Cần kiểm tra quyền và giao diện nền tảng thật trước khi vận hành.

Bản này là cập nhật cho máy đã có ứng dụng nền. Chạy `python -B install_campaign.py` trong thư mục ứng dụng sau khi chép mã cập nhật. Kho công khai giữ bản xem trước 0.3 và phần nâng cấp Windows.

## Sản phẩm và hoa hồng · 0.8.1

**Bản đang dùng trên Windows** mở bằng `MinMin Affiliate.cmd`. [Bản cập nhật tìm hàng và sổ hoa hồng](ung-dung/KET-NOI.md) bổ sung cho ứng dụng Windows 0.8 đã cài. Mã cập nhật nằm trong [ung-dung](ung-dung). Bộ cài nền, video, danh mục kinh doanh, báo cáo cá nhân và khóa API được giữ tại máy.

- **Tìm sản phẩm** lọc kho, nhập CSV, lưu lựa chọn và chuyển tới bàn duyệt theo mã hàng.
- **Hoa hồng** đối chiếu theo sàn, tài khoản, mã bài và trạng thái thanh toán. Đọc API theo yêu cầu hoặc tự đọc đơn khi bật cho từng tài khoản.
- **Kiểm thử** dùng `python -B test_commerce.py` trong ung-dung. Kết nối Shopee và TikTok Shop mới kiểm thử bằng phản hồi mô phỏng. Cần quyền Affiliate và đối chiếu báo cáo thật cho từng tài khoản.

## Duyệt giao diện 0.3 · Bản lưu

Một ứng dụng Windows dự kiến có hai khu vực **AutoVid** và **King Muse**, dùng chung thư viện, tài khoản, lịch đăng và báo cáo. Tên khu vực bám theo ảnh và hướng dẫn gốc.

[Đối chiếu 35 nhóm thao tác và mở danh mục 62 video](docs/doi-chieu.md) · [Mã giao diện](preview/index.html) · [Kiểm thử](review_test.py)

**Mở trên Windows** · Vào [preview/index.html](preview/index.html), chọn Download raw file, mở tệp đã tải bằng Chrome hoặc Edge. Bản GitHub dùng hình vẽ. Nút **Chọn ảnh minh họa** cho phép xem với tối đa 12 ảnh tại máy. Bản mẫu không cần máy chủ và không yêu cầu đăng nhập. Tải lại trang sẽ đặt lại dữ liệu.

## Ra lệnh chiến dịch · Mô phỏng

Mở **Ra lệnh chiến dịch** hoặc **Tự động hóa**. Chọn một trong ba lệnh mẫu, sửa ba con số và ngày bắt đầu, rồi chọn **Tính lịch mẫu**. Bộ đọc lệnh chỉ nhận các mẫu đã định, chưa có AI hiểu chỉ dẫn bất kỳ. Dữ liệu được tính tại máy và mất khi tải lại trang. Không có lệnh gửi tới tài khoản thật.

| Tình huống giả lập | Kết quả cần thấy |
| --- | --- |
| 50 tài khoản Facebook | Tạm giữ. Tài khoản đăng nhập có thể quản lý nhiều Page hoặc không có Page. Phải xác định đúng đích đăng và loại trùng. |
| 50 Fanpage yêu cầu thẻ Shopee | Tạm giữ nếu không xác minh được quyền gắn thẻ mua hàng. Không tự thay bằng link. |
| 50 Fanpage chỉ cần bình luận có link, đủ quyền | 5 Reels/Page/ngày trong 10 ngày, 2.500 mã việc. Mỗi Page có 50 lịch. |
| Hai Page lỗi | 100 việc chờ, còn 2.400 việc có thể xếp lịch trong giả lập. |
| Thử khôi phục lô 2.500 việc | 883 bài mẫu đã đăng, 1 bài chưa rõ kết quả, 1 bình luận lỗi, 1.615 bài còn chờ đăng. Chỉ xử lý bình luận lỗi sau khi nhận diện đúng bài. |

Lịch chiến dịch cố định theo Page, ngày và thứ tự trong ngày. Mỗi Page có độ lệch trong một giờ, phục vụ phân bổ công việc. Nếu một giờ đã bị chiếm, việc được giữ lại để xử lý. Cơ chế này độc lập với bộ chia đều lô video theo số kênh trong **Quản lý đăng bài**. Nút **Xem việc** minh họa mẫu nội dung và đường dẫn giả. Nút **Xuất lịch mẫu CSV** chỉ xuất lịch, không tạo video hay link.

## Quyền cần kiểm tra khi triển khai

- [Meta Reels Publishing API](https://developers.facebook.com/documentation/video-api/guides/reels-publishing) và [bình luận](https://developers.facebook.com/docs/graph-api/reference/object/comments/) có các quyền khác nhau. Chỉ đưa Page đã được cấp quyền vào lịch thật. Cổng trình duyệt không thay thế quyền truy cập của nền tảng.
- [Open API Shopee Affiliate](https://open-api.affiliate.shopee.vn/explorer/v2) có thao tác tạo link và báo cáo. Cần kiểm tra quyền tài khoản, sản phẩm và cách gắn mã theo dõi cho từng liên kết.
- [Chương trình Facebook và Shopee](https://help.shopee.vn/portal/10/article/190889) có quy trình liên kết riêng. [Hướng dẫn Meta](https://www.facebook.com/business/learn/lessons/facebook-affiliate-partnerships) giới hạn việc tự nhận link ở mô tả hoặc bình luận cấp đầu trong ứng dụng Facebook. Không suy ra có thẻ mua hàng từ việc thêm link qua API. [Đăng chéo Shopee Video sang Facebook](https://help.shopee.vn/portal/10/article/209209) là một luồng khác cần kiểm tra trên tài khoản đủ điều kiện.
- Kiểm thử tài khoản nhỏ trước khi tăng công suất. Cần đo số video độc lập đạt chất lượng mỗi ngày, chi phí, khả năng kiểm soát lệnh dừng, giới hạn thực tế và phục hồi sau khi mất kết nối. Cần lưu độc lập mã chiến dịch, mã video, mã bài, mã bình luận và kết quả kiểm tra sản phẩm.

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
