---
name: "growthops-deck-design"
description: "Hệ thiết kế deck NINA Ecom Center (bộ nhận diện 09/2026) và bộ tư duy, khuôn prompt Claude Design: dùng khi dựng deck NEC, viết prompt Claude Design, decode thiết kế, đóng gói asset slide."
---

# NEC DECK DESIGN – HỆ THIẾT KẾ DECK VÀ PROMPT CLAUDE DESIGN CỦA NINA ECOM CENTER

Phiên bản 1.4 · 10/11/2026 · Tách từ skill `growthops-partnership` v1.2, giữ nguyên số mục 13 và 14. Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center.

Dùng cùng skill `growthops-partnership`: nội dung, số liệu, case, giọng thương hiệu (mục 2), quy tắc viết trang, ngôn ngữ, thuật ngữ, tuân thủ (mục 12) nằm ở skill đó. Khi skill này nhắc "mục 2.x" hoặc "mục 12.x" là nói mục trong `growthops-partnership`.

Khi nào dùng: dựng deck NEC, viết prompt cho Claude Design, decode thiết kế, đóng gói asset slide.

Cập nhật: theo mục 17 của `growthops-partnership`; ghi nhật ký ở cả hai skill.

---

## 13. HỆ THIẾT KẾ DECK NEC – BỘ NHẬN DIỆN 09/2026

Nguồn chuẩn, theo thứ tự ưu tiên:

1. **NEC Brand Guideline 09/2026** (The Plan Z thực hiện): logo, màu, font, gradient, visual cue.
2. **Nina Ecom Center Presentation Template** (16 trang, nằm trong Guideline trang 50–63): nền, thẻ, bảng, dòng thời gian, phễu, trang kết.
3. **Credential T10.2026**, **Event Credentials 2026**, **Set Design & Production Credentials**: cách áp vào trang case và trang ảnh.
4. Deck NEC × Intrepid: **chỉ tham chiếu mạch nội dung và logic bố cục** (mục 12, kho bố cục 13.7). Không lấy màu, font, khối chữ N đồng đỏ.

Hệ cũ đã bỏ: đỏ `#E60012` và các tông đỏ đi kèm, font Be Vietnam Pro, khối chữ N 3D đồng đỏ, đầu trang có vòng tròn đỏ. Một số trang Credential còn dùng tiêu đề xanh đậm hoặc font hiển thị khác; khi dựng deck mới, **Guideline thắng** – trừ khi Sao yêu cầu bám thiết kế Credential, khi đó dùng mục 13.10.

### 13.1 Khung và lưới

- Khung 16:9, **1920 × 1080 px**. Nếu công cụ chỉ cho 1440 × 810, nhân mọi số đo với 0,75.
- Lề trái phải 96 px. Lưới 12 cột, khoảng cách cột 24 px.
- Vị trí theo trục dọc:
  - Logo y 48–100.
  - Nhãn mục y ≈ 150.
  - Tiêu đề y ≈ 180–320.
  - Nội dung y 340–970.
  - Nguồn y ≈ 990.
  - Chân trang y ≈ 1035.
- Bo góc: thẻ 24–32 px; viên thuốc tròn hẳn; ảnh 16–24 px.

### 13.2 Logo

File chính thức trong bộ `Full Logo (PNG)`: `Primary Logo`, `Secondary Logo`, `Brand mark`, `Brand mark & name`, mỗi loại có bản `Black`, `White`, `Orange`. Bản 3D kính cam lấy từ ảnh trong Template và Credential.

| Loại | Dùng khi | Cỡ tối thiểu số |
|---|---|---|
| Primary, chữ dưới, căn giữa | Bìa, trang kết, trang giữa | 85 px rộng |
| Secondary, chữ ngang bên phải | **Góc trên trái mọi slide nội dung** | 70 px rộng |
| Brand mark, chỉ chữ N | Chỗ chật, icon, dấu ấn chìm | 20 px |
| Brand mark & name | Ô vuông, ảnh đại diện | 62 px |
| Chữ N kính 3D cam | Bìa, trang chương, trang kết, key visual | — |

- Logo đơn sắc là mặc định. Logo cam chỉ để tạo điểm nhấn.
- Nền tối hoặc nền gradient cam dùng bản trắng. Nền sáng dùng bản đen. Bản cam chỉ đặt trên nền trắng hoặc nền đen.
- Vùng an toàn bốn phía = chiều rộng phần chân của Brand mark. Không chữ, ảnh, icon trong vùng này.
- Cấm: đổi màu ngoài 3 bản, đổi hình, đổi font chữ logo, thêm hiệu ứng, bỏ thành phần, đặt trên nền thiếu tương phản, vẽ lại chữ N, xoay, đổi vị trí dòng chữ.
- **Đồng thương hiệu:** logo NEC bên trái, đường chia dọc cao bằng logo, logo đối tác bên phải. Khoảng cách giữa hai logo = 2 × chiều rộng chân Brand mark. Chiều cao logo đối tác = chiều cao logo NEC, được lố tối đa 1/4 (Primary) hoặc 1/3 (Secondary) lên trên và xuống dưới. Logo đối tác chỉ dùng khi đối tác gửi file chính thức; nếu chưa có, ghi tên đối tác bằng chữ Roboto Bold.

### 13.3 Font – chỉ Roboto

Áp cho hướng Guideline. Hướng bám Credential dùng font theo mục 13.10.

| Vai trò, hệ số Guideline | Font và cỡ |
|---|---|
| Thông điệp chính, tiêu đề lớn (×4) | Roboto Bold 64–80 px; bìa và trang chương 96–160 px |
| Số nổi bật | Roboto Black 120–200 px, cam `#FF5400` |
| Số thứ tự 01 02 03 | Roboto Bold 48–64 px, cam |
| Tiêu đề phụ (×2) | Roboto Bold 32–40 px |
| Nhãn mục, tiêu đề khối (×1) | Roboto Bold 20–24 px, VIẾT HOA |
| Nội dung (×1) | Roboto Regular 20–24 px, giãn dòng 1,4 |
| Bảng | Roboto 16–18 px |
| Chú thích, nguồn | Roboto Regular 13–14 px, xám |
| Trang chương kiểu Credential | Roboto Light hoặc Thin cỡ rất lớn, trắng, tràn mép dưới trái (như "Our Services", "Event Portfolio") |

Nhấn một cụm từ trong tiêu đề bằng màu cam: *"One of Vietnam's **fastest-growing** creative ecosystems."*

### 13.4 Màu

| Tên | Mã | Vai trò |
|---|---|---|
| Vibrant Orange (Nina Original Orange) | `#FF5400` | Màu chủ đạo: số lớn, tiêu đề nhấn, nút, đường kẻ |
| Thang cam 9 bậc | `#FF5400` `#FF6E26` `#FF884D` `#FFA273` `#FFBB99` `#FFD4BF` `#FFE6D9` `#FFF1EA` `#FFF8F4` | Nền thẻ, phễu, bảng, tầng |
| Black | `#000000` | Chữ chính, nền tối |
| Gray (Silver Tech) | `#A8A8A8` | Đường kẻ, chữ phụ, thanh trung tính |
| White | `#FFFFFF` | Nền |
| Technology Blue, màu phụ | `#244E7A` | Điểm nhấn hiếm, chữ phụ trên nền sáng |
| Vivid Sky Blue (Blue Tech), màu phụ | `#289FE7` | Chủ yếu trong gradient |

- Tỷ lệ một slide: khoảng 60% trắng hoặc bạc, 25% cam, 10% đen, 5% xanh.
- Không dùng màu ngoài bảng.
- Gradient chỉ cho sản phẩm số: deck, web, mạng xã hội, màn LED. Ấn phẩm in dùng màu phẳng.

**Bốn nền chuẩn:**

| Mã | Tên | Mô tả | Dùng cho |
|---|---|---|---|
| N1 | Bạc kính gân dọc (Silver) | Nền trắng `#F7F8FA` có vân kính gân dọc mảnh; ánh cam nhạt góc trái, ánh xanh nhạt góc dưới phải | Slide số liệu, bảng, tài chính |
| N2 | Bright Gradient, nền chính | Cam `#FF5400` phía trên → hồng đào, bạc ở giữa → xanh `#289FE7` góc dưới trái | Bìa, trang chương, trang tuyên bố |
| N3 | Cam nhạt chuyển trắng | Cam góc trên trái → trắng góc dưới phải, có gân dọc mờ | Slide nội dung, kết luận, trang ảnh |
| N4 | Dark Gradient, nền phụ | Đen, ánh navy góc trên trái → cam cháy → `#FF5400` góc dưới phải | 1–2 slide tạo nhịp: quy trình, chương, trích dẫn |

Thêm **dải brand ngang**: gradient đỏ cam `#FF3B30` → cam `#FF8A4C` → xám tím → xanh `#3F95DB`, cao 100–200 px, đặt sát mép trên hoặc mép dưới (như trang thành tựu và trang đội ngũ trong Event Credentials). Mã màu dải này đo từ ảnh, chỉ dùng như hình trang trí.

### 13.5 Đầu trang và chân trang

- **Kiểu A**, cho slide hình, sơ đồ, câu chuyện:
  - Nền N3 hoặc N4.
  - Logo Secondary góc trên trái.
  - Tiêu đề đen (trắng trên N4), cụm nhấn cam.
  - Dấu ấn chữ N chìm hoặc ảnh tràn mép phải.
- **Kiểu B**, cho slide bảng, số, tài chính:
  - Nền N1.
  - Nhãn mục và tiêu đề màu cam `#FF5400`.
  - Đường kẻ mảnh 1 px xám `#A8A8A8` từ cuối nhãn mục kéo hết lề phải, như các trang Guideline.
- **Kiểu C – Tab chữ N**, cho trang mở một mảng dịch vụ hoặc một chương con:
  - Khối Brand mark cam liền với viên thuốc gradient cam chứa tiêu đề chữ trắng (như "Launching Event. Activation.", "Our Clients & Partners" trong Event Credentials).

Kiểu A và B dùng xen kẽ; kiểu C tối đa 1 lần mỗi chương.

Chân trang: dòng bảo mật bên trái (Roboto 14 px xám, theo 12.3) và số trang 2 chữ số bên phải (Roboto 18 px). Trên nền tối dùng chữ trắng 70%.

### 13.6 Thành phần chuẩn

Giữ số thứ tự 1–18 như bản cũ để kho bố cục 13.7 không đổi; mỗi thành phần đã đổi sang nhận diện mới. Từ 19 trở đi là thành phần mới rút từ Template và Credential.

1. **Ô số cam đặc:** nền `#FF5400` hoặc gradient cam, số trắng Roboto Black.
2. **Ô số kính:** thẻ kính trắng, viền cam 1,5 px, số cam.
3. **Thẻ kính trắng:** trắng 70% độ trong, làm mờ nền 24 px, viền trắng 1 px 60%, bóng `0 12 40 rgba(255,84,0,0.12)`, bo 28 px.
4. **Bảng cam:** hàng tiêu đề `#FFE6D9`, cột số thứ tự chữ cam Bold, ô trắng trong 50% trên nền N3, chỉ kẻ trắng 1 px, hàng tổng nền cam đặc chữ trắng, cột nhấn `#FFD4BF`.
5. **Nhãn viên thuốc:** viền cam 1,5 px hoặc nền gradient cam, chữ 16 px Bold.
6. **Danh sách đánh số 01 02 03:** Roboto Bold cam.
7. **Gạch nhấn cam:** 48 × 3 px, hoặc thanh gradient cam mảnh dưới tiêu đề cột (như "O2O Livestream" trong Credential).
8. **Dòng `→` ý nghĩa.**
9. **Thẻ kết luận:** thanh ngang toàn chiều rộng nội dung, nền `#FF5400`, chữ trắng Bold 24 px, bắt đầu bằng `→`.
10. **Dòng thời gian:** nút tròn cam đặc 96 px có chữ trắng, nối đường dọc cam 3 px (mốc thường: nút viền cam rỗng).
11. **Tháp tầng trong elip nét đứt:** tầng theo thang cam, đỉnh cam đậm nhất.
12. **Thác nước ngang:** cột cam là phần tăng, xám `#A8A8A8` là trung tính, cột tổng màu đen hoặc cam đậm.
13. **Cột chồng có bảng số dưới trục:** thang cam, tối đa 4 lớp.
14. **Sơ đồ mạng nút:** nút trung tâm là Brand mark cam, nút vệ tinh là viên thuốc kính.
15. **Ảnh bo góc có khối cam lệch:** ảnh bo 16 px, khối cam đặc lệch góc dưới phải (như trang video khách hàng trong Credential).
16. **Thanh nhãn ảnh:** dải kính tối 40% ở đáy ảnh, chữ trắng 2 dòng: tên dự án / loại hình.
17. **Cụm 4 khối kính:** 4 khối pha lê cam 3D hoặc 4 icon trắng trong tròn cam, mỗi khối kèm tiêu đề Bold VIẾT HOA và 3–4 dòng mô tả (như trang "1-Stop-Shop" trong Set Design Credentials).
18. **Chữ N kính 3D cam:** chỉ ở bìa, trang chương, trang kết. Đặt tràn mép phải, cắt khung.
19. **Thẻ tối → cam:** gradient đen → `#B33A00` → `#FF5400` từ trên xuống, chữ trắng, chứa ảnh bo 16 px; xếp 3 thẻ xen kẽ tối và cam (như "Project Strategy", trang 3 cơ sở).
20. **Viên thuốc tối phát sáng:** nền đen, viền phát sáng cam, chữ trắng Bold; nối đường kẻ cam mảnh có mũi tên và nhãn số ngày (như trang quy trình trong Template).
21. **Phễu cam:** 4–5 tầng hình thang theo thang cam, chữ trắng, chú thích bên phải có đường kẻ xám.
22. **Khung số lớn:** thẻ kính rộng, số Roboto Black cam rất lớn ở giữa, 2–4 gạch đầu dòng bên dưới.
23. **Dấu ấn chữ N chìm:** Brand mark phóng to, cam 6–10% độ đậm, đặt chìm sau nội dung, tràn mép.
24. **Visual cue "Lively Stream":** các lớp chữ N lồng nhau phát sáng cam, hoặc vòng tròn sáng cam mờ; chỉ dùng làm nền phụ cho trang tối.
25. **Tab chữ N:** Brand mark cam + viên thuốc gradient chứa tiêu đề, theo 13.5 kiểu C.
26. **Trang case kiểu Credential:** nửa trái nền N3 gồm ảnh lớn đóng khung trắng, tên dự án cỡ lớn, đoạn mô tả 2 dòng, 3 dòng ghi công `Creative & Art / Production / Location` (nhãn cam, giá trị đen); nửa phải là lưới 3–4 ảnh bo góc.
27. **Dải brand ngang:** theo 13.4.

### 13.7 Kho bố cục

Mã và tên dưới đây là để Claude Design tham chiếu, không xuất hiện trên slide. **Logic bố cục giữ nguyên như bản 1.0**; khi dựng, khoác thành phần ở 13.6 và nền ở 13.4.

**Bố cục chép từ deck Intrepid (L01–L23):**

| Mã | Bố cục | Nền gợi ý |
|---|---|---|
| L01 | Bìa: chữ lớn trái + chữ N kính 3D phải | N2 |
| L02 | Trang chương: số chương cam + tiêu đề trắng | N4 hoặc N2 |
| L03 | Hàng 4 ô số + 2 khối sơ đồ | N1 |
| L04 | Chuỗi hộp dọc + ô số bên | N3 |
| L05 | Bảng + 4 bước | N1 |
| L06 | Tháp tầng + thẻ cam kết | N3 |
| L07 | Ô số + hàng ảnh bằng chứng | N3 |
| L08 | Bảng có nhãn | N1 |
| L09 | Thác nước + 2 số nổi bật | N1 |
| L10 | Cột chồng + thẻ % | N1 |
| L11 | Bảng + dòng mốc + thanh kết | N1 |
| L12 | Bản đồ chiến lược + 4 thẻ | N3 |
| L13 | Trang case, dùng thành phần 26 | N3 |
| L14 | Lưới ảnh + ô số | N3 |
| L15 | Ảnh lớn khối lệch + 3 mục | N3 |
| L16 | Tháp hạng + ô cộng đồng + ảnh | N3 |
| L17 | Danh sách số + ô % | N1 |
| L18 | Phối cảnh + chương trình | N3 |
| L19 | 3 cột dịch vụ, dùng thành phần 19 | N1 |
| L20 | Công thức thẻ A + B + C | N1 |
| L21 | Dòng thời gian + bảng cam kết dịch vụ | N1 |
| L22 | Dòng thời gian + cổng, dùng thành phần 20 | N4 |
| L23 | Bước tiếp theo | N3 |

**Bố cục rút từ Credential (L24–L27):**

| Mã | Bố cục |
|---|---|
| L24 | Dải hạ tầng: 3 thẻ tối/cam chứa ảnh 3 cơ sở (thành phần 19), bỏ địa chỉ |
| L25 | Mặt bằng + phối cảnh Ecom Center |
| L26 | Cụm 4 khối kính (thành phần 17) |
| L27 | Ảnh đội ngũ toàn trang, đen trắng, dải brand ngang trên và dưới |

**Bố cục render thêm theo cùng phong cách (L28–L40):**

| Mã | Bố cục |
|---|---|
| L28 | Sơ đồ tổ chức |
| L29 | Ma trận vai trò bằng ký hiệu |
| L30 | Vòng quay |
| L31 | Cũ → Mới |
| L32 | Bậc thang hạng |
| L33 | 3 thẻ gói |
| L34 | Bản đồ tâm – vệ tinh đối tác (thành phần 14) |
| L35 | Làn quy trình |
| L36 | Đường dòng tiền chữ J |
| L37 | 6 thẻ quyết định |
| L38 | Kiến trúc tầng + lớp xuyên suốt |
| L39 | Cột tăng trưởng theo mốc |
| L40 | Thẻ mảng chuẩn |

**Bố cục mới từ Template và Credential 2026 (L41–L50):**

| Mã | Bố cục | Nguồn mẫu |
|---|---|---|
| L41 | Trang tuyên bố: 1–2 câu căn giữa, cụm nhấn cam, nền N3 | Template trang 2 |
| L42 | Mục lục: chữ lớn trái, cột 01–04 cam bên phải trên nền gradient | Template trang 3 |
| L43 | Trang chương tối: số cam + tiêu đề trắng + đoạn văn trái, ảnh sản phẩm phải | Template trang 4, 7 |
| L44 | Biểu đồ tròn hoặc vành + 2 đoạn văn + chú giải | Template trang 6 |
| L45 | Khung số lớn (thành phần 22) | Template trang 11 |
| L46 | Chữ lớn mờ nền + ảnh trung tâm + 2 thẻ kính hai bên | Template trang 10 |
| L47 | Trang chương kiểu Credential: chữ Light cực lớn tràn mép dưới + chữ N kính 3D | Event Credentials trang 8, 12 |
| L48 | Tường logo khách hàng theo ngành: thẻ gradient cam có nhãn ngành, logo trắng | Credential T10.2026 trang 4 |
| L49 | Dòng thành tựu theo năm: 4 cột năm cam nối mũi tên kép, dải brand trên dưới | Event Credentials trang 11 |
| L50 | Trang kết: chữ N kính 3D trên nền tối cam, "THANK YOU" + 3 viên thuốc liên hệ | Template trang 16 |

### 13.8 Hình ảnh

- Chỉ dùng 5 nguồn:
  - Credential T10.2026 (mã `CR-`);
  - Event Credentials 2026 (mã `EV-`);
  - Set Design & Production Credentials (mã `SD-`);
  - Presentation Template và Brand Guideline (mã `TP-`, `GL-`);
  - deck NEC × Intrepid (mã `I`) và ảnh NEC đã đăng trên kênh chính thức: website ninanguyen.com.vn, fanpage, TikTok, cộng đồng Zalo NEC.
- Ảnh Credential 08/2026 (mã `C` cũ) chỉ dùng khi bản mới không có, ví dụ Vincom Red Sale, Obagi, TheraBreath studio.
- Ảnh người mẫu trong Template và Guideline (đồng hồ, tai nghe, cô gái cầm túi) là ảnh minh họa của bộ nhận diện: chỉ dùng cho bìa hoặc trang chương, **không** dùng làm bằng chứng năng lực.
- Cấm ảnh kho, ảnh người do AI tạo, ảnh đối thủ.
- Thiếu ảnh thì đặt khung giữ chỗ: `ẢNH NEC: [mô tả] – nguồn gợi ý: [mã trang]`.
- **Cắt bỏ mọi dòng địa chỉ** dưới ảnh hạ tầng (Credential T10.2026 trang 3, 26, 35; Event Credentials trang 7). Không ghi địa điểm Ecom Center.
- Cắt chữ do thiết kế cũ đặt chồng lên ảnh, nếu khác ngôn ngữ deck.
- Logo đối tác chỉ dùng khi đối tác gửi file chính thức. Tường logo khách hàng (CR-04, EV-10) chỉ dùng các logo NEC đã công bố; được tách từng logo và dựng lại lưới theo 13.13 mục A, không thêm logo ngoài khối gốc.
- Mọi ảnh cắt từ file phải qua quy trình xử lý ở 13.13 mục A trước khi đặt lên slide.
- Tối đa 6 ảnh mỗi slide; trang lưới ảnh tối đa 12.

**Mã ảnh – Credential T10.2026 (số trang PDF)**

| Mã | Nội dung |
|---|---|
| CR-01 | Bìa "The Leading O2O Commerce Ecosystem", chữ N kính |
| CR-03 | 5 số năng lực + 4 ảnh cơ sở (bỏ địa chỉ) |
| CR-04, CR-05 | Tường logo 300+ thương hiệu theo 6 ngành |
| CR-06 | Cơ hội thị trường, 4 số |
| CR-07 | Bài toán thị trường: 6 "bẫy vận hành" |
| CR-08 | 6 sản phẩm NEC |
| CR-10 | Daily Livestream: 5 màn hình TRESemmé, L'Oréal, Maybelline, Pantene, 3CE |
| CR-11 | Mega Livestream: lưới 16 ảnh |
| CR-12 | Masan: 2 màn hình live + 2 ảnh studio |
| CR-14, CR-15 | TheraBreath: thiết kế gian hàng, studio, ROAS 8+ ROI 3+ |
| CR-17 | Vifon: video, lượt xem gấp 3 |
| CR-18 | Video khách hàng: Masan, Xiaomi, Cam Sành, Vifon |
| CR-20 | 300+ creators: Talent Booking, MCN, Affiliate |
| CR-21 | Ecom Center Day – The NEC Station: 4 ảnh + ảnh đám đông |
| CR-22 | Khách tham dự cầm điện thoại kết nối |
| CR-24, CR-25 | Học viện: lớp livestream, lễ trao chứng nhận |
| CR-26 | Khóa 5, cổng NINA Next Space (bỏ địa chỉ) |
| CR-28 | Lưới 12 ảnh sự kiện |
| CR-29 | Launching: Tinder, SC VivoCity, Swarovski |
| CR-30 | Show: Labella Stella, Velvet Vogue, Nous by Sun Life |
| CR-31 | Triển lãm: Fujifilm, Soleil Des Art, Neo Nirvana |
| CR-32 | Workshop: Sony Alpha, Production Design, Sun Life |
| CR-33 | Sự kiện cùng TikTok Shop: Siêu hội Creator, Tết Kết Nối, Creators Playground |
| CR-34 | 3 cam kết: 0đ CAPEX, 99% uptime, go-live |

**Mã ảnh – Event Credentials 2026**

| Mã | Nội dung |
|---|---|
| EV-05, EV-06 | Đội ngũ Nina Warriors, ảnh đen trắng |
| EV-07 | 3 cơ sở trong thẻ tối/cam (bỏ địa chỉ) |
| EV-10 | Tường logo khách hàng và đối tác |
| EV-11 | Thành tựu 2022–2025 |
| EV-13 | Launching & Activation: Tinder, SC VivoCity, Swarovski |
| EV-14, EV-15 | SC VivoCity 10 năm |
| EV-16, EV-17 | United Colors of Benetton, Crescent Mall |
| EV-18, EV-19 | Cotton On, Vincom Mega Mall Thảo Điền |
| EV-20, EV-21 | Apple iPhone 15 Tết, NINA Next Space |
| EV-22, EV-23 | Labella Stella, Park Hyatt Saigon |
| EV-24, EV-25 | Flair by Sun Life, Angsana Hồ Tràm |
| EV-27, EV-28 | Nous by Sun Life |
| EV-29, EV-30 | Celin Gala |
| EV-31, EV-32 | Velvet Vogue Night |
| EV-33 – EV-36 | Concert Hà Nhi, Vũ Cát Tường |
| EV-38, EV-39 | Ô Exhibition by L'Officiel |
| EV-40, EV-41 | CLO User Summit 2024 |
| EV-44 – EV-51 | Triển lãm: Neo Nirvana, Dragon Capital, Suối Tiên, Fujifilm |
| EV-52 | Workshop tổng hợp |
| EV-53, EV-54 | FORTEC Summit 2024 |
| EV-55, EV-56 | Workshop VPBank |
| EV-58 – EV-67 | Trang trí cửa hàng, TTTM: Swarovski, Hermès, Gucci, Mango, Banana Republic, MCM |
| EV-68 – EV-84 | Trang trí mùa lễ, nhà hàng, câu lạc bộ, nhà riêng |

**Mã ảnh – Set Design & Production Credentials**

| Mã | Nội dung |
|---|---|
| SD-02 | Giới thiệu set design và sản xuất video |
| SD-06 | 1-Stop-Shop: 4 năng lực (thành phần 17) |
| SD-09 – SD-46 | Photoshoot: Bvlgari, Dior, L'Officiel, Range Rover, Heritage Fashion |
| SD-47 – SD-51 | MV |
| SD-52 | Show Teen Models Vietnam 2024 |
| SD-53 | Video thương mại |

**Ảnh hợp ngành Nhà cửa & Đời sống, sản phẩm cồng kềnh** (theo số trang PDF):
- Set Design trang 44: Range Rover Velar trong studio.
- Event Credentials trang 64: Bad Habits – cửa hàng di động trên xe tải.
- Event Credentials trang 81–84: trang trí nội thất nhà riêng, villa dịp Tết.
- Event Credentials trang 58–62: window display Hermès, Gucci, Mango, Banana Republic.
- Credential T10.2026 trang 4: khối logo "Công nghệ & Điện tử" (Nguyễn Kim, Điện máy Xanh, Toshiba, Panasonic, Samsung, Sony…) – dùng nguyên khối.

**Ảnh hợp ngành FMCG:** Credential T10.2026 trang 12 – studio Masan dựng như gian bếp; trang 17 – video Vifon; trang 4 – khối logo "FMCG & Hàng tiêu dùng" (Masan, Mondelez, Acecook, Vifon, Orion, Nestlé) và "Mẹ & Bé".

**Tasco:** Sao cho biết NEC đã livestream cho Tasco – hồ sơ hiện chưa có ảnh, số liệu; hỏi Sao trước khi dùng.

**Mã ảnh – Template và Guideline**

| Mã | Nội dung |
|---|---|
| TP-01 | Bìa chữ N kính 3D trên N2 |
| TP-09 | Phối cảnh nội thất Ecom Center, màn hình quảng cáo chữ N |
| TP-10 | Bàn tay cầm chữ N kính – trang tuyên bố |
| TP-16 | Trang kết chữ N kính trên nền tối cam |
| GL-15 | Chữ N kính 3D đứng, nền trắng |
| GL-33 | Logo 3D phát sáng tại sảnh Ecom Center (không ghi địa điểm) |

**Mã ảnh – deck Intrepid, vẫn dùng:** I08 4 ảnh năng lực · I15–I17 case · I18 lưới livestream nhãn hàng làm đẹp · I19 sự kiện · I20 nội dung người dùng tạo, lớp học · I22 phối cảnh Ecom Center.

### 13.9 Icon

- Nét đơn 2 px, đầu nét bo tròn, lưới 24 px. Đơn sắc: cam trên nền trắng, hoặc trắng trên nền cam hay nền tối.
- Không chữ trong icon. Không emoji. Không 3D (trừ khối kính ở thành phần 17).
- Ba cách đặt icon:
  - icon trần 32–40 px;
  - icon trong vòng tròn cam 56–64 px;
  - icon trong cụm 4 khối kính.

### 13.10 Hướng Credential T10.2026 – bố cục art, đường dẫn ánh nhìn

Dùng khi Sao yêu cầu "bám thiết kế Credential". Lần đầu áp dụng: deck đề xuất Wilmar CLV và Nestlé Việt Nam, 11/2026.

**Font thật của Credential T10.2026** (kiểm bằng pdffonts): tiêu đề **SVN-Outer Sans** (chữ rộng); thân bài Inter, Roboto. Không có SVN-Outer Sans thì tiêu đề dùng **Unbounded SemiBold**; thân bài Roboto.

**Màu đo từ Credential:**

| Vai trò | Mã |
|---|---|
| Tiêu đề | Xanh `#004E9C` |
| Thẻ, dải cam | Gradient `#FC3630 → #FF8A48` |
| Đuôi dải, góc nền chương | Xanh `#4E96D2` |
| Nền | Bạc `#F5F7FB` có gân dọc |
| Khối lót sau ảnh, thẻ | Xám `#EAEAEA` |
| Góc cong | `#FC7242` |

**Năm luật dẫn ánh nhìn:**

1. Mỗi slide có **một đường dẫn chính** – dải cam chảy, vòng cung, góc cong hoặc nét mảnh – đi từ logo, tiêu đề tới số hoặc câu kết luận.
2. Khối nội dung **xếp lệch nhịp dọc theo đường dẫn**, không xếp lưới đều; chừa ≥ 30% khoảng trống.
3. **Điểm nút** trên đường (chấm cam 14 px, vòng sáng 36 px) là chỗ đặt số lớn, mốc thời gian, nút hành động.
4. **Highlight đường nét:** nét sáng trắng 2 px chạy trên mép dải ở chỗ đi qua tiêu đề hoặc số lớn.
5. Mỗi slide được **một phần tử tràn mép**, không hơn.

**Bảy nền mẫu FM-00…FM-06** (đã dựng file trong bộ asset Wilmar–Nestlé):

| Mã | Nền | Dùng cho |
|---|---|---|
| FM-00 | Bìa Credential đã xóa chữ: gradient cam – xanh + chữ N kính 3D; không lật ngang | Bìa, 1 trang chương, trang kết |
| FM-01 | Bạc + dải cam chữ S từ trên phải xuống dưới trái | Câu chuyện, insight |
| FM-02 | Bạc + góc cong cam trên phải và dưới trái, nối nét đứt | Danh sách, thẻ |
| FM-03 | Bạc + vòng tròn gradient mở có điểm nút | Vòng tăng trưởng, kiến trúc giải pháp |
| FM-04 | Bạc + sóng mảnh ở đáy | Số liệu, bảng |
| FM-05 | Bạc + hai dải dọc lệch giữa | So sánh, ba phương án |
| FM-06 | Bạc + dải sóng ngang giữa slide | Dòng thời gian, lịch nội dung |

**Thành phần rút từ Credential:** thẻ cam gradient số lớn (CR-07) · thẻ cam xếp tầng trên khối xám (CR-34) · ảnh đặt lệch trên khối xám lót (CR-21) · nhãn viên cam dưới ảnh (CR-03) · góc cong cam chứa logo trắng (CR-21, CR-24) · nét dọc mảnh cạnh chú thích (CR-12) · dải gradient đáy chứa số năng lực (CR-04).

Trong hướng này, logo NEC đặt **góc trên phải** như Credential (bản Black trên nền sáng, bản White trên góc cong cam); logo đối tác góc trên trái, chỉ ở các slide nói về đối tác.

### 13.11 Bộ 3 file nguồn chuẩn và cách rút asset

Sao chốt 10/11/2026: mọi deck NEC bám 100% ba file sau. Khi Sao gửi kèm, đọc cả ba trước khi viết prompt.

| File | Tên file thường gặp | Dùng để |
|---|---|---|
| Brand Guideline | `NEC_Brand_Guideline_20260922.pdf` (76 trang, 24 MB) | Chuẩn cao nhất: logo, màu, font, gradient, visual cue (trang 12–36); Template nằm ở trang 50–66 |
| Presentation Template | `Nina_Ecom_Center_Presentation_Template.pptx` (16 trang, 87 MB, có 2 GIF động lớn) | Nền, thẻ, bảng, dòng thời gian, trang kết; nguồn file logo và nền gốc |
| Hồ sơ năng lực | `VIE_NINA_ECOM_CENTER_CREDENTIAL_T10.2026` (35 trang) | Slide giới thiệu NEC, ảnh thật, số năng lực |

**Mã asset rút từ Template (`ppt/media`)**, dùng cố định cho mọi bộ asset:

| Mã | File media | Nội dung |
|---|---|---|
| LG-01 | image38.png | Secondary logo Black |
| LG-02 | image16.png hoặc image31.png | Secondary logo White |
| LG-03 | image29.png | Primary logo Orange |
| LG-04 | image39.png | Chữ N kính 3D cam, nền trong |
| LG-05 | image10.png | Dấu ấn chữ N chìm |
| BG-N1 | image17.png | Bạc kính gân dọc |
| BG-N1b | image2.png, image13.jpg | Bạc ánh xanh |
| BG-N1c | image41.png | Bạc gân xanh |
| BG-N2 | image9.png | Bright Gradient |
| BG-N3 | image3.png | Cam nhạt chuyển trắng |
| BG-N4 | image42.png | Dark Gradient |
| BG-N4b | image8.png | Nền tối có chữ N |
| BG-VC1 | image20.png, image14.png | Sóng kính gân |
| BG-VC2 | image15.png | Vòng sáng cam Lively Stream |
| BG-VC3 | image44.png | Vòng tròn cam |
| TP-09a, TP-09b | image24.jpg, image40.png | Màn hình chữ N; phối cảnh Ecom Center |
| TP-10 | image37.png | Bàn tay cầm chữ N, chữ GROWTH |

**Slide giới thiệu NEC lấy từ Credential T10.2026:** trang 3 (định vị, 5 số, 4 cơ sở – bỏ địa chỉ), trang 4–5 (tường logo – cắt bỏ dải số ở đáy vì ghi 6,000 M²), trang 8 (6 sản phẩm), trang 10–11 (daily livestream, Mega Livestream), trang 24–25 (Academy). Trang 25–26 ghi tên cơ quan cũ và có logo TIMC: chỉ lấy ảnh, làm mờ logo, không chép chữ.

**Cách rút nhanh:** giải nén pptx lấy `ppt/media`; đổi pptx sang PDF bằng LibreOffice rồi render 1920 px làm trang tham chiếu TP-01…TP-16; `pdfimages -j -p` lấy ảnh gốc từ Credential; render trang Credential ở 96 dpi, trang Guideline ở 192 dpi để ra 1920 px; tách nền ảnh diễn giả bằng rembg (isnet-general-use), giữ vùng liền lớn nhất để bỏ đốm nhiễu.

**Cấu trúc bộ asset chuẩn gửi Claude Design:** `00_PROMPT_CLAUDE_DESIGN.md` · `00_DANH_MUC_ASSET.png` (bảng ảnh thu nhỏ có mã) · `01_Logo_NEC` · `02_Nen_Background` · `03_Speakers` · `04_Anh_NEC_Credential` · `05_Anh_[chủ đề]` · `06_Trang_mau_tham_chieu/{Template,Credential,Guideline}`.

### 13.12 Deck đào tạo, hội thảo cùng cơ quan nhà nước

Lần đầu áp dụng: Chuyên đề 2 "Kỹ năng livestream bán hàng chuyên nghiệp", hội thảo Vĩnh Long 13/11/2026.

- **Tên cơ quan:** ghi đúng nguyên văn Sao đưa, từng chữ, VIẾT HOA Roboto Bold. Không tự sửa theo văn bản cũ; nếu văn bản kế hoạch ghi khác thì hỏi Sao.
- **Logo cơ quan:** chỉ dùng khi cơ quan gửi file chính thức. Hiện không dùng logo TIMC (đang kiện toàn bộ máy). Ảnh có logo, con dấu cơ quan phải làm mờ hoặc cắt.
- **Cụm đồng thương hiệu:** cơ quan nhà nước đứng trước (bên trái) theo lễ tân hội nghị → đường chia dọc → logo NEC. Đây là ngoại lệ của quy tắc NEC bên trái ở 13.2.
- **Bìa:** tên hội thảo nguyên văn theo kế hoạch, số chuyên đề, tiêu đề chuyên đề, ngày giờ, nơi tổ chức, cụm diễn giả tách nền.
- **Slide 2–3:** chương trình cả ngày làm nổi chuyên đề của NEC; lộ trình theo phút khớp đúng khung giờ trong kế hoạch.
- **Giới thiệu NEC 5–6 phút** từ Credential; không nêu tên cơ quan cấp chứng nhận khi tên đang thay đổi.
- **Chữ to cho hội trường:** nội dung ≥ 24 px, bảng ≥ 20 px.
- **Chân trang:** tên chuyên đề · địa phương, ngày – không ghi Confidential.
- **Deck dài 40+ trang:** nền N4 được dùng 3 lần (2 trang chương + trang kết).
- **Số liệu thị trường từ đối tác nội dung** (ví dụ TVH Media): kiểm nguồn gốc trước khi đưa lên slide; không trộn số tuyệt đối của nguồn này với tỷ lệ tăng của nguồn khác.
- **Ví dụ minh họa** đổi theo địa phương (sản phẩm OCOP, đặc sản), không lấy ví dụ tỉnh khác làm ví dụ chính.
- **Tuân thủ:** deck kỹ năng có một trang nhắc quy định, dẫn về chuyên đề pháp luật của cơ quan; có nhà tài trợ ngành dinh dưỡng thì nhắc sản phẩm dinh dưỡng cho trẻ dưới 24 tháng không được quảng cáo.
- **Thành phần mới:** 28 – Thẻ diễn giả: ảnh tách nền trên vòng tròn gradient cam nhạt hoặc thẻ kính, tên Roboto Bold 28 px, chức danh 18 px, chân ảnh thẳng hàng. 29 – Khung điện thoại dọc bo 40 px, viền đen 12 px, chứa ảnh màn hình livestream thật (CR-10).
- **File mẫu "Quản trị và phát triển livestream chuyên nghiệp"** (tông tím, 27 trang): chỉ lấy ảnh chụp và ý nội dung. Mã LS-01…LS-15 là ảnh studio, ekip, set live thật; LS-M1…LS-M8 là ảnh minh họa (micro, sóng âm, cảm xúc), chỉ dùng cỡ nhỏ. Bỏ màu tím và minh họa 3D tím.

### 13.13 Chuẩn chất lượng thiết kế – xử lý ảnh, vừa khung, mạch liền

Áp cho mọi deck và mọi prompt Claude Design từ 10/11/2026. Mục A, B, C do Sao yêu cầu; mục D là chuẩn bổ sung Sao đã duyệt.

**A. Ảnh cắt từ file: tách nền và diễn họa lại bố cục**

Không dán nguyên ảnh cắt còn viền trắng, nền thừa, khung cũ, bóng cũ, chữ cũ hay nhãn của thiết kế gốc.

1. **Cắt sát chủ thể**, bỏ viền trắng và vùng nền thừa (tự động cắt viền đồng màu, rồi soát bằng mắt).
2. **Tách nền thành PNG nền trong** khi chủ thể là người, sản phẩm, thiết bị, màn hình điện thoại, logo, hoặc khi ảnh nằm trên nền trắng, nền màu, khung của thiết kế cũ.
3. **Diễn họa lại bố cục bằng thành phần NEC:** đặt chủ thể đã tách lên nền N1–N4, thêm khối lót bo góc, bóng đổ mềm cam nhạt, viền sáng cam mảnh, hoặc vòng tròn gradient phía sau; không để chủ thể trơ trọi trên nền trắng.
4. **Ảnh không gian** (studio, sự kiện, lớp học) giữ nền thật nhưng cắt lại đúng tỷ lệ khung đặt (16:9, 4:3, 4:5, 1:1, 3:4), lấy chủ thể theo quy tắc một phần ba; không méo, không kéo giãn.
5. **Trang gốc có nhiều ảnh dàn sẵn:** không chụp cả trang; tách từng ảnh rồi dựng lưới mới theo lưới NEC.
6. **Ảnh chụp màn hình điện thoại:** cắt bỏ thanh trạng thái và thanh điều hướng, đặt vào khung điện thoại (thành phần 29).
7. **Tường logo:** tách từng logo, đặt lại lưới đều, cân chiều cao quang học, cùng một màu (trắng trên thẻ cam hoặc đen trên nền sáng).
8. **Độ phân giải:** không phóng ảnh quá 150% kích thước gốc; ảnh nhỏ thì dùng cỡ nhỏ, ghép lưới, hoặc đặt trong khung điện thoại, thẻ nhỏ.
9. **Khi Claude chuẩn bị bộ asset:** tự cắt viền, tách nền trước (rembg isnet-general-use, giữ vùng liền lớn nhất); đặt hậu tố `_cutout.png` cho ảnh đã tách nền, `_crop.jpg` cho ảnh đã cắt lại; bảng danh mục asset đánh dấu ảnh độ phân giải thấp. Prompt ghi rõ ảnh nào đã tách nền sẵn, ảnh nào Claude Design phải tự tách và diễn họa lại.

**B. Bố cục và chữ vừa khung, không chừa khoảng trống thừa**

1. Khối nội dung lấp ít nhất 85% vùng nội dung (y 340–970) và chạm đủ hai lề 96 px. Không để vùng trống lớn hơn 120 px nếu không có chủ đích.
2. Khoảng trống chỉ được phép khi có chủ đích: trang tuyên bố, trang chương, khoảng thở quanh số lớn, chỗ cho đường sáng hay hình chìm chạy qua.
3. **Cân chữ theo khung:** chữ ít thì tăng cỡ, tăng kích thước thẻ, thêm icon hay ảnh, hoặc đổi sang bố cục số lớn; chữ nhiều thì rút ý hoặc tách slide, không ép cỡ chữ dưới mức tối thiểu.
4. Thẻ cùng hàng cao bằng nhau; chiều cao thẻ ôm nội dung, padding 32–40 px; không để thẻ trống nửa dưới.
5. Mọi khối bám lưới 12 cột; không có khối lơ lửng lệch lưới; khoảng cách giữa các khối dùng bội số 8 px.
6. Tiêu đề hai dòng cân độ dài; không để một chữ mồ côi ở dòng cuối; không tách cụm từ dính nghĩa hoặc số với đơn vị ("1.000 follower", "Vĩnh Long", "19h – 21h").
7. Slide có ảnh: ảnh chiếm 40–60% diện tích để cân trọng lượng với chữ.

**C. Phong cách mềm mại, các slide nối với nhau bằng bố cục chìm và đường sáng**

1. **Đường sáng:** nét gradient cam `#FF5400` → trắng, dày 2–4 px, phát sáng mờ 12–24 px. Đường đi ra ở mép phải slide trước cùng tọa độ y với đường đi vào ở mép trái slide sau, để khi chuyển slide mạch nhìn liền.
2. **Điểm nút** trên đường sáng (chấm cam 14 px, vòng sáng 36 px) là chỗ đặt số lớn, mốc thời gian, icon, câu kết luận.
3. **Bố cục chìm theo chương:** mỗi chương một motif chìm lặp ở mọi slide trong chương, cùng một họ hình. Ví dụ: chữ N chìm 6–10%; sóng kính gân BG-VC1; vòng sáng Lively Stream BG-VC2; số chương cực lớn mờ 5–8%.
4. Trang chương là nơi đường sáng khởi phát; slide cuối chương cho đường sáng hội tụ vào thẻ kết luận.
5. **Hình khối mềm:** bo 24–32 px, góc cong lớn, dải cong chữ S, vòng cung; tránh khối vuông cạnh sắc và đường kẻ chia cứng. Thay đường kẻ chia bằng khoảng cách hoặc gradient mờ.
6. Bóng đổ mềm màu cam nhạt; không dùng bóng đen gắt; lớp kính làm mờ nền 24 px.
7. Nếu xuất bản trình chiếu: chuyển cảnh mượt 300–500 ms, đường sáng vẽ dần theo hướng đọc.

**D. Chuẩn bổ sung**

1. **Quy tắc 3 giây:** mỗi slide có đúng một điểm nhìn đầu tiên (tiêu đề hoặc số lớn), một tầng nội dung, một tầng kết luận; người xem nắm thông điệp trong 3 giây.
2. **Cỡ chữ theo nơi trình chiếu:** họp đối tác ≥ 20 px; hội trường ≥ 24 px; màn LED, sân khấu xa ≥ 28 px. Độ tương phản chữ với nền tối thiểu 4,5 : 1.
3. **Chữ trên ảnh hoặc gradient:** luôn có lớp phủ gradient tối hoặc thẻ kính; không đặt chữ mảnh lên vùng bạc giữa nền N2 hay lên ảnh nhiều chi tiết.
4. **Số liệu kể chuyện:** số lớn + đơn vị nhỏ hơn + một dòng ngữ cảnh + nguồn; tối đa 4 số lớn mỗi slide; các số cùng hàng thẳng chân chữ.
5. **Nhất quán trong cả deck:** cùng loại nội dung luôn dùng cùng một thành phần (mọi checklist một kiểu ô đánh dấu, mọi câu mẫu một kiểu thẻ trích dẫn, mọi trang chương một cấu trúc).
6. **Tiết chế nhấn mạnh:** mỗi slide tối đa 2 cách nhấn (màu cam, độ đậm hoặc cỡ chữ); không dồn gạch chân, nghiêng, đậm cùng lúc.
7. **Ảnh người:** ánh mắt hoặc hướng cơ thể quay vào nội dung; không cắt ngang khớp cổ, khuỷu tay, đầu gối; các thẻ diễn giả cùng tỷ lệ đầu – vai và cùng đường chân ảnh.
8. **Duyệt mẫu trước khi dựng hết:** Claude Design dựng 3 slide mẫu trước (bìa, một trang chương, một slide nội dung dày nhất), dừng lại cho Sao duyệt phong cách rồi mới dựng toàn bộ.
9. **Tự soát bằng ảnh xuất:** xuất ảnh từng slide và soát 7 lỗi: tràn chữ, khoảng trống thừa, ảnh còn viền trắng hoặc nền cũ, ảnh vỡ, lệch lưới, chữ mồ côi, tương phản thấp; sửa xong mới giao, ghi kết quả soát ở trang phụ lục.

---

## 14. BỘ TƯ DUY VIẾT PROMPT CHO CLAUDE DESIGN

### 14.1 Mười nguyên tắc viết prompt chuẩn

1. **Vai trò và mục tiêu rõ:** ai dựng, cho ai xem, để ra quyết định gì.
2. **Một nguồn sự thật cho nội dung**, như file Word hoặc kịch bản slide. Cấm thêm số ngoài nguồn.
3. **Thông số thiết kế bằng số đo chính xác:** mã màu, cỡ chữ, tọa độ lưới. Không viết "đẹp, hiện đại".
4. **Thư viện thành phần và kho bố cục có mã**, để mỗi slide chỉ cần gọi mã.
5. **Kịch bản từng slide theo một khuôn**, gồm 9 mục:
   - Nhãn mục
   - Đầu trang A hoặc B
   - Bố cục
   - Thông điệp
   - Nội dung
   - Hình
   - Icon
   - Số liệu và nhãn
   - Kết luận
6. **Ràng buộc đo được:** số từ tối đa, số ảnh tối đa, số dòng tiêu đề.
7. **Quy tắc ảnh có phương án dự phòng**, là khung giữ chỗ. Không để Claude Design tự tìm ảnh ngoài nguồn.
8. **Quy tắc ngôn ngữ tuyệt đối** cùng bảng thuật ngữ.
9. **Quy trình làm việc theo bước:** đọc mẫu → dựng thành phần → cắt ảnh → dựng slide → tự kiểm tra.
10. **Danh sách kiểm tra cuối** và yêu cầu trang phụ lục: mã ảnh đã dùng, khung giữ chỗ, thuật ngữ đã tự chuyển ngữ.
11. **Chuẩn chất lượng 13.13 dán nguyên vào prompt:** xử lý ảnh cắt, vừa khung, đường sáng và bố cục chìm theo chương, quy tắc 3 giây. Kịch bản từng slide ghi rõ motif chìm và điểm vào, điểm ra của đường sáng.
12. **Duyệt mẫu trước:** yêu cầu Claude Design dựng 3 slide mẫu và dừng chờ duyệt trước khi dựng toàn bộ.

### 14.2 Khuôn prompt tiếng Việt

Điền các phần trong ngoặc vuông.

```
# PROMPT CHO CLAUDE DESIGN – [TÊN DECK]

## 0. TÀI LIỆU ĐÍNH KÈM
1. [File nội dung] – nguồn nội dung duy nhất.
2. NEC_Brand_Guideline_20260922.pdf – chuẩn nhận diện cao nhất: logo, màu, font, gradient.
3. Nina_Ecom_Center_Presentation_Template.pdf – mẫu trình chiếu chính thức: nền, thẻ, bảng, dòng thời gian, trang kết.
4. Credential T10.2026 · Event Credentials 2026 · Set Design & Production Credentials (PDF) – ảnh thật, cách dựng trang case.
5. Full_Logo_PNG.zip – logo chính thức: Primary, Secondary, Brand mark, Brand mark & name; bản Black, White, Orange.
6. [Deck NEC x Intrepid (PDF) – chỉ tham chiếu mạch nội dung và bố cục, KHÔNG lấy màu, font, khối chữ N đồng đỏ.]
7. [Thư mục ảnh từ kênh NEC, nếu có] · [Logo chính thức của đối tác, nếu có].

## 1. VAI TRÒ VÀ MỤC TIÊU
Bạn là Giám đốc sáng tạo trình bày của NINA Ecom Center. Dựng deck [mục đích] cho [đối tượng: vai trò, cấp quyết định].
Mục tiêu: [quyết định mong muốn sau buổi trình].
16:9, 1920×1080 px. [Số] trang. Ngôn ngữ: [100% tiếng Việt | 100% tiếng Anh].

## 2. HỆ THIẾT KẾ – BỘ NHẬN DIỆN NEC 09/2026
Bỏ hoàn toàn hệ cũ: đỏ #E60012, font Unbounded / Be Vietnam Pro, khối chữ N đồng đỏ, vòng tròn đỏ đầu trang.
[Dán nguyên mục 13.1–13.6 của skill: khung lưới, logo, font Roboto, màu và 4 nền N1–N4, đầu trang A/B/C, thành phần 1–27.]
Chân trang: "NINA Ecom Center × [Đối tác] · [Confidential | Nội bộ – mật]" + số trang.
[Nếu có đối tác: cụm đồng thương hiệu ở bìa theo 13.2.]

## 3. HÌNH ẢNH
[Dán mục 13.8, kèm bảng mã ảnh cần dùng: CR-, EV-, SD-, TP-, GL-, I.]
[Dán 13.13 mục A: ảnh nào đã tách nền sẵn (_cutout), ảnh nào Claude Design phải tự tách nền và diễn họa lại bố cục.]

## 3B. CHUẨN CHẤT LƯỢNG THIẾT KẾ
[Dán 13.13 mục B, C, D. Kèm bảng motif chìm theo chương và quy ước đường sáng: điểm ra mép phải – điểm vào mép trái cùng tọa độ y.]

## 4. ICON
[Dán mục 13.9, kèm danh mục icon theo ý tưởng của deck.]

## 5. NGÔN NGỮ
[Bản Việt: quy tắc 12.4 bản 1.3 – tiếng Việt viết đầy đủ, đúng chuyên môn, không viết cụt khó hiểu; thuật ngữ chuyên ngành tiếng Anh dùng thẳng; tuyệt đối không viết tiếng Việt rồi mở ngoặc tiếng Anh hoặc ngược lại; thuật ngữ khán giả có thể chưa quen thì giải nghĩa bằng câu tiếng Việt riêng. Kèm danh sách thuật ngữ dùng thẳng của deck, ví dụ đúng và ví dụ sai.]
[Bản Anh: quy tắc 100% tiếng Anh + bảng thuật ngữ cột phải.]
Giọng: Leading – Connected – Innovation – All in one (mục 2.1).
Không chèn ngôn ngữ khác trong ngoặc. Số có nguồn hoặc nhãn "Giả định" / "Illustrative".

## 6. KHO BỐ CỤC VÀ NHỊP NỀN
[Dán mục 13.7.]
[Bảng nhịp: trang – nền N1/N2/N3/N4 – bố cục Lxx. Không 2 slide liền nhau cùng nền; N4 tối đa 1–2 trang.]

## 7. KỊCH BẢN TỪNG SLIDE
[Lặp cho từng slide:]
**SLIDE n · [TÊN]**
| Nhãn mục | … | Đầu | A/B/C | Nền | N1–N4 | Bố cục | Lxx |
| Thông điệp | [câu hành động ≤ 18 từ, 1 cụm nhấn cam] |
- Nội dung: [ý chính, số liệu kèm nguồn]
- Thành phần: [số thành phần ở 13.6]
- Hình: [mã ảnh] · Icon: [mô tả] · Nhãn: [Giả định / nguồn]
- Kết luận: → [câu kết]

## 8. QUY TRÌNH
Đọc Guideline và Template → dựng trang mẫu chủ: 4 nền, logo, chân trang, motif chìm từng chương, đường sáng → dựng thư viện thành phần → cắt ảnh theo mã, bỏ địa chỉ, tách nền và diễn họa lại bố cục → **dựng 3 slide mẫu (bìa, trang chương, slide nội dung dày nhất) và dừng chờ duyệt** → dựng toàn bộ theo thứ tự → xuất ảnh từng slide tự soát 7 lỗi → sửa → giao.

## 9. KIỂM TRA CUỐI
Chỉ Roboto, chỉ màu 13.4, không còn đỏ #E60012 · logo đúng bản màu theo nền, đúng vùng an toàn · đầu trang A/B xen kẽ · không 3 slide liền cùng bố cục, không 2 slide liền cùng nền · chữ N kính 3D chỉ ở bìa, chương, kết · ảnh đúng nguồn, không địa chỉ · ngôn ngữ 100% đúng bản · số khớp nguồn · mỗi slide ≤ 60 từ ngoài bảng, có kết luận · không ảnh nào còn viền trắng, nền cũ, chữ cũ · nội dung lấp ≥ 85% vùng nội dung, không khoảng trống thừa, thẻ cùng hàng cao bằng nhau · đường sáng nối liền giữa các slide, motif chìm đúng chương · không chữ mồ côi, tương phản ≥ 4,5 : 1.
Trang phụ lục: mã ảnh theo slide, khung giữ chỗ cần thay, thuật ngữ đã tự chuyển ngữ, kết quả tự soát 7 lỗi.
```

### 14.3 Khuôn prompt tiếng Anh

Dùng cho deck gửi đối tác quốc tế.

```
# CLAUDE DESIGN PROMPT – [DECK NAME]

## 0. ATTACHMENTS
1. [Content file] – single source of truth for content.
2. NEC_Brand_Guideline_20260922.pdf – master brand reference: logo, color, type, gradients.
3. Nina_Ecom_Center_Presentation_Template.pdf – official slide template: backgrounds, cards, tables, timelines, closing page.
4. NEC Credential T10.2026 · Event Credentials 2026 · Set Design & Production Credentials (PDF) – real photography and case-page layouts.
5. Full_Logo_PNG.zip – official logos: Primary, Secondary, Brand mark, Brand mark & name; Black, White, Orange.
6. [NEC x Intrepid deck (PDF) – content flow and layout logic only; do NOT use its colors, fonts or copper-red N block.]
7. [NEC channel image folder, if any] · [Partner's official logo, if provided].

## 1. ROLE AND GOAL
You are NINA Ecom Center's presentation creative director. Build a [purpose] deck for [audience and decision level].
Goal: [decision expected after the meeting].
16:9, 1920×1080 px, [n] slides. Language: 100% English.

## 2. DESIGN SYSTEM – NEC BRAND IDENTITY 09/2026
Canvas and grid: 96 px side margins; 12-column grid, 24 px gutter.
Vertical positions: logo y 48–100, kicker y≈150, title y≈180–320, content y 340–970, source y≈990, footer y≈1035.
Logo: Secondary logo top-left on every content slide (black on light, white on dark or orange gradient); Primary logo on cover and closing. Clear space = width of the brand-mark base. Never recolor, rotate, distort or add effects.
Co-branding: NEC logo left, vertical divider, partner logo right, gap = 2× brand-mark base width.
Type: Roboto only. Key message Bold 64–80 px; hero numbers Black 120–200 px in #FF5400; sub-header Bold 32–40 px; kicker Bold 20–24 px uppercase; body Regular 20–24 px; tables 16–18 px.
Colors: Vibrant Orange #FF5400 (primary) with a 9-step tint ramp to #FFF8F4; Black #000000; Gray #A8A8A8; White; supporting Technology Blue #244E7A and Vivid Sky Blue #289FE7.
Backgrounds: N1 silver fluted glass; N2 Bright Gradient orange → peach/silver → sky blue (cover, chapters); N3 orange-to-white; N4 Dark Gradient black → burnt orange (1–2 slides max). Gradients are digital only.
Header A: black title with one orange highlight, faded N watermark or bleeding image. Header B: orange kicker and title with a 1 px gray rule. Header C: orange N-mark tab with gradient pill title. Alternate A and B.
Footer: "NINA Ecom Center × [Partner] · Confidential" and a two-digit page number.
Components: [list components 1–27 from section 13.6, in English].
3D glass N mark only on cover, chapter and closing pages.

## 3. IMAGERY
Use only images from NEC Credential T10.2026, Event Credentials 2026, Set Design & Production Credentials, the Template/Guideline, the Intrepid deck, or NEC's official channels.
Template model photos are brand mood only – never use them as proof of work.
No stock photos, no AI-generated people.
If an image is missing, use a grey placeholder labelled "NEC IMAGE: [description]".
Remove addresses. Never state the Ecom Center location.

## 4. ICONS
2 px single-stroke line icons; orange on white or white on orange/dark; no text; no emoji.

## 5. LANGUAGE
100% English, concise executive tone, active voice. Brand voice: Leading, Connected, Innovation, All-in-one.
Approved abbreviations: GMV, NMV, CIR, P&L, KOC, KOL, SLA, SOW, MSA, JBP, O2O.
Currency format: VND 13.0bn/month.
Label modelled numbers "Illustrative" and cite sources.

## 6. LAYOUT LIBRARY AND BACKGROUND RHYTHM
[Codes L01–L50 with English names and suggested background.]
No two consecutive slides on the same background; dark N4 on 1–2 slides only.

## 7. SLIDE-BY-SLIDE SCRIPT
**SLIDE n · [NAME]**
Kicker | Header A/B/C | Background N1–N4 | Layout Lxx
Headline (action title, ≤ 2 lines, one orange highlight)
Body · Components · Images · Icons · Data labels · Takeaway → [line]

## 8. WORKFLOW
Study the Guideline and Template → build master pages (4 backgrounds, logo, footer, per-chapter watermark motif, light trail) and the component library → crop images by code, removing addresses; cut out subjects and rebuild their layout on NEC backgrounds (no white borders, old frames or old text) → build 3 sample slides (cover, chapter page, densest content slide) and stop for approval → build all slides → export every slide and self-check → fix → deliver.

Quality rules: content fills ≥ 85% of the content area with no unintended empty space; cards in a row share one height; text sized to fit the frame; soft rounded shapes; a glowing orange light trail exits each slide at the same y where it enters the next; one watermark motif per chapter; one focal point per slide (3-second rule); contrast ≥ 4.5:1.

## 9. FINAL QA
Roboto only · palette from section 13.4 only, no #E60012 · correct logo version per background with clear space · header styles alternate · no layout on 3 consecutive slides, no background on 2 consecutive slides · 3D glass N only on cover, chapter and closing pages · approved images only, no addresses · numbers match source · ≤ 60 words per slide outside tables · every slide has a takeaway.
Appendix page: image codes per slide, placeholders to replace, terms translated outside the glossary.
```

### 14.4 Quy trình sau khi nghiên cứu xong một đối tác

Chạy liền một mạch, không cần chờ Sao nhắc từng bước:

1. Phiếu đối tác, theo mục 4.3.
2. Điểm phù hợp, theo mục 5.
3. Mảnh ghép và tiêu chí hợp tác, theo mục 3 và 6.
4. 3 phương án và 1 khuyến nghị, kèm kinh tế, theo mục 7 và 8.
5. Mạch đề xuất 12.1 hoặc 12.2, viết thành kịch bản từng slide.
6. **Prompt Claude Design** theo khuôn 14.2 hoặc 14.3. Lưu thành file .md.
7. Lời mở liên hệ, câu hỏi khám phá, bước tiếp theo.
8. Mục "Quyết định cần anh xác nhận".
9. Kiểm tra mục 17 xem có cần cập nhật skill không.

---

## NHẬT KÝ PHIÊN BẢN NEC-DECK-DESIGN

- **v1.2 – 06/11/2026.** Tách từ `growthops-partnership` v1.2.
- **v1.3 – 10/11/2026.** Rút từ bộ prompt Chuyên đề 2 livestream, hội thảo Vĩnh Long 13/11/2026; Sao yêu cầu:
  - Mục 13.11 mới: bộ 3 file nguồn chuẩn (Brand Guideline 20260922, Presentation Template pptx, Credential T10.2026), mã asset cố định rút từ Template, trang Credential dùng cho phần giới thiệu NEC, cách rút asset, cấu trúc bộ asset.
  - Mục 13.12 mới: deck đào tạo, hội thảo cùng cơ quan nhà nước – tên cơ quan nguyên văn, không logo TIMC, cơ quan đứng trước trong cụm đồng thương hiệu, chữ ≥ 24 px, thành phần 28 thẻ diễn giả và 29 khung điện thoại.
  - Mục 14.2: phần ngôn ngữ bản Việt đổi theo quy tắc 12.4 bản 1.3 – thuật ngữ tiếng Anh dùng thẳng, không mở ngoặc.
- **v1.4 – 10/11/2026.** Sao yêu cầu nâng chuẩn chất lượng thiết kế:
  - Mục 13.13 mới: A – ảnh cắt từ file phải cắt sát, tách nền và diễn họa lại bố cục bằng thành phần NEC; B – bố cục và chữ vừa khung, không khoảng trống thừa; C – phong cách mềm mại, slide nối nhau bằng bố cục chìm theo chương và đường sáng; D – chuẩn bổ sung Sao duyệt: quy tắc 3 giây, cỡ chữ theo nơi trình chiếu, tương phản, số liệu kể chuyện, nhất quán thành phần, tiết chế nhấn mạnh, ảnh người, duyệt 3 slide mẫu trước, tự soát 7 lỗi bằng ảnh xuất.
  - Mục 13.8: tường logo được tách và dựng lại lưới; mọi ảnh cắt phải qua 13.13 mục A.
  - Mục 14.1 thêm nguyên tắc 11, 12; khuôn 14.2 thêm phần 3B, bước duyệt mẫu, mục kiểm tra mới; khuôn 14.3 thêm quy tắc chất lượng bản tiếng Anh.