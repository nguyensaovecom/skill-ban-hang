# Dựng mẫu tin ZBS trên CNV CDP

URL: `https://hub.cnvcdp.com/zns-template-builder`
Danh sách mẫu: `https://hub.cnvcdp.com/application/zalo-oa-management/message-zns`
Sửa mẫu đã có: `https://hub.cnvcdp.com/zns-template-builder/<template-guid>`

## Điều kiện tiên quyết

- Zalo OA đã kết nối và gói còn hạn (Zalo OA → Quản lý kết nối)
- **Credit > 0** — mẫu duyệt xong vẫn không gửi được tin nếu Credit bằng 0. Kiểm tra ở header.

## Quy trình 3 bước

**Bước 1 — Thông tin cơ bản**
- Tên mẫu ZBS (≤60 ký tự) — đặt theo mã kịch bản để đối chiếu plan, vd `PS1 - Tiep nhan yeu cau tu van tiec`
- Chọn OA
- Chọn loại ZBS: **ZBS Tuỳ chỉnh** cho tin thường; **ZBS Voucher** khi phát mã giảm giá; ZBS Xác thực / Đánh giá dịch vụ / Yêu cầu thanh toán theo đúng mục đích
- Chọn Cấp độ 1 / 2 / 3

**Bước 2 — Thiết kế mẫu tin**
- Tab **Image**: tải ảnh 16:9 <500KB. Sau khi tải hiện hộp thoại Cắt Ảnh — kéo thanh **Tỉ lệ thu phóng về 0.8** thì khung cắt vừa khít ảnh 16:9, giữ trọn khung hình; để mặc định 100% sẽ cắt mất ~27% mỗi cạnh
- Tiêu đề (≤65), Văn bản (tối đa 4 khối, mỗi khối ≤400), Bảng (tối đa 8 dòng), Nút thao tác (tối đa 3)
- Nút **Quan tâm OA** không cần URL — dùng khi chưa có link thật, đồng thời đẩy khách follow OA để sau này gửi tin UID rẻ hơn

**Bước 3 — Gửi duyệt**
- Cài đặt kỹ thuật cho từng tham số (bảng kiểu bên dưới)
- Nội dung mẫu: giá trị ví dụ thật, đúng định dạng
- Ghi chú cho kiểm duyệt: mô tả tin gửi khi nào, cho ai, vì sao; dán link bài minh chứng nếu có ưu đãi
- Tick điều khoản → **Gửi duyệt**

## Bảng kiểu tham số (Cài đặt kỹ thuật)

| # | Kiểu | Dùng cho |
|---|---|---|
| 1 | Tên khách hàng (30) | `customer_name` — tự động gán |
| 2 | Số điện thoại (15) | |
| 3 | Địa chỉ (200) | |
| 4 | **Mã số (30)** | mã đơn hàng, mã khách hàng, mã lịch hẹn, mã báo giá, mã giới thiệu |
| 5 | **Nhãn tùy chỉnh (30)** | loại tiệc, hạng thành viên, dịp, kỳ bản tin |
| 6 | Trạng thái giao dịch (30) | |
| 7 | Thông tin liên hệ (50) | |
| 8 | Giới tính / Danh xưng (5) | |
| 9 | Tên sản phẩm / Thương hiệu (200) | tên sản phẩm — **không** dùng cho tên doanh nghiệp khách hàng |
| 10 | **Số lượng / Số tiền (20)** | số điểm, số lượng khách |
| 11 | **Thời gian (20)** | định dạng mẫu `14:00:00 20/08/2026` |
| 12 | OTP (10) | |
| 13 | URL (200) | |
| 14 | Tiền tệ VNĐ (12) | |
| 15 | Ghi chú chuyển khoản (90) | |

## Chi phí tham khảo

ZBS Tuỳ chỉnh 350đ + hình ảnh 300đ + VAT → khoảng **715đ/tin qua SĐT**, **517đ/tin qua UID**. Tin UID rẻ hơn đáng kể nên ưu tiên đẩy khách quan tâm OA.

## Trạng thái và khả năng sửa

| Trạng thái | Sửa được? |
|---|---|
| Nháp | Có |
| **Đang duyệt** | **Không** — hệ thống khoá, không có nút Chỉnh sửa |
| Bị từ chối | Có — nút **Chỉnh sửa** ở khối báo lỗi |
| Đã duyệt | Có — sửa xong phải gửi duyệt lại |

Mẫu đang duyệt mà biết chắc sẽ rớt thì tạo mẫu mới đã chuẩn hoá, đừng chờ.

## Bẫy giao diện đã gặp

- **Trình tạo mẫu nặng, hay treo tab.** Thao tác chậm, chờ đủ giữa các bước, dùng "Lưu và thoát" để giữ nháp.
- **Click bằng toạ độ rất hay trượt** vì tỉ lệ ảnh chụp màn hình khác viewport CSS. Ưu tiên click theo ref từ cây accessibility.
- **Cửa sổ Chrome bị minimize** → `document.visibilityState === 'hidden'`, mọi click/gõ phím tổng hợp đều không tới được trang. Với trang cùng domain có thể lách bằng cách dispatch MouseEvent trực tiếp qua JS; với iframe khác domain (vd Haravan admin) thì không lách được, phải nhờ người dùng mở lại cửa sổ.
- **App là Angular**, không phải React. Ghi giá trị vào input bằng native setter rồi dispatch `input` + `change` là ăn. Dropdown OA là `ng-select`, mở bằng dispatch `mousedown` lên `.ng-select-container` rồi click `.ng-option`. Các ô Cài đặt kỹ thuật ở bước 3 là `<select>` thuần, set `value` theo số thứ tự trong bảng trên.
- **Bảng tham số ở bước 3 có thể hiển thị dữ liệu cũ** nếu vừa đổi nội dung ở bước 2. Bấm quay lại bước 2 rồi Tiếp tục lần nữa để làm mới danh sách tham số.
