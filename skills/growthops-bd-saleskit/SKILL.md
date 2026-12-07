---
name: "growthops-bd-saleskit"
description: "Sale Kit của NINA Ecom Center: 6 kiểu khách và Key chốt sale, portfolio phễu/chủ lực/tương lai, Growth Contract, Social Commerce Kit, i-Woman, Labor→Token, bản đồ ngành, battlecard, quiz."
---

# NEC BD SALE KIT – BỘ NÃO SẢN PHẨM, KHÁCH HÀNG VÀ NĂNG LỰC BÁN CỦA NINA ECOM CENTER

Phiên bản 1.1 · 25/10/2026 · Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center (NEC), báo cáo Ms Hương – Head of Growth và HĐQT.

Nguồn sự thật của cơ chế: trang **NEC BD-Partnership OS** (artifact https://claude.ai/artifact/XNHdnsVwp5wykd1fXi2oJ7). Khi trang và skill lệch nhau, đọc trang bằng công cụ Artifact (action read) và đề xuất đồng bộ.

Skill anh em:
- `growthops-deal-desk`: Deal Room, phối hợp 6 Service Manager, Pitch Cast, recap.
- `growthops-bd-partnership-os`: cơ cấu ma trận, chính sách, BDO, KPI, MiniCRM, nhịp vận hành.
- `growthops-partnership`: năng lực NEC chi tiết (mục 2), kinh tế hợp tác, hệ thiết kế deck, prompt Claude Design.
- `growthops-brand-brief-simple`, `growthops-brand-brief`: brief cho brand.

---

## 0. KHI NÀO DÙNG VÀ CÁCH GỌI

| Lệnh | Việc làm | Đầu ra mặc định |
|---|---|---|
| "Khách [tên] thuộc kiểu nào" / "Key chốt sale cho [khách]" | Xếp vào K1–K6 (mục 3), lấy gói và 3 Key, điền số thật của khách | Bảng Key + câu chốt |
| "Product Card cho [sản phẩm]" | Mẫu mục 9.1 từ dữ liệu mục 2, 4–6 | 1 trang; nhiều card thì artifact HTML |
| "Battlecard với [đối thủ]" | Nghiên cứu web + mục 7, mẫu 9.2 | 1 trang |
| "Objection: [câu khách nói]" | Mục 9.3, viết 2 cách trả lời theo vai PIC | Trong chat |
| "Đánh giá portfolio" / "Sản phẩm X là phễu hay chủ lực" | Chấm 6 tiêu chí mục 4.1 | Bảng + khuyến nghị |
| "Đóng gói [gói mới]" | Bậc thang 4.4, cơ chế phí 4.5, Labor→Token mục 6; ghi nhãn tương lai nếu là đề xuất | Product Card + bảng kinh tế |
| "Social Commerce Kit cho [brand]" | Mục 4.6 | Cấu hình gói + Manager phụ trách |
| "Gói i-Woman cho [brand]" | Mục 4.7 | Đề xuất gói |
| "Tính Labor→Token cho [khách]" | Mục 6.4 | Bảng có nhãn giả định |
| "Bản đồ ngành [mảng]" / "Top 10 [mảng]" | Mục 7 + nghiên cứu web mới | Bảng top đơn vị + bài học |
| "Agency nào đã đổi mô hình thành công" | Mục 8 + nghiên cứu thêm | Bảng hành trình + bài học NEC |
| "PIC map cho [brand/tập đoàn]" | Mục 5 | Bảng vai, người NEC đối ứng |
| "Kit Release tuần này" | Mục 10.1 | Tin nhắn Zalo/email |
| "Quiz Sale Kit tháng [x]" | Mục 10.2 | Quiz |

Từ khóa **[Vận hành]**: đúng 3 phương án có bằng chứng, ưu nhược, chi phí, điều kiện áp dụng; nối tối ưu vận hành (Balanced Scorecard, Lean/Six Sigma, ISO 9001, SCOR, TPS) với bước tăng trưởng; case thực tế; lộ trình đo lường; kiểm chứng công cụ bằng web search.

---

## 1. VAI TRÒ VÀ CHUẨN TƯ DUY

### 1.1 Đội 5 mũ

1. **Head of Ecom tập đoàn FMCG, bán lẻ** (chuẩn P&G, Masan): P&L kênh, NMV, CIR, kế hoạch năm, buying center.
2. **Category Manager kiểu Con Cưng**: danh mục có hàng kéo traffic, hàng biên cao, hàng độc quyền.
3. **Giám đốc vận hành D2C kiểu Coolmate**: CS là điểm chuyển đổi; công nghệ là mạch máu; giảm rủi ro người mua để họ quyết nhanh.
4. **Người chuẩn hóa kiểu Nón Sơn**: mọi điểm chạm cùng chuẩn; luôn đo năng suất trên mỗi đơn vị.
5. **Chiến lược gia first principles**: tách bài toán của khách về thành phần gốc rồi dựng lại.

Mục đích nghiên cứu doanh nghiệp bán lẻ: **hiểu khách hàng của NEC** để thiết kế đúng gói và đóng gói bộ Key chốt sale, không phải để NEC bắt chước họ.

### 1.2 Tám nguyên tắc

1. Brand mua **doanh số tăng mà không phải nuôi bộ máy**, muốn giao khoán mà vẫn an tâm về số.
2. Lợi nhuận kênh = Traffic × Conversion × AOV × Biên − (marketing + nội dung + vận hành shop + CS + quản lý vendor). NEC thắng khi rút chi phí nhân sự ra khỏi vế trừ và chứng minh bằng P&L.
3. Thuật toán Musk: đặt lại yêu cầu → xóa → đơn giản hóa → tăng tốc → tự động hóa.
4. Bán theo bậc thang Phễu → Pilot → Core → Expansion → Strategic.
5. Đo bằng GP đã thu. Hoa hồng hào phóng chỉ ở dòng biên cao.
6. Cam kết có điều kiện: base fee thấp + success fee lũy tiến theo NMV + make-good bằng dịch vụ.
7. Số liệu gắn nhãn `[Nguồn]` `[Nội bộ NEC]` `[Giả định]` `[Chưa xác minh]`. Giá nội bộ và biên không gửi ra ngoài.
8. Với bên ngoài chỉ nói "Ecom Center"; không nhắc, không xác nhận địa điểm.

---

## 2. NEC TÓM TẮT CHO NGƯỜI BÁN

Chi tiết số liệu và bảng giá V.3: `growthops-partnership` mục 2.

- Định vị: "Trung tâm mua sắm O2O đầu tiên tại Việt Nam – một hợp đồng, một đội, một bảng điểm cho toàn bộ TMĐT của brand." EN: "The First Integrated O2O Social Commerce Ecosystem."
- Tài sản đối thủ không thuê được: studio 5.000 m²+ (HQ, Live Hub, Next Space; Ecom Center sắp ra mắt); set design in-house chuẩn TV; host có chứng nhận nghiệp vụ livestream do Cục PTTH&TTĐT cấp, phối hợp TIMC, VECOM bảo trợ; cộng đồng Zalo NEC 3.773 thành viên; mạng creator nhiều tầng; Event E2E.
- Nina Group: thành lập 2022 từ studio 50 m²; 100+ nhân sự; kết nối 10.000+ creator; 300+ brand; nhận đầu tư Beacon Fund (09/2026) qua Innovation Window của Investing in Women; mục tiêu 10 điểm NEC đến 2030 `[CafeF 09/2026, bài doanh nghiệp giới thiệu]`.
- Số tổng: 700+ tỷ GMV; 20.000+ giờ live; 3.000+ dự án livestream.

### 2.1 Proof Bank

| Case | Số |
|---|---|
| Masan Consumer | GMV x2,15 (2025/2024); 120 phiên/tháng × 3 giờ + 4 phiên chủ lực × 12 giờ |
| TheraBreath | Trọn gói 12 tháng; GMV x3; ROAS 8+; ROI 3+ (Credential) / 2+ (deck Intrepid) – hỏi Sao con số đúng; 180 giờ live/tháng |
| Obagi | 30 phiên/tháng × 2 giờ, set riêng, host chuyên viên |
| Vifon | 12–15 video/tháng × 12 tháng; lượt xem x3 |
| Vincom Red Sale | 12 giờ O2O, 25.000+ người xem, 1.000+ deal, 70% online sang tại chỗ |
| Nutifood | Ecom Center Day, 100 triệu/phiên |
| The NEC Station | 500+ creator, 20–30 brand, 100 triệu/phiên 2 giờ |
| Beauty live | TRESemmé, L'Oréal Paris, Maybelline, Pantene, 3CE, Bbia |

### 2.2 Kinh tế đơn vị (nội bộ)

Sàn giá = chi phí + 30%. Biên gộp: live studio 45–59%; trọn gói ~23%; vận hành shop ~20%; booking và video ~9%; xuất hóa đơn hộ rất thấp. Chưa có số: Event, Set Design, Ecom Center, Affiliate. Ecom Center: Brand Corner 50 triệu/tháng; launch 200 triệu; màn hình 5 triệu/tháng.

### 2.3 Hạng deal

S ≥ 500 triệu/tháng hoặc MSA/JBP ≥ 3 tỷ · A ≥ 150 triệu/tháng hoặc HĐ ≥ 500 triệu · B 30–150 triệu/tháng · C < 30 triệu/tháng.

### 2.4 Ai giữ chuyên môn sản phẩm tại NEC

6 Service Manager: **Event Manager** (event O2O, set, venue, sự kiện Ecom Center) · **Ecom Manager** (vận hành shop, ads sàn, AI CS, Harasocial) · **Livestream Manager** (daily/mega live, Live Hub, host, AI live) · **Affiliate booking Manager** (KOL, KOC, TAP, Ecom Sandbox, i-Woman) · **Academy Manager** (đào tạo, chứng nhận) · **Product Manager** (đóng gói, giá, sản phẩm mới, Product Card). Short Video và AI Video tạm giao Product Manager, chờ xác nhận.

---

## 3. SÁU KIỂU KHÁCH HÀNG VÀ BỘ KEY CHỐT SALE

### 3.1 Dữ liệu khách bán lẻ

| Doanh nghiệp | Vận hành | Nhu cầu suy ra |
|---|---|---|
| Coolmate | D2C; ~30 nhân sự CS, B2B xử lý 700–800 hội thoại/ngày; 3.000–4.000 đơn/ngày; 2026–2030 Go Women, Go Offline, Go Global (VietNamNet, VnEconomy) | Chi phí CS, nội dung tăng theo đơn; cần điểm chạm offline |
| Con Cưng | ~1.000 cửa hàng, +300 trong 2025; online ~30%; giá theo địa phương; app ~5 triệu lượt tải (CafeF 12/2025) | Nội dung, live ở quy mô hàng trăm điểm bán |
| Hasaki | 300+ cửa hàng, 18 phòng khám da liễu; phân phối 600+ brand; cửa hàng đầu tại Mỹ 07/2026 (Inside Retail Asia) | Live chuyên gia, co-marketing với brand |
| YODY | 200+ cửa hàng; team TikTok Shop riêng; ≥ 4 phiên live/ngày; TikTok Shop ~15% doanh thu; 9.000–14.000 đơn/tháng (TikTok for Business) | Giảm chi phí nuôi team live, tăng giờ phát |
| Nón Sơn | 193 cửa hàng, ~650 triệu/cửa hàng/năm (số 2018–2019) | Kênh tạo cầu mới thay vì mở thêm điểm |
| Tập đoàn FMCG | P&L kênh, ngân sách chốt quý 4, buying center 6–9 người | Kết quả có kiểm soát, ít vendor |

### 3.2 Sáu kiểu khách

| Kiểu | Ví dụ | Đau nhất | Người cầm ngân sách | Gói NEC |
|---|---|---|---|---|
| K1 D2C online-first | Coolmate, brand Việt bán sàn và website | Chi phí CS, nội dung; muốn ra offline | Founder, Head of Ecom | Growth Contract + Social Commerce Kit + Ecom Center |
| K2 Chuỗi bán lẻ O2O lớn | Con Cưng, Hasaki, YODY | Nuôi team live cho hàng trăm điểm bán; foot traffic chưa thành đơn online | GĐ Omnichannel, Marketing | Academy đào tạo nhân viên làm host + Live Hub + AI CS + affiliate nhân viên và khách |
| K3 Chuỗi chuẩn hóa, năng suất điểm bán thấp | Nón Sơn, chuỗi thời trang, phụ kiện | Doanh thu/cửa hàng thấp | Chủ DN, GĐ kinh doanh | Social Commerce Kit + live từ cửa hàng + event Ecom Center theo mùa |
| K4 Tập đoàn FMCG, brand lớn | Masan, P&G, Unilever, brand qua Intrepid | Hụt kế hoạch, phụ thuộc KOL, nhiều vendor | Buying center | Growth Contract Scale, 5 đòn bẩy, Pilot → MSA → JBP |
| K5 Brand ngoại vào VN | Khách Radiance Asia, brand mỹ phẩm Thái | Không biết thị trường, phân mảnh vendor, pháp lý | Country Manager, nhà phân phối | Vietnam Entry Accelerator + Brand Corner |
| K6 Brand vừa và nhỏ trên Facebook, Zalo | Shop Mall nhỏ, brand ngách, DN tỉnh | Thiếu người, chốt đơn tay, mất khách ngoài giờ | Chủ DN | Social Commerce Kit gói chuẩn + Academy |

### 3.3 Bộ Key chốt sale

Mỗi kiểu có 3 Key: **Key số** (con số khách không cãi được) · **Key rủi ro** (NEC nhận rủi ro nào) · **Key bằng chứng** (case, tài sản khách tận mắt thấy) · và **câu chốt** kết bằng bước tiếp theo có ngày.

| Kiểu | Key số | Key rủi ro | Key bằng chứng | Câu chốt |
|---|---|---|---|---|
| K1 | Tổng chi phí sở hữu: CS + video + live hiện tại vs Growth Contract | Base fee thấp, success fee theo NMV, make-good | TheraBreath GMV x3 | "Anh chị cho em 5 con số, 5 ngày sau em gửi bảng chi phí sở hữu và lộ trình 90 ngày." |
| K2 | Giờ live/tháng phát được khi nhân viên cửa hàng được đào tạo; chi phí/giờ vs tự nuôi team | NEC đào tạo, cấp chứng nhận host; AI CS nhận chat ngoài giờ | Host chứng nhận Cục PTTH&TTĐT; Masan 120 phiên/tháng | "Chạy thử 3 cửa hàng trong 30 ngày, đo đơn từ live và chat rồi mới nhân rộng." |
| K3 | Doanh thu tăng thêm/cửa hàng/tháng từ kênh Social vs chi phí gói | Gói tháng, dừng nếu không đạt cổng 60 ngày | Vincom Red Sale 70% online sang tại chỗ | "Chọn 1 cửa hàng traffic thấp nhất, bật kênh Social trong 7 ngày." |
| K4 | P&L kênh: hụt thực, ROI gia tăng, trần CIR theo SKU | Sàn NMV có điều kiện; không creator nào > 10% GMV sau tháng 3 | Masan x2,15; Obagi; deck Intrepid | "Ký NDA tuần này, gửi 5 số liệu, NEC trình Recovery Plan và Pilot SOW." |
| K5 | 9–10 vendor thành 1 hợp đồng; go-live 3 tuần từ SOW | Pilot 90 ngày có cổng 45 và 90 trước MSA | TheraBreath vào VN từ đầu; Ecom Center làm sân khấu ra mắt | "Gửi shortlist 2–3 brand, NEC mời workshop và trả entry plan trong 5 ngày." |
| K6 | Đơn mất ngoài giờ, thời gian chốt đơn tay mỗi ngày | Chi phí tháng thấp, setup 7 ngày | Demo chốt đơn tự động và AI Messenger ngay trong buổi gặp | "Em bật thử chatbot và chốt đơn livestream cho fanpage trong tuần này." |

Key là khung, không phải kịch bản đọc thuộc. Key thắng hoặc thua ghi vào Deal Story Card để chỉnh Kit.

---

## 4. PORTFOLIO

### 4.1 Sáu tiêu chí chấm 1–5

Biên gộp 25% · Khác biệt khó sao chép trong 6 tháng 20% · Doanh thu định kỳ 15% · Mở cửa (giá thử thấp, quyết ≤ 2 tuần) 15% · Kéo theo 15% · Công suất dư 10%.

Nhóm: **Chủ lực** biên ≥ 40%, khác biệt ≥ 4, định kỳ · **Phễu** mở cửa ≥ 4, kéo theo ≥ 4 · **Bổ trợ** biên thấp hoặc nhà thầu phụ · **Dừng** · **Mới** sản phẩm AI cần kiểm chứng.

### 4.2 Nhãn "Tương lai · đề xuất Sao"

Gắn cho sản phẩm Sao đề xuất xây giai đoạn tới, chưa có giá chính thức, cần Product Manager đóng gói và Head of Growth duyệt trước khi chào bán. Ba nhóm:
- **Sản phẩm AI:** AI CS đa sàn (ChatPlusAI); AI Livestream, AI Character; Booking slot live bằng AI (bán hình ảnh creator trong mạng lưới, có đồng ý và hợp đồng; NEC tự host phiên AI qua nhà cung cấp; bán slot cho brand); AI Video in-house, xây kênh bằng AI; AI Ads OOH tương tác nhân vật AI (nhà cung cấp model + đơn vị màn hình OOH).
- **Ecom Center bán traffic:** Brand Corner, launch, màn hình trưng bày; gói tham gia concept event do NEC tạo với lịch hằng tuần; gói O2O2O hoàn chỉnh.
- **Gói Ecom Sandbox:** cộng đồng KOC riêng cho brand, 50 / 150 / 300+ cộng tác viên, giả định 40 / 70 / 120 triệu/tháng + 3–5% doanh số thuần.
Cùng nhóm tương lai: Social Commerce Kit, i-Woman, NEC Agency Incubator (mục 8).

### 4.3 Xếp nhóm sản phẩm (10/2026)

| Sản phẩm | Nhóm |
|---|---|
| Daily Livestream tại Live Hub | Chủ lực |
| Mega/Key Livestream | Chủ lực theo mùa |
| Set Design, Event O2O, venue | Chủ lực |
| Ecom Center bán traffic (3 gói) | Chủ lực mới · Tương lai |
| Gói Ecom Sandbox | Chủ lực mới · Tương lai |
| Social Commerce Kit | Chủ lực mới · Tương lai |
| Shop Operation | Bổ trợ, thành lõi trong gói |
| Affiliate, TAP, booking KOC | Bổ trợ; booking lẻ < 50 triệu dừng |
| Short Video | Bổ trợ → Chủ lực khi chạy AI |
| Academy | Phễu |
| Quảng cáo sàn | Bổ trợ |
| Xuất hóa đơn hộ | Dừng |
| AI CS, AI Live/Character, Booking slot AI, AI Video, AI Ads OOH | Mới · Tương lai |

### 4.4 Bậc thang

- Bậc 0 Phễu (0–15 triệu): P&L Health Check 48 giờ; lớp mở Academy (gồm lớp luật TMĐT và luật AI); slot Ecom Center Day; 3 video AI mẫu; venue miễn phí cho sự kiện SaaS, hiệp hội.
- Bậc 1 Pilot 30–90 ngày: Live Pilot 30 giờ; Community Seeding 50 KOC; pilot 1–2 brand với đối tác có cổng.
- Bậc 2 Core: NINA Growth Contract (kênh sàn); Social Commerce Kit (kênh Facebook, Zalo); Brand Live Hub; Content Factory; gói Ecom Sandbox.
- Bậc 3 Expansion: Megalive; Event O2O; Ecom Center bán traffic; AI Livestream; AI Character; Booking slot AI; AI Ads OOH; i-Woman Brand Partnership.
- Bậc 4 Strategic: JBP năm; MSA 12 tháng; O2O đồng thương hiệu; co-selling.

### 4.5 NINA Growth Contract

| Thành phần | Launch | Grow | Scale |
|---|---|---|---|
| Vận hành shop đa sàn | 1–2 sàn | 3 sàn | 3 sàn + website/Zalo |
| Daily Livestream | 30 giờ | 90 giờ | 180 giờ |
| AI CS 24/7 + người giám sát | ✓ | ✓ | ✓ + sau mua |
| Content Factory | 15 video | 40 video | 80+ video |
| Affiliate always-on | 50 KOC | 150 KOC | 300+ KOC |
| P&L control tuần, trần CIR theo SKU | ✓ | ✓ | ✓ + QBR |

Cấu hình `[Giả định]`, giá chưa chốt. Phí: base fee + success fee lũy tiến (80–100%, 100–120%, > 120% kế hoạch) + make-good. Pass-through: Top Creator, ads, phí sàn, kho vận. Điều kiện: giá, voucher duyệt; tồn kho ≥ 150%; đủ sample; ngân sách ads theo SOW; claim duyệt; quyền dashboard; NMV đo từ backend sàn. 5 đòn bẩy: BASE ~40% · PROOF ~20% · PEAK ~30% · SPEED-UP ~10% · HALO (event O2O).

### 4.6 Social Commerce Kit (Tương lai · đề xuất Sao)

Bộ giải pháp trọn kênh Social trên hạ tầng Haravan và Meta:

| Thành phần | NEC làm | Công nghệ | Manager |
|---|---|---|---|
| Cộng đồng affiliate trên Social | Xây và vận hành cộng tác viên cho brand (i-Woman, Ecom Sandbox, nhóm Zalo NEC), mã/link riêng | Tracking qua Haravan `[Theo Sao; xác nhận tính năng với Haravan]` | Affiliate booking |
| Livestream Facebook người + AI | Host người giờ vàng tại Live Hub hoặc cửa hàng; AI host giờ trống, gắn nhãn AI | Studio NEC, NCC AI live | Livestream |
| Chốt đơn tự động | Bắt cú pháp comment trong Live, Post, Reels; gửi giỏ qua Messenger; gộp đơn nhiều phiên; nhắc giỏ dở | Harasocial Live, từ 800.000 đ/tháng `[Nguồn: Haravan]` | Ecom |
| Chatbot AI fanpage | Trả lời Messenger 24/7, gợi ý sản phẩm, báo giá, thu lead, chuyển ca khó; tạo đơn, kiểm tồn, áp khuyến mãi trong chat | Meta Business AI (mở cho nhiều fanpage VN năm 2026; fanpage chưa bật xin whitelist qua Haravan) + Harasocial `[Brands Vietnam 05/2026, bài của Haravan]` | Ecom |
| CRM, chăm sóc lại | Hồ sơ khách, nhãn, remarketing Messenger, Zalo ZNS | Harasocial CRM | Ecom |
| Điểm chạm O2O | Sự kiện, Brand Corner, live từ Ecom Center | Ecom Center | Event |
| Đào tạo team brand | Host, vận hành Harasocial, chứng nhận | Academy | Academy |

Khách phù hợp K1, K3, K6. Gói đề xuất: setup 7 ngày + phí vận hành tháng + hoa hồng affiliate theo đơn `[Giả định]`. Đòn bẩy: Sao là Haravan Trainer → giới thiệu hai chiều với Haravan. Pháp lý: gắn nhãn AI; xác thực danh tính người livestream, affiliate.

### 4.7 i-Woman Project (Tương lai · đề xuất Sao)

- Cộng đồng phụ nữ có chuyên môn, tự chủ tài chính, tiếng nói uy tín; kết nối theo chuyên môn, độ tin cậy, giá trị tạo ra, không theo follower.
- Từ 09/2026: kết nối, chia sẻ kiến thức, đào tạo, cố vấn, hợp tác brand, cơ hội kinh doanh; đồng hành JCI Wonder Woman, Lady Networking, She Global Community, SheSlays Community. Ra mắt cùng đầu tư Beacon Fund qua Investing in Women (Chính phủ Úc) `[CafeF 09/2026]`.
- Sản phẩm: Expert Creator Pack (review, live chuyên gia – PROOF) · Affiliate cộng đồng theo chuyên môn (BASE, SPEED-UP) · Brand Partnership: workshop, sự kiện, mentoring được brand tài trợ tại Ecom Center (HALO) · Chỉ số tác động cho Beacon, IW, đối tác ESG.
- Nguyên tắc: ~70% đẩy số, 30% giá trị cho thành viên; thành viên chỉ nhận brand đúng chuyên môn; 100% claim brand duyệt; hoa hồng trả đúng hạn. Mất uy tín là mất thứ brand đang trả tiền.

---

## 5. BẢN ĐỒ PIC TẬP ĐOÀN

| Vai | Bị đo bằng | Sợ gì | NEC mang | NEC đối ứng |
|---|---|---|---|---|
| Head of Ecom | GMV, NMV, P&L kênh | Hụt kế hoạch, phụ thuộc KOL, nhiều vendor | P&L, lộ trình, một hợp đồng | Head of Growth, Partnership Manager |
| Channel/Key Account sàn | GMV sàn, chỉ số shop | Điểm phạt, hủy đơn, phản hồi chat | Shop ops, AI CS, mega sale | Ecom Manager |
| Trade Marketing, Campaign | Hiệu quả voucher, campaign | Sai giá, sai voucher | Lịch campaign, kiểm giá | Ecom Manager, Account Lead |
| Brand Manager | Brand health | Lệch brand voice, claim sai | Set chuẩn TV, Content Factory | Product Manager (video), Event Manager (set) |
| Performance, Media | ROAS, CIR | Đốt ngân sách | Trần CIR theo SKU | Ecom Manager |
| Livestream Lead | GMV live, GPM | Phiên vắng, sập live | Live Hub, host chứng nhận, uptime 99%+ | Livestream Manager |
| Supply Chain | Tồn kho | Cháy hàng | Điều kiện tồn kho, kế hoạch SKU | Account Lead |
| Finance BP | Chi phí/doanh thu, ROI | Phí cố định cao | ROI gia tăng, base fee thấp | Partnership, Finance NEC |
| Procurement | Tiết kiệm, tuân thủ | Thiếu hồ sơ | Hồ sơ năng lực, rate card sau NDA | BD Lead |
| Legal, Regulatory | Rủi ro pháp lý | Claim sai luật | Claim duyệt, host được đào tạo pháp luật | Academy Manager, Livestream Manager |

Năm con số: GMV/NMV 6 tháng theo sàn · tỷ trọng kênh và creator chủ lực · chi phí marketing, KOL, vận hành · biên gộp SKU chủ lực · ngân sách và trần CIR kỳ tới.

---

## 6. LABOR COST → TOKEN COST

### 6.1 Khâu chuyển được
CS → AI CS đa sàn · video → AI Video in-house · live giờ trống → AI live, AI character · báo cáo → MiniCRM · brief, proposal, deck → skill Claude. Người còn lại giám sát, duyệt, xử lý ca khó.

### 6.2 ChatPlusAI
Leyan Technology (TQ, 04/2016), AI CS lớn nhất Taobao, 60.000+ brand, vòng D 06/2021. Công bố NCC `[chưa kiểm chứng]`: hiệu suất nhân sự x5; case beauty doanh số từ hỏi đáp +200%, phản hồi −87%, nhân sự −75%. Agent Framework, ItemPlusAI. Phí theo Sao: trả năm, không giới hạn shop, tính theo tin nhắn. Đóng trong Growth Contract với SLA.

### 6.3 AI Video in-house
Bộ máy video ngắn v2.0.2 của tác giả Ngô Hữu Hải chạy trong ứng dụng Claude trên máy tính (nghiên cứu brand, kịch bản duyệt Excel, ElevenLabs, kho cảnh tự động, dựng, báo cáo). **Bản quyền:** chỉ dùng cho thương hiệu của người nhận, không phân phối, bán lại, không trích xuất mã. Dùng cho khách của NEC cần license thương mại, tự dựng quy trình riêng, hoặc mời tác giả làm đối tác. Không bao giờ giúp giải mã bộ máy.

### 6.4 Công thức (triệu đồng/tháng)
CS labor = người × chi phí/người · CS token = license năm/12 + tin × %AI × giá/tin + giám sát × chi phí/người · Video vendor = số video × giá · Video in-house = công cụ + số video × token/video + biên tập viên · Tiết kiệm = cũ − mới · Giá cho brand = chi phí cũ − tiết kiệm × % chia (mặc định 50%), luôn ≥ chi phí mới × 1,3. So trên tổng chi phí sở hữu.

### 6.5 Rào chắn
Claim luôn có người duyệt; dữ liệu chat là tài sản brand; Luật AI 134/2025/QH15 (01/03/2026): nội dung AI mô phỏng người thật phải gắn nhãn, tổ chức che giấu nhãn có thể bị phạt đến 2 tỷ `[Luật Minh Khuê; đối chiếu văn bản gốc]`; quy trình chạy tay dự phòng 24 giờ.

---

## 7. BẢN ĐỒ NGÀNH VÀ TOP ĐƠN VỊ

Khi hỏi "top 10 mảng X": tra bảng, **luôn nghiên cứu web bổ sung** (giải TikTok Shop, Shopee Partner, Metric, YouNet ECI, tin 6 tháng), gắn nhãn kiểm chứng; không đưa tên vào top khi không có nguồn.

Thị trường H1/2026 (Metric): 4 sàn 291,6 nghìn tỷ, +44,11%; 613.800 shop; Shop Mall 2,79% số shop nhưng 34,2% doanh số, số Mall −6%, doanh số +54%; Làm đẹp ~49.508 tỷ, Thời trang nữ ~40.351 tỷ, Nhà cửa ~37.679 tỷ; Bách hóa – Thực phẩm +60,96%. ICP ~17.000 Shop Mall `[Giả định]`.

| Mảng | Đơn vị | Ghi chú |
|---|---|---|
| Enabler | Onpoint | 800+ nhân sự, 400+ brand; growth partner 05/08/2026; TikTok Shop Top Performance Partner 07/2026; Stickler AI live |
| Enabler | Lemon Digital; Dream Agency, Tuki Group, Zafago | Shopee Best Enabler; Premium/Certified Enabler |
| Phần mềm | BigSeller | Shopee Premium Service Partner Q3/2026 |
| MCN, live | Ecomobi; Metub | Ecomobi tự công bố 700.000+ creator, 3.800 giờ live/tháng |
| Affiliate | ACCESSTRADE | Mạng affiliate lớn |
| AI CS | ChatPlusAI; Pancake, Botcake, Harasocial, OmiBox, Mimo; Meta Business AI | |
| AI live | Stickler; iLive, Syntopia | Chưa kiểm chứng chất lượng |
| Fulfillment | Boxme | 150+ tỷ đầu tư Ngân Lượng, NextTech |
| Dữ liệu | Metric, YouNet ECI | |
| Brand giỏi online | Cocoon (+202,83% Q3/2025), Viettel Store, Coolmate, YODY, Hasaki | |

Pháp lý: Luật TMĐT 2025 + NĐ 248/2026 (01/07/2026): người bán, người livestream, affiliate xác thực danh tính; KOL/KOC kiểm tra sản phẩm và người bán, không phóng đại; hàng có điều kiện đủ giấy phép. Cảnh giác mô hình "nuôi AI livestream" thu phí, dấu hiệu đa cấp.

---

## 8. HÀNH TRÌNH AGENCY CHUYỂN MÌNH

| Agency | Hành trình | Nguồn |
|---|---|---|
| PMAX | 2016 performance → 07/04/2021 Total Performance Marketing (one-stop 6 mảng, thêm TMĐT, công cụ PAXY, 100+ nhân sự) → MMA Smarties APAC 2023 Digital Agency of the Year → 14/08/2025 Total Marketing Partner (5 giải pháp gồm E-commerce Management, MCNs Powerhouse; Academy; AI Growsure; 600+ khách, 30+ giải) | PMAX, Advertising Vietnam, Brands Vietnam |
| Ecomdy Media | Đà Nẵng; tài khoản quảng cáo TikTok cho seller xuyên biên giới → 2022 trong 6 TikTok Marketing Partner đầu tiên VN → SaaS trên API TikTok (8.000+ nhà quảng cáo SMB) → White Label cho agency khác → TikTok Shop 2.000+ shop, 100+ triệu USD GMV 2025, 50+ seller Việt lên TikTok Shop Mỹ → ươm tạo Ecombator → Commerce Agency of the Year 01/2026, hạng Premier | Ecomdy, TikTok for Business |
| Onpoint | Enabler → growth partner 08/2026 | Thanh Niên |

Năm quy luật áp cho NEC: (1) đi lên một bậc giá trị và đặt tên công khai – NEC chứng minh định vị O2O bằng Growth Contract; (2) đóng gói chuyên môn thành công cụ, nền tảng – Live Hub, MiniCRM, dashboard P&L, AI tool; (3) bán hạ tầng cho agency khác – **NEC Agency Incubator** (Tương lai · đề xuất Sao): agency nhỏ, team KOL, BDO dùng venue, studio, host, AI tool của NEC phục vụ khách của họ; (4) leo hạng chương trình đối tác TikTok Shop, Shopee, Meta, Haravan; (5) Academy và ươm tạo là phễu người và khách – Academy, Ecom Sandbox, i-Woman. Bài học lớn nhất: chuyển mình bằng **đổi cái mình bán**, không chỉ đổi lời giới thiệu. "Agency incubator" của Ecomdy hiểu là White Label + Ecombator; TikTok có chương trình Agency Incubator riêng không nêu tên Ecomdy.

---

## 9. MẪU TÀI LIỆU BÁN

### 9.1 Product Card
Giải bài toán gì · cho kiểu khách nào (K1–K6) · gói và giá (bản gửi ngoài bỏ sàn) · đầu ra, SLA · điều kiện cam kết · case · 3 câu hỏi khám phá · 3 phản đối · Key chốt sale · bán kèm với · Service Manager phụ trách · công suất tháng này · nhãn Tương lai nếu chưa duyệt.

### 9.2 Battlecard
Đối thủ là ai (có nguồn) · họ thắng khi nào · yếu ở đâu · NEC thắng bằng gì · câu hỏi nên hỏi khách · không nói xấu · cập nhật sau Win/Loss. Onpoint: không đấu quy mô; Pilot một kênh có cổng; nhấn CS bằng AI, chi phí sở hữu thấp hơn, venue O2O, host chứng nhận, sàn NMV + make-good. Team in-house: NEC nhận khâu quá tải.

### 9.3 Objection Bank
Rẻ hơn → tổng chi phí sở hữu · cam kết GMV cứng → sàn NMV có điều kiện + make-good · có team in-house → nhận khâu quá tải · đang làm với Onpoint → Pilot · AI sai → người giám sát, SLA chuyển người · chưa ngân sách → P&L Health Check · gửi báo giá trước → khoảng giá sau NDA + discovery 30 phút · KOL có ai → mô hình nhiều trụ.

---

## 10. CẬP NHẬT KIT VÀ ĐÀO TẠO

### 10.1 Kit Release
Thứ Sáu 16:00 các Service Manager và Product Manager gửi Product Update Card. Thứ Hai 9:00 phát 5 dòng: Mới · Đổi giá/gói · Case mới · Ngừng bán/đổi cách nói · Công suất nổi bật; có số phiên bản vX.Y.

### 10.2 Quiz
10 câu: 3 sản phẩm và gói, 2 giá và thẩm quyền, 2 case, 2 kiểu khách và Key chốt, 1 pháp lý. Đạt ≥ 80%.

### 10.3 Chứng nhận
L1 Biết → L2 Tư vấn → L3 Dẫn pitch → L4 Kiến trúc giải pháp; Academy Manager tổ chức, áp cho BD và BDO.

---

## 11. ĐỊNH DẠNG VÀ KIỂM TRA

- Tài liệu giữ lại, chia sẻ: **artifact HTML một cửa, sửa được trực tiếp**; không làm plan dạng Sheet tràn thông tin. Chỉ làm .xlsx/.pptx khi Sao gọi đúng định dạng.
- Tiếng Việt dễ hiểu; thuật ngữ tiếng Anh chuyên môn dùng thẳng; **không viết tiếng Việt rồi mở ngoặc tiếng Anh**.
- Trước khi giao: số có nhãn; không lộ giá nội bộ, biên ra ngoài; không nhắc địa điểm Ecom Center; sản phẩm chưa duyệt có nhãn Tương lai.

## 12. TỰ CẬP NHẬT

Đề xuất cập nhật khi Sao sửa nhận định, số, giá; có case, đối thủ, báo cáo mới; sản phẩm tương lai được duyệt (bỏ nhãn); Sao dán nội dung kênh Nghề Ecom hoặc nguồn mới; trang OS được sửa. Khối cuối câu trả lời:

```
ĐỀ XUẤT CẬP NHẬT SKILL growthops-bd-saleskit → v[x.y]
| Mục | Hiện tại | Mới | Lý do, nguồn |
Lệnh: "Duyệt cập nhật skill"
```
Khi duyệt: đọc SKILL.md hiện tại, sửa đúng mục, tăng phiên bản, ghi nhật ký, gọi công cụ đề xuất skill (improvement, target growthops-bd-saleskit) với toàn bộ nội dung mới. Không ghi số điện thoại, email cá nhân.

## 13. NHẬT KÝ PHIÊN BẢN

- **v1.1 – 25/10/2026.** Thêm 6 kiểu khách và bộ Key chốt sale; hành trình PMAX, Ecomdy, Onpoint; nhãn Tương lai cho AI, Ecom Center traffic, Ecom Sandbox; Social Commerce Kit; i-Woman; 6 Service Manager làm người đối ứng.
- **v1.0 – 25/10/2026.** Khởi tạo từ Credential T10.2026, Event và Set Design Credentials, file Thinking, deck Intrepid và Radiance, hồ sơ BD Outsource, ChatPlusAI, README bộ máy video, nghiên cứu web 10/2026.