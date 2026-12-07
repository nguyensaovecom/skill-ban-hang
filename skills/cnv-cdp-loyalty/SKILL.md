---
name: "cnv-cdp-loyalty"
description: "Hướng dẫn vận hành CNV CDP (hub.cnvcdp.com) và CNV Loyalty (app.cnvloyalty.com): dựng chiến dịch Automation, chọn trigger/phễu dữ liệu, cấu hình hành động, tạo mẫu tin ZBS/ZNS đúng Tag 1-2-3, thiết lập hạng thành viên, điểm thưởng, voucher, Dynamic Action, Data Hub, Segment. Dùng khi làm việc với hệ thống CNV cho khách hàng."
---

# CNV CDP & CNV Loyalty — Sổ tay vận hành

Hai hệ thống của CNV Holdings, dùng chung một hệ dữ liệu khách hàng:

| Hệ thống | URL | Vai trò |
|---|---|---|
| **CNV Loyalty HUB** | app.cnvloyalty.com | Hạng thành viên, điểm thưởng, ưu đãi/voucher, sản phẩm, đơn hàng, khách hàng, báo cáo |
| **CNV CDP** | hub.cnvcdp.com | Automation (chiến dịch tự động), Data Hub, Segment, Dynamic Action, Zalo OA, Gamification |

Tài liệu gốc: `huongdan.cnvloyalty.com` và `huongdan.cnvcdp.com`. **Mẹo đọc nhanh:** thêm `.md` vào cuối bất kỳ URL tài liệu nào để lấy bản Markdown; `huongdan.cnvcdp.com/llms.txt` và `huongdan.cnvloyalty.com/llms.txt` cho toàn bộ mục lục.

---

## 1. Automation — 9 loại chiến dịch

Chọn đúng loại quyết định việc chiến dịch có chạy đúng và tốn bao nhiêu token.

| Loại | Khi nào dùng | Ghi chú token |
|---|---|---|
| **Hàng loạt** | Gửi Banner/Popup Mini App cho toàn bộ khách, không cần điều kiện | **Miễn phí token** |
| **Thủ công** | Admin bấm kích hoạt theo dịp (Tết, Black Friday), chạy 1 lần rồi kết thúc | Tùy chỉnh cao |
| **Dữ liệu thêm mới** | Khách mới đăng ký, đơn hàng mới → chào mừng, cộng điểm | Phải chọn ≥1 trường bắt buộc |
| **Dữ liệu thay đổi** | Đổi trạng thái đơn, thăng hạng thành viên | Phải chọn ≥1 trường |
| **Thêm mới HOẶC thay đổi** | Gộp 2 case trên — dùng nhiều nhất cho luồng đơn hàng | Linh hoạt nhất |
| **Webhook Trigger** | Hệ thống ngoài (form, LP, CRM) gọi URL webhook → kích hoạt | Realtime, tích hợp API |
| **Định kỳ** | Sinh nhật, ưu đãi hạng cao hàng tháng | Chạy lặp theo lịch |
| **Sự kiện plugin** | Gamification, Topup, Affiliate, Haravan, Sapo | Rút ngắn logic setup |
| **Dynamic Hook** | Kích hoạt từ submit Dynamic Action / bấm button | Xử lý logic động, trả kết quả ngay |

## 2. Phễu dữ liệu (nguồn trigger)

- **Khách hàng tiềm năng (Lead)** — người quan tâm/nhắn tin/follow OA, chưa mua
- **Khách hàng** — đã có hồ sơ, dùng cho thăng hạng, RFM, win-back
- **Đơn hàng** — trigger theo trạng thái đơn (Hoàn thành, Đã thanh toán, Hủy)
- **Data Hub** — bảng dữ liệu tùy chỉnh do doanh nghiệp tự định nghĩa (booking, khảo sát, lịch hẹn…)

## 3. Hành động (Action) — 4 nhóm

**I. Tương tác khách hàng & Loyalty**
- Gửi thông báo: Push Notification · **ZBS Template** (Zalo duyệt) · **Tin Follow OA** (CNV tự tạo)
- Khách hàng: Thêm thẻ (tag) / Xoá thẻ
- Loyalty: Gửi ưu đãi · Ưu đãi đổi điểm · Cộng điểm thành viên · Điều chỉnh điểm · Điều chỉnh hạng · Thêm lượt chơi game · Home Popup/Banner

**II. Quản lý dữ liệu**
- Data Hub: thêm / cập nhật / xoá / tìm 1 bản ghi / tìm nhiều bản ghi (tối đa 100 dòng)
- Core Data: CRUD đơn hàng, khách hàng, sản phẩm trong CDP

**III. Logic & tích hợp**
- Trì hoãn (Delay) · Đếm (Count) · Tạm dừng · Kết thúc chiến dịch · Cài đặt giá trị biến · Vòng lặp
- HTTP Request (GET/POST/PUT/DELETE) · Mapping dữ liệu · Mã hóa (MD5…)

**IV. Đối tác ngoại vi** — Haravan, Sapo, Nhanh, iPOS, KiotViet, Misa AMIS: CRUD trực tiếp trên hệ đối tác

**Điều kiện sau hành động:** dùng để kiểm tra đúng/sai của bước trước rồi rẽ nhánh — đây là cách làm escalate (VD: sau 2h chưa có phản hồi → nhắc lần 2).

## 4. Mẫu tin Zalo — quy tắc sống còn

**ZNS đã ngừng từ 01/01/2026, thay bằng ZBS.** ZBS gửi được cả bằng **UID** và **SĐT**. Tin UID (Follow OA) định dạng cũ ngừng hoạt động từ 01/03/2026 — phải chuyển sang ZBS.

**3 Tag theo mục đích (chọn sai = bị từ chối duyệt):**

| Tag | Loại | Yêu cầu nội dung bắt buộc |
|---|---|---|
| **Tag 1 – Giao dịch** | Khẩn cấp, liên quan tài sản/quyền lợi | Tên KH **+ ≥1 tham số định danh** (mã đơn, mã hóa đơn, ngày mua). Không có tên KH → cần ≥3 tham số |
| **Tag 2 – CSKH** | Cập nhật, duy trì quan hệ, không khẩn cấp | Tên KH **+ ≥1 biến định danh/giao dịch** |
| **Tag 3 – Hậu mãi** | Quảng bá, upsell, cross-sell, khuyến mãi | Tên KH bắt buộc; nếu có KM phải ghi rõ **thể lệ + điều kiện + hạn dùng**; hotline nên là 1800/1900 |

Tag 3 gửi được cho khách **chưa** follow OA (vào Business Box).

**Các loại mẫu ZBS khi tạo mới:** Thư viện mẫu (có sẵn) · ZBS Tuỳ chỉnh (từ 350đ) · ZBS Xác thực (450đ) · ZBS Đánh giá dịch vụ (350đ) · ZBS Yêu cầu thanh toán (350đ) · ZBS Voucher (450đ).

**Quy trình tạo mẫu:** Zalo OA → Mẫu tin ZBS → Tạo mới → ① Thông tin cơ bản (tên mẫu, chọn OA, loại ZBS, cấp độ Tag) → ② Thiết kế mẫu tin → ③ Gửi duyệt. Có nút **Lưu và thoát** để giữ bản nháp. Zalo duyệt thường 1–2 ngày làm việc.

## 5. Gói dịch vụ, Token, Credit

- **Token** = số hành động đã chạy qua chiến dịch. Gói Enterprise 24tr/năm: 3.000.000 token/năm, giới hạn 30.000 token/24h, reset 0h00 hằng ngày.
- Hết token → mua thêm (12đ/token, gói 50k–1.2tr token). Hệ thống trừ token gói mặc định trước, token phát sinh không chịu giới hạn 24h của gói.
- **Credit** = tiền nạp vào tài khoản, dùng trả phí gửi tin cho Zalo (ZBS ~363–495đ/tin tùy UID/SĐT). **Credit = 0 thì không gửi được tin dù campaign đã bật.**
- **AI Credit** riêng, dùng cho tính năng AI của CDP.
- Kiểm tra: góc phải header hiển thị Credit / Token / AI Credit còn lại.

## 6. CNV Loyalty — cấu hình lõi

**Hạng thành viên** (Loyalty → Hạng thành viên): xét theo **điểm xét hạng**, không phải tiền trực tiếp. Muốn quy theo doanh thu thì đặt tỉ lệ quy đổi ở Điểm thưởng rồi tính ngược (VD 1 điểm/100.000đ → hạng 500 điểm ≈ 50 triệu chi tiêu). Mỗi hạng nhập được danh sách quyền lợi (gõ rồi Enter để thêm từng dòng), màu sắc, icon, ảnh thẻ. App **Reset hạng thành viên** cho phép tự động xét lại sau chu kỳ.

**Điểm thưởng** (Loyalty → Điểm thưởng): tên chương trình · cách tính (Số tiền chi tiêu) · tỉ lệ quy đổi 1 điểm · **hạng thành viên áp dụng (bắt buộc chọn, để trống sẽ báo lỗi "Hạng thành viên áp dụng không hợp lệ")** · sự kiện kích hoạt (Đơn hàng mới) · tick "Không bao giờ hết hạn" nếu là chương trình lõi.

**Khuyến mãi** (Loyalty → Khuyến mãi): 2 nhánh — *Tạo mã khuyến mãi* (voucher có mã) và *Tạo chương trình khuyến mãi* (giảm trực tiếp). Với mã: tên · loại mã (nhiều mã/1 mã) · kênh (Mobile App, Zalo Mini App, HUB, Web, Offline/POS) · số lần sử dụng · loại giảm (số tiền / phần trăm) · **nhập giá trị > 0 nếu không sẽ báo "Không tạo được với phần trăm là 0"** · áp dụng cho.

**Kết nối dữ liệu** (Cấu hình → Cổng kết nối dữ liệu): Haravan, KiotViet, Sapo, Nhanh, iPOS, GetFly, Pancake, Misa AMIS + import file Excel dữ liệu cũ.

## 7. Bẫy thường gặp khi thao tác

- Form Loyalty **reset khi đổi lựa chọn** — điền tên/giá trị SAU khi đã chọn xong loại và các dropdown.
- Ô số dùng định dạng có dấu phẩy (1,000). Muốn ghi đè: click → `ctrl+a` → `Delete` → gõ lại.
- Trình tạo mẫu ZBS nặng, dễ treo tab — thao tác chậm, ưu tiên `Lưu và thoát` sớm để giữ nháp.
- Campaign chỉ chọn được hành động gửi tin **khi đã có mẫu tin tồn tại** trong hệ thống. Không có mẫu → luồng dừng ở bước Action.
- Trạng thái gói OA (Quản lý kết nối) phải còn hạn; "Hết hạn" sẽ chặn gửi tin thật.

## 8. Trình tự triển khai khuyến nghị cho một dự án mới

1. Kết nối Zalo OA (OA phải đã xác thực doanh nghiệp) + xác thực SĐT doanh nghiệp trên CDP
2. Kết nối nguồn đơn hàng (Haravan/POS) → có dữ liệu khách & đơn
3. Cấu hình Loyalty: hạng → điểm thưởng → voucher
4. Tạo bộ mẫu tin ZBS theo từng kịch bản, gửi duyệt sớm (1–2 ngày)
5. Dựng campaign Automation ở trạng thái **nháp**, gắn mẫu tin sau khi duyệt
6. Test với 5 số nội bộ → người chịu trách nhiệm duyệt nội dung → mới bật thật
7. Theo dõi token/credit hằng tuần; đối soát số liệu với hệ bán hàng

## 9. Nguyên tắc thiết kế kịch bản tốt

- **Suppression**: khách đang có deal mở / đang được sale chăm → loại khỏi campaign nurture tự động (dùng tag để lọc).
- Mỗi kịch bản luôn kèm **hành động phụ**: gắn tag, cộng điểm, ghi Data Hub — để nuôi báo cáo RFM và đo ROAS về sau.
- Tin UID rẻ hơn ZBS gửi qua SĐT → ưu tiên UID cho nurture khối lượng lớn, để dành ZBS SĐT cho tin quan trọng (xác nhận, nhắc lịch).
- Đặt tên campaign theo mã kịch bản (PS1, AS3…) để đối chiếu với plan/tài liệu nội bộ.

