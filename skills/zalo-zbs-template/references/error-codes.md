# Mã lỗi kiểm duyệt Zalo và cách sửa

Zalo thường gộp nhiều lỗi trong một dòng, phân tách bằng `;`. Xử lý từng vế.

## Nhóm CT — nội dung

| Mã | Zalo nói gì | Sửa thế nào |
|---|---|---|
| **CT_1** | Lỗi chính tả, viết tắt, icon, ký tự đặc biệt, tiếng Việt không dấu, link/SĐT trong nội dung | Viết lại tiếng Việt có dấu, bỏ icon và viết tắt, chuyển link/SĐT xuống nút |
| **CT_7** | *Không dùng các cụm "anh/chị" để xưng hô — cần sử dụng biến giới tính hoặc các từ trung tính (VD: bạn; quý khách; khách hàng)* | Thay toàn bộ "Anh/Chị" bằng "quý khách"/"quý công ty". Kiểm tra cả tiêu đề |
| **CT_13** | *Nội dung cần có các cặp tham số định danh khách hàng gồm TÊN KHÁCH HÀNG kết hợp với MÃ ĐƠN HÀNG/MÃ KHÁCH HÀNG/MÃ HỢP ĐỒNG, và mỗi tham số phải có tiền tố làm rõ* | Bổ sung một tham số dạng mã (kiểu Mã số) và đưa mọi tham số xuống bảng, mỗi dòng có nhãn tiếng Việt |
| **CT_T3** | Thiếu thể lệ/điều kiện/hạn dùng của ưu đãi | Ghi đủ 3 phần ngay trong nội dung |
| **CT_T3_Lang** | Dùng từ khẳng định tuyệt đối | Bỏ "nhất", "duy nhất", "cam kết"... |

## Nhóm IMG — hình ảnh

| Mã | Zalo nói gì | Sửa thế nào |
|---|---|---|
| **IMG_14** | *Nội dung hình ảnh phải có liên quan trực tiếp hoặc bổ sung cho nội dung template* | Đổi ảnh khớp chủ đề tin |
| **IMG_17** | *Vui lòng sử dụng hình ảnh hiển thị toàn bộ/không bị cắt xén* | Dùng **ảnh gốc chụp ngang**, crop nhẹ về 16:9. Ảnh dọc ép về 16:9 luôn bị cắt mất chủ thể |
| **IMG_BD / IMG_Holiday** | Tin sinh nhật / lễ tết thiếu hình | Bổ sung hình ảnh |

## Nhóm VAR — tham số

| Mã | Zalo nói gì | Sửa thế nào |
|---|---|---|
| **VAR_1** | Tham số sai định dạng hoặc không có tiền tố làm rõ | Đặt tên `<snake_case>`, đưa vào bảng kèm nhãn tiếng Việt |
| — | *vui lòng không sử dụng Doanh nghiệp `<company_name>`* | Bỏ tham số tên doanh nghiệp gắn kiểu "Tên sản phẩm/Thương hiệu". Thay bằng mã khách hàng kiểu Mã số |

## Nhóm CTA — nút thao tác

| Mã | Zalo nói gì | Sửa thế nào |
|---|---|---|
| **CTA_1** | Link/SĐT phải ở CTA, không ở nội dung. Cấm link rút gọn, link dẫn tới nhóm chat Zalo/Facebook/Telegram/Messenger, chatbot kịch bản | Chuyển link xuống nút, dùng link đầy đủ thuộc domain doanh nghiệp |
| **CTA_2** | Domain phải thuộc sở hữu hoặc được uỷ quyền, brand name khớp tên OA | Dùng domain chính chủ hoặc nộp giấy uỷ quyền tên miền |

## Nhóm PROMO

| Mã | Zalo nói gì | Sửa thế nào |
|---|---|---|
| **PROMO_1** | Mẫu gửi mã giảm giá/voucher bắt buộc dùng **Mẫu Voucher** | Đổi loại mẫu sang ZBS Voucher. Ngoại lệ: gửi nhiều voucher hoặc khách đổi trong app — khi đó phải nêu rõ cách thức và có CTA |

## Lỗi dạng câu chữ hay gặp (không có mã)

**"cung cấp đường link chứa thông tin ưu đãi/sự kiện/khoá học/học bổng/quà tặng được nhắc tới trong mẫu tin"**
→ Viết một bài công khai mô tả chương trình (thể lệ, quyền lợi, điều kiện, thời hạn), publish lên website, dán link vào **Ghi chú cho kiểm duyệt**. Xem `haravan-blog.md`.

**"thêm vào nội dung phương thức để liên hệ đặt lịch VD liên hệ OA để đặt bàn hoặc phản hồi tin nhắn này để nhận hỗ trợ và đăng ký"**
→ Thêm vào khối văn bản cuối một câu chỉ rõ cách liên hệ, ví dụ: *"Quý khách vui lòng quan tâm Zalo OA <tên OA> hoặc phản hồi tin nhắn này để được chuyên viên hỗ trợ đăng ký."*

**"Chương trình chúc mừng sinh nhật/đăng ký thành viên/khách hàng thân thiết — chọn gửi tin cấp độ 2 — bắt buộc sử dụng hình ảnh và cung cấp thông tin chương trình ưu đãi vào ghi chú kiểm duyệt"**
→ Giữ hình ảnh, dán link chính sách khách hàng thân thiết công khai vào ghi chú, và đảm bảo có tên khách hàng + mã định danh.
