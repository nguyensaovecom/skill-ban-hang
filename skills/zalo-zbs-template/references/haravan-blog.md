# Viết bài minh chứng chương trình trên Haravan

Zalo yêu cầu link công khai cho mọi ưu đãi/quà tặng/sự kiện nhắc trong mẫu tin. Bài viết blog trên website doanh nghiệp là cách nhanh nhất để đáp ứng.

Tài liệu gốc: https://help.haravan.com/docs/website/blogs/huong-dan-su-dung-blog/

## Đường dẫn

Admin: `https://<shop>.myharavan.com/admin/sale_channels/online_store/articles`
→ nút **Tạo bài viết** ở góc phải trên.

Giao diện admin Haravan mới nằm trong iframe khác domain (`web.haravan.app`). Không điều khiển được bằng script từ trang cha; cửa sổ trình duyệt phải đang hiển thị thì thao tác chuột mới ăn.

## Các trường cần điền

| Trường | Ghi chú |
|---|---|
| Tiêu đề | Nêu đúng tên chương trình, có tên thương hiệu |
| Nội dung | Soạn theo cấu trúc 6 phần bên dưới |
| Mô tả ngắn / SEO | Tóm tắt 1–2 câu |
| Ảnh đại diện | Ảnh liên quan chương trình |
| Blog / Danh mục | vd "Tin tức" |
| Trạng thái hiển thị | Phải để **hiển thị công khai**, nếu không Zalo không truy cập được |

Bấm **Lưu**, sau đó lấy link công khai (dạng `https://<domain>/blogs/<blog-handle>/<article-handle>`) — mở bài viết ở chế độ xem trước hoặc copy từ danh sách bài viết.

## Cấu trúc bài viết cần có

Zalo đọc bài này để đối chiếu với nội dung tin, nên phải đủ 6 phần:

1. **Giới thiệu chương trình** — tên, đối tượng áp dụng
2. **Thể lệ** — khách tham gia bằng cách nào, từng bước
3. **Quyền lợi** — được gì, giá trị cụ thể bằng số
4. **Điều kiện áp dụng** — giá trị đơn tối thiểu, số lần áp dụng, phạm vi, loại trừ
5. **Thời hạn** — ngày kết thúc cụ thể, không viết "đến khi có thông báo mới"
6. **Cách thức liên hệ và đăng ký** — nêu rõ kênh, thường là Zalo OA

Con số trong bài **phải khớp tuyệt đối** với con số trong mẫu tin. Lệch một chi tiết là Zalo trả về.

## Dán link vào CDP

Vào mẫu tin → bước **3 Gửi duyệt** → ô **Ghi chú cho kiểm duyệt**, viết mô tả tin kèm câu:

> Thông tin chi tiết chương trình được công khai tại: `<link bài viết>`
