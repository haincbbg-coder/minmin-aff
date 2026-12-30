# MinMin Aff • Duyệt giao diện 0.1

Tải [preview/index.html](preview/index.html) bằng nút Download raw file và mở trong Chrome hoặc Edge. Bản này chạy tại máy, không cần máy chủ. Chọn ảnh minh họa để thay hình vẽ bằng tối đa 12 ảnh riêng. Tải lại trang sẽ xóa mọi thay đổi trong phiên.

**Giai đoạn duyệt UI.** Chưa có trình cài, kết nối thật, quét nguồn, tạo video, đăng bài hay đối soát. Tất cả số liệu, tài khoản, ảnh kết quả và trạng thái là ví dụ. Không nhập khóa dịch vụ. Hai tên trong bộ chuyển là nhãn chức năng tạm thời theo giao diện tham khảo.

## Kịch bản duyệt

1. AutoVid → Thư viện video. Lọc theo nguồn, tìm tên, chọn nhiều thẻ. Đổi sáng tối ở góc phải.
2. Mở King Muse. Chọn tab dự án, đối chiếu ba cột ảnh, sửa lời và duyệt lại cảnh. Thử chuyển tài khoản mẫu trong Tài khoản AI.
3. AutoVid → Render hàng loạt → Mô phỏng render. Mẫu bỏ qua video đã xuất. Các lựa chọn ngôn ngữ, giọng và độ phân giải chỉ minh họa bố cục.
4. Chọn kênh đăng → Chọn video → Tạo lịch nháp. Thử tạo lại cùng kênh, video và thời điểm. Trong mẫu, mỗi video tiếp theo cách 30 phút để dễ nhìn lịch.
5. Xem Số liệu và Hoa hồng Shopee. Hai bảng minh họa độc lập với lịch thử.

## Đánh giá từ ảnh giao diện

| Phạm vi | Điểm đáng giữ | Điều cần cải thiện hoặc kiểm chứng |
| --- | --- | --- |
| AutoVid | Đi theo quy trình lấy nguồn, thư viện, render, đăng. Có lọc trạng thái và chọn hàng loạt. | Cần phân biệt số video nguồn, số đầu ra theo ngôn ngữ và số bài trên mỗi kênh. Xác định rõ chọn tất cả có bao gồm kết quả bị lọc hay không. |
| King Muse | Tab dự án, bốn bước và ba cột đối chiếu từng cảnh giúp kiểm tra sản phẩm, người nói và thời lượng. | Nhiều chữ nhỏ, khó nhận biết cảnh cần duyệt. Đổi ảnh hay sửa thoại phải đánh dấu phần bị ảnh hưởng. Gắn chi phí dự kiến trước khi tạo lại. |
| Hồ sơ Chrome | Theo dõi nhiều hồ sơ, ánh xạ kênh và trạng thái kết nối. | Khi mất kết nối, giữ đúng chủ kênh và tạm dừng. Chỉ xác nhận đăng thành công khi có mã bài từ nền tảng. |
| Hoa hồng | Theo dõi click, đơn và Sub-ID. | Đối soát theo từng bài và từng sản phẩm, tách phần dự kiến, bị hủy và đã xác nhận. Ảnh không chứng minh lợi nhuận. |

## Sau khi duyệt

- Dùng một kho dữ liệu cục bộ chung cho nguồn, phiên bản video, cảnh, tệp đầu ra, kênh, lịch và Sub-ID. Mỗi thao tác gửi có mã riêng. Nếu mất phản hồi phải đối chiếu lịch sử trước khi gửi lại.
- Tách mô-đun nhà cung cấp. Muse qua API dự án, Flow qua hồ sơ được phép sau khi kiểm tra khả năng gắn đủ ảnh. Chọn rõ nhà cung cấp, tài khoản và giới hạn đồng thời. Không tự động chuyển dịch vụ. Khóa giữ tại máy ngoài repo.
- Thử một luồng nhỏ từ tệp có quyền sử dụng đến một bản nháp, kiểm tra điểm dừng và khôi phục sau mất kết nối. Sau đó mới mở rộng nhập lô, chia cảnh, giọng, phụ đề, Motion Control, xuất video và thiết lập từng kênh.
- Đối chiếu chức năng quét và theo dõi kênh, trợ lý AI, quản lý bình luận, link sản phẩm, báo cáo và tiện ích trình duyệt với tài liệu sản phẩm khi có. Ảnh Zoom chỉ cho thấy giao diện.
- Kiểm thử từng chức năng từ ngoài vào, rà soát thay đổi, chạy lại trên Windows, kiểm tra bản cài và khả năng nâng cấp giữ dữ liệu.

## Tham khảo quy trình

[Superpowers](https://github.com/obra/superpowers) · [Anthropic skills](https://github.com/anthropics/skills) · [Matt Pocock](https://github.com/mattpocock/skills) · [Addy Osmani](https://github.com/addyosmani/agent-skills). Không đóng gói mã hoặc tiện ích bên thứ ba vào bản duyệt.
