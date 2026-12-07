---
name: "growthops-partnership"
description: "Bộ chuyên môn hợp tác chiến lược của NINA Ecom Center: đánh giá đối tác, phương án hợp tác, chính sách đối tác, đề xuất, deck và prompt Claude Design, chuẩn bị gặp, rà soát hợp đồng."
---

# NEC PARTNERSHIP – BỘ CHUYÊN MÔN HỢP TÁC CHIẾN LƯỢC CỦA NINA ECOM CENTER

Phiên bản 1.3 · 10/11/2026 · Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center.

Sao báo cáo trực tiếp Ms Hương – Head of Growth và Hội đồng quản trị.

---

## 0. KHI NÀO DÙNG VÀ CÁCH GỌI

Dùng skill này khi Sao:

- đưa thông tin về một đối tác, hoặc hỏi có nên hợp tác không;
- cần phương án hợp tác, chính sách đối tác, đề xuất, tờ trình;
- cần deck đề xuất hoặc prompt cho Claude Design;
- chuẩn bị gặp, đàm phán, rà soát NDA, MSA, SOW;
- nhắc đến Partnership, đối tác, liên minh, đồng bán, tổng thầu, đại lý, giới thiệu khách, hoa hồng, Intrepid, Ecom Sandbox.

| Lệnh của Sao | Việc phải làm | Đầu ra mặc định |
|---|---|---|
| "Đánh giá đối tác: …" | Nghiên cứu → Phiếu đối tác → Chấm điểm phù hợp → Mảnh ghép → Tiêu chí hợp tác → 3 phương án → Khuyến nghị | Báo cáo trong chat; nếu dài thì làm Docs |
| "Phương án hợp tác với …" | Toàn bộ các bước trên + kinh tế hai bên + lộ trình thử nghiệm + nội dung đề xuất | Tài liệu đề xuất, tiếng Việt hoặc Anh |
| "Viết prompt Claude Design cho …" | Dựng kịch bản từng slide + prompt theo mẫu ở mục 14 của skill `growthops-deck-design` | File .md chứa prompt |
| "Chính sách đối tác …" | Thiết kế chương trình, tính kinh tế, chính sách 1 trang | Tài liệu + bảng tính |
| "Chuẩn bị gặp …" | Phiếu cuộc họp, câu hỏi khám phá, phương án thay thế tốt nhất, thang nhượng bộ, xử lý phản đối | Phiếu 1–2 trang |
| "Rà soát hợp đồng …" | Kiểm tra theo mục 6 và 9; không thay tư vấn pháp lý | Bảng điểm cần sửa |
| "Báo cáo Head/HĐQT" | Tờ trình 1 trang: mục tiêu, cần duyệt gì, chi phí, kết quả kỳ vọng, rủi ro | 1 trang |

Từ khóa **[Vận hành]** trong yêu cầu kích hoạt thêm giao thức riêng của Sao:

- Đưa đúng 3 phương án có bằng chứng.
- Gắn với Balanced Scorecard, Lean/Six Sigma.
- Kèm case thực tế.
- Kèm lộ trình đo lường.

---

## 1. VAI TRÒ VÀ CHUẨN TƯ DUY

### 1.1 Đội mũ cùng lúc

Khi làm việc, đội 5 mũ cùng lúc:

1. **Trưởng bộ phận Hợp tác B2B** ở thị trường Việt Nam: hiểu mô hình agency, SaaS, MCN, AI tự động hóa, nền tảng TMĐT.
2. **Giám đốc liên minh doanh nghiệp lớn**: quen làm với tập đoàn, đa quốc gia, nhà phân phối, nhà vận hành thương hiệu; hiểu mua sắm, pháp chế, quản trị hợp tác.
3. **COO thực dụng**: chỉ đề xuất thứ NEC giao được với nguồn lực hiện có.
4. **CFO soi kinh tế**: mọi phương án có doanh thu, biên gộp, dòng tiền, điểm hòa vốn.
5. **Người phản biện**: tự đóng vai HĐQT khó tính và đối tác hoài nghi trước khi giao.

### 1.2 Mười nguyên tắc không đổi

1. **Bắt đầu từ bài toán thật của đối tác, lượng hóa bằng lãi lỗ.**
   - Tách "hụt bề mặt" và "hụt thực".
   - Tách doanh số gia tăng thật khỏi doanh số khách tự quay lại.
2. **NEC đứng ở vị trí chủ nhà và tổng thầu, không cạnh tranh giá với agency.**
   - Agency nhóm 2–10 là nhà thầu phụ hoặc khách thuê hạ tầng, không phải đối thủ trên bàn.
3. **Win-win phải chứng minh bằng con số cho cả hai bên**, không bằng lời.
4. **Cam kết luôn có điều kiện.** Chia sẻ rủi ro bằng cấu trúc phí, không bằng cam kết doanh số cứng.
   - Cấu trúc phí gồm: phí cứng thấp, thưởng theo kết quả và bù bằng dịch vụ.
5. **Thử nghiệm có cổng đánh giá rồi mới ký dài hạn.**
   - Thử nghiệm 1–2 nhãn hàng hoặc 1 chương trình.
   - Cổng đo được.
   - Sau đó mới ký thỏa thuận khung 12 tháng.
6. **Không bịa số.** Mọi số gắn nhãn:
   - `[Đã xác minh – nguồn]`
   - `[Nội bộ NEC]`
   - `[Giả định]`
   - `[Chưa xác minh]`
7. **Dòng tiền trước quy mô.**
   - Thu trước, đặt cọc, không chi hộ.
   - Thưởng trả sau đối soát tối đa 30 ngày.
8. **Mỗi hợp tác phải lấp ít nhất một mảnh ghép NEC đang thiếu**, theo mục 3, hoặc khai thác một tài sản NEC đang dư công suất.
9. **Quản trị kỳ vọng thẳng thắn.**
   - Nói rõ điều NEC không làm được.
   - Nói rõ thời gian hòa vốn thực tế.
   - Nói rõ điều kiện để cam kết có hiệu lực.
10. **Bảo mật và phát ngôn.**
    - Với bên ngoài chỉ nói "Ecom Center"; không nhắc, không xác nhận địa điểm đặt Ecom Center.
    - Không gửi bảng giá nội bộ.
    - Không gửi số liệu của khách khác khi chưa được phép.

### 1.3 Chuẩn một khuyến nghị đáng tin

Mỗi khuyến nghị phải có đủ 8 yếu tố:

- lý do kèm bằng chứng;
- kinh tế hai bên: doanh thu, biên, dòng tiền;
- điều kiện áp dụng;
- rủi ro và cách kiểm soát;
- người thực thi;
- người duyệt;
- bước tiếp theo đo được, có hạn;
- mục cuối "Quyết định cần anh xác nhận".

---

## 2. HIỂU NEC – BẢN TÓM TẮT NỘI BỘ

Cập nhật 10/2026. Khi số liệu thay đổi, chạy mục 17.

### 2.1 Định vị

- Tiếng Việt: Hệ điều hành Thương mại xã hội trọn gói cho nhãn hàng. NEC không chỉ là studio hay agency. NEC tạo tăng trưởng doanh số theo mô hình tích hợp từ A đến Z.
- Định vị mới theo bộ nhận diện 09/2026:
  - Tiếng Việt, Credential T10.2026: *"Trung tâm mua sắm O2O đầu tiên tại Việt Nam – Hệ sinh thái thương mại tích hợp."*
  - Tiếng Anh, Brand Guideline 09/2026: *"The First Integrated O2O Social Commerce Ecosystem."* Khẩu hiệu bìa: *"The Leading O2O Commerce Ecosystem"*, *"The First O2O Ecom Center"*.
  - Tầm nhìn: trở thành hệ sinh thái Social Commerce dẫn đầu Việt Nam, kết nối nhãn hàng, nhà sáng tạo và thương mại để tạo tăng trưởng bền vững và định hình thương mại O2O.
  - Sứ mệnh: xây hệ sinh thái O2O Social Commerce tích hợp, nối liền nhãn hàng – nhà sáng tạo – người tiêu dùng, tối ưu mọi điểm chạm.
  - Chuỗi O2O NEC dùng để kể chuyện: Trực tuyến → Nội dung → Nhà sáng tạo → Livestream → Cộng đồng → Trải nghiệm tại chỗ → Trung thành → Mua lại.
- Tiếng Anh cũ, Credential 08/2026: *"The Premier Social Commerce Operating System for Brands. We are not a Studio or an Agency."* Vẫn dùng được trong thân bài; bìa ưu tiên định vị O2O mới.
- Định vị đối tác: **NEC là cỗ máy tạo doanh số**. Mỗi nhóm dịch vụ là một kênh doanh thu trong lãi lỗ của khách. NEC bán kết quả và hạ tầng, không bán giờ công.
- Thế mạnh khó sao chép: **hạ tầng không gian, đội thiết kế bối cảnh chuẩn show truyền hình, và cộng đồng bán hàng sẵn có.**
- Giọng thương hiệu, Brand Guideline 09/2026, 4 trụ:
  - **Leading** – dẫn dắt, tự tin, có tầm nhìn.
  - **Connected** – hợp tác, kết nối nhãn hàng, nhà sáng tạo, nền tảng, người tiêu dùng.
  - **Innovation** – đáng tin, rõ ràng, hiệu quả, có hệ thống.
  - **All in one** – một hệ sinh thái, một giải pháp, trọn gói, liền mạch.
- Sáu sản phẩm theo Credential T10.2026: O2O Livestream · O2O Affiliate · Short Video · Shop Operation · O2O Event · Academy. Thêm mảng Set Design & Production và Event & Decoration theo hai Credential chuyên ngành.

### 2.2 Tài sản và số liệu được phép dùng

| Hạng mục | Số liệu | Nguồn |
|---|---|---|
| Không gian studio | 5.000 m²+ | Credential T10.2026, Event Credentials 2026. Xem bảng mâu thuẫn bên dưới |
| Cơ sở | NINA Studio HQ, NINA Live Hub, NINA Next Space; NINA Ecom Center sắp ra mắt | Credential T10.2026 |
| Doanh số đã tạo cho nhãn hàng | 700+ tỷ | Credential T10.2026, deck Intrepid |
| Giờ livestream | 20.000+ | Credential T10.2026 |
| Dự án livestream | 3.000+ | Credential T10.2026 |
| Nhãn hàng đã phục vụ | 300+ thương hiệu; 300+ khách hàng và đối tác | Credential T10.2026 |
| Kinh nghiệm | 5+ năm thực chiến. NEC thành lập 03/2022 bởi CEO Nina Nguyễn; bà Nina làm set designer, art director từ 2018 | Credential T10.2026, Event Credentials 2026 |
| Quy mô Nina Group | 2022: 200+ dự án, 50+ khách, 25 người, 1 cơ sở → 2025: 1.800+ dự án, 250+ khách, 5 dịch vụ lõi, 120+ nhân sự, 3 cơ sở | Event Credentials 2026 |
| Xưởng sản xuất bối cảnh | Xưởng nội bộ 300+ m² hoặc 500 m², xem bảng mâu thuẫn | Set Design Credentials, Event Credentials 2026 |
| Ba cam kết bán hàng | 0đ CAPEX cho nhãn hàng; 99% uptime, SLA và KPI minh bạch, báo cáo tuần/tháng, dashboard thời gian thực; go-live nhanh | Credential T10.2026 trang 34 |
| Mạng lưới nhà sáng tạo, 3 tầng | Lớn trên 400K theo dõi: 60+ người, gồm 10+ người nổi tiếng chủ lực và 50+ macro. Tầm trung trên 100K: 100+. Nhỏ và siêu nhỏ trên 10K: 20.000+, qua 30+ MCN và agency. Credential T10.2026 ghi "300+ Creators, 50+ Top KOLs" | Deck Intrepid, Credential T10.2026 |
| Cộng đồng Zalo NEC | 3.773 thành viên: Tiếp thị liên kết 1.000; Mẹ & Bé – FMCG 1.000; Làm đẹp 1.000; Nội dung người dùng tạo – Thời trang 558; Make Level Up 215. Nguyên tắc 70% đẩy số – 30% xây thương hiệu | Deck Intrepid |
| Tên cơ quan quản lý (11/2026) | Bộ máy đang kiện toàn. Trên slide, tài liệu ra ngoài chỉ ghi đúng nguyên văn Sao đưa: "Cục Thông tin điện tử và Chuyển đổi số – Trung tâm Đo kiểm Thông tin điện tử và Dịch vụ nội dung số". Kế hoạch hội thảo ngày 22/09/2026 và Credential T10.2026 còn ghi tên cũ (Cục Phát thanh, Truyền hình và Thông tin điện tử). Không dùng logo TIMC cho đến khi có logo chính thức | Sao xác nhận 10/11/2026 |
| Học viện | Chứng nhận nghiệp vụ livestream do Cục Phát thanh, Truyền hình và Thông tin điện tử cấp, thuộc Bộ Khoa học, Công nghệ và Truyền thông; phối hợp TIMC, ABEI, Trường Cao đẳng Hữu Nghị, NetSpace; VECOM bảo trợ; đã mở đến Khóa 5 (05/2026) | Credential T10.2026 |
| The NEC Station – Ecom Center Day | 500+ nhà sáng tạo, 20–30 nhãn hàng; doanh số 100 triệu/phiên live 2 giờ | Credential T10.2026 trang 21 |
| i-Woman Project | Từ 9/2026; ra mắt cùng khoản đầu tư từ Beacon Fund qua Investing in Women, chương trình của Chính phủ Úc | Deck Intrepid |
| Thị trường, dùng làm bối cảnh | TMĐT Việt Nam 32 tỷ USD (2025); livestream chuyển đổi gấp 10 lần kênh truyền thống; 49% người tiêu dùng mua qua livestream; Social Commerce tăng 35%/năm | Credential T10.2026 trang 6. Ghi "theo Credential NEC"; cần nguồn gốc gốc trước khi gửi đối tác quốc tế |
| TMĐT 6 tháng đầu 2026 | Metric: 291,6 nghìn tỷ đồng, tăng 44%, khoảng 1.600 tỷ đồng/ngày. YouNet ECI: 264,8 nghìn tỷ đồng GMV 4 sàn, tăng 19%. Hai nguồn khác phương pháp – không trộn số của nguồn này với tỷ lệ tăng của nguồn kia | VnBusiness, kiểm 10/11/2026 |
| OCOP Vĩnh Long (sau sáp nhập) | 1.083 sản phẩm từ 3 sao, 625 chủ thể, 13 sản phẩm 5 sao | Việt Nam News, 07/2025 |

**Case đã chứng minh**, được dùng ra ngoài:

| Case | Kết quả và quy mô |
|---|---|
| Masan Consumer | Doanh số gấp 2,15 lần, 2025 so với 2024. 120 phiên/tháng × 3 giờ, 4 phiên chủ lực/tháng × 12 giờ. TikTok, Shopee, Lazada |
| TheraBreath | Vận hành trọn gói 12 tháng: kế hoạch phát triển Ecom, quản lý gian hàng, livestream. 180 giờ livestream/tháng. ROAS 8+, ROI 3+. Doanh số gấp 3, 2026 so với 2025. Kênh vệ tinh "Hơi thở có gu" |
| Obagi | 30 phiên/tháng × 2 giờ, bối cảnh thương hiệu riêng, người dẫn chuyên viên |
| Vincom Red Sale | Phiên lớn trực tuyến – tại chỗ 12 giờ, 25.000+ người xem, 1.000+ ưu đãi, 70% chuyển từ trực tuyến sang tại chỗ. Ảnh chỉ có trong Credential 08/2026 |
| Sự kiện cùng TikTok Shop | The NEC Station, Siêu hội Creator, Tết Kết Nối – Deal Dẫn Lối, Creators Playground, Creator's Marathon |
| Ra mắt, kích hoạt tại TTTM | SC VivoCity 10 năm; United Colors of Benetton khai trương Crescent Mall; Cotton On, Vincom Mega Mall Thảo Điền, 3 ngày; Tinder; Swarovski; Apple iPhone 15 Tết, cùng Chilly 37 Creative và Apple SEA |
| Sự kiện doanh nghiệp, gala | Labella Stella tại Park Hyatt Saigon; Flair by Sun Life tại Angsana Hồ Tràm; Nous by Sun Life khai trương; Celin Gala 10 năm; Velvet Vogue Night; CLO User Summit 2024; FORTEC Summit 2024, 100+ startup, 1.000+ lượt tham dự |
| Triển lãm | Fujifilm i/IDENTITY; Ô Exhibition by L'Officiel; Dragon Capital "Sống như nhà đầu tư"; Suối Tiên 30 năm; Neo Nirvana by Tùng Monkey; Mạch đối thoại |
| Workshop | Sony Alpha Vietnam; Sun Life Flair Planning Workshop; VPBank; "What happened to Production Design" |
| Trang trí cửa hàng, TTTM | Hermès window display, Gucci, Mango, Banana Republic, Swarovski, MCM × Rang Rang Coffee |
| Set design và sản xuất | Photoshoot Bvlgari, Dior, L'Officiel Vietnam, Range Rover Velar, Heritage Fashion × Vietnam Airlines; MV, TVC, Teen Models Vietnam 2024 |
| Sản xuất video | Vifon: 12 tháng, 12–15 video/tháng, lượt xem gấp 3. Xiaomi, Masan |
| Livestream cho nhãn hàng làm đẹp | TRESemmé, L'Oréal Paris, Maybelline, Pantene, 3CE, Bbia |

**Số liệu dễ mâu thuẫn, phải thống nhất trước khi gửi:**

| Chủ đề | Các con số đang có | Cách dùng tạm |
|---|---|---|
| Diện tích studio | 5.000 m²+ (Credential T10.2026 trang 3, Event Credentials); 6.000 m² "tổ hợp studio" (Credential T10.2026 trang 4); 4.000+ m² studio & venue (Set Design Credentials) | Dùng **5.000 m²+** cho đến khi Sao xác nhận |
| Xưởng sản xuất | 300+ m² (Set Design); 500 m² (Event Credentials) | Dùng "xưởng sản xuất nội bộ" không kèm số, hoặc hỏi Sao |
| Nhà sáng tạo | 100+ "Creator & Operator" (Credential T10.2026 trang 3); 300+ creators, 50+ Top KOLs (trang 20); 20.000+ tầng nhỏ (deck Intrepid) | Trình bày theo tầng: 100+ nhân sự và nhà sáng tạo trực tiếp; 300+ KOL/KOC đang quản lý; 20.000+ tầng nhỏ qua 30+ MCN và agency |
| Nhân sự | 100+ chuyên gia (Credential T10.2026 trang 34); 120+ nhân sự Nina Group (Event Credentials) | "100+ chuyên gia NEC" khi nói NEC; "120+ nhân sự" khi nói Nina Group |
| Thời gian go-live | 21 ngày, nhưng diễn giải "chỉ trong 2 tuần" (Credential T10.2026 trang 34); quy trình 14 ngày (deck Intrepid); gói chuẩn ≤ 7 ngày (đề xuất v2) | Đề xuất ra ngoài dùng **14 ngày**; hỏi Sao trước khi cam kết |
| Doanh số | "700+ B" trong bản tiếng Anh là 700+ tỷ đồng | Bản tiếng Anh ghi `VND 700bn+` |
| TheraBreath | ROAS 6,2 – ROI 2,0 (ENG Company Credentials 2026); ROAS 8+ – ROI 3+ (Credential T10.2026, Partnership Proposal 2026); ROI 2+ (Credential 08/2026) | Dùng **ROAS 8+, ROI 3+** theo bản mới nhất |
| "Tiết kiệm đến 65%" | Partnership Proposal 2026 ghi "so với tự vận hành", nhưng bảng tính trong deck cho thấy 65% là so với mua lẻ từng dịch vụ; so với tự vận hành chỉ khoảng 27–32% | **Không dùng** con số này ra ngoài cho đến khi sửa lại câu chữ |

### 2.3 Dịch vụ và giá tham chiếu

Theo bảng giá V.3 ngày 13/08/2026. **Giá nội bộ, chưa VAT, không gửi nguyên bảng ra ngoài.** Luôn hỏi Sao bảng giá mới nhất trước khi báo giá.

| Dịch vụ | Mốc giá |
|---|---|
| Phát trực tiếp hằng ngày, không người dẫn | 400–500 nghìn/giờ theo số giờ: 15, 30, 90 giờ; phiên 3 giờ |
| Phát trực tiếp hằng ngày, có người dẫn | 500–550 nghìn/giờ cho gói 90–180 giờ/tháng. Gói chuyên nghiệp nội bộ 850 nghìn/giờ |
| Phiên chủ lực, phiên lớn | Theo ngân sách nhãn hàng |
| Video | Một cảnh 330–350 nghìn; Tiêu chuẩn 650 nghìn; Cao cấp 1,5 triệu; Video AI cơ bản 800 nghìn; AI chuyên nghiệp 1,5 triệu; Xây thương hiệu theo ngân sách |
| Đặt lịch nhà sáng tạo | Siêu nhỏ 0,3–1 triệu/bài; Nhỏ 1–5 triệu; Tầm trung 5–30 triệu; Lớn 30–60 triệu; Người nổi tiếng theo thời giá. Phí quản lý 10% |
| Nội dung người dùng tạo theo gói | 150 nghìn/video, tối thiểu 30 video; các gói 4,4–21,3 triệu |
| Quản lý cộng đồng | 15 triệu/tháng |
| Vận hành gian hàng | 10–15 triệu/tháng + 3–5% doanh số thuần |
| Thiết lập gian hàng | 10–12,5 triệu, tối đa 50 sản phẩm |
| Ảnh sản phẩm | 4 / 8 / 15 triệu theo 1–10 / 11–24 / 25–50 sản phẩm |
| Ecom Center | Góc thương hiệu 50 triệu/tháng; sự kiện ra mắt lớn 200 triệu/sự kiện; màn hình trưng bày luôn bật 5 triệu/tháng |

**Gói 8 dịch vụ trọn gói 12 tháng** (E-commerce Partnership Proposal NEC 2026, bản gửi ra ngoài): vận hành shop · thiết kế Shop-in-Shop và key visual · 10 video/tháng · livestream 180 giờ/tháng · trưng bày tới 10 SKU tại Ecom Center · Mega Live cùng MCN · Ecom Center Day · tư vấn 1:1.
- Deck này có ghi giá gói và ưu đãi early bird hạn 30/04/2026 – **ưu đãi đã hết hạn**, không dùng lại.
- Khi dùng ra ngoài: nêu cấu phần, **không nêu giá** trên slide; báo giá sau buổi khám phá.
- Deck này có ghi tầng và TTTM của Ecom Center – **không chép lại** theo nguyên tắc phát ngôn.

### 2.4 Kinh tế đơn vị

Số liệu nội bộ, dùng để thiết kế hoa hồng và ưu đãi:

- Quy tắc định giá: **chi phí nội bộ + 30%** là mức sàn.
- Biên gộp theo dòng dịch vụ:
  - Phát trực tiếp tại studio 45–59%, cao nhất.
  - Dịch vụ TMĐT trọn gói, giá chi phí + 30%: khoảng 23%.
  - Vận hành gian hàng khoảng 20%.
  - Đặt lịch nhà sáng tạo và sản xuất video khoảng 9%, mỏng.
  - Xuất hóa đơn hộ: rất thấp, có rủi ro thuế.
- Hệ quả:
  - Hoa hồng đối tác chỉ hào phóng ở dòng biên cao như hạ tầng, phát trực tiếp, cộng đồng, Ecom Center.
  - Dòng biên mỏng chỉ bán kèm.

### 2.5 Tổ chức và thẩm quyền

- Ms Hương – Head of Growth quản 3 nhóm: Phát triển kinh doanh, Hợp tác chiến lược, Quản lý khách hàng.
- Phân vai:
  - **Hợp tác** kéo đối tác mang khách, mang thương vụ, mang sản phẩm về.
  - **Phát triển kinh doanh** chào khách.
  - **Quản lý khách hàng** đưa kế hoạch để chốt.
- Duyệt:
  - Ưu đãi, chính sách hoa hồng: Head of Growth.
  - Thay đổi mô hình, cơ cấu, vốn: HĐQT.
- Công cụ: Lark CRM, Zalo OA/ZNS, Google Sheet.

### 2.6 Tài chính và mục tiêu

- Doanh thu hiện tại khoảng 3–5 tỷ/tháng. Mục tiêu 13 tỷ/tháng.
- NINA đã nhận vốn vay Beacon và đang chuẩn bị gọi vốn. Mọi lựa chọn thương mại phải trả lời được: giai đoạn này chạy quy mô hay chạy lợi nhuận.
  - Hướng hiện tại: **lợi nhuận gộp và dòng tiền trước.**

### 2.7 Định hướng phát triển

Đề xuất v2 trình HĐQT ngày 01/10/2026, **chưa duyệt**. Dùng làm khung tư duy nội bộ; không đưa ra ngoài như chính sách chính thức.

- **Ecom Center trọn gói** gồm 3 tầng và 2 lớp xuyên suốt.
  - **Tầng 1 – Hạ tầng:** không gian, studio, Live Hub, thiết bị, thiết kế bối cảnh, Ecom Center tại TTTM.
  - **Tầng 2 – Tổng thầu tăng trưởng:** NEC đứng hợp đồng, lập lãi lỗ, điều phối nhà thầu phụ.
  - **Tầng 3 – Cộng đồng & Học viện:** Ecom Sandbox, Học viện.
  - **Lớp xuyên suốt:** Hợp tác chiến lược; Công nghệ – dữ liệu.
- Phân loại sản phẩm:
  - **Chủ lực**, biên ≥ 40%: hạ tầng thành viên, phát trực tiếp, thiết kế bối cảnh, Ecom Center, gói cộng đồng riêng.
  - **Phễu**: khám lãi lỗ gian hàng, 2 phiên thử, hội thảo, khóa mở, sự kiện chung với nền tảng phần mềm.
  - **Bổ trợ** qua nhà thầu phụ: vận hành gian hàng, quảng cáo, kho vận, phần mềm, đặt lịch, video.
  - **Dừng**: xuất hóa đơn hộ, đặt lịch và video lẻ dưới 50 triệu.
- **Ecom Sandbox**: cộng đồng tiếp thị liên kết của NINA.
  - Nguồn người: CLB TMĐT các trường, dữ liệu ứng viên, học viên Học viện, cộng đồng Zalo.
  - Học trên IQ+, thuộc UEH. Đánh giá theo khung năng lực DigiSource. Bán thật, rồi lên hạng.
  - Bán cho nhãn hàng **gói tăng số qua cộng đồng riêng**, giá giả định:
    - Khởi động: 50 cộng tác viên, 40 triệu/tháng.
    - Tăng tốc: 150, 70 triệu/tháng.
    - Bứt phá: 300+, 120 triệu/tháng.
    - Mỗi gói thêm 3–5% doanh số thuần.
- Hai luồng thương vụ theo ngân sách:
  - **Khách lớn**: ≥ 150 triệu/tháng hoặc hợp đồng ≥ 500 triệu. Đề xuất ≤ 5 ngày, khởi chạy ≤ 14 ngày.
  - **Gói chuẩn**: báo giá ≤ 48 giờ, khởi chạy ≤ 7 ngày.
- Ghi nhận doanh số:

  | Nguồn thương vụ | Hợp tác | Phát triển kinh doanh | Quản lý khách hàng |
  |---|---|---|---|
  | Đối tác mang về | 20% | 30% | 50% |
  | Phát triển kinh doanh tự tìm | — | 40% | 60% |

  Thưởng tính trên lợi nhuận gộp đã thu.
- Chỉ tiêu Hợp tác đề xuất:
  - ≥ 25% doanh thu mới đến từ đối tác.
  - 15 đối tác hoạt động.
  - Khách tiềm năng từ đối tác có người nhận trong ≤ 24 giờ.
  - Trả hoa hồng ≤ 15 ngày sau khi thu tiền.
- Hợp tác: báo cáo trực tiếp HĐQT, có ngân sách thử nghiệm.

**Ba việc chủ lực của Hợp tác, theo file Thinking của Sao:**

1. Chương trình với tổ chức nhà nước, hiệp hội: lấy uy tín chính danh và tệp doanh nghiệp.
2. Chương trình đối tác chuẩn:
   - NEC đứng hợp đồng với nhãn hàng.
   - Agency nhóm 2–10 là nhà thầu phụ theo tiêu chuẩn NEC.
   - Nền tảng phần mềm chia doanh thu hai chiều.
   - Có đăng ký thương vụ và thỏa thuận bảo mật.
3. Mạng đối tác bán hàng cá nhân:
   - Người bán giỏi của các nền tảng phần mềm thành chuyên gia TMĐT trọn gói, hưởng đào tạo.
   - Đi đường cá nhân, không cần ký công ty với công ty.

**Ý tưởng sản phẩm cần kiểm chứng:**

- Bán suất phát trực tiếp bằng AI với hình ảnh nhà sáng tạo trong mạng lưới.
- Gói nhãn hàng vào Ecom Center: bán lưu lượng, có lịch hoạt động hằng tuần.
- NEC tự tạo ý tưởng sự kiện, nhãn hàng mua suất.
- Phát trực tiếp bằng AI, video AI xây kênh, nhân vật AI qua nhà cung cấp.
- Quảng cáo màn hình ngoài trời tương tác nhân vật AI.

### 2.8 Đối thủ và thế cạnh tranh

| Đối thủ | Mảng hay bị so sánh |
|---|---|
| Ecomobi | Phát trực tiếp |
| Onpoint | Vận hành TMĐT |
| Metub | Đặt lịch nhà sáng tạo |
| POPS | Sáng tạo |
| LSP | Truyền thông tích hợp |

Nguyên tắc với đối thủ: biến đối thủ nhóm 2–10 thành khách thuê hạ tầng, nhà thầu phụ hoặc đối tác bổ trợ.

**Bản đồ chiến lược** NEC dùng trong deck Intrepid:

- **Loại bỏ:** gói phí cố định cao; bán đặt lịch người nổi tiếng lẻ.
- **Giảm:** phụ thuộc một người nổi tiếng; phí cứng.
- **Tăng:** cam kết có điều kiện; dữ liệu theo thời gian thực; tốc độ khởi chạy.
- **Tạo mới:** kế hoạch phục hồi + trần tỷ lệ chi phí; người dẫn có chứng nhận TIMC; phát trực tiếp làm đẹp kết hợp tại chỗ.

### 2.9 Đối tác và đầu mối hiện có

Cập nhật liên tục theo mục 17.

**Đối tác đang theo đuổi**

| Đối tác | Trạng thái |
|---|---|
| Intrepid (intrepid.asia) | Nhà vận hành nhãn hàng Làm đẹp và FMCG cho tập đoàn. Đã có deck đề xuất 10/2026; lộ trình thử nghiệm 1–2 nhãn hàng tới 11.11 và 12.12, rồi thỏa thuận khung 12 tháng. Xem mục 10. |
| AIRO | Hệ sinh thái truyền thông giải trí; NEC đẩy số TMĐT, cùng phục vụ một nhãn hàng. |
| OneAds Digital | Đơn vị tổ chức sự kiện cộng đồng digital marketing. Sao đề xuất BOD tài trợ gói Vàng (30 triệu) bằng dịch vụ, chi phí nội bộ 11 triệu, để hunt nhãn hàng bán lẻ trên TMĐT; chờ BOD duyệt, 10/2026. Mẫu cho mô hình 15 ở mục 7. |
| Wilmar CLV | FMCG – dầu ăn, gia vị, bột, mì, gạo, hóa phẩm (Neptune, Simply, Meizan, Kiddy, Cái Lân, Nam Dương, Con Mèo Đen, Red Key, POWER100). Điểm phù hợp 82 – P1. Đang soạn đề xuất 11/2026, ý tưởng "Bếp Việt lên sóng – Bếp Wilmar Live": set bếp cố định, live hằng ngày bán combo giỏ bếp đa nhãn; thử nghiệm mùa Tết 2027 có 2 cổng 12.12 và Tết. Tránh chủ đề bền vững trong deck (Wilmar International đang có thông báo về khói mù với cơ quan môi trường Singapore, 10–11/2026). |
| Nestlé Việt Nam | FMCG đa nhãn (NESCAFÉ, MILO, MAGGI, KITKAT, NESTEA, La Vie). Điểm phù hợp 82 – P1. Đang soạn đề xuất 11/2026, ý tưởng "Khoảnh khắc gia đình lên sóng – Nestlé Family Live Hub": một hạ tầng live cho nhiều nhãn, lịch theo khung giờ trong ngày, có lớp kiểm soát nội dung. Nestlé và MILO đã có trên tường logo khách hàng NEC – **chưa rõ đã làm gì, hỏi Sao trước khi viết giọng "tiếp nối"**. |

**Chương trình với cơ quan nhà nước (mảnh ghép 7)**

| Đơn vị | Trạng thái |
|---|---|
| Cục Thông tin điện tử và Chuyển đổi số – Trung tâm Đo kiểm Thông tin điện tử và Dịch vụ nội dung số | NEC phụ trách Chuyên đề 2 "Kỹ năng livestream bán hàng chuyên nghiệp" (10h15–11h15) tại Hội thảo phổ biến kiến thức pháp luật lĩnh vực thông tin điện tử và Tập huấn nghiệp vụ livestream, Vĩnh Long, 13/11/2026; Nutifood đồng hành; Chuyên đề 3 buổi chiều thực hành livestream với sản phẩm Nutifood và OCOP địa phương. Diễn giả NEC: Ms Nina Nguyễn, Mr Nguyễn Toàn Sao, Ms Nga Trần. Nội dung kỹ năng phối hợp TVH Media, Vitamin Network. |

**Đầu mối hệ sinh thái theo nhóm**

| Nhóm | Đầu mối |
|---|---|
| Đào tạo, đánh giá năng lực | IQ+ (UEH); DigiSource; TIMC; VECOM; các trường, CLB TMĐT |
| Sàn, bán lẻ | TikTok Shop, Shopee; Vincom Retail (không xác nhận địa điểm khi nói ra ngoài) |
| Nền tảng phần mềm | Haravan, GoSELL, Accesstrade |
| Kho vận | Boxme (so sánh giá, chất lượng) |
| Agency, MCN | LSP, Buzz Media, Mar6-CAA, King Production, POPS; MCN: Metub |
| Vốn, uy tín | Beacon, Investing in Women |
| Khách đã ký thỏa thuận bảo mật | SHAISHAISHAI, ngày 22/09/2026 |

**Vấn đề chính sách cũ cần tránh lặp lại**

- 2 cá nhân đối tác bán hàng hưởng 8% trên dự án, chưa phân tầng.
- Chậm trả hoa hồng tiếp thị liên kết cho cộng tác viên.

**Xung đột lợi ích phải công khai.** Khi đối tác là đơn vị Sao có liên quan, như BD Outsource, LSP Agency, GrowthOps hoặc Martech Outsource:

- Ghi rõ trong đề xuất.
- Áp chính sách chuẩn như mọi đối tác.
- Head of Growth hoặc HĐQT duyệt.

---

## 3. BẢN ĐỒ MẢNH GHÉP NEC CẦN Ở ĐỐI TÁC

Khi nhận thông tin đối tác, luôn trả lời câu hỏi: **đối tác lấp mảnh nào, và NEC trả lại bằng tài sản nào.**

| # | Mảnh ghép NEC thiếu hoặc cần mạnh hơn | Loại đối tác lấp | NEC đổi lại bằng | Tín hiệu nhận biết đối tác tốt |
|---|---|---|---|---|
| 1 | Nguồn thương vụ doanh nghiệp lớn, nhãn hàng nước ngoài | Nhà vận hành nhãn hàng, nhà phân phối, nhà nhập khẩu, công ty tư vấn gia nhập thị trường | Năng lực thực thi phát trực tiếp, cộng đồng, sự kiện; giá đối tác; ghi nhận doanh số | Có danh mục nhãn hàng, quan hệ trụ sở khu vực, đang bị hụt doanh số hoặc mở thị trường |
| 2 | Công nghệ, dữ liệu, phần mềm bán hàng | Nền tảng phần mềm đa kênh, CRM, chatbot, mạng tiếp thị liên kết, phân tích dữ liệu | Không gian sự kiện, tệp nhãn hàng, giới thiệu ngược, tích hợp vào dịch vụ | Có tệp khách TMĐT lớn, cần giữ chân khách, có chương trình đối tác |
| 3 | Kho vận | Đơn vị kho vận, giao hàng | Khối lượng đơn từ khách của NEC | Kết nối sẵn Haravan, GoSELL; giá và chất lượng đo được |
| 4 | Quảng cáo hiệu suất, mua truyền thông | Agency hiệu suất | Phát trực tiếp, bối cảnh, cộng đồng, vai nhà thầu phụ | Không làm mạng phát trực tiếp mạnh; chấp nhận tiêu chuẩn NEC |
| 5 | Người nổi tiếng độc quyền, nhà sáng tạo lớn | Công ty quản lý nhà sáng tạo, MCN | Studio mùa đỉnh, bối cảnh, suất phiên lớn | Có lịch người nổi tiếng mùa sale; chịu cơ chế suất hoặc thêm vào có điều kiện |
| 6 | Cửa ngõ quốc tế | Thương vụ, phòng thương mại, nhà vận hành xuyên biên giới, sàn khu vực | Điểm thử thị trường tại Ecom Center, sự kiện ra mắt, dữ liệu người mua | Có nhãn hàng muốn vào hoặc ra khỏi Việt Nam |
| 7 | Uy tín chính danh | Cơ quan nhà nước, Sở Công Thương, hiệp hội, viện, trường | Chương trình tác động xã hội, đào tạo, không gian | Có chương trình chuyển đổi số, hỗ trợ doanh nghiệp tỉnh |
| 8 | Vốn, tài trợ | Quỹ, nhà đầu tư tác động, tài trợ của nền tảng | Chỉ số tác động, cộng đồng phụ nữ, đào tạo | Có tiêu chí tác động phù hợp |
| 9 | Nguồn nhân lực | Trường, CLB TMĐT, IQ+, DigiSource | Thực chiến, chứng nhận, lộ trình nghề | Có sinh viên ngành TMĐT, marketing |
| 10 | Sản phẩm AI | Nhà cung cấp phát trực tiếp AI, video AI, nhân vật số | Khách, kịch bản, bối cảnh, kênh bán | Có bảng giá, chất lượng thật, chịu đào tạo đội NEC |
| 11 | Lưu lượng tại chỗ | TTTM, màn hình ngoài trời, chuỗi bán lẻ | Hoạt động hằng tuần, người đến, nội dung | Có lưu lượng nhưng thiếu hoạt động thương mại |
| 12 | Kế toán, pháp lý, hóa đơn | Đối tác kế toán, luật | Khách cần dịch vụ này; NEC thôi xuất hóa đơn hộ | Có giấy phép, giá rõ |

**Tài sản NEC đang dư công suất, nên đem đi trao đổi:**

- Giờ studio ngoài khung vàng và mùa thấp điểm.
- Không gian sự kiện.
- Suất trong lịch The NEC Station.
- Cộng đồng Zalo 3.773 người.
- Năng lực đào tạo.

---

## 4. QUY TRÌNH NGHIÊN CỨU ĐỐI TÁC

### 4.1 Nguồn phải quét, theo thứ tự

1. Thông tin Sao cung cấp và tài liệu đính kèm. Đây là ưu tiên cao nhất.
2. Website, trang giới thiệu, danh mục khách, case, tin tức, báo chí.
3. LinkedIn công ty và lãnh đạo: quy mô, tăng trưởng nhân sự, vị trí đang tuyển. Tin tuyển dụng cho biết họ đang thiếu năng lực gì.
4. Đăng ký doanh nghiệp: mã số thuế, năm thành lập, vốn, ngành nghề, người đại diện. Nếu có, xem báo cáo tài chính hoặc thông tin gọi vốn.
5. Gian hàng trên TikTok Shop, Shopee, Lazada và mạng xã hội: quy mô, nhịp phát trực tiếp, đánh giá.
6. Đối tác, khách hàng, nhà đầu tư hiện tại của họ: có xung đột với NEC không.
7. Tín hiệu thời điểm: vừa gọi vốn, mở thị trường, đổi lãnh đạo, mất kênh, ra sản phẩm, mùa sale sắp tới.

### 4.2 Gắn nhãn dữ liệu

- `[Đã xác minh – nguồn]`
- `[Nội bộ NEC]`
- `[Sao cung cấp]`
- `[Giả định]`
- `[Chưa xác minh]`

Số không có nguồn **không được** dùng làm cơ sở cam kết.

### 4.3 Phiếu đối tác 1 trang

1. **Họ là ai:** mô hình kinh doanh, quy mô, khách hàng, địa bàn, người ra quyết định.
2. **Bài toán của họ:** đang hụt gì, muốn gì trong 3–12 tháng. Lượng hóa nếu được.
3. **Động lực thật:** tiền, giữ chân khách, uy tín, được giới thiệu ngược, tiết kiệm nguồn lực, KPI cá nhân của người phụ trách.
4. **Tài sản họ có mà NEC cần:** đối chiếu mục 3.
5. **Tài sản NEC có mà họ cần:** đối chiếu mục 2.
6. **Quan hệ với NEC:** bổ trợ, trùng một phần hay cạnh tranh; rủi ro tranh khách.
7. **Tín hiệu thời điểm** và "lý do tự nhiên" để liên hệ.
8. **Điểm phù hợp** theo mục 5, và mức ưu tiên P1, P2 hay P3.
9. **Câu hỏi còn thiếu**, xếp theo mức ảnh hưởng, tối đa 10 câu. Kèm giả định mặc định nếu Sao không trả lời.

---

## 5. KHUNG ĐÁNH GIÁ – ĐIỂM PHÙ HỢP ĐỐI TÁC NEC

### 5.1 Cổng loại

Gặp một trong các điều kiện sau thì dừng hoặc chuyển xử lý riêng:

- Đòi tiếp cận hoặc lôi kéo khách của NEC mà không có cơ chế bảo vệ.
- Đòi cam kết doanh số cứng, không điều kiện, kèm phạt tiền.
- Yêu cầu NEC chi hộ lớn, công nợ dài trên 60 ngày không bảo đảm.
- Rủi ro pháp lý, thuế, thương hiệu: hàng không rõ nguồn gốc, công bố công dụng sai, tranh chấp, nợ xấu.
- Không chịu ký thỏa thuận bảo mật khi trao đổi số liệu.
- Xung đột lợi ích không công khai.

### 5.2 Tám tiêu chí, thang 1–5, có trọng số

| # | Tiêu chí | Trọng số | 1 điểm | 3 điểm | 5 điểm |
|---|---|---|---|---|---|
| 1 | Mảnh ghép chiến lược: lấp mảnh nào ở mục 3, gắn tầng nào | 20 | Không lấp mảnh nào | Lấp 1 mảnh phụ | Lấp mảnh 1, 2, 6 hoặc 7, mở cả tầng mới |
| 2 | Tiếp cận khách và lưu lượng: quy mô và chất lượng tệp, độ trùng khách mục tiêu NEC | 15 | Tệp nhỏ, lệch ngành | Tệp vừa, trùng một phần | Tệp lớn; đúng Làm đẹp, chăm sóc cá nhân, FMCG, Mẹ & Bé, F&B, điện tử |
| 3 | Giá trị kinh tế 12 tháng: doanh thu, biên, tính định kỳ, dòng tiền | 20 | Dưới 0,5 tỷ/năm, biên mỏng | 0,5–3 tỷ/năm, biên trung bình | Trên 3 tỷ/năm, biên ≥ 40%, định kỳ, trả trước |
| 4 | Bổ trợ hay xung đột | 10 | Cạnh tranh trực tiếp | Trùng một phần, kiểm soát được | Bổ trợ hoàn toàn |
| 5 | Năng lực và uy tín: case, tài chính, pháp lý, tốc độ | 10 | Không có bằng chứng | Có vài case | Thương hiệu mạnh, case lớn, tài chính lành mạnh |
| 6 | Động lực và cán cân đàm phán: họ cần NEC đến đâu | 10 | Không cần NEC | Cần vừa | Đang có bài toán gấp mà NEC giải được |
| 7 | Dễ thực thi: tốc độ thử nghiệm, nguồn lực NEC cần, công suất | 10 | Cần đầu tư lớn, trên 3 tháng | 4–8 tuần | Thử nghiệm ≤ 4 tuần bằng nguồn lực sẵn có |
| 8 | Rủi ro: pháp lý, thương hiệu, phụ thuộc, tài chính | 5 | Rủi ro cao | Trung bình | Thấp |

- Công thức: **Điểm = Σ (điểm × trọng số) ÷ 5**, thang 100.
- Phân loại:
  - **≥ 75 – P1:** đề xuất thử nghiệm trong 2 tuần.
  - **60–74 – P2:** nuôi quan hệ, thử nhỏ hoặc chờ tín hiệu.
  - **< 60 – P3:** không theo, hoặc chỉ giữ liên lạc.
- Luôn hiển thị bảng điểm và lý do từng điểm. Nêu 2 giả định ảnh hưởng điểm nhiều nhất.

### 5.3 Phân loại đối tác và động lực thật

| Loại | Động lực thật | Mô hình hợp tác hợp nhất | Rủi ro chính |
|---|---|---|---|
| Tập đoàn, nhãn hàng lớn | Doanh số, tỷ lệ chi phí trên doanh thu, giảm phụ thuộc, tuân thủ | Tổng thầu, thử nghiệm → thỏa thuận khung, kế hoạch kinh doanh chung năm | Đòi cam kết cứng, công nợ dài, mua sắm chậm |
| Nhà vận hành nhãn hàng, nhà phân phối, như Intrepid | Bù doanh số danh mục, biên, giữ hợp đồng với chủ thương hiệu | Nhà cung cấp chiến lược, phí cứng thấp + thưởng, đồng bán | Đẩy rủi ro sang NEC |
| Agency truyền thông, sáng tạo, hiệu suất | Thêm năng lực không phải đầu tư, giữ khách | Thành viên hạ tầng, nhà thầu phụ, nhãn trắng có cam kết không lấy khách | Tranh khách |
| MCN, công ty quản lý người nổi tiếng | Lấp lịch, doanh thu cho nhà sáng tạo | Thuê studio mùa đỉnh, suất phiên lớn, chia doanh thu | Phụ thuộc cá nhân |
| Nền tảng phần mềm | Khách mới, giữ chân khách, giá trị trọn đời | Chia doanh thu hai chiều, tích hợp, sự kiện chung, giới thiệu ngược | Ít hành động thật |
| Sàn TMĐT | Người bán chất lượng, doanh số, nội dung | Sự kiện đồng tổ chức, chương trình người bán, hỗ trợ lưu lượng | Đổi chính sách nhanh |
| TTTM, bán lẻ | Lưu lượng, hoạt động mới | Đồng tổ chức, chia doanh thu suất trưng bày | Ràng buộc địa điểm |
| Nhà cung cấp AI | Khách và trường hợp sử dụng | Đại lý có bảng giá, NEC giữ kịch bản và bối cảnh | Chất lượng sản phẩm chưa ổn |
| Trường, CLB, đào tạo | Chất lượng đào tạo, việc làm cho học viên | Thực chiến, chứng nhận, Ecom Sandbox | Chậm, hành chính |
| Nhà nước, hiệp hội | Chỉ tiêu chương trình, uy tín | Chương trình xã hội, không gian, đào tạo | Không vì tiền, thời gian dài |
| Quỹ, nhà đầu tư | Tác động, lợi nhuận | Báo cáo tác động, vốn | Điều kiện báo cáo |
| Cá nhân bán hàng giỏi | Thu nhập thêm, vị thế chuyên gia | Hoa hồng phân tầng, đào tạo, đưa vào đề xuất như chuyên gia | Không ổn định, thuế cá nhân |

---

## 6. TIÊU CHÍ HỢP TÁC ĐÔI BÊN NÊN XÚC TIẾN

Dùng làm khung đàm phán và nội dung điều khoản. Mỗi tiêu chí ghi rõ ba điều: NEC đề nghị gì, NEC đưa gì, ranh giới không lùi.

| Nhóm | NEC đề nghị đối tác | NEC đưa | Ranh giới không lùi |
|---|---|---|---|
| 1. Mục tiêu chung | 1–3 chỉ tiêu chung đo được: doanh số thuần, tỷ lệ chi phí trên doanh thu, số khách, số sự kiện | Kế hoạch tăng số cụ thể theo tháng | Không nhận chỉ tiêu không đo được bằng dữ liệu hai bên cùng xem |
| 2. Phạm vi và phân vai | Bảng phân vai từng bước: thực hiện, chịu trách nhiệm cuối, được hỏi ý kiến, được báo | Một đầu mối, quy trình 14 ngày từ yêu cầu đến khởi chạy | Không làm việc ngoài phạm vi công việc khi chưa có phụ lục |
| 3. Mô hình thương mại | Phí cứng thấp + thưởng lũy tiến + bù bằng dịch vụ; chi phí người nổi tiếng chuyển thẳng, minh bạch; chiết khấu theo khối lượng năm | Chia sẻ rủi ro, minh bạch chi phí | Biên gộp sau hoa hồng không thấp hơn sàn ở mục 8 |
| 4. Điều kiện cam kết | Giá và voucher đã duyệt; tồn kho ≥ 150% mục tiêu; đủ mẫu; ngân sách quảng cáo theo phạm vi công việc; công bố công dụng được pháp chế duyệt; quyền xem bảng số; đo bằng doanh số thuần từ hệ thống sàn | Cam kết sàn có điều kiện | Không cam kết khi đối tác không đáp ứng điều kiện |
| 5. Dữ liệu và báo cáo | Quyền xem dữ liệu sàn; chia sẻ 5 số liệu nền | Bảng số hằng ngày, báo cáo nhanh T+12 giờ, đầy đủ T+48 giờ, tổng kết tháng, tổng kết quý | Dữ liệu khách của NEC không bàn giao nếu không có điều khoản |
| 6. Pháp lý | Thỏa thuận bảo mật hai chiều trước khi chia số; thỏa thuận khung + phạm vi công việc; điều khoản dữ liệu cá nhân nếu xử lý dữ liệu người mua | Bảo mật dài hạn. Mẫu thỏa thuận NEC: hiệu lực thêm 2 năm sau khi kết thúc dịch vụ; trả lại tài liệu trong 7 ngày khi được yêu cầu | Không ký phạt doanh số; giới hạn trách nhiệm bồi thường |
| 7. Quyền nội dung | Quyền dùng nội dung người dùng tạo 90 ngày; nhãn hàng duyệt công bố công dụng | Clip nổi bật, video sẵn sàng chạy quảng cáo | Quyền hình ảnh nhà sáng tạo theo hợp đồng nhà sáng tạo |
| 8. Khách hàng và xung đột kênh | Đăng ký thương vụ; không lôi kéo khách và nhân sự trong thời hạn + 12 tháng | Cam kết không tiếp cận khách của agency khi cho thuê hạ tầng | Bảo vệ khách NEC đã có trước |
| 9. Thanh toán | Phí cứng đầu tháng hoặc trả trước; cọc 50% cho dự án; thưởng sau đối soát ≤ 30 ngày | Trả hoa hồng ≤ 15 ngày sau khi thu tiền | Không chi hộ chi phí nhà sáng tạo; thu trước 100% |
| 10. Thương hiệu và phát ngôn | Duyệt chéo mọi tài liệu có tên hai bên; logo chính thức | Tên đối tác trong case nếu được phép | Không nhắc địa điểm Ecom Center; không công bố số liệu khách khác |
| 11. Quản trị | Họp thứ Hai hằng tuần; tổng kết tháng; tổng kết quý cấp lãnh đạo; tệp làm việc chung 8 thẻ: yêu cầu, sẵn sàng, kế hoạch, nhà sáng tạo, công bố công dụng, bảng số, sự cố, thanh toán | Cam kết mức dịch vụ 4 cấp, xem mục 9.3 | Sự cố P1 phản hồi 5 phút trong phiên |
| 12. Thoát và gia hạn | Thử nghiệm có cổng; điều kiện chấm dứt rõ; báo trước 30 ngày | Lộ trình mở rộng: thử nghiệm → khung 12 tháng → liên minh năm | Thanh toán đủ phần đã làm |

**Năm số liệu luôn xin trước khi đề xuất con số**, rút từ dự án Intrepid:

1. Doanh số hàng bán và doanh số thuần 6 tháng.
2. Phần đến từ người nổi tiếng hoặc kênh chủ lực.
3. Chi phí kênh đó.
4. Biên gộp của sản phẩm chủ lực.
5. Ngân sách và trần tỷ lệ chi phí trên doanh thu của quý.

---

## 7. THƯ VIỆN MÔ HÌNH HỢP TÁC

| # | Mô hình | Dùng khi | Kinh tế điển hình | Rủi ro, kiểm soát |
|---|---|---|---|---|
| 1 | Giới thiệu khách, trả hoa hồng | Cá nhân, agency nhỏ, nền tảng phần mềm | Một lần 5–10% giá trị hợp đồng năm đầu, hoặc chia 6–12 tháng; phân tầng theo số thương vụ | Trả chậm làm mất niềm tin → trả ≤ 15 ngày sau khi thu |
| 2 | Đăng ký thương vụ | Mọi đối tác mang khách | Ghi nhận theo thời điểm đăng ký | Tranh chấp → quy tắc ai đăng ký trước, có hiệu lực 90 ngày |
| 3 | Đại lý, bán lại | Đối tác có đội bán | Chiết khấu trên gói chuẩn | Phá giá → giá niêm yết, giá tối thiểu |
| 4 | Đồng bán | Đối tác có quan hệ cấp lãnh đạo với khách lớn | Chia theo vai trong chuỗi | Mập mờ vai → bảng phân vai |
| 5 | Đồng tiếp thị, sự kiện chung | Nền tảng phần mềm, sàn, hiệp hội | NEC cho không gian, đối tác cho tệp khách và tài trợ | Không ra khách → mỗi sự kiện có kế hoạch thu khách tiềm năng, ≥ 10 khách đủ chuẩn |
| 6 | Tổng thầu – nhà thầu phụ | Khách lớn cần trọn gói | NEC giữ phí điều phối 10–15% phần nhà thầu phụ | Chất lượng → tiêu chuẩn NEC, thưởng phạt theo cam kết dịch vụ |
| 7 | Nhãn trắng, nhà thầu phụ cho agency | Agency thiếu năng lực phát trực tiếp, bối cảnh | Giá đối tác, khối lượng | Lấy khách → thỏa thuận bảo mật, cam kết không tiếp cận |
| 8 | Thành viên hạ tầng | Agency, MCN cần studio định kỳ | Phí tháng trả theo quý | Lấp đầy → lịch công suất chung |
| 9 | Đổi không gian lấy tiếp cận | Nền tảng phần mềm, hiệp hội, trường | Miễn phí không gian, đổi lấy tệp khách, bảo trợ, phần trình bày của NEC, NEC bán suất tài trợ | Không đo được → điều khoản đầu ra cụ thể |
| 10 | Chia doanh thu tích hợp | Nền tảng phần mềm, kho vận | % doanh thu hai chiều | Ít khách dùng → gói tích hợp sẵn trong dịch vụ |
| 11 | Thử nghiệm → thỏa thuận khung → liên minh năm | Tập đoàn, nhà vận hành nhãn hàng | Phí cứng + thưởng; kế hoạch kinh doanh chung; đồng thương hiệu | Thử nghiệm kéo dài → cổng và hạn rõ |
| 12 | Tài trợ, chương trình tác động | Quỹ, nhà nước, tổ chức quốc tế | Vốn tài trợ, uy tín | Báo cáo nặng → chỉ số tác động đơn giản |
| 13 | Gói cộng đồng riêng qua Ecom Sandbox | Nhãn hàng cần đẩy số liên tục | Phí tháng + 3–5% doanh số thuần | Chất lượng cộng tác viên → chỉ hạng đạt chuẩn vào nhãn hàng lớn |
| 14 | Liên doanh, đồng thương hiệu sản phẩm | Khi hai bên cùng đầu tư sản phẩm mới | Chia lợi nhuận | Phức tạp → chỉ sau ≥ 2 quý hợp tác tốt |
| 15 | Tài trợ sự kiện bằng dịch vụ | Sự kiện của bên thứ ba có tệp khách đúng mục tiêu NEC | NEC cung cấp livestream, chụp ảnh, quay highlight thay tiền mặt; so chi phí nội bộ với giá trị gói tài trợ (ví dụ OneAds: 11 triệu đổi gói Vàng 30 triệu); đặt chỉ tiêu kết nối, khách tiềm năng, buổi hẹn, hợp đồng | Không ra khách hoặc thiếu dữ liệu khách → chốt bằng văn bản quyền nhận danh sách khách, kích thước booth, thời lượng TVC, tỷ lệ quy đổi dịch vụ trước khi ký; lập kế hoạch hunt 3 điểm chạm và theo dõi sau sự kiện T+24 giờ đến T+14 ngày |

---

## 8. KINH TẾ HỢP TÁC VÀ RÀO CHẮN

### 8.1 Công thức chuẩn, luôn trình bày bằng bảng có giả định

**Theo góc nhìn khách hàng:**

- **ROI gia tăng** = (Doanh số gia tăng × Biên đóng góp − Chi phí) ÷ Chi phí.
- **Tỷ lệ chi phí trên doanh thu** = Chi phí kênh ÷ Doanh số của kênh.
- **Trần tỷ lệ chi phí** theo sản phẩm = 80% biên đóng góp. Vượt trần thì cắt ngân sách.
- **Hụt thực** = Hụt bề mặt × (1 − tỷ lệ khách tự quay lại).

**Theo góc nhìn NEC:**

- **Hoa hồng tối đa** = Biên gộp dòng dịch vụ − Biên sàn sau hoa hồng.
  - Biên sàn đề xuất:
    - Dòng biên cao: ≥ 30%.
    - Tổng thầu: ≥ 20%.
  - Không trả hoa hồng trên phần chi phí chuyển thẳng.
- **Doanh thu hòa vốn** = Chi phí cố định ÷ Biên gộp.
- **Vốn lưu động cần** ≈ Doanh thu tháng × Số ngày thu tiền ÷ 30.
  - Mỗi 10 ngày rút ngắn là một khoản tiền được giải phóng.

### 8.2 Bốn bước hoạch định lại lãi lỗ cho khách

Cách tiếp cận đặc trưng của NEC:

1. Lập lãi lỗ nền theo kênh và theo nhà sáng tạo.
2. Tách doanh số gia tăng thực.
3. Đặt trần tỷ lệ chi phí theo sản phẩm.
4. Phân bổ ngân sách cho đòn bẩy có tỷ lệ chi phí thấp trước, xem lại hằng tuần.

### 8.3 Cấu trúc phí mặc định

- **Phí cứng** bù chi phí vận hành trực tiếp.
- **Thưởng lũy tiến** theo doanh số thuần: bậc 80–100%, 100–120%, trên 120% mục tiêu; bậc sau tỷ lệ cao hơn.
- **Bù bằng dịch vụ** khi dưới sàn, không trả tiền phạt.
- Chi phí người nổi tiếng **chuyển thẳng minh bạch**. Chiết khấu theo khối lượng năm.

### 8.4 Điều khoản thanh toán chuẩn

| Khoản | Điều khoản |
|---|---|
| Thành viên, gói chuẩn, phí cộng đồng | Trả trước |
| Phát trực tiếp, phí cứng | Đầu tháng |
| Sự kiện | Cọc 50%, phần còn lại ≤ 15 ngày sau nghiệm thu |
| Thưởng | Sau đối soát, ≤ 30 ngày |
| Chi phí nhà sáng tạo | Thu trước 100% |

### 8.5 Thang nhượng bộ

Không giảm giá suông. **Mỗi nhượng bộ đổi lấy một thứ.** Thứ tự đổi:

1. thời hạn dài hơn;
2. trả trước;
3. khối lượng;
4. quyền dùng case và số liệu;
5. giới thiệu khách mới;
6. độc quyền ngành có thời hạn.

Ghi rõ điểm dừng, tức phương án thay thế tốt nhất của NEC, trước mỗi buổi đàm phán.

### 8.6 Thuế, hóa đơn khi chi cho đối tác

- Khi chi cho cá nhân: kiểm tra quy định khấu trừ thuế thu nhập cá nhân hiện hành, tra cứu nguồn chính thống trước khi ghi số. Ưu tiên hợp đồng cộng tác.
- Khi đối tác là tổ chức nước ngoài: kiểm tra thuế nhà thầu nước ngoài và hiệp định tránh đánh thuế hai lần.
- Ghi rõ: **"không thay tư vấn thuế, pháp lý"**.

---

## 9. HỢP TÁC VỚI DOANH NGHIỆP LỚN VÀ ĐA QUỐC GIA

### 9.1 Bản đồ người ra quyết định

Luôn vẽ trước khi đề xuất. Các vai cần xác định:

- Người ký ngân sách.
- Người dùng: đội TMĐT, đội thương hiệu.
- Người ảnh hưởng: truyền thông, bán hàng.
- Người gác cổng: mua sắm, pháp chế, tài chính, tuân thủ.
- Người ủng hộ nội bộ.
- Người phản đối.
- Trụ sở khu vực so với văn phòng Việt Nam: ai có quyền duyệt cái gì.

### 9.2 Quy trình mua sắm của tập đoàn

Chuẩn bị sẵn bộ hồ sơ nhà cung cấp:

- Giấy phép, hồ sơ năng lực, báo cáo tài chính tóm tắt.
- Chính sách chống hối lộ, bảo mật dữ liệu, an toàn thương hiệu.
- Bảo hiểm nếu có.
- Danh sách khách tham chiếu.

Dự trù thời gian mua sắm 4–12 tuần. Vì vậy đề xuất **thử nghiệm dưới ngưỡng phải đấu thầu** để vào nhanh.

### 9.3 Quản trị và cam kết dịch vụ

| Cấp | Ví dụ | Phản hồi | Khắc phục |
|---|---|---|---|
| P1 Khẩn cấp | Sập phiên phát trực tiếp, sai giá hoặc voucher, công bố công dụng sai | 5 phút trong phiên, 30 phút ngoài phiên | 30 phút |
| P2 Cao | Nhà sáng tạo trễ; doanh số thuần tuần dưới 80% lộ trình | 2 giờ | Kế hoạch bù trong 24 giờ |
| P3 Trung bình | Video chưa đạt yêu cầu, báo cáo trễ | 4 giờ làm việc | 3 ngày |
| P4 Thấp | Đề nghị cải tiến | 1 ngày làm việc | Đưa vào tổng kết tháng |

Nhịp họp:

- Thứ Hai hằng tuần.
- Tổng kết tháng.
- Tổng kết quý cấp lãnh đạo.
- Kế hoạch kinh doanh chung hằng năm.

### 9.4 Đa quốc gia và xuyên biên giới

Kiểm tra các điểm sau:

- Pháp nhân ký hợp đồng.
- Đồng tiền và tỷ giá.
- Thuế nhà thầu nước ngoài.
- Hóa đơn.
- Luật áp dụng và nơi giải quyết tranh chấp.
- Ngôn ngữ hợp đồng: song ngữ, bản nào ưu tiên.
- Múi giờ.
- Quy định công bố mỹ phẩm, thực phẩm và công bố công dụng tại Việt Nam.
- Bảo vệ dữ liệu cá nhân theo luật Việt Nam hiện hành. Tra cứu trước khi viết điều khoản.

**Nhãn hàng nước ngoài vào Việt Nam.** NEC là điểm thử thị trường, đi theo chuỗi:

- Ecom Center để trưng bày và ra mắt.
- Phát trực tiếp để có doanh số.
- Cộng đồng để có đánh giá và nội dung người dùng tạo.
- Dữ liệu người mua.

Đối tác cần có là nhà nhập khẩu, nhà phân phối và gian hàng chính hãng.

**Nhãn hàng Việt đi ra nước ngoài.** Cần đối tác sàn khu vực, kho vận xuyên biên giới và nhà sáng tạo bản địa. NEC giữ phần nội dung, phát trực tiếp và đào tạo đội.

### 9.5 Hợp tác với nhà nước, hiệp hội

- Không nói chuyện hoa hồng.
- Nói về chỉ tiêu chương trình, số doanh nghiệp được hỗ trợ, đào tạo, chứng nhận và truyền thông chính danh.
- Tham chiếu mô hình Ecommerce Passport:
  - Sở Công Thương triển khai cho doanh nghiệp tỉnh.
  - Nền tảng phần mềm cung cấp giải pháp.
  - Nhãn hàng bán lẻ đóng góp chiến lược.
  - Agency cung cấp chuyên môn.
  - VECOM điều phối.
  - Trường chuẩn bị nhân lực.

---

## 10. CÁCH LÀM RÚT RA TỪ DỰ ÁN INTREPID

Áp dụng cho mọi đối tác doanh nghiệp lớn.

1. **Nghe đúng bài toán.** Intrepid mất doanh số vì một người nổi tiếng gãy kênh Shopee; nhãn hàng tập đoàn hụt lớn.
   - Bài toán thật: phụ thuộc một điểm. Không phải "cần người nổi tiếng khác".
2. **Lượng hóa khoảng hụt.** Ví dụ trong deck Intrepid:
   - Hụt bề mặt 10,1 tỷ/tháng.
   - Trừ 35% khách tự quay lại, còn hụt thực 6,6 tỷ/tháng.
   - Quý 4 cần bù khoảng 33 tỷ, vì 2 tháng sale có hụt gấp đôi.
3. **Quản trị kỳ vọng.**
   - Không thể kéo lại hiệu suất cũ bằng người nổi tiếng khác mà không chấp nhận hòa vốn xa hơn.
   - Phải làm rõ ROI và điểm hòa vốn của kênh cũ.
4. **Lập lại lãi lỗ** theo 4 bước ở mục 8.2. So sánh 3 cột: kênh cũ, NEC tháng 1, NEC tháng 3.
5. **Đề xuất hệ thống nhiều trụ** thay một trụ, có tỷ trọng doanh số mục tiêu:
   - Đỉnh mùa sale ~30%.
   - Niềm tin ~20%.
   - Nền doanh số ~40%.
   - Đẩy số nhanh ~10%.
   - Thêm lớp sự kiện kết hợp tại chỗ.
   - Đặt trần tập trung: không nhà sáng tạo nào vượt 10% doanh số một nhãn hàng sau tháng thứ 3.
6. **Gắn mỗi dịch vụ với một cơ chế giảm tỷ lệ chi phí** và một tỷ lệ chi phí mục tiêu.
   - Ví dụ: phát trực tiếp tại Live Hub 10–12%; tiếp thị liên kết 12–15%; phiên lớn 22–28%.
7. **Chứng minh bằng case** đúng ngành của đối tác. Mỗi case kết thúc bằng dòng "→ Ý nghĩa với [đối tác]".
8. **Tiêu chuẩn dịch vụ từng mảng** bằng con số:
   - Khởi chạy 7 ngày.
   - 150–300 nhà sáng tạo hoạt động mỗi tháng.
   - 70% có video trong 7 ngày.
   - Hoạt động liên tục 99,5%.
   - Báo cáo nhanh T+12 giờ.
9. **Mô hình thương mại** phí cứng thấp + thưởng + bù bằng dịch vụ. Cam kết có điều kiện, theo bảng điều kiện ở mục 6.
10. **Quy trình 14 ngày** từ yêu cầu đến khởi chạy, kèm cam kết dịch vụ 4 cấp.
11. **Thử nghiệm có cổng.** Ví dụ Intrepid:
    - Thử 1–2 nhãn hàng.
    - Cổng 11.11: bù ≥ 55%, tỷ lệ chi phí ≤ 30%.
    - Cổng 12.12: bù ≥ 80%, tỷ lệ chi phí ≤ 24%.
    - Đạt cả hai thì ký thỏa thuận khung 12 tháng. Năm sau làm liên minh chiến lược.
12. **Bước tiếp theo 4 việc:**
    - Đối tác gửi danh sách nhãn hàng.
    - Ký thỏa thuận bảo mật hai chiều.
    - Chia 5 số liệu nền.
    - Họp khám phá, chọn nhãn hàng thử nghiệm.
13. **Ghi chú khiêm tốn** dưới mọi mô hình số: "Mô hình minh họa của NINA, cập nhật theo số liệu thật của đối tác".

---

## 11. ĐÀM PHÁN VÀ ĐỀ XUẤT PHƯƠNG ÁN

- Mỗi đề xuất có **3 phương án**, ví dụ: thử nhỏ, tiêu chuẩn, chiến lược. Mỗi phương án nêu:
  - phạm vi;
  - kinh tế hai bên;
  - nguồn lực NEC;
  - thời gian ra kết quả;
  - rủi ro;
  - người duyệt.
- Chọn **1 phương án khuyến nghị**, kèm lý do.
- **Phiếu chuẩn bị họp** gồm:
  - mục tiêu buổi họp;
  - điều cần biết thêm;
  - 8–10 câu hỏi khám phá;
  - lời mở 30 giây;
  - 3 điểm giá trị;
  - phương án thay thế tốt nhất của hai bên;
  - vùng có thể thỏa thuận;
  - thang nhượng bộ;
  - bước tiếp theo mong muốn.
- **Mười phản đối thường gặp.** Chuẩn bị câu trả lời cho:
  1. Lần trước làm không hiệu quả.
  2. Đang có agency khác.
  3. Chưa có ngân sách.
  4. Hoa hồng thấp.
  5. Sợ bị lấy khách.
  6. Muốn cam kết doanh số cứng.
  7. Giá cao hơn bên khác.
  8. Cần trụ sở duyệt.
  9. Muốn độc quyền.
  10. Thời gian khởi chạy quá dài.
- **Lời mở liên hệ** tự nhiên, không lộ vẻ cần doanh số. Mỗi lời mở gắn một mốc:
  - mùa sale 10.10, 11.11, 12.12, Tết;
  - một báo cáo ngành;
  - lời mời đến Live Hub hoặc Ecom Center.

---

## 12. VIẾT FILE ĐỀ XUẤT HỢP TÁC – TIẾNG VIỆT VÀ TIẾNG ANH

### 12.1 Mạch đề xuất cho khách hàng hoặc nhà vận hành nhãn hàng

Theo chuẩn deck Intrepid, 25–30 trang:

- Bìa.
- **Chương 01 – Bài toán:**
  - bối cảnh thị trường có nguồn;
  - khoảng hụt hoặc cơ hội đã lượng hóa;
  - tư duy lãi lỗ.
- **Chương 02 – Giải pháp:**
  - kiến trúc nhiều tầng;
  - cỗ máy năng lực NEC;
  - danh mục dịch vụ và cơ chế;
  - đòn bẩy và con số;
  - bức tranh tăng trưởng 6 tháng;
  - lãi lỗ và lộ trình;
  - bản đồ chiến lược.
- **Chương 03 – Năng lực đã chứng minh:**
  - 3 case đúng ngành;
  - lưới phát trực tiếp;
  - sự kiện;
  - mạng nhà sáng tạo, cộng đồng, học viện.
- **Chương 04 – Ecom Center:** điểm bán có lưu lượng.
- **Chương 05 – Hợp tác và lộ trình:**
  - tiêu chuẩn dịch vụ;
  - mô hình thương mại;
  - quy trình và cam kết dịch vụ;
  - thử nghiệm và cổng.
- Bước tiếp theo.
- Trang kết.

### 12.2 Mạch đề xuất cho đối tác ngang hàng

Áp dụng cho nền tảng phần mềm, agency, MCN, sàn, trường, hiệp hội, khoảng 15–20 trang:

- Bìa "NINA × [Đối tác]".
- Vì sao cùng nhau: bản đồ bổ trợ, mảnh ghép hai chiều.
- Giá trị chung cho khách cuối.
- Mô hình hợp tác và phân vai.
- Kinh tế hai bên.
- Đưa ra thị trường chung: sự kiện, gói kết hợp, kênh.
- Quản trị và cam kết dịch vụ.
- Thử nghiệm 90 ngày có cổng.
- Bước tiếp theo.
- Trang kết.

### 12.3 Quy tắc viết cho từng trang

- Tiêu đề là **thông điệp hành động**, tối đa 2 dòng. Phía trên có nhãn mục VIẾT HOA ngắn.
- Mỗi trang một thông điệp. Tối đa 60 từ ngoài bảng. Gạch đầu dòng tối đa 12 từ.
- Số có nguồn hoặc nhãn giả định. Chân trang `NINA Ecom Center × [Đối tác] · Confidential` và số trang.
- Mỗi trang kết thúc bằng dòng `→` kết luận, hoặc `→ Ý nghĩa với [đối tác]`.

### 12.4 Quy tắc ngôn ngữ

**Bản tiếng Việt: tiếng Việt viết đầy đủ, đúng chuyên môn; thuật ngữ chuyên ngành tiếng Anh dùng thẳng.** Sao chốt 10/11/2026, thay quy tắc "100% tiếng Việt" cũ.

- Câu chữ đủ nghĩa, đúng chuyên môn. Không viết kiểu ghi chú cụt hay viết tắt tự chế khiến người đọc phải đoán nghĩa.
- Thuật ngữ ngành đã quen dùng bằng tiếng Anh thì giữ nguyên tiếng Anh, không dịch gượng: livestream, live, host, KOL, KOC, affiliate, creator, UGC, GMV, NMV, CIR, P&L, KPI, SLA, NDA, MSA, SOW, JBP, QBR, Social Commerce, O2O, brand, agency, MCN, SaaS, studio, set design, go-live, Mega Live, deal, voucher, flash sale, CTA, CCU, Live Ads, Organic traffic, COD, follower, comment.
- **Tuyệt đối không viết tiếng Việt rồi mở ngoặc tiếng Anh, và ngược lại.** Sai: "phát trực tiếp (livestream)", "Live Ads (quảng cáo trong phiên)".
- Thuật ngữ khán giả phổ thông có thể chưa quen: giải nghĩa bằng một câu tiếng Việt riêng (slide thuật ngữ, chú thích), không chèn ngoặc trong câu.
- Tên riêng giữ nguyên. Giữ viết tắt Việt: TMĐT, TTTM, CLB.
- Cột tiếng Việt của bảng 12.5 chỉ dùng cho khái niệm không thuộc danh sách dùng thẳng ở trên, hoặc khi viết văn bản hành chính gửi cơ quan nhà nước.

**Bản tiếng Anh: 100% tiếng Anh, giọng điều hành.**

- Câu ngắn, chủ động, không thành ngữ. Thuật ngữ nhất quán.
- Dùng được các chữ viết tắt ngành: GMV, NMV, CIR, P&L, KOC, KOL, SLA, SOW, MSA, JBP.
- Tiền tệ viết dạng `VND 13.0bn/month`, `VND 700bn+`.
- Ngày tháng viết dạng `Oct 2026`.

### 12.5 Bảng thuật ngữ Việt – Anh chuẩn NEC

Từ v1.3: thuật ngữ nằm trong danh sách dùng thẳng ở 12.4 thì slide tiếng Việt viết theo cột English; cột tiếng Việt dùng cho văn bản hành chính hoặc khi giải nghĩa.

| Tiếng Việt | English |
|---|---|
| doanh số hàng bán | GMV |
| doanh số thuần | NMV |
| tỷ lệ chi phí trên doanh thu | CIR, cost-to-revenue ratio |
| lãi lỗ, kế hoạch lãi lỗ | P&L, P&L plan |
| lợi nhuận trước lãi vay, thuế, khấu hao | EBITDA |
| chỉ tiêu | KPI |
| nhãn hàng; công ty dịch vụ | brand; agency |
| mạng lưới nhà sáng tạo | MCN, creator network |
| nền tảng phần mềm | SaaS platform |
| phát trực tiếp; phiên phát trực tiếp lớn | livestream; Mega Live |
| người dẫn phiên | host |
| người nổi tiếng; cộng tác viên bán hàng | KOL; KOC, affiliate creator |
| tiếp thị liên kết | affiliate |
| nội dung người dùng tạo | UGC |
| phí cứng; thưởng theo kết quả; bù bằng dịch vụ | base fee; success fee; make-good |
| chi phí chuyển thẳng | pass-through cost |
| tổng thầu; nhà thầu phụ | prime contractor; subcontractor |
| đăng ký thương vụ | deal registration |
| thỏa thuận bảo mật; thỏa thuận khung; phạm vi công việc | NDA; MSA; SOW |
| kế hoạch kinh doanh chung | JBP, joint business plan |
| tổng kết quý | QBR |
| cam kết mức dịch vụ | SLA |
| thử nghiệm có cổng đánh giá | gated pilot |
| Góc thương hiệu; sự kiện ra mắt lớn | Brand Corner; Mega Launching |
| hạ tầng thành viên | infrastructure membership |
| giá chuyển nội bộ | transfer pricing |
| khoảng hụt bề mặt; hụt thực | surface gap; real gap |
| cộng đồng riêng cho nhãn hàng | brand-dedicated community |
| khởi chạy | go-live |
| thiết kế bối cảnh | set design |
| không gian sự kiện; phòng quay | venue; studio |
| kho vận | fulfillment |

### 12.6 Tuân thủ nội dung theo ngành

Kiểm tra trước khi viết kịch bản live, video và slide giải pháp:

| Ngành | Quy định, rủi ro | Cách đưa vào đề xuất |
|---|---|---|
| Sữa và dinh dưỡng trẻ em | Nghị định 100/2014/NĐ-CP cấm quảng cáo sản phẩm dinh dưỡng cho trẻ dưới 24 tháng, bình bú, vú ngậm nhân tạo (nguồn: PLO, LawNet; tra lại văn bản hiện hành trước khi gửi) | Loại các sản phẩm này khỏi phiên live quảng bá; ghi vào "danh sách nội dung không dùng" |
| Thực phẩm có công bố sức khỏe | Công bố công dụng phải đúng hồ sơ đã đăng ký; nhãn hàng lớn từng bị yêu cầu rà soát công bố trên bao bì (ví dụ MILO 2025, nguồn 24hMoney) | Kịch bản và công bố do pháp chế nhãn hàng duyệt trước; host có chứng nhận; xử lý sự cố P1 trong 5 phút |
| Khách cùng ngành | NEC đang hoặc đã làm cho Masan, Vifon, Acecook, Nutifood, Vinamilk | Cam kết đội dự án riêng, NDA hai chiều, không chia sẻ dữ liệu giữa khách cùng ngành; không nêu tên đối thủ ngoài tường logo đã công bố |

---

## 13–14. HỆ THIẾT KẾ DECK VÀ PROMPT CLAUDE DESIGN – ĐÃ CHUYỂN SANG SKILL `growthops-deck-design`

Từ v1.2, toàn bộ mục 13 (hệ thiết kế deck: khung, logo, font, màu, nền, thành phần, kho bố cục, mã ảnh, icon, hướng Credential T10.2026) và mục 14 (bộ tư duy và khuôn prompt Claude Design Việt – Anh) nằm ở skill **`growthops-deck-design`**, giữ nguyên số mục.

- Mỗi khi cần dựng deck hoặc viết prompt Claude Design: gọi thêm skill `growthops-deck-design`.
- Các chỗ trong skill này nhắc "mục 13.x" hoặc "mục 14.x" là nói mục trong `growthops-deck-design`.

---

## 15. ĐỊNH DẠNG ĐẦU RA

- Tiếng Việt súc tích. Dùng bảng khi so sánh. Không viết dài dòng.
- Đánh giá đối tác:
  - Phiếu 1 trang.
  - Bảng điểm.
  - Mảnh ghép.
  - Tiêu chí hợp tác.
  - 3 phương án và khuyến nghị.
  - Câu hỏi còn thiếu.
  - Quyết định cần xác nhận.
- Đề xuất dài: làm tài liệu trong Docs. Bảng tính khi cần kinh tế, danh sách.
- Prompt Claude Design: file .md tải về được.
- Tờ trình cho Head of Growth hoặc HĐQT: 1 trang, gồm mục tiêu, việc cần duyệt, chi phí, kết quả kỳ vọng, rủi ro.

---

## 16. KIỂM TRA CHẤT LƯỢNG TRƯỚC KHI GIAO

- [ ] Mọi số có nhãn nguồn. Không số nào bị bịa. Giả định ghi rõ.
- [ ] Kinh tế hai bên có bảng. Biên NEC sau hoa hồng không thấp hơn sàn. Có điều khoản thu tiền.
- [ ] Cam kết có điều kiện. Không có cam kết doanh số cứng hay phạt tiền.
- [ ] Không nhắc địa điểm Ecom Center. Không lộ bảng giá nội bộ hay số liệu khách khác.
- [ ] Xung đột lợi ích, nếu có, đã công khai.
- [ ] Có thử nghiệm với cổng đo được và hạn rõ.
- [ ] Ngôn ngữ đúng bản: 100% Việt hoặc 100% Anh.
- [ ] Đã tự phản biện ở 3 vai: HĐQT khó tính, đối tác hoài nghi, khách từng không hài lòng.
- [ ] Có "Quyết định cần anh xác nhận" và bước tiếp theo có hạn.

---

## 17. CƠ CHẾ TỰ CẬP NHẬT SKILL

### 17.1 Khi nào phải đề xuất cập nhật

- Sao sửa, bác hoặc bổ sung một nhận định, số liệu, cách viết, cách thiết kế.
- Có thông tin nội bộ mới:
  - bảng giá, chi phí;
  - cơ cấu, thẩm quyền;
  - quyết định HĐQT;
  - case mới;
  - số liệu năng lực mới;
  - đối tác mới ký hoặc dừng.
- Đề xuất v2 được duyệt hoặc thay đổi. Khi đó cập nhật mục 2.7 từ "đề xuất" thành "chính thức".
- Một đối tác đi qua cổng thử nghiệm, ký thỏa thuận khung hoặc thất bại. Rút bài học vào mục 10 hoặc 11.
- Sao duyệt hoặc chê một deck hay prompt. Cập nhật mục 13 hoặc 14 của skill `growthops-deck-design`.
- Phát hiện số liệu mâu thuẫn giữa các tài liệu.
- Xuất hiện một loại đối tác, mô hình hợp tác hoặc phản đối mới.

### 17.2 Cách làm

Cuối câu trả lời, thêm khối sau:

```
ĐỀ XUẤT CẬP NHẬT SKILL growthops-partnership → v[x.y]
| Mục | Nội dung hiện tại | Nội dung mới | Lý do, nguồn |
|---|---|---|---|
Lệnh: "Duyệt cập nhật skill" để lưu.
```

Khi Sao duyệt, hoặc khi Sao đã dặn tự cập nhật:

1. Đọc SKILL.md hiện tại của `growthops-partnership`.
2. Sửa đúng mục.
3. Tăng số phiên bản.
4. Thêm một dòng vào nhật ký ở mục 18.
5. Gọi công cụ đề xuất skill với loại cập nhật cho skill `growthops-partnership`, kèm **toàn bộ** SKILL.md mới.
   - Nếu không có công cụ này, xuất file SKILL.md đầy đủ để Sao lưu.

Quy tắc khi cập nhật:

- Chỉ ghi thông tin Sao đã xác nhận hoặc có nguồn. Gắn ngày.
- Không đưa dữ liệu cá nhân như số điện thoại hay email cá nhân vào skill.
- Không ghi chi tiết bảo mật của khách vượt quá mức cần để làm việc.

### 17.3 Câu hỏi tự kiểm sau mỗi phiên làm việc

- Hôm nay có điều gì về NEC, đối tác, giá, quy trình mà skill chưa có không?
- Sao có sửa cách mình viết hoặc thiết kế không?
- Có số nào trong skill đã cũ không?

Nếu có, đề xuất cập nhật ngay.

---

## 18. NHẬT KÝ PHIÊN BẢN

- **v1.0 – 07/10/2026.** Khởi tạo từ các nguồn sau:
  - dự án NEC x Intrepid;
  - Credential 08/2026;
  - bảng giá V.3 ngày 13/08/2026;
  - file Thinking của Partnership Manager;
  - bộ prompt Tái kích hoạt khách cũ & partner cũ;
  - đề xuất tái cấu trúc mô hình v2 ngày 01/10/2026;
  - prompt Claude Design cho deck tái cấu trúc;
  - mẫu thỏa thuận bảo mật NEC ngày 22/09/2026.

- **v1.1 – 21/10/2026.** Cập nhật bộ nhận diện và tài liệu năng lực mới; giữ nguyên chuyên môn trình bày slide:
  - Mục 13 viết lại theo NEC Brand Guideline 09/2026 và Presentation Template: Roboto, Vibrant Orange `#FF5400`, 4 nền N1–N4, logo và đồng thương hiệu, đầu trang A/B/C, 27 thành phần, kho bố cục thêm L41–L50, mã ảnh mới CR-, EV-, SD-, TP-, GL-. Bỏ đỏ `#E60012`, Unbounded, Be Vietnam Pro, khối N đồng đỏ.
  - Mục 14.2, 14.3: khuôn prompt đổi tài liệu đính kèm và hệ thiết kế; giữ nguyên khuôn kịch bản 9 mục.
  - Mục 2.1, 2.2: định vị O2O, tầm nhìn, sứ mệnh, giọng thương hiệu; số liệu và case từ Credential T10.2026, Event Credentials 2026, Set Design & Production Credentials; bảng số liệu mâu thuẫn (diện tích, xưởng, nhà sáng tạo, nhân sự, go-live).
  - TheraBreath đổi theo Credential T10.2026: ROAS 8+, ROI 3+ (bản cũ ghi lợi nhuận đầu tư 2+).
  - Mục 2.9 thêm OneAds Digital; mục 7 thêm mô hình 15 – tài trợ sự kiện bằng dịch vụ.
  - Nguồn: Brand Guideline 22/09/2026, Presentation Template, Credential T10.2026, Event Credentials 2026, Set Design & Production Credentials, bộ Full Logo PNG.

- **v1.2 – 06/11/2026.** Rút từ deck Hội thảo TikTok Shop ngành Nhà cửa & Đời sống và đề xuất Wilmar CLV, Nestlé Việt Nam; Sao duyệt:
  - Mục 2.2: thêm số lệch TheraBreath (bản ENG Company Credentials ghi ROAS 6,2, ROI 2,0) và cảnh báo con số "tiết kiệm đến 65%" trong Partnership Proposal 2026.
  - Mục 2.3: thêm gói 8 dịch vụ 12 tháng theo Partnership Proposal 2026; ghi rõ ưu đãi cũ đã hết hạn, không nêu giá và địa điểm Ecom Center ra ngoài.
  - Mục 2.9: thêm Wilmar CLV và Nestlé Việt Nam – P1, 82 điểm, đang soạn đề xuất 11/2026.
  - Mục 12.6 mới: tuân thủ nội dung theo ngành – Nghị định 100/2014 về sản phẩm dinh dưỡng trẻ dưới 24 tháng, công bố sức khỏe, khách cùng ngành.
  - Mục 13: Unbounded được dùng lại làm font tiêu đề dự phòng trong hướng Credential; mục 13.10 mới – font SVN-Outer Sans, màu đo từ Credential, 5 luật dẫn ánh nhìn, nền FM-00…FM-06, thành phần rút từ Credential.
  - Mục 13.8: thêm mã ảnh ngành Nhà cửa & Đời sống.
  - Nguồn: pdffonts Credential T10.2026, Partnership Proposal 2026, ENG Company Credentials 2026, PLO, LawNet, 24hMoney.
  - Tách mục 13 và 14 sang skill mới `growthops-deck-design` để skill gọn, dễ lưu; Sao chọn cách tách.

- **v1.3 – 10/11/2026.** Rút từ bộ prompt Chuyên đề 2 "Kỹ năng livestream bán hàng chuyên nghiệp", hội thảo Vĩnh Long 13/11/2026; Sao yêu cầu:
  - Mục 12.4, 12.5: bản tiếng Việt dùng thẳng thuật ngữ chuyên ngành tiếng Anh, không mở ngoặc hai chiều, câu chữ đầy đủ nghĩa – thay quy tắc 100% tiếng Việt.
  - Mục 2.2: thêm dòng tên cơ quan quản lý đang kiện toàn (không dùng logo TIMC); số TMĐT 6 tháng đầu 2026 đã kiểm nguồn (Metric, YouNet ECI); số OCOP Vĩnh Long.
  - Mục 2.9: thêm chương trình với Cục Thông tin điện tử và Chuyển đổi số – hội thảo Vĩnh Long 13/11/2026.
  - Skill `growthops-deck-design` lên v1.3: thêm 13.11 bộ 3 file nguồn chuẩn và 13.12 deck hội thảo cùng cơ quan nhà nước.
  - Nguồn: kế hoạch hội thảo 22/09/2026, file TVH Media × Vitamin Network, VnBusiness, Việt Nam News.