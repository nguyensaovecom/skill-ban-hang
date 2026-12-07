# PROMPT CHO CLAUDE DESIGN – KẾ HOẠCH SƠ BỘ NINA × TRENDY BEAUTY

## 0. TÀI LIỆU ĐÍNH KÈM
1. File này: nguồn nội dung duy nhất. Không thêm số, tên hay case nào ngoài file này.
2. Slide_Deck NEC x Intrepid (PDF): chuẩn bố cục, lưới và thành phần. Theo 100%.
3. CREDENTIAL_DECK NINA ECOM CENTER Aug.26 (PDF): ảnh thật, logo NINA, khối chữ N 3D.
4. Bộ nhận diện Trendy Beauty: logo chính thức, mã màu, ảnh founder nếu brand gửi. Thiếu thì dùng khung giữ chỗ.

## 1. VAI TRÒ VÀ MỤC TIÊU
Bạn là creative director phụ trách deck của NINA Ecom Center. Dựng deck **Kế hoạch sơ bộ** gửi kèm Brief cho ban điều hành Trendy Beauty: founder, trưởng nhóm TMĐT, người duyệt ngân sách.
Sau khi đọc, Trendy cần: thấy NINA hiểu đúng bài toán, nhớ được cách NINA làm và tiêu chuẩn NINA giữ, rồi điền Brief và đồng ý một buổi workshop cùng đợt audit 14 ngày.
Đây là deck sơ bộ. **Không bảng tính, không giải thích con số, không báo giá.** Chỉ có: chiến lược riêng cho Trendy, tiêu chuẩn NINA, các mốc, KPI cần đạt, và những cách làm riêng của NINA.
Khung 16:9, 1440×810 px, 18 trang. Ngôn ngữ: tiếng Việt, thuật ngữ ngành giữ tiếng Anh.

## 2. HỆ THIẾT KẾ
Giữ nguyên hệ thiết kế NEC: bố cục, lưới, font, thành phần. **Chỉ đổi màu theo Trendy Beauty** bằng bảng token dưới. Giữ các dấu hiệu của NINA để khách nhớ NINA. Gồm: logo NINA, khối chữ N 3D (chỉ ở bìa, trang chương, trang kết), font Unbounded cho số và tiêu đề lớn, nhãn mục viết hoa, dòng `→` kết luận.

### 2.1 Khung và lưới
- Khung 16:9, 1440 × 810 px. Lề trái phải 72 px. Lưới 12 cột, khoảng cách cột 24 px.
- Trục dọc: nhãn mục y≈56 · tiêu đề y≈84 · nội dung y 210–730 · nguồn y≈745 · chân trang y≈775.
- Bo góc: khối 16 px; nhãn viên thuốc tròn hẳn; ảnh 0–8 px.

### 2.2 Font
| Vai trò | Font và cỡ |
|---|---|
| Tiêu đề bìa, chương; số thứ tự 01 02 03; chữ số lớn | Unbounded Bold. Bìa và chương 72–96 px; số trong ô 48–56 px |
| Nhãn mục, tiêu đề slide | Be Vietnam Pro Bold. Tiêu đề 40–44 px; nhãn mục 15–16 px VIẾT HOA |
| Nội dung | Be Vietnam Pro Regular. 18–22 px; bảng 14–16 px; chú thích 11–13 px |

### 2.3 Màu – mood & tone Trendy Beauty
Bảng token thay vào đúng vai trò màu của hệ NEC (tính bằng `brand_palette.py` từ mã màu brand. Xác nhận lại mã chính thức với Trendy trước khi dựng):

| Vai trò màu | Mã |
|---|---|
| Primary (thay Đỏ NINA #E60012) | `#1F2B3A` |
| Dark (thay Đỏ đậm #B3151B) | `#161F2A` |
| Mid (thay Đỏ trung #EE515D) | `#4B688C` |
| Light (thay Hồng nhạt #FBE3E3) | `#E0E1E3` |
| Blush (thay Hồng rất nhạt #FEF4F5) | `#F4F4F5` |
| Accent (chỉ để nhấn số lớn/nhãn, ≤ 5% diện tích) | `#E8B4B8` |
| Panel Grey / Mid Grey / Chữ phụ / Chữ / Nền | `#F0F0F0` / `#A0A0A0` / `#6B6B6B` / `#111111` / `#FFFFFF` |

- Tương phản chữ trắng trên Primary 14.3:1, dùng được mọi cỡ.
- Tỷ lệ trên một slide: ~70% trắng, 15% Primary, 10% xám, 5% Accent/đen.
- Khối chữ N 3D giữ màu đồng đỏ gốc. Đây là dấu hiệu riêng của NINA, không đổi màu.
- Không dùng màu nào ngoài bảng.

### 2.4 Đầu trang
- **Kiểu A** cho slide hình, sơ đồ, câu chuyện: nhãn mục và tiêu đề màu #111111. Vòng tròn Primary lớn tràn từ góc trên phải, bán kính ~380 px. Logo NINA trắng đè lên vòng tròn.
- **Kiểu B** cho slide bảng, chỉ số: nhãn mục và tiêu đề màu Primary. Kẻ Primary 2 px dưới tiêu đề. Không vòng tròn. Logo NINA đen góc phải.
- Dùng xen kẽ hai kiểu. Logo Trendy (file chính thức) đặt nhỏ cạnh logo NINA ở bìa và trang kết. Các trang khác chỉ ghi tên ở chân trang.
- Chân trang: trái `NINA Ecom Center × Trendy Beauty · Confidential`, phải số trang 2 chữ số.

### 2.5 Thành phần chuẩn
1 Ô số đặc màu Primary · 2 Ô số viền Primary · 3 Khối xám bo góc · 4 Bảng: hàng tiêu đề Primary, chỉ kẻ ngang, cột nhấn Light · 5 Nhãn viên thuốc · 6 Danh sách 01 02 03 bằng Unbounded màu Primary · 7 Gạch nhấn 48×3 px Primary · 8 Dòng `→` ý nghĩa · 9 Thẻ kết luận ngang toàn chiều rộng nền Primary · 10 Dòng thời gian: nút rỗng mốc thường, nút đặc mốc quan trọng · 11 Tháp tầng trong elip nét đứt · 12 Cây chỉ số dạng ô nối phép tính · 13 Ma trận vai trò bằng ký hiệu · 14 Ảnh có khối màu lệch · 15 Thanh nhãn ảnh · 16 Cụm 4 hình thoi có icon trắng · 17 Khối chữ N 3D (chỉ bìa, chương, kết).

### 2.6 Kho bố cục (mã tham chiếu, không hiện trên slide)
L01 Bìa · L02 Trang chương · L03 Hàng 4 ô số + khối sơ đồ · L04 Chuỗi hộp dọc + ô bên · L06 Tháp tầng + thẻ cam kết · L13 Trang case · L14 Lưới ảnh + ô số · L15 Ảnh lớn khối lệch + 3 mục · L17 Danh sách số + ô nhấn · L19 Cột dịch vụ · L22 Dòng thời gian + cổng · L23 Bước tiếp theo · L29 Ma trận vai trò · L31 Cũ → Mới · L33 Thẻ gói · L38 Kiến trúc tầng + lớp xuyên suốt · L40 Thẻ mảng chuẩn.

## 3. HÌNH ẢNH
- Chỉ dùng: ảnh trong Credential, ảnh trong deck Intrepid, ảnh NEC đã đăng trên kênh chính thức; ảnh sản phẩm/founder do Trendy gửi.
- Cấm ảnh kho, ảnh người do AI tạo, ảnh đối thủ. Tối đa 6 ảnh mỗi slide.
- Thiếu ảnh: khung xám giữ chỗ ghi `ẢNH: [mô tả], nguồn gợi ý: [kênh]`.
- Cắt bỏ địa chỉ dưới ảnh hạ tầng. Không ghi địa điểm đặt Ecom Center.
- Mã ảnh dùng trong deck: C03 hạ tầng · C11 live hằng ngày · C12 lưới phiên lớn · C15/C16 NEC Station · C24 tháp creator · C25 cộng đồng Zalo · C28 TheraBreath · C34–C36 học viện · I18 lưới live làm đẹp · I22 phối cảnh Ecom Center.

## 4. ICON
Nét đơn 2 px, đầu bo tròn, lưới 24 px, đơn sắc: Primary trên nền trắng hoặc trắng trên nền Primary. Không chữ trong icon, không emoji, không 3D.

## 5. NGÔN NGỮ VÀ VĂN PHONG
- Câu viết tiếng Việt tự nhiên. Thuật ngữ ngành giữ tiếng Anh và viết thẳng: GMV, NMV, CIR, ROI, KPI, KOC, KOL, creator, affiliate, livestream, host, set design, booking, sampling, content, campaign, voucher, SKU, dashboard, go-live, SLA, NDA, O2O.
- Không viết từ Việt rồi mở ngoặc tiếng Anh. Sai: "doanh số thuần (NMV)". Đúng: "NMV".
- Câu ngắn, một ý một câu. Không mở bài, không câu tổng kết chung chung.
- Không dùng: toàn diện, tối ưu hóa, đột phá, nâng tầm, hành trình, trong bối cảnh, không chỉ… mà còn, đóng vai trò, mang lại giá trị, đảm bảo.
- Không dùng gạch dài để nối ý. Dùng dấu chấm hoặc dấu hai chấm.
- Mọi mức KPI ghi nhãn: "Mức định hướng, chốt sau Brief".

## 6. QUY TẮC TỪNG TRANG
Tiêu đề là một câu nói rõ ý chính, tối đa 2 dòng. Phía trên có nhãn mục VIẾT HOA. Mỗi trang một ý, tối đa 60 chữ ngoài bảng, mỗi gạch đầu dòng tối đa 12 chữ. Trang nào cũng kết bằng một dòng `→`.

## 7. KỊCH BẢN TỪNG SLIDE

**SLIDE 01 · BÌA**
| Nhãn mục | KẾ HOẠCH SƠ BỘ | Đầu | — | Bố cục | L01 |
- Tiêu đề: NINA × TRENDY BEAUTY
- Phụ đề: Kéo lại doanh số TikTok Shop, rồi tăng trưởng nhờ chuyên môn của founder
- Dòng nhỏ: Tháng 10/2026 · Confidential · Gửi kèm Brief
- Hình: khối chữ N 3D bên phải. Logo NINA và logo Trendy góc trên trái.

**SLIDE 02 · NINA ĐÃ NGHE GÌ**
| Nhãn mục | BỐI CẢNH | Đầu | A | Bố cục | L03 |
| Thông điệp | Sản phẩm của Trendy không có vấn đề. Doanh số TikTok đang chững |
- 4 ô viền, chữ thay cho số lớn: "NMV hai sàn giảm khoảng một phần ba trong quý 3" · "Phần lớn phần giảm nằm ở TikTok Shop" · "Hai founder là chuyên gia makeup" · "Brand muốn giữ chi phí marketing trong trần".
- Khối bên phải: "Số liệu cho biết giảm ở đâu. Brief giúp tìm ra vì sao."
- Nhãn: Thông tin từ buổi trao đổi đầu, cần đối soát Seller Center.
- → NINA bắt đầu bằng việc hiểu cách Trendy đang bán, chưa nói tới giá.

**SLIDE 03 · GỐC VẤN ĐỀ**
| Nhãn mục | CHẨN ĐOÁN | Đầu | B | Bố cục | L04 + cây chỉ số |
| Thông điệp | Chỗ nghẽn là traffic trên TikTok và trần chi phí, không phải sản phẩm |
- Cây chỉ số 2 hàng: NMV = Traffic × CVR × AOV × (1 − hủy/hoàn). Lãi tăng thêm = NMV × biên lãi − chi phí. Ô Traffic và ô CIR tô Primary, các ô khác nền xám.
- 3 giả thuyết, đánh số 01–03: số video và creator đang bán trên TikTok giảm · doanh số dựa vào vài creator lớn · trần chi phí đang tính chung, chưa theo biên lãi từng SKU.
- → Brief sẽ xác nhận hoặc gạt bỏ từng giả thuyết bằng số liệu.

**SLIDE 04 · CHƯƠNG 01**
| Nhãn mục | CHƯƠNG 01 | Bố cục | L02 |
- Tiêu đề: CHIẾN LƯỢC RIÊNG CHO TRENDY. Khối chữ N 3D.

**SLIDE 05 · KIẾN TRÚC TĂNG TRƯỞNG**
| Nhãn mục | CÁCH NINA DỰNG DOANH SỐ | Đầu | A | Bố cục | L06 |
| Thông điệp | Bốn trụ và một lớp O2O thay cho một điểm phụ thuộc |
- Tháp 4 tầng, không ghi %: ĐỈNH MÙA SALE: Megalive 11.11, 12.12, Tết · NIỀM TIN: founder, makeup artist, cộng đồng Besties · NỀN DOANH SỐ: livestream hằng ngày tại NINA Live Hub, gian hàng, affiliate · ĐẨY SỐ NHANH: KOC mass, flash deal theo mã màu. Dải dưới cùng: O2O, workshop makeup và ra mắt tại NINA Ecom Center.
- Thẻ cam kết bên phải: "Sau tháng 3, không creator nào quá 10% doanh số của Trendy".
- → Doanh số không còn treo vào một người hay một kênh.

**SLIDE 06 · HAI HƯỚNG ĐI**
| Nhãn mục | CHỌN HƯỚNG | Đầu | B | Bố cục | L33, 2 thẻ và thanh đề xuất |
| Thông điệp | Hai hướng đi. NINA đề xuất kéo lại doanh số trước, xây niềm tin song song |
- Thẻ PA1 · Kéo lại TikTok nhanh: livestream hằng ngày tại Live Hub, KOC makeup chạy liên tục, ads cho video đã ra đơn. Hợp khi Brand chấp nhận chi phí đầu kỳ cao hơn.
- Thẻ PA2 · Tăng trưởng nhờ founder: founder làm gương mặt chuyên gia, cộng đồng Besties, kênh vệ tinh chọn màu. Hợp khi founder có lịch đều.
- Thanh đề xuất nền Primary: "Làm cả hai. 90 ngày đầu chạy PA1, song song gieo PA2. Từ tháng 4 chuyển dần sang PA2."
- → Trendy chọn hướng trong Brief. NINA chỉnh lại sau audit.

**SLIDE 07 · VAI TRÒ TỪNG SÀN**
| Nhãn mục | KÊNH BÁN | Đầu | A | Bố cục | L19, 2 cột |
| Thông điệp | TikTok tạo nhu cầu, Shopee chốt đơn. Không chia ngân sách đều |
- TIKTOK SHOP: demo chọn màu · creator đúng tệp makeup · livestream trả lời thắc mắc, gắn đúng mã · ads cho video đã ra đơn.
- SHOPEE: trang sản phẩm có bảng màu · combo theo tone da · tìm kiếm và lịch campaign · khách mua lại.
- Icon: camera, giỏ hàng.
- → Trước mỗi đợt sale, NINA khớp content, giá và tồn kho trên hai sàn.

**SLIDE 08 · CONTENT TRẢ LỜI THẮC MẮC TRƯỚC KHI MUA**
| Nhãn mục | CONTENT | Đầu | A | Bố cục | L15 |
| Thông điệp | Mỗi video trả lời một câu: chọn màu nào, dùng thế nào, lên da ra sao |
- 3 mục: 01 Chọn màu: swatch dưới cùng một ánh sáng · 02 Cách dùng: lượng dùng và cách tán · 03 Lên da: hiệu ứng thật.
- Khối lệch: "Quân Nguyễn và Pu Lê là gương mặt chuyên gia. NINA biến chuyên môn của hai founder thành video, kịch bản host và brief cho creator."
- Hình: ẢNH: founder Trendy, nguồn gợi ý: Trendy gửi.
- → Chuyên môn của founder là thứ đối thủ khó sao chép nhất.

**SLIDE 09 · CHƯƠNG 02**
| Nhãn mục | CHƯƠNG 02 | Bố cục | L02 |
- Tiêu đề: NINA LÀM THẾ NÀO VÀ GIỮ CHUẨN GÌ. Khối chữ N 3D.

**SLIDE 10 · TIÊU CHUẨN NINA**
| Nhãn mục | TIÊU CHUẨN | Đầu | B | Bố cục | L40 |
| Thông điệp | Mảng nào cũng có tiêu chuẩn đo được |
- Thẻ LIVESTREAM: set riêng trong 7 ngày · host có chứng nhận TIMC · uptime từ 99,5% · sự cố trong phiên xử lý trong 5 phút.
- Thẻ CREATOR VÀ AFFILIATE: 150–300 creator hoạt động mỗi tháng · 70% đăng video trong 7 ngày · quyền dùng content 90 ngày.
- Thẻ BÁO CÁO: dashboard hằng ngày · báo cáo nhanh 12 giờ sau phiên lớn, đầy đủ sau 48 giờ · họp thứ Hai hằng tuần.
- Thẻ TUÂN THỦ: claim nào cũng do Trendy duyệt · số đo lấy trên hệ thống sàn.
- → Trendy biết trước NINA giao gì, khi nào, đo bằng gì.

**SLIDE 11 · CÁCH LÀM RIÊNG CỦA NINA**
| Nhãn mục | CÁCH NINA LÀM | Đầu | A | Bố cục | L17 |
| Thông điệp | Sáu thói quen nghề giúp NINA ra số nhanh hơn với chi phí thấp hơn |
- 01 Hook 3 giây, giọng tự nhiên, không dàn dựng quá tay.
- 02 KOC nhỏ nhưng đông và đều, để GMV Max có đủ dữ liệu.
- 03 Đổi concept set live theo từng mùa sale.
- 04 Megalive: add-in trước, chỉ mua slot khi có deal độc quyền.
- 05 Rà CIR từng đòn bẩy mỗi tuần, vượt trần là cắt.
- 06 Mở kênh vệ tinh theo nhu cầu, như kênh Hơi thở có gu của TheraBreath.
- Ô nhấn: "Mỗi đòn bẩy có một trần chi phí riêng."
- → Đây là cách NINA đang chạy cho các brand làm đẹp và FMCG.

**SLIDE 12 · CÁC MỐC**
| Nhãn mục | LỘ TRÌNH | Đầu | B | Bố cục | L22 |
| Thông điệp | Bốn giai đoạn. Qua cổng mới mở thêm ngân sách |
- Dòng thời gian: AUDIT (tuần 0–2): NDA, quyền xem số liệu, audit 14 ngày · PHỤC HỒI (tháng 1–3): Live Hub, KOC chạy liên tục, sửa trang sản phẩm · XÂY NIỀM TIN (tháng 4–6): founder, cộng đồng, workshop O2O · TĂNG TRƯỞNG (tháng 7–12): dồn ngân sách vào đòn bẩy CIR thấp, mùa sale.
- Cổng, vẽ nút đặc: Ngày 45: video và livestream chạy ổn · Ngày 90: NMV đạt mức kế hoạch, CIR trong trần · Tháng 6: không creator nào quá 10% GMV.
- → Mỗi đồng ngân sách mới đều phải qua một cổng.

**SLIDE 13 · KPI CẦN ĐẠT**
| Nhãn mục | KPI | Đầu | B | Bố cục | L38 |
| Thông điệp | Một chỉ số chính, ba chỉ số chi phí, bốn tín hiệu sớm |
- Tầng trên, ô đặc Primary: NMV sau hủy/hoàn, lấy trên Seller Center.
- Tầng giữa, ô viền: CIR theo từng giai đoạn · ROI tăng thêm · tỷ lệ hủy/hoàn.
- Tầng dưới, khối xám: creator hoạt động mỗi tháng · tỷ lệ đăng video trong 7 ngày · GMV mỗi giờ live · không creator nào quá 10% GMV.
- Nhãn: Mức định hướng, chốt sau Brief.
- → Chốt cách đo trước, đặt số sau khi có dữ liệu thật.

**SLIDE 14 · GÓI DỊCH VỤ**
| Nhãn mục | PHẠM VI | Đầu | A | Bố cục | L33, 3 thẻ |
| Thông điệp | Bắt đầu với phần cần để ra số, mở rộng theo cổng |
- MUST-HAVE: vận hành TikTok Shop và Shopee · livestream hằng ngày tại Live Hub · affiliate tầng KOC · content bán hàng · kiểm soát P&L.
- SHOULD-HAVE: quản lý ads · creator chuyên gia và cộng đồng Besties · Megalive mùa sale.
- NICE-TO-HAVE: workshop và ra mắt tại Ecom Center · kênh vệ tinh chọn màu · AI live và chatbot tư vấn màu.
- → Trendy chọn từng dòng trong tab Gói dịch vụ của Brief.

**SLIDE 15 · NINA ĐÃ LÀM ĐƯỢC GÌ**
| Nhãn mục | NĂNG LỰC | Đầu | A | Bố cục | L14 |
| Thông điệp | NINA đang chạy livestream cho nhiều brand làm đẹp lớn, từ phiên hằng ngày tới Megalive |
- 3 ô: TheraBreath: vận hành trọn 12 tháng, doanh số gấp 3 · Obagi: livestream chuyên gia mỗi ngày trên set riêng · Các brand làm đẹp: TRESemmé, L'Oréal Paris, Maybelline, 3CE, Bbia.
- Hình: C28, I18, C11, tối đa 6 ảnh.
- → Với Trendy: mô hình livestream chuyên gia và vận hành trọn gói đã chạy thật.

**SLIDE 16 · HAI BÊN LÀM VIỆC THẾ NÀO**
| Nhãn mục | PHỐI HỢP | Đầu | B | Bố cục | L29 |
| Thông điệp | Mỗi việc một người chịu trách nhiệm. Hai bên xem chung một bảng số |
- Ma trận ký hiệu, cột Trendy và NINA: sản phẩm, giá, tồn kho · claim và quyền hình ảnh · gian hàng và campaign · livestream, content, creator · ads · CSKH, đơn, đổi trả · báo cáo.
- Nhịp họp: thứ Hai hằng tuần · tổng kết tháng · QBR với lãnh đạo mỗi quý.
- → Trendy lo hàng và giao hàng. NINA lo bán.

**SLIDE 17 · BƯỚC TIẾP THEO**
| Nhãn mục | BƯỚC TIẾP THEO | Đầu | A | Bố cục | L23 |
| Thông điệp | Bốn bước để bắt đầu trong tháng này |
- 01 Trendy điền Brief, file Google Sheet gửi kèm.
- 02 Hai bên ký NDA. Trendy gửi 5 số liệu nền.
- 03 Workshop tại NINA Live Hub để chốt gốc vấn đề, hướng đi và KPI.
- 04 NINA gửi kế hoạch chi tiết và đề xuất pilot 90 ngày.
- → Ký NDA xong là NINA bắt đầu audit.

**SLIDE 18 · TRANG KẾT**
| Bố cục | Trang kết theo deck Intrepid, nền Primary |
- "Cảm ơn Trendy Beauty" · Right market. Right time. Right team. · Nguyễn Toàn Sao, Partnership Manager · www.ninanguyen.com.vn · contact@ninanguyen.com.vn · Khối chữ N 3D.

## 8. QUY TRÌNH
Đọc deck Intrepid và Credential. Dựng trang mẫu với bảng màu Trendy. Dựng thư viện thành phần. Cắt ảnh theo mã. Dựng slide theo thứ tự. Tự kiểm tra.

## 9. KIỂM TRA CUỐI
- Font và lưới đúng chuẩn. Chỉ dùng màu trong bảng 2.3.
- Đầu trang A và B xen kẽ. Không có 3 slide liền nhau cùng bố cục.
- Khối N chỉ ở bìa, trang chương, trang kết. Ảnh đúng nguồn, không có địa chỉ.
- Câu tiếng Việt, thuật ngữ ngành giữ tiếng Anh. Không dịch trong ngoặc. Không có cụm từ cấm ở mục 5.
- Không bảng tính, không báo giá. Slide nào cũng tối đa 60 chữ ngoài bảng và có dòng `→`.
- Trang phụ lục nội bộ: mã ảnh theo slide, khung giữ chỗ cần thay, mã màu cần Trendy xác nhận.
