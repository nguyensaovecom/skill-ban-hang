---
name: "growthops-brand-brief-simple"
description: "Brief đơn giản của NINA Ecom Center cho Brand tự điền (kể cả khi gửi qua đối tác như Radiance Asia): câu hỏi vừa đủ có ví dụ, PIC, pháp lý sản phẩm, list SKU focus, mục tiêu & ngân sách, playbook đơn giản; xuất .xlsx chuẩn NINA."
---

# NINA BRAND BRIEF – SIMPLE VERSION

Phiên bản 1.0 · 16/10/2026 · Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center (NEC).
Skill anh em:
- `growthops-brand-brief`: bản đầy đủ (chẩn đoán, PA1/PA2, KPI, gói Must/Should/Nice, deck sơ bộ). Văn phong theo mục 1A của skill đó.
- `growthops-partnership`: năng lực NEC, kinh tế, hệ thiết kế.
Mẫu gốc: brief "NEC – Radiance Brief · Foreign Books" (10/2026), Sao đã duyệt thứ tự tab.

---

## 0. KHI NÀO DÙNG

Dùng khi Sao cần một brief **dạng form để Brand tự điền**, ngắn, có ví dụ mẫu, không cần chẩn đoán sâu:
- Brand đến qua đối tác (Radiance Asia, agency, SaaS): đối tác chuyển file, **Brand là người điền**.
- Brand mới, NEC chưa có buổi trao đổi sâu, cần thông tin chuẩn để lên đề xuất.
- Brand ngoại vào Việt Nam, cần hỏi pháp lý sản phẩm và năng lực cung ứng.

Không dùng skill này khi Sao đã có ghi chú cuộc gọi chi tiết và cần giả thuyết vấn đề gốc, PA1/PA2: dùng `growthops-brand-brief`.

| Lệnh của Sao | Việc làm | Đầu ra |
|---|---|---|
| "Brief simple cho [Brand] ([ngành]), gửi qua [Đối tác]" | Mục 2 | 1 file `Brief_Simple_[Brand]_NEC.xlsx` + 3–5 dòng tóm tắt trong chat |
| "Brief simple tiếng Việt / tiếng Anh" | Như trên, đổi `lang` | 1 file |
| "Đọc brief [Brand] đã điền" | Đọc file, tóm tắt PIC, pháp lý, SKU, mục tiêu, ngân sách, điểm thiếu; đề xuất bước tiếp theo (có thể chuyển sang `growthops-brand-brief`) | Trả lời trong chat |

---

## 1. ĐẦU VÀO

| Thông tin | Nếu thiếu |
|---|---|
| Tên brand (hoặc "[Brand]" nếu đối tác chưa tiết lộ) | Dùng "[Brand]" |
| Ngành hàng và sản phẩm | Hỏi Sao một câu. Không đoán ngành |
| Đối tác chuyển brief (nếu có) | Bỏ trống `brand.partner`: file thành bản gửi thẳng cho Brand |
| Brand Việt hay brand ngoại vào Việt Nam | Suy từ thông tin; brand ngoại thì giữ đủ câu nhà nhập khẩu, seller of record |
| Ngôn ngữ | Brand/đối tác nước ngoài: `en`. Brand Việt: `vi`. Một ngôn ngữ cho cả file |
| Logo NINA | Nếu có Credential PDF: cắt logo (mục 8.3). Không có thì script in chữ "NINA ECOM CENTER" |

Nghiên cứu nhanh (≤ 15 phút, nếu có web): quy định pháp lý của ngành hàng (mục 5), quy mô thị trường, sàn. Mỗi dòng bối cảnh có nguồn. Không có nguồn thì bỏ dòng đó.

---

## 2. QUY TRÌNH (CHẠY LIỀN MẠCH)

1. Chốt brand, ngành, đối tác, ngôn ngữ. Ghi giả định nếu thiếu.
2. Chọn **module ngành** ở mục 5 → lấy câu pháp lý (phần B), cột SKU, hồ sơ, đòn bẩy playbook.
3. Viết spec JSON theo khung mục 7, lấy ngân hàng câu hỏi mục 4. Mục tiêu **25–30 câu, khoảng 15–18 câu CORE**, cộng bảng PIC. Viết lại ví dụ cho đúng ngành (dữ liệu giả định, tên brand giả định).
4. Chạy script mục 8 → file `.xlsx`. Script in số câu, số câu CORE và cảnh báo văn phong. Sửa hết cảnh báo.
5. Recalc (skill `xlsx`, `scripts/recalc.py`) → 0 lỗi. Render kiểm tra 3 trang: tab 1, trang đầu tab 2 (bảng PIC), tab 6.
6. Gửi file + hướng dẫn mở bằng Google Sheets (mục 9). Trong chat: 3–5 dòng gồm module ngành đã dùng, giả định, "Quyết định cần anh xác nhận" (khung ngân sách, ngày đề xuất, email nhận brief).

---

## 3. CẤU TRÚC FILE (CỐ ĐỊNH, THEO THỨ TỰ SAO ĐÃ DUYỆT)

| Tab | Nội dung | Ai điền |
|---|---|---|
| 1. Start Here | Mục đích · Cách điền 5 bước · Phân vai (NEC vận hành, không mua bán lại) · NEC at a glance · 3 case · Bối cảnh thị trường & pháp lý (có nguồn) | NEC |
| 2. Brief | Phần 0 → G, 4 cột: Câu hỏi & gợi ý · Brand trả lời (ô hồng) · Ví dụ câu trả lời tốt (ô xám) · Vì sao NEC hỏi | Brand |
| 3. Targets & Budget | Mục tiêu NMV, AOV, số sp/đơn, biên lãi, ngân sách 4 khoản → tự tính số đơn, tồn kho 150%, CIR, trần CIR = 80% biên lãi, lãi sau marketing, kiểm tra trong/vượt trần | Brand |
| 4. Documents | Hồ sơ pháp lý và dữ liệu, số đỏ = cần trước go-live, dropdown trạng thái | Brand |
| 5. SKU List | Danh sách SKU focus theo ngành, 1 dòng ví dụ, biên lãi tự tính (giá trừ VAT), dropdown Hero / trạng thái pháp lý | Brand |
| 6. Solution Playbook | 4 giai đoạn có cổng · 4 đòn bẩy theo ngành · 3 phương án A/B/C kèm khung ngân sách | NEC |

**Phần trong tab Brief** (giữ thứ tự):

| Phần | Tên (EN / VI) | Số câu | Ghi chú |
|---|---|---|---|
| 0 | CONTACTS & PIC / LIÊN HỆ & PIC | Bảng PIC 6–7 dòng + 1–2 câu | P1 PIC chính, P2 người quyết định là CORE |
| A | PRODUCT & FOCUS SKUs / SẢN PHẨM & SKU TRỌNG TÂM | 3–4 | Dẫn sang tab 5 |
| B | PRODUCT LEGAL STATUS / PHÁP LÝ SẢN PHẨM | 3–5 | Lấy từ module ngành |
| C | SUPPLY & PRICING / CUNG ỨNG & GIÁ | 3 | Tồn kho, nhập hàng, giao vận, biên lãi |
| D | MARKET & CURRENT STATUS / THỊ TRƯỜNG & HIỆN TRẠNG | 2 | Khách mua, kênh, doanh số nền |
| E | GOALS / MỤC TIÊU | 2 | Dẫn sang tab 3 |
| F | NEC SERVICES YOU NEED / DỊCH VỤ BRAND CẦN | 5–6 dòng dịch vụ | Dropdown Must-have / Nice-to-have / Not now / Advise me |
| G | WORKING MODEL & BUDGET / MÔ HÌNH HỢP TÁC & NGÂN SÁCH | 4 | Ngân sách luôn ở cuối, sau khi đã có phạm vi và mục tiêu |

---

## 4. NGÂN HÀNG CÂU HỎI (VIẾT LẠI CHO ĐÚNG NGÀNH)

### 4.1 Luật viết
1. **Người điền là Brand.** Gọi "you / your brand" (EN) hoặc "Brand" (VI). Đối tác chỉ xuất hiện ở dòng phân vai, bảng PIC (liên hệ đối tác) và nhãn "Shared by". Không viết "on behalf of the client".
2. Mỗi câu: tiêu đề in đậm ≤ 12 chữ + dòng gợi ý (liệt kê điều cần ghi) + ví dụ câu trả lời tốt có số + "Vì sao NEC hỏi" bắt đầu bằng "→", ≤ 25 chữ, nối với việc NEC sẽ làm.
3. Ví dụ dùng brand giả định và số giả định hợp ngành. Không dùng số liệu của khách thật.
4. Câu có lựa chọn thì thêm `list` (dropdown), Brand chọn rồi ghi thêm chi tiết trong cùng ô.
5. Không đưa giá dịch vụ. Ngân sách chỉ hỏi theo khung. Phí chỉ nói nguyên tắc: base fee + success fee trên NMV + pass-through.
6. Câu nhạy cảm (biên lãi, chi phí) cho phép trả lời theo dải.
7. Văn phong theo `growthops-brand-brief` mục 1A: câu ngắn, business, không khẩu ngữ, không cụm từ kiểu AI, không gạch dài nối ý (dùng ":" hoặc "·"). Bản VI giữ thuật ngữ ngành bằng tiếng Anh (GMV, NMV, CIR, KOC, livestream…), không dịch trong ngoặc.
8. Không ghi địa điểm Ecom Center. Không nêu số liệu khách khác ngoài các case đã công bố trong Credential.

### 4.2 Bảng PIC (phần 0) – luôn có
| # | Vai trò (EN) | Phụ trách |
|---|---|---|
| P1 (CORE) | Main PIC working with NEC day to day | Brief, họp tuần, điều phối duyệt. Ví dụ: tên · chức danh · email · SĐT · múi giờ |
| P2 (CORE) | Decision-maker | Ký ngân sách và hợp đồng |
| P3 | Content & claims approver | Duyệt kịch bản, creator brief, claim, hình trong 24–48 giờ |
| P4 | Legal & regulatory PIC | Giấy phép, công bố, nhãn hiệu, khiếu nại IP |
| P5 | Supply & warehouse PIC | Tồn kho, nhập hàng, nhãn phụ, giao vận |
| P6 | Finance & invoicing PIC | Pháp nhân xuất hóa đơn, thanh toán, đối soát |
| P7 | [Partner] contact | Chỉ khi có đối tác chuyển brief |

Câu đi kèm: 0.1 (CORE) Công ty và brand bán tại Việt Nam · 0.2 Quy trình và thời gian duyệt (HQ, khu vực, Việt Nam).

### 4.3 Câu lõi theo phần (EN, viết lại cho ngành)
| ID | CORE | Câu hỏi | Gợi ý cần ghi | Vì sao NEC hỏi |
|---|---|---|---|---|
| A1 | ✔ | Launch scope: Phase 1 SKUs vs. full range | Số SKU giai đoạn 1, danh mục chính | 20–50 hero SKU khi ra mắt: đủ để combo, đủ tập trung cho content và tồn kho |
| A2 | ✔ | Hero SKUs (top 5–10) and why each will sell in Vietnam | Bán chạy ở đâu, giải thưởng, điểm khác biệt; đánh dấu Hero ở tab 5 | Mỗi hero SKU có một góc content riêng |
| A3 | ✔/– | Câu đặc thù ngành (edition, công thức, size…) | Theo module mục 5 | Quyết định lộ trình pháp lý hoặc kịch bản bán |
| A4 | – | Content-use rights and brand assets | Quyền dùng hình, video, founder/chuyên gia, tài sản từ HQ | Biết giới hạn trước khi viết kịch bản |
| B1–B4 | ✔ phần lớn | Pháp lý theo module ngành | Mục 5 | NEC chỉ đặt ngày go-live trên SKU đã đủ pháp lý |
| C1 | ✔ | Stock at go-live and replenishment | Tồn tại Việt Nam theo hero SKU, thời gian nhập lại, MOQ | Chuẩn NEC: tồn ≥ 150% mục tiêu tháng campaign |
| C2 | – | Fulfilment (list) | Kho, 3PL, kết nối sàn, D+1, đóng gói | Tốc độ giao quyết định điểm shop |
| C3 | ✔ | Price, margin and promotion headroom | Giá bán, giá vốn/landed cost, biên lãi, mức giảm tối đa ngày thường và mega day | P&L theo SKU, trần CIR |
| D1 | ✔ | Primary buyer (list) and channel priority | Chân dung khách, xếp hạng sàn | Chọn creator, cộng đồng, khung giờ live |
| D2 | ✔ | Current Vietnam presence (list) and baseline | Doanh số 6 tháng theo kênh, GMV hay NMV, kết quả thị trường tương tự | Đặt mức tăng thực tế |
| E1 | ✔ | Objective (list) and targets at Month 3 and 6 | NMV/tháng, đơn, rating, CIR tối đa; thử ở tab 3 | Cam kết có điều kiện, có cổng |
| E2 | ✔ | Go-live date and anchor moment | Ngày go-live, mốc sale (11.11, 12.12, Tết, ngày ngành) | Tính ngược tồn kho, content, creator |
| F1–F6 | dropdown | Dịch vụ NEC | Mục 6.2 | Proof từ case |
| G1 | ✔ | NEC is an operating partner, not a distributor (Agree / Need to discuss / Does not fit) | NEC vận hành thay seller of record, không mua, nhập, bán lại hàng | Lệch mô hình thì nói ngay |
| G2 | ✔ | Commercial model and gated pilot | Base fee + success fee + pass-through; pilot 90 ngày có cổng, rồi 12 tháng | Chia sẻ rủi ro |
| G3 | ✔ | Monthly budget bracket (list) | < 150tr · 150–300tr · 300–600tr · > 600tr · Need NEC to recommend | Khớp phương án A/B/C ở tab 6 |
| G4 | ✔ | Decision timeline | Hạn đề xuất, ngày quyết, go-live, đơn vị đang so sánh | NEC trả đề xuất trong 5 ngày làm việc sau khi đủ brief |

Brand Việt bán trong nước: bỏ câu nhà nhập khẩu, giữ câu seller of record nếu brand bán qua nhà phân phối.

---

## 5. MODULE NGÀNH

Mỗi module cho: câu phần B (pháp lý), câu A3 đặc thù, cột SKU, hồ sơ, 4 đòn bẩy playbook. **Tra cứu văn bản hiện hành trước khi ghi số hiệu luật vào file**; không chắc thì hỏi dạng câu, không khẳng định. Luôn ghi "Scoping guidance only, not legal advice".

### 5.1 Sách ngoại nhập (đã chạy thật: Radiance Asia 10/2026)
- **B:** Importer of record (list: own licensed entity / licensed importer appointed / under negotiation / need introductions) · Title registration với Cục Xuất bản, In và Phát hành (Bộ VHTTDL) + rà nội dung (bản đồ, Hoàng Sa – Trường Sa, chính trị, tôn giáo, độ tuổi) · Seller of record, hóa đơn VAT (sách phần lớn 5%, sách giáo khoa và khoa học kỹ thuật không chịu thuế) và chuỗi ủy quyền Mall · Sách lậu và claim được phép.
- **A3:** Language & edition (bản gốc nhập khẩu / song ngữ / bản dịch Việt xuất bản qua NXB trong nước).
- **SKU:** ISBN-13 · Title · Author/series · Language/edition · Format · Reader age · Retail VND incl. VAT · VAT (mặc định 5%) · Landed cost · GM auto · Stock · Hero? · Legal status (Registered and cleared / Submitted / Not started / Local edition) · Notes.
- **Hồ sơ:** giấy phép nhập khẩu xuất bản phẩm của nhà nhập khẩu · xác nhận đăng ký danh mục · ĐKKD và MST seller of record · LOA · nhãn hiệu · title data file · claims · tồn kho · NDA.
- **Đòn bẩy:** read-along livestream · BookTok creators · launch event/author day + Mega Live · reviews & authenticity.
- **Bối cảnh có nguồn (10/2026):** 52.100 đầu sách, 585 triệu bản, doanh thu xuất bản ~4,8 nghìn tỷ (Cục XB qua Báo Văn Hóa) · Luật Xuất bản sửa đổi thông qua 24/8/2026, hiệu lực 1/3/2027 (VCCI) · Luật TMĐT 122/2025/QH15 hiệu lực 1/7/2026 · Luật Thuế GTGT 48/2024/QH15.

### 5.2 Mỹ phẩm, chăm sóc cá nhân
- **B:** Phiếu công bố sản phẩm mỹ phẩm còn hiệu lực cho từng SKU (đơn vị đứng tên công bố) · Hàng nhập: CFS, nhà nhập khẩu, nhãn phụ tiếng Việt · Claim đã được pháp chế brand duyệt, claim cấm (điều trị, chữa bệnh) · Seller of record, ủy quyền Mall, nhãn hiệu.
- **A3:** Loại da/tone, routine, bảng màu, size dùng thử.
- **SKU:** SKU code · Product · Variant/shade · Size · Skin concern · Retail VND · Cost · GM auto · Stock · Hero? · Notification status (Valid / In progress / Not started) · Expiry date of batch · Notes.
- **Hồ sơ:** phiếu công bố · CFS (hàng nhập) · LOA · nhãn hiệu · claims list · bảng thành phần · tồn kho theo lô · NDA.
- **Đòn bẩy:** live chuyên gia/swatch · KOC làm đẹp theo tầng · Megalive + mini size · cộng đồng Làm đẹp NEC.

### 5.3 Thực phẩm, thực phẩm bảo vệ sức khỏe
- **B:** Hồ sơ tự công bố (thực phẩm thường) hoặc giấy tiếp nhận đăng ký bản công bố (TPBVSK) · Xác nhận nội dung quảng cáo nếu thuộc diện phải xin · Hạn dùng, điều kiện bảo quản, kho lạnh · Không công bố công dụng chữa bệnh.
- **A3:** Hạn dùng tối thiểu khi giao, quy cách, combo.
- **SKU:** SKU · Product · Pack size · Shelf life (months) · Storage · Retail · Cost · GM auto · Stock · Hero? · Declaration status · Notes.
- **Đòn bẩy:** live tình huống dùng/thử vị · KOC review · bundle mua lại · cộng đồng Mẹ & Bé–FMCG.

### 5.4 Mẹ & Bé (sữa, dinh dưỡng, đồ dùng)
- **B:** Như 5.3 cho dinh dưỡng; **hỏi rõ sản phẩm dinh dưỡng cho trẻ dưới 24 tháng**: quy định hạn chế quảng cáo, tra cứu văn bản hiện hành trước khi đề xuất livestream/creator · Đồ dùng: chứng nhận chất liệu, hợp quy nếu thuộc diện.
- **SKU:** thêm Age range, Certification.
- **Đòn bẩy:** live tư vấn theo độ tuổi · KOC mẹ bỉm · cộng đồng Mẹ & Bé NEC · gói dùng thử.

### 5.5 Điện tử, gia dụng
- **B:** Hợp quy (dấu CR) và nhãn năng lượng nếu thuộc diện · Bảo hành, trung tâm bảo hành, đổi trả · Thông số đã xác minh, không phóng đại.
- **SKU:** Model · Product · Key spec · Warranty · Retail · Cost · GM auto · Stock · Hero? · Conformity status · Notes.
- **Đòn bẩy:** live demo tình huống · so mẫu · kênh vệ tinh ngành · hậu mãi/phụ kiện.

### 5.6 Thời trang, phụ kiện
- **B:** Nhãn hàng hóa (thành phần vải, xuất xứ, hướng dẫn giặt), nhãn phụ nếu nhập · Nhãn hiệu, quyền hình ảnh từ HQ · Chính sách đổi trả size.
- **SKU:** SKU · Product · Collection · Size range · Color · Retail · Cost · GM auto · Stock by size · Hero? · Notes.
- **Đòn bẩy:** live thử đồ nhiều dáng người · UGC thử đồ · Megalive theo BST/preorder · cộng đồng khách mua lại.

### 5.7 Hàng nhập khẩu khác
- **B:** Nhà nhập khẩu và seller of record · Giấy phép chuyên ngành nếu có · Nhãn phụ tiếng Việt, CO/CQ · Ủy quyền Mall, nhãn hiệu.
- **SKU:** như 5.6 bỏ size, thêm Origin, Import status.

---

## 6. NĂNG LỰC NEC DÙNG TRONG FILE

### 6.1 Số liệu và case (theo Credential 08/2026, không thêm số khác)
- At a glance: 5,000m²+ studio & venue · VND 700bn+ GMV delivered · 300+ brands · 20,000+ livestream hours · 20,000+ micro-creators via 30+ MCNs.
- Ghi chú: 100+ creators & operators trong hệ sinh thái NEC; 3,700+ thành viên cộng đồng Zalo NEC; Academy chứng nhận bởi Cục Phát thanh, Truyền hình và Thông tin điện tử. Cơ sở: NINA Studio HQ, NINA Live Hub, NINA Next Space, NINA Ecom Center (không ghi địa chỉ).
- Case (chọn 3 hợp ngành, cột "→ What it means for [Brand]" viết riêng):
  - TheraBreath: brand mới vào Việt Nam, vận hành 12 tháng, 180 giờ live/tháng → GMV x3 (2026 vs 2025), ROAS 8+.
  - Masan Consumer: 120 phiên/tháng × 3h + 4 phiên 12h → GMV x2.15 (2025 vs 2024).
  - Nutifood: Ecom Center Day, 300+ creator → VND 100m GMV mỗi mega session.
  - Vincom Red Sale: Mega Live O2O 12h → 25,000+ người xem, 70% online-to-offline.
  - Vifon: 12–15 video/tháng × 12 tháng → lượt xem x3.
  - Obagi (dược mỹ phẩm): 30 phiên/tháng × 2h, set riêng, host chuyên viên.

### 6.2 Dòng dịch vụ phần F (chọn 5–6)
Official store set-up & operations · Daily livestream · Creator & affiliate network · Mega Live & O2O launch event · Video production · Community, CRM & AI. Thêm "Expert livestream" cho dược mỹ phẩm, "Academy training" khi brand muốn tự vận hành sau này.

### 6.3 Playbook mặc định (tab 6)
- **Giai đoạn:** P0 Readiness check (tuần 0–2) · P1 Set-up (ngày 1–20) · P2 Go-live & launch (ngày 21–60) · P3 Scale (tháng 3–6). Cổng: P0 pháp lý và tồn kho đủ · P1 gian hàng live, 30+ video · P2 rating ≥ 4.8★, NMV ≥ 80% kế hoạch, CIR trong trần · P3 đạt NMV và CIR thì ký 12 tháng.
- **Chuẩn:** go-live trong 3 tuần sau hợp đồng, 1 account manager từ ngày đầu, họp KPI tuần, báo cáo tháng.
- **Phương án:** A Market Test (pilot 90 ngày, VND 150–300m) · B Growth Launch (VND 300–600m) · C Full Operating Partner (> VND 600m). Ghi chú bắt buộc: khung ngân sách gồm dịch vụ + media, chỉ để định hướng, không phải báo giá.
- **Tab 3:** ví dụ minh họa mặc định NMV 600tr · AOV 380k · 1,8 sp/đơn · biên 45% · phí 90tr · ads 50tr · creator 40tr · voucher 25tr → CIR 34,2% < trần 36%. Đổi AOV, sp/đơn, biên theo ngành.

---

## 7. SPEC JSON

Khung (mọi chuỗi viết bằng ngôn ngữ của `lang`):

```json
{
  "lang": "en | vi", "us": "NEC", "logo": "đường dẫn logo.png (tùy chọn)",
  "brand": {"name": "Tên brand hoặc [Brand]", "category": "Ngành", "partner": "Tên đối tác hoặc rỗng"},
  "meta": {"date": "Oct 2026", "contact": "contact@ninanguyen.com.vn, Attn: Partnership Manager"},
  "title_start": "E-COMMERCE SOLUTION BRIEF", "subtitle": "…",
  "title_brief": "SOLUTION BRIEF  ·  …", "subtitle_brief": "Completed by: ___ · Date: ___ · …",
  "purpose": "3–4 câu",
  "roles_note": "NEC OPERATES, IT DOES NOT RESELL",
  "roles": [["Bên", "Vai trò", "Sở hữu", "Bàn giao", "Chi trả"]],
  "roles_takeaway": "→ …",
  "stats": [["5,000m²+", "Studio & venue space"], "… 5 ô"], "stats_note": "…",
  "proof": [["Case", "NEC đã làm", "Kết quả", "→ Ý nghĩa với brand", "Nguồn"]],
  "context": [["Chủ đề", "Thông tin", "Nguồn"]],
  "sections": [
    {"code": "0", "title": "CONTACTS & PIC", "intro": "…", "pic_core": 2,
     "pic": [["Vai trò", "Phụ trách + ví dụ"]],
     "questions": [{"id": "0.1", "core": true, "q": "…", "guide": "…", "example": "…", "why": "→ …", "list": ["tùy chọn"]}]},
    {"code": "F", "title": "NEC SERVICES YOU NEED", "intro": "…",
     "services": [{"id": "F1", "q": "Dịch vụ", "guide": "NEC bàn giao gì", "example": "Kết quả mẫu", "why": "→ Proof"}]}
  ],
  "targets_example": [600000000, 380000, 1.8, 0.45, 90000000, 50000000, 40000000, 25000000],
  "documents": [[true, "Hồ sơ", "Dùng để", "Ai cung cấp"]],
  "sku": {"title": "…", "note": "…", "vat_default": 0.08, "rows": 40,
          "columns": [{"h": "Tiêu đề", "w": 15, "type": "text|money|int|pct|gm|list", "key": "price|cost|vat", "options": ["cho list"]}],
          "example": ["1 giá trị mỗi cột, cột gm để null"]},
  "playbook": {"title": "…", "subtitle": "…", "phases": [["Giai đoạn", "Thời gian", "NEC làm", "Brand chuẩn bị", "Cổng"]],
               "standard": "→ …", "levers": [["Đòn bẩy", "Cách làm", "Đầu ra", "KPI"]],
               "options": [["A  Tên\\nmô tả", "Khung ngân sách", "Phạm vi", "Hợp khi", "Kết quả tháng 6"]], "note": "* …"}
}
```

- Cột `gm` cần đủ cột `key: price` và `key: cost`; có cột `key: vat` thì tính trên giá trừ VAT (ô trống dùng `vat_default`). Sách: 0.05. Ngành khác: hỏi Sao hoặc để 0.08/0.10 theo thuế suất hiện hành.
- Phần không có câu hỏi thì bỏ khỏi `sections`. Có thể đổi `code` nhưng giữ thứ tự 0 → G.

Ví dụ đã chạy ở mục 10.

---

## 8. SCRIPT DỰNG FILE

### 8.1 Cách chạy
Lần đầu trong phiên: ghi script dưới đây nguyên văn ra `nina_simple/build_simple_brief.py`. Cần `openpyxl` (và `Pillow` nếu dùng logo).
```
python3 nina_simple/build_simple_brief.py spec_[brand].json Brief_Simple_[Brand]_NEC.xlsx
python3 <xlsx skill>/scripts/recalc.py Brief_Simple_[Brand]_NEC.xlsx 60
```
Script tạo: màu NINA (#E60012, #B3151B, #EE515D, #FBE3E3, #FEF4F5, xám, đen), font Be Vietnam Pro và Unbounded, tắt lưới mọi tab, 6 tab đúng thứ tự, nhãn cố định theo `lang`, dropdown qua tab ẩn `Lists`, cố định hàng tiêu đề, khổ in ngang vừa chiều rộng, chân trang "NINA Ecom Center × [Brand] · Confidential". Cuối cùng in số câu, số câu CORE và cảnh báo văn phong.

### 8.2 Render kiểm tra
Máy chưa có font thì lấy qua npm (GitHub có thể bị chặn):
```
mkdir -p fontpkg && cd fontpkg && npm pack @fontsource/be-vietnam-pro @fontsource/unbounded
for t in *.tgz; do tar xzf $t --one-top-level; done
python3 - <<'EOF'
import glob, os
from fontTools.ttLib import TTFont
d = os.path.expanduser('~/.fonts'); os.makedirs(d, exist_ok=True)
for p in glob.glob('**/*-latin-[47]00-normal.woff', recursive=True):
    f = TTFont(p); f.flavor = None; f.save(os.path.join(d, os.path.basename(p)[:-5] + '.ttf'))
EOF
fc-cache -f
```
Rồi `soffice --headless --convert-to pdf` và `pdftoppm -png -r 70`, xem tab 1, trang đầu tab 2, tab 6.

### 8.3 Logo
Có Credential PDF: `pdftoppm -f 1 -l 1 -png -scale-to-x 4000 -scale-to-y -1 credential.pdf p1`, cắt vùng góc trên trái (khoảng x 180–840, y 180–380), tự cắt viền trắng bằng PIL `getbbox()` trên ảnh đảo màu, lưu `logo.png`, ghi đường dẫn vào `spec.logo`.

### 8.4 Mã nguồn
```python
#!/usr/bin/env python3
"""NINA Brand Brief (simple version) -> .xlsx, NINA identity, Google Sheets ready.
Usage: python3 build_simple_brief.py spec.json out.xlsx
Tabs (fixed order): 1 Start Here · 2 Brief · 3 Targets & Budget · 4 Documents · 5 SKU List · 6 Solution Playbook
spec["lang"] = "en" | "vi". All text in the spec is written in that language.
"""
import json, sys, math, re, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.utils import get_column_letter

S = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2]
LANG = S.get("lang", "en")
US = S.get("us", "NEC")
BR = S["brand"]["name"]
PARTNER = S["brand"].get("partner", "")

# ---------------- NINA tokens
RED, DRED, MRED, PINK, BLUSH = "E60012", "B3151B", "EE515D", "FBE3E3", "FEF4F5"
PANEL, MGREY, SUB, TEXT, WHITE = "F0F0F0", "A0A0A0", "6B6B6B", "111111", "FFFFFF"
BODY, HEAD = "Be Vietnam Pro", "Unbounded"

# ---------------- fixed labels
L = {
 "en": dict(
  tabs=["1. Start Here", "2. Brief", "3. Targets & Budget", "4. Documents", "5. SKU List", "6. Solution Playbook"],
  edition=("SHARED BY " + PARTNER.upper() + "  ·  FOR " + BR.upper()) if PARTNER else ("PREPARED FOR " + BR.upper()),
  purpose="PURPOSE", how="HOW TO COMPLETE IT", who="WHO DOES WHAT", glance=US + " AT A GLANCE", proof="PROOF",
  context="MARKET & REGULATORY CONTEXT", disclaimer="Regulatory notes are for scoping only and are not legal or tax advice.",
  roles_h=["Party", "Role", "Owns / decides", "Typical deliverables", "Paid by / pays"],
  proof_h=["Case", "What " + US + " did", "Result", "→ What it means for " + BR, "Source"],
  ctx_h=["Topic", "Fact", "Source"],
  legend=["CORE question: minimum needed for a proposal", "Your answer (select or type)", "e.g. Worked example (fictional)", "→ Why " + US + " asks"],
  brief_h=["#", "Question & guidance", "Your answer", "What a strong answer looks like", "Why " + US + " asks"],
  pic_h=["#", "Role and what they own", "Name · title", "Email", "Phone · Zalo / WhatsApp · time zone"],
  svc_h=["#", "Service · what " + US + " delivers", "Your need (select)", "Example outcome", "Proof"],
  svc_list=["Must-have", "Nice-to-have", "Not now", "Advise me"],
  closing="Thank you. Please return the completed file to the " + US + " Partnership team ({c}). " + US + " treats all information in this brief as confidential.",
  steps=[("Tab 2 · Brief", "Answer in the pink cells. A red question ID marks a CORE question. Where a list appears, select an option, then add detail in the same cell. Section 0 names the people who will work with " + US + "."),
         ("Use the examples", "The grey column shows what a strong answer looks like (fictional data). Replace it with your facts. Write \"Unknown\" rather than leaving a cell blank."),
         ("Tab 3 · Targets & Budget", "Enter targets and budget. The sheet calculates orders and stock needed, cost-to-revenue (CIR) and contribution."),
         ("Tabs 4 & 5 · Documents, SKU List", "Select a status for each document and list your focus SKUs. Return the file to {c}."),
         ("Tab 6 · Solution Playbook", "Shows how " + US + " would run your launch: phases, growth levers and three engagement options. Use it when choosing services in the Brief.")],
  t_title="TARGETS & BUDGET CHECK",
  t_sub="Enter targets and budget in the pink cells. Formulas show what the targets require and whether the budget sits inside a healthy cost-to-revenue ceiling.",
  t_h=["Metric", "Unit", "Example (Month 3)", "Month 1", "Month 3", "Month 6", "How " + US + " uses it"],
  t_in1="INPUTS · TARGETS", t_in2="INPUTS · MONTHLY BUDGET", t_calc="CALCULATED · WHAT THE TARGETS REQUIRE",
  t_rows=[("Target net sales (NMV) per month", "VND", "Net of cancellations and returns, as shown on platform dashboards."),
          ("Average order value (AOV)", "VND", "Basket target from bundles and sets."),
          ("Units per order", "units", "Drives units sold and stock needed."),
          ("Gross margin at retail", "%", "Retail price minus landed cost, as % of retail."),
          ("Service fees (" + US + ")", "VND", "Base fee + success fee."),
          ("Ads: platform & social", "VND", "Passed through at cost."),
          ("Creator / KOL fees & commission", "VND", "Passed through at cost."),
          ("Vouchers & campaign co-funding", "VND", "Funded by the brand or its distributor."),
          ("Orders needed per month", "orders", "Order volume the store, livestream and creators must generate."),
          ("Units sold per month", "units", "Basis for replenishment planning."),
          ("Stock needed for a campaign month (≥150%)", "units", US + " standard: stock ≥ 150% of the sales target in campaign months."),
          ("Total monthly cost (services + media)", "VND", "Should sit inside the budget bracket selected in the Brief."),
          ("Cost-to-revenue ratio (CIR)", "%", "Total cost ÷ NMV."),
          ("CIR ceiling (80% of gross margin)", "%", US + " rule: keep CIR below 80% of margin so every sale still contributes."),
          ("Contribution after marketing", "VND", "NMV × gross margin − total cost."),
          ("Health check", "", "Above ceiling: rethink targets, price or budget before launch.")],
  ok="Within ceiling", bad="Above ceiling: adjust price, targets or budget",
  t_note="Grey column = illustrative example. Pink cells = your inputs; all other figures are formulas. Illustrative model by NINA Ecom Center.",
  d_title="DOCUMENT CHECKLIST", d_sub="Select a status for each document. Red number = needed before go-live. Copies or links are enough at brief stage.",
  d_h=["#", "Document", "Why it is needed", "Usually provided by", "Status (select)", "Link / notes"],
  d_list=["Ready: attached", "In progress", "Not available", "Not applicable"],
  s_title="FOCUS SKU LIST", p_title="SOLUTION PLAYBOOK",
  p_h1="01   LAUNCH PHASES", p_h2="02   GROWTH LEVERS", p_h3="03   ENGAGEMENT OPTIONS",
  ph_h=["Phase", "Timing", "What " + US + " does", "What you provide", "Gate to pass"],
  lv_h=["Lever", "How it works for your category", "Typical output (illustrative)", "KPI tracked"],
  op_h=["Option", "Budget bracket / month*", "Scope", "Best for", "Outcome by Month 6 (illustrative)"],
  example="e.g.", core_tag="CORE"),
 "vi": dict(
  tabs=["1. Hướng dẫn", "2. Brief", "3. Mục tiêu & Ngân sách", "4. Hồ sơ", "5. Danh sách SKU", "6. Playbook giải pháp"],
  edition=("GỬI QUA " + PARTNER.upper() + "  ·  DÀNH CHO " + BR.upper()) if PARTNER else ("DÀNH CHO " + BR.upper()),
  purpose="MỤC ĐÍCH", how="CÁCH ĐIỀN", who="PHÂN VAI", glance="NĂNG LỰC " + US, proof="CASE TIÊU BIỂU",
  context="BỐI CẢNH THỊ TRƯỜNG & PHÁP LÝ", disclaimer="Thông tin pháp lý chỉ dùng để định hướng, không thay tư vấn pháp lý hoặc thuế.",
  roles_h=["Bên", "Vai trò", "Sở hữu / quyết định", "Bàn giao chính", "Chi trả / nhận"],
  proof_h=["Case", US + " đã làm", "Kết quả", "→ Ý nghĩa với " + BR, "Nguồn"],
  ctx_h=["Chủ đề", "Thông tin", "Nguồn"],
  legend=["Câu CORE: tối thiểu để " + US + " lên đề xuất", "Brand trả lời (chọn hoặc gõ)", "Ví dụ câu trả lời tốt (giả định)", "→ Vì sao " + US + " hỏi"],
  brief_h=["#", "Câu hỏi & gợi ý", "Brand trả lời", "Ví dụ câu trả lời tốt", "Vì sao " + US + " hỏi"],
  pic_h=["#", "Vai trò và phạm vi phụ trách", "Họ tên · chức danh", "Email", "Điện thoại · Zalo / WhatsApp"],
  svc_h=["#", "Dịch vụ · " + US + " bàn giao gì", "Nhu cầu (chọn)", "Ví dụ kết quả", "Bằng chứng"],
  svc_list=["Must-have", "Nice-to-have", "Chưa cần", "Cần tư vấn"],
  closing="Cảm ơn Brand. Đề nghị gửi lại file cho đội Partnership " + US + " ({c}). " + US + " bảo mật toàn bộ thông tin trong brief.",
  steps=[("Tab 2 · Brief", "Brand trả lời ở ô hồng. Mã câu màu đỏ là câu CORE. Ô có danh sách thì chọn, sau đó ghi thêm chi tiết trong cùng ô. Phần 0 ghi người phụ trách làm việc với " + US + "."),
         ("Dùng cột ví dụ", "Cột xám là ví dụ câu trả lời tốt (số liệu giả định). Brand thay bằng thông tin thật. Chưa có số thì ghi \"Chưa có\", không để trống."),
         ("Tab 3 · Mục tiêu & Ngân sách", "Brand nhập mục tiêu và ngân sách. File tự tính số đơn, tồn kho cần có, CIR và lãi sau marketing."),
         ("Tab 4 & 5 · Hồ sơ, SKU", "Chọn trạng thái từng hồ sơ và liệt kê SKU trọng tâm. Gửi lại file cho {c}."),
         ("Tab 6 · Playbook giải pháp", "Cách " + US + " triển khai cho Brand: giai đoạn, đòn bẩy và 3 phương án hợp tác. Dùng khi chọn dịch vụ trong Brief.")],
  t_title="KIỂM TRA MỤC TIÊU & NGÂN SÁCH",
  t_sub="Brand nhập mục tiêu và ngân sách ở ô hồng. Công thức cho biết mục tiêu cần bao nhiêu đơn, tồn kho, và ngân sách có nằm trong trần CIR không.",
  t_h=["Chỉ số", "Đơn vị", "Ví dụ (tháng 3)", "Tháng 1", "Tháng 3", "Tháng 6", US + " dùng để"],
  t_in1="ĐẦU VÀO · MỤC TIÊU", t_in2="ĐẦU VÀO · NGÂN SÁCH THÁNG", t_calc="TỰ TÍNH · MỤC TIÊU ĐÒI HỎI GÌ",
  t_rows=[("NMV mục tiêu mỗi tháng", "VND", "Sau hủy/hoàn, lấy từ Seller Center."),
          ("AOV", "VND", "Giá trị đơn trung bình, tăng bằng combo."),
          ("Số sản phẩm mỗi đơn", "sp", "Tính số sản phẩm bán và tồn kho."),
          ("Biên lãi gộp", "%", "Giá bán trừ giá vốn, chia giá bán."),
          ("Phí dịch vụ " + US, "VND", "Base fee + success fee."),
          ("Ads sàn và mạng xã hội", "VND", "Chuyển thẳng, không tính lời."),
          ("Phí creator / KOL và hoa hồng", "VND", "Chuyển thẳng, không tính lời."),
          ("Voucher và đồng tài trợ campaign", "VND", "Brand hoặc nhà phân phối chi."),
          ("Số đơn cần mỗi tháng", "đơn", "Khối lượng đơn gian hàng, livestream và creator phải tạo."),
          ("Số sản phẩm bán mỗi tháng", "sp", "Cơ sở lên kế hoạch nhập hàng."),
          ("Tồn kho cần cho tháng campaign (≥150%)", "sp", "Chuẩn " + US + ": tồn kho ≥ 150% mục tiêu bán."),
          ("Tổng chi phí tháng (dịch vụ + media)", "VND", "Nằm trong khung ngân sách đã chọn ở Brief."),
          ("CIR", "%", "Tổng chi phí chia NMV."),
          ("Trần CIR (80% biên lãi)", "%", "Luật " + US + ": CIR dưới 80% biên lãi để mỗi đơn vẫn có lãi."),
          ("Lãi sau marketing", "VND", "NMV × biên lãi − tổng chi phí."),
          ("Kiểm tra", "", "Vượt trần: điều chỉnh mục tiêu, giá hoặc ngân sách trước khi chạy.")],
  ok="Trong trần", bad="Vượt trần: điều chỉnh giá, mục tiêu hoặc ngân sách",
  t_note="Cột xám là ví dụ minh họa. Ô hồng do Brand nhập; các ô khác là công thức. Mô hình minh họa của NINA Ecom Center.",
  d_title="DANH MỤC HỒ SƠ", d_sub="Chọn trạng thái từng hồ sơ. Số màu đỏ là hồ sơ cần có trước go-live. Ở bước brief chỉ cần bản chụp hoặc link.",
  d_h=["#", "Hồ sơ", "Dùng để", "Thường do ai cung cấp", "Trạng thái (chọn)", "Link / ghi chú"],
  d_list=["Đã có: đính kèm", "Đang làm", "Chưa có", "Không áp dụng"],
  s_title="DANH SÁCH SKU TRỌNG TÂM", p_title="PLAYBOOK GIẢI PHÁP",
  p_h1="01   GIAI ĐOẠN TRIỂN KHAI", p_h2="02   ĐÒN BẨY TĂNG TRƯỞNG", p_h3="03   PHƯƠNG ÁN HỢP TÁC",
  ph_h=["Giai đoạn", "Thời gian", US + " làm gì", "Brand chuẩn bị", "Cổng đánh giá"],
  lv_h=["Đòn bẩy", "Cách làm cho ngành hàng", "Đầu ra điển hình (minh họa)", "KPI theo dõi"],
  op_h=["Phương án", "Khung ngân sách/tháng*", "Phạm vi", "Hợp khi", "Kết quả tháng 6 (minh họa)"],
  example="VD", core_tag="CORE")}[LANG]
CONTACT = S["meta"].get("contact", "contact@ninanguyen.com.vn")
FOOTER = f"NINA Ecom Center × {BR} · Confidential"

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(sz=10, b=False, color=TEXT, name=BODY, i=False): return Font(name=name, size=sz, bold=b, color=color, italic=i)
def al(v="top", h="left", ind=0): return Alignment(wrap_text=True, vertical=v, horizontal=h, indent=ind)
hair = Side(style="thin", color="D0D0D0"); inbox = Side(style="thin", color=MGREY)
BOT = Border(bottom=hair); BOX = Border(left=inbox, right=inbox, top=inbox, bottom=inbox)

def nlines(text, width, sz):
    cpl = width * (1.2 if sz <= 9 else 1.06 if sz <= 10 else 0.95)
    return sum(max(1, math.ceil(len(p) / cpl)) for p in str(text or "").split("\n"))

def fit(ws, r, parts, minh=20, pad=8):
    h = minh
    for t, w, sz in parts:
        h = max(h, nlines(t, w, sz) * (13.2 if sz <= 9 else 14.6 if sz <= 10 else 16.5) + pad)
    ws.row_dimensions[r].height = h

def widths(ws, d):
    for k, v in d.items(): ws.column_dimensions[k].width = v

def setup(ws, one_page=False, portrait=False):
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "portrait" if portrait else "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1 if one_page else 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.oddFooter.left.text = FOOTER; ws.oddFooter.left.size = 8
    ws.oddFooter.right.text = "&P / &N"; ws.oddFooter.right.size = 8
    ws.sheet_properties.tabColor = RED

def cols_range(a, b): return [get_column_letter(i) for i in range(ws_col(a), ws_col(b) + 1)]
def ws_col(c): from openpyxl.utils import column_index_from_string as ci; return ci(c)

def masthead(ws, a, b, title, sub):
    ws.row_dimensions[1].height = 10; ws.row_dimensions[2].height = 34
    logo = S.get("logo")
    if logo and os.path.exists(logo):
        from openpyxl.drawing.image import Image as XI
        from PIL import Image as PI
        w0, h0 = PI.open(logo).size
        img = XI(logo); img.height = 30; img.width = int(30 * w0 / h0)
        ws.add_image(img, f"{a}2")
    else:
        c = ws[f"{a}2"]; c.value = "NINA ECOM CENTER"; c.font = Font(name=HEAD, size=12, bold=True, color=TEXT); c.alignment = al("center")
    c = ws[f"{b}2"]; c.value = L["edition"]; c.font = font(9, True, RED); c.alignment = Alignment(horizontal="right", vertical="center")
    ws.row_dimensions[3].height = 8
    ws.merge_cells(f"{a}4:{b}4"); c = ws[f"{a}4"]; c.value = title
    c.font = Font(name=HEAD, size=15, bold=True, color=WHITE); c.fill = fill(RED); c.alignment = al("center", ind=1)
    ws.row_dimensions[4].height = 36
    ws.merge_cells(f"{a}5:{b}5"); c = ws[f"{a}5"]; c.value = sub
    c.font = font(9.5, False, SUB); c.alignment = al("center", ind=1); ws.row_dimensions[5].height = 30
    for col in cols_range(a, b): ws[f"{col}5"].border = Border(bottom=Side(style="thin", color=RED))

def kicker(ws, r, a, b, text):
    ws.merge_cells(f"{a}{r}:{b}{r}"); c = ws[f"{a}{r}"]; c.value = text
    c.font = font(10.5, True, RED); c.alignment = Alignment(vertical="bottom"); ws.row_dimensions[r].height = 26
    for col in cols_range(a, b): ws[f"{col}{r}"].border = Border(bottom=Side(style="medium", color=RED))

def band(ws, r, a, b, text, color=RED, sz=11, h=24, fc=WHITE):
    ws.merge_cells(f"{a}{r}:{b}{r}"); c = ws[f"{a}{r}"]; c.value = text
    c.font = font(sz, True, fc); c.fill = fill(color); c.alignment = al("center", ind=1); ws.row_dimensions[r].height = h

def header(ws, r, pairs, color=DRED, h=26):
    for col, v in pairs:
        c = ws[f"{col}{r}"]; c.value = v; c.font = font(9.5, True, WHITE); c.fill = fill(color); c.alignment = al("center", "center")
    ws.row_dimensions[r].height = h

def table(ws, r, cols, rows, wd, bold_first=True, red_col=None, sz=9.5, minh=28):
    for row in rows:
        for i, (col, v) in enumerate(zip(cols, row)):
            c = ws[f"{col}{r}"]; c.value = v; c.alignment = al(); c.border = BOT
            c.font = font(sz, (i == 0 and bold_first) or col == red_col, RED if col == red_col else TEXT)
        fit(ws, r, [(row[i], wd[i], sz) for i in range(len(row))], minh=minh); r += 1
    return r

def note(ws, r, a, b, text, red=False):
    ws.merge_cells(f"{a}{r}:{b}{r}"); c = ws[f"{a}{r}"]; c.value = text
    if red: c.font = font(10, True, WHITE); c.fill = fill(RED); c.alignment = al("center", ind=1); ws.row_dimensions[r].height = 28
    else: c.font = font(8.5, False, SUB, i=True); c.alignment = al(); fit(ws, r, [(text, 150, 9)])
    return r + 1

def footer(ws, r, a, b):
    ws.row_dimensions[r].height = 10; band(ws, r + 1, a, b, FOOTER, color=TEXT, sz=8.5, h=20)

wb = Workbook()
wl = wb.active; wl.title = "Lists"; LCOL = [0]
def dv(ws, items, title="Select"):
    LCOL[0] += 1; col = get_column_letter(LCOL[0])
    for i, v in enumerate(items, start=2): wl[f"{col}{i}"] = v
    name = f"L{LCOL[0]}"
    wb.defined_names[name] = DefinedName(name, attr_text=f"Lists!${col}$2:${col}${len(items)+1}")
    d = DataValidation(type="list", formula1=f"={name}", allow_blank=True, showErrorMessage=False)
    d.promptTitle = title[:30]; d.prompt = "Select, then add detail if needed." if LANG == "en" else "Chọn, sau đó ghi thêm chi tiết nếu cần."
    d.showInputMessage = True; ws.add_data_validation(d); return d

# ================================================================ 1. START HERE
ws = wb.create_sheet(L["tabs"][0]); setup(ws, portrait=True)
widths(ws, {"A": 2, "B": 3, "C": 24, "D": 30, "E": 30, "F": 30, "G": 30, "H": 2})
masthead(ws, "C", "G", S["title_start"], S["subtitle"])
r = 7; kicker(ws, r, "C", "G", L["purpose"]); r += 1
ws.merge_cells(f"C{r}:G{r}"); c = ws[f"C{r}"]; c.value = S["purpose"]; c.font = font(10); c.alignment = al(); fit(ws, r, [(S["purpose"], 140, 10)]); r += 2
kicker(ws, r, "C", "G", L["how"]); r += 1
for i, (h, body) in enumerate(L["steps"], 1):
    body = body.format(c=CONTACT)
    c = ws[f"C{r}"]; c.value = f"{i:02d}"; c.font = Font(name=HEAD, size=16, bold=True, color=RED); c.alignment = al()
    c = ws[f"D{r}"]; c.value = h; c.font = font(10, True); c.alignment = al()
    ws.merge_cells(f"E{r}:G{r}"); c = ws[f"E{r}"]; c.value = body; c.font = font(10); c.alignment = al()
    for col in "CDEFG": ws[f"{col}{r}"].border = BOT
    fit(ws, r, [(body, 88, 10)], minh=30); r += 1
r += 1
kicker(ws, r, "C", "G", L["who"] + (" · " + S["roles_note"] if S.get("roles_note") else "")); r += 1
header(ws, r, list(zip("CDEFG", L["roles_h"]))); r += 1
r = table(ws, r, "CDEFG", S["roles"], [24, 30, 30, 30, 30])
if S.get("roles_takeaway"): r = note(ws, r, "C", "G", S["roles_takeaway"], red=True)
r += 1
kicker(ws, r, "C", "G", L["glance"]); r += 1
for col, (num, lab) in zip("CDEFG", S["stats"]):
    c = ws[f"{col}{r}"]; c.value = num; c.font = Font(name=HEAD, size=15, bold=True, color=WHITE); c.fill = fill(RED); c.alignment = al("center", "center")
    c = ws[f"{col}{r+1}"]; c.value = lab; c.font = font(9, True, WHITE); c.fill = fill(RED); c.alignment = al("top", "center")
ws.row_dimensions[r].height = 34; ws.row_dimensions[r + 1].height = 24; r += 2
if S.get("stats_note"):
    ws.merge_cells(f"C{r}:G{r}"); c = ws[f"C{r}"]; c.value = S["stats_note"]; c.font = font(9, False, SUB); c.alignment = al(); fit(ws, r, [(S["stats_note"], 140, 9)]); r += 2
kicker(ws, r, "C", "G", L["proof"]); r += 1
header(ws, r, list(zip("CDEFG", L["proof_h"]))); r += 1
r = table(ws, r, "CDEFG", S["proof"], [24, 30, 30, 30, 30], red_col="E"); r += 1
if S.get("context"):
    kicker(ws, r, "C", "G", L["context"]); r += 1
    header(ws, r, [("C", L["ctx_h"][0]), ("D", L["ctx_h"][1]), ("G", L["ctx_h"][2])]); ws.merge_cells(f"D{r}:F{r}"); r += 1
    for topic, fact, src in S["context"]:
        ws[f"C{r}"].value = topic; ws[f"C{r}"].font = font(9.5, True); ws[f"C{r}"].alignment = al()
        ws.merge_cells(f"D{r}:F{r}"); ws[f"D{r}"].value = fact; ws[f"D{r}"].font = font(9.5); ws[f"D{r}"].alignment = al()
        ws[f"G{r}"].value = src; ws[f"G{r}"].font = font(8.5, False, SUB); ws[f"G{r}"].alignment = al()
        for col in "CDEFG": ws[f"{col}{r}"].border = BOT
        fit(ws, r, [(fact, 90, 9.5), (src, 30, 9)], minh=28); r += 1
    r = note(ws, r, "C", "G", L["disclaimer"])
footer(ws, r, "C", "G")

# ================================================================ 2. BRIEF
ws = wb.create_sheet(L["tabs"][1]); setup(ws)
W = {"A": 2, "B": 7, "C": 50, "D": 44, "E": 40, "F": 40, "G": 2}; widths(ws, W)
masthead(ws, "B", "F", S["title_brief"], S["subtitle_brief"])
c = ws["B6"]; c.value = "A1"; c.font = font(9, True, WHITE); c.fill = fill(RED); c.alignment = al("center", "center")
for col, txt, fl, fc in [("C", L["legend"][0], None, SUB), ("D", L["legend"][1], BLUSH, SUB), ("E", L["legend"][2], PANEL, SUB), ("F", L["legend"][3], None, DRED)]:
    c = ws[f"{col}6"]; c.value = txt; c.font = font(9, False, fc); c.alignment = al("center")
    if fl: c.fill = fill(fl)
ws["D6"].border = BOX; ws.row_dimensions[6].height = 22; ws.row_dimensions[7].height = 8
header(ws, 8, list(zip("BCDEF", L["brief_h"]))); ws.freeze_panes = "A9"; ws.print_title_rows = "8:8"
r = 9

def rich(t, g):
    p = [TextBlock(InlineFont(rFont=BODY, b=True, sz=10, color=TEXT), t)]
    if g: p.append(TextBlock(InlineFont(rFont=BODY, sz=9, color=SUB), "\n" + g))
    return CellRichText(p)

def qrow(r, q, svc=False):
    c = ws[f"B{r}"]; c.value = q["id"]; c.alignment = al("top", "center")
    c.font = font(9.5, True, WHITE if q.get("core") else TEXT); c.fill = fill(RED if q.get("core") else PANEL)
    ws[f"C{r}"].value = rich(q["q"], q.get("guide", "")); ws[f"C{r}"].alignment = al()
    c = ws[f"D{r}"]; c.fill = fill(BLUSH); c.border = BOX; c.alignment = al(ind=1); c.font = font(10)
    lst = L["svc_list"] if svc else q.get("list")
    if lst: dv(ws, lst, q["id"]).add(f"D{r}")
    c = ws[f"E{r}"]; c.value = q.get("example", ""); c.font = font(9, False, SUB); c.fill = fill(PANEL); c.alignment = al(ind=1)
    c = ws[f"F{r}"]; c.value = q.get("why", ""); c.font = font(9, False, DRED); c.alignment = al(ind=1)
    h = nlines(q["q"], W["C"], 10) * 14.6 + nlines(q.get("guide", ""), W["C"], 9) * 13.2 + 10
    for k, w in (("example", W["E"]), ("why", W["F"])): h = max(h, nlines(q.get(k, ""), w, 9) * 13.2 + 10)
    ws.row_dimensions[r].height = max(h, 40)

def section(r, s):
    band(ws, r, "B", "F", f"{s['code']}   ·   {s['title']}", h=26); r += 1
    ws.merge_cells(f"B{r}:F{r}"); c = ws[f"B{r}"]; c.value = s["intro"]; c.font = font(9.5); c.fill = fill(BLUSH)
    c.alignment = al("center", ind=1); fit(ws, r, [(s["intro"], 170, 9.5)], minh=24, pad=10); return r + 1

def subheader(r, labels):
    for col, v in zip("BCDEF", labels):
        c = ws[f"{col}{r}"]; c.value = v; c.font = font(9, True); c.fill = fill(PINK); c.alignment = al("center", "center")
    ws.row_dimensions[r].height = 22; return r + 1

for s in S["sections"]:
    r = section(r, s)
    if s.get("pic"):
        r = subheader(r, L["pic_h"])
        for i, (role, guide) in enumerate(s["pic"], 1):
            c = ws[f"B{r}"]; c.value = f"P{i}"; c.font = font(9.5, True, WHITE if i <= s.get("pic_core", 2) else TEXT)
            c.fill = fill(RED if i <= s.get("pic_core", 2) else PANEL); c.alignment = al("top", "center")
            ws[f"C{r}"].value = rich(role, guide); ws[f"C{r}"].alignment = al()
            for col in "DEF":
                c = ws[f"{col}{r}"]; c.fill = fill(BLUSH); c.border = BOX; c.font = font(10); c.alignment = al(ind=1)
            ws.row_dimensions[r].height = max(34, nlines(role, 50, 10) * 14.6 + nlines(guide, 50, 9) * 13.2 + 10); r += 1
        if s.get("questions"): r = subheader(r, L["brief_h"])
    if s.get("services"):
        r = subheader(r, L["svc_h"])
        for q in s["services"]: qrow(r, q, svc=True); r += 1
    for q in s.get("questions", []): qrow(r, q); r += 1
    ws.row_dimensions[r].height = 10; r += 1
ws.merge_cells(f"B{r}:F{r}"); c = ws[f"B{r}"]; c.value = L["closing"].format(c=CONTACT)
c.font = font(10, True, WHITE); c.fill = fill(RED); c.alignment = al("center", ind=1); ws.row_dimensions[r].height = 34
footer(ws, r + 1, "B", "F")

# ================================================================ 3. TARGETS & BUDGET
ws = wb.create_sheet(L["tabs"][2]); setup(ws, one_page=True)
widths(ws, {"A": 2, "B": 40, "C": 9, "D": 19, "E": 17, "F": 17, "G": 17, "H": 46, "I": 2})
masthead(ws, "B", "H", L["t_title"], L["t_sub"])
header(ws, 7, list(zip("BCDEFGH", L["t_h"]))); r = 8
ex = S.get("targets_example", [600000000, 380000, 1.8, 0.45, 90000000, 50000000, 40000000, 25000000])
fmts = ["#,##0", "#,##0", "0.0", "0.0%", "#,##0", "#,##0", "#,##0", "#,##0"]
R = {}
def in_row(r, k):
    lab, unit, nt = L["t_rows"][k]
    ws[f"B{r}"].value = lab; ws[f"B{r}"].font = font(10, True); ws[f"B{r}"].alignment = al("center")
    ws[f"C{r}"].value = unit; ws[f"C{r}"].font = font(9, False, SUB); ws[f"C{r}"].alignment = al("center", "center")
    c = ws[f"D{r}"]; c.value = ex[k]; c.number_format = fmts[k]; c.font = font(10, False, SUB); c.fill = fill(PANEL); c.alignment = Alignment(horizontal="right", vertical="center")
    for col in "EFG":
        c = ws[f"{col}{r}"]; c.fill = fill(BLUSH); c.border = BOX; c.number_format = fmts[k]; c.font = font(10); c.alignment = Alignment(horizontal="right", vertical="center")
    ws[f"H{r}"].value = nt; ws[f"H{r}"].font = font(9, False, SUB); ws[f"H{r}"].alignment = al("center", ind=1)
    ws.row_dimensions[r].height = 26; R[k] = r
band(ws, r, "B", "H", L["t_in1"], color=PINK, sz=9.5, h=20, fc=DRED); r += 1
for k in range(4): in_row(r, k); r += 1
band(ws, r, "B", "H", L["t_in2"], color=PINK, sz=9.5, h=20, fc=DRED); r += 1
for k in range(4, 8): in_row(r, k); r += 1
band(ws, r, "B", "H", L["t_calc"], color=DRED, sz=9.5, h=20); r += 1
for k in range(8, 16): R[k] = r + (k - 8)
def F(k, c):
    n, a, u, g, s1, s4 = (f"{c}{R[0]}", f"{c}{R[1]}", f"{c}{R[2]}", f"{c}{R[3]}", f"{c}{R[4]}", f"{c}{R[7]}")
    me = lambda j: f"{c}{R[j]}"
    return {8: f'=IF(OR({n}="",{a}=""),"",{n}/{a})',
            9: f'=IF(OR({me(8)}="",{u}=""),"",{me(8)}*{u})',
            10: f'=IF({me(9)}="","",{me(9)}*1.5)',
            11: f'=IF(COUNT({s1}:{s4})=0,"",SUM({s1}:{s4}))',
            12: f'=IF(OR({me(11)}="",{n}="",{n}=0),"",{me(11)}/{n})',
            13: f'=IF({g}="","",0.8*{g})',
            14: f'=IF(OR({n}="",{g}="",{me(11)}=""),"",{n}*{g}-{me(11)})',
            15: f'=IF(OR({me(12)}="",{me(13)}=""),"",IF({me(12)}<={me(13)},"{L["ok"]}","{L["bad"]}"))'}[k]
cf = {8: "#,##0", 9: "#,##0", 10: "#,##0", 11: "#,##0", 12: "0.0%", 13: "0.0%", 14: "#,##0;(#,##0);-", 15: "@"}
for k in range(8, 16):
    rr = R[k]; lab, unit, nt = L["t_rows"][k]
    ws[f"B{rr}"].value = lab; ws[f"B{rr}"].font = font(10, True); ws[f"B{rr}"].alignment = al("center")
    ws[f"C{rr}"].value = unit; ws[f"C{rr}"].font = font(9, False, SUB); ws[f"C{rr}"].alignment = al("center", "center")
    for col in "DEFG":
        c = ws[f"{col}{rr}"]; c.value = F(k, col); c.number_format = cf[k]; c.border = BOT
        c.font = font(10, True, SUB if col == "D" else TEXT); c.alignment = Alignment(horizontal="right", vertical="center", wrap_text=True)
        if col == "D": c.fill = fill(PANEL)
    ws[f"H{rr}"].value = nt; ws[f"H{rr}"].font = font(9, False, SUB); ws[f"H{rr}"].alignment = al("center", ind=1)
    ws.row_dimensions[rr].height = 34 if k == 15 else 26
k = R[15]
ws.conditional_formatting.add(f"D{k}:G{k}", FormulaRule(formula=[f'D{k}="{L["bad"]}"'], font=Font(name=BODY, bold=True, color=RED), fill=fill(PINK)))
r = R[15] + 2; r = note(ws, r, "B", "H", L["t_note"]); footer(ws, r, "B", "H")

# ================================================================ 4. DOCUMENTS
ws = wb.create_sheet(L["tabs"][3]); setup(ws, one_page=True)
widths(ws, {"A": 2, "B": 5, "C": 44, "D": 50, "E": 20, "F": 20, "G": 34, "H": 2})
masthead(ws, "B", "G", L["d_title"], L["d_sub"])
header(ws, 7, list(zip("BCDEFG", L["d_h"]))); r = 8; d = dv(ws, L["d_list"], "Status")
for i, (core, doc, why, by) in enumerate(S["documents"], 1):
    c = ws[f"B{r}"]; c.value = i; c.alignment = al("center", "center"); c.font = font(9.5, True, WHITE if core else TEXT); c.fill = fill(RED if core else PANEL)
    ws[f"C{r}"].value = doc; ws[f"C{r}"].font = font(9.5, True); ws[f"C{r}"].alignment = al("center")
    ws[f"D{r}"].value = why; ws[f"D{r}"].font = font(9, False, SUB); ws[f"D{r}"].alignment = al("center")
    ws[f"E{r}"].value = by; ws[f"E{r}"].font = font(9); ws[f"E{r}"].alignment = al("center")
    for col in "FG":
        c = ws[f"{col}{r}"]; c.fill = fill(BLUSH); c.border = BOX; c.font = font(9.5); c.alignment = al("center", ind=1)
    d.add(f"F{r}"); fit(ws, r, [(doc, 44, 9.5), (why, 50, 9)], minh=28); r += 1
footer(ws, r + 1, "B", "G")

# ================================================================ 5. SKU LIST
ws = wb.create_sheet(L["tabs"][4]); setup(ws)
SK = S["sku"]; cols = SK["columns"]; letters = [get_column_letter(i + 2) for i in range(len(cols) + 1)]
widths(ws, {"A": 2, letters[0]: 5, get_column_letter(len(cols) + 3): 2, **{letters[i + 1]: cols[i]["w"] for i in range(len(cols))}})
masthead(ws, letters[0], letters[-1], SK.get("title", L["s_title"]), SK["note"])
for col, h in zip(letters, ["#"] + [x["h"] for x in cols]):
    c = ws[f"{col}7"]; c.value = h; c.font = font(9, True, WHITE); c.fill = fill(DRED); c.alignment = al("center", "center")
ws.row_dimensions[7].height = 40; ws.freeze_panes = f"{letters[min(3, len(letters)-1)]}8"
key = {x["key"]: letters[i + 1] for i, x in enumerate(cols) if x.get("key")}
def gm(rr):
    p, cst = f"{key['price']}{rr}", f"{key['cost']}{rr}"
    net = f"{p}/(1+IF({key['vat']}{rr}=\"\",{SK.get('vat_default', 0.08)},{key['vat']}{rr}))" if "vat" in key else p
    return f'=IF(OR({p}="",{cst}="",{p}=0),"",({net}-{cst})/({net}))'
FMT = {"money": "#,##0", "int": "#,##0", "pct": "0%", "gm": "0.0%", "text": "@"}
ws[f"{letters[0]}8"].value = L["example"]
for i, x in enumerate(cols):
    c = ws[f"{letters[i+1]}8"]; v = SK["example"][i] if i < len(SK["example"]) else None
    c.value = gm(8) if x.get("type") == "gm" else v
for col in letters:
    c = ws[f"{col}8"]; c.font = font(9, False, SUB); c.fill = fill(PANEL); c.alignment = al("center")
for i, x in enumerate(cols):
    if x.get("type") in FMT and x.get("type") != "text": ws[f"{letters[i+1]}8"].number_format = FMT[x["type"]]
ws.row_dimensions[8].height = 30
n = SK.get("rows", 40)
for i, x in enumerate(cols):
    if x.get("type") == "list": dv(ws, x["options"], x["h"]).add(f"{letters[i+1]}9:{letters[i+1]}{8+n}")
for j in range(1, n + 1):
    rr = 8 + j; c = ws[f"{letters[0]}{rr}"]; c.value = j; c.font = font(9, True); c.fill = fill(PANEL); c.alignment = al("center", "center")
    for i, x in enumerate(cols):
        c = ws[f"{letters[i+1]}{rr}"]; c.font = font(9, x.get("type") == "gm"); c.alignment = al("center")
        c.border = Border(left=hair, right=hair, top=hair, bottom=hair)
        if x.get("type") == "gm": c.value = gm(rr)
        else: c.fill = fill(BLUSH)
        c.number_format = FMT.get(x.get("type"), "General") if x.get("type") != "list" else "General"
    ws.row_dimensions[rr].height = 20
footer(ws, 8 + n + 1, letters[0], letters[-1])

# ================================================================ 6. SOLUTION PLAYBOOK
ws = wb.create_sheet(L["tabs"][5]); setup(ws)
widths(ws, {"A": 2, "B": 22, "C": 16, "D": 42, "E": 38, "F": 36, "G": 2})
P = S["playbook"]; masthead(ws, "B", "F", P.get("title", L["p_title"]), P["subtitle"])
r = 7; kicker(ws, r, "B", "F", L["p_h1"]); r += 1
header(ws, r, list(zip("BCDEF", L["ph_h"]))); r += 1
r = table(ws, r, "BCDEF", P["phases"], [22, 16, 42, 38, 36], red_col="B", minh=34)
if P.get("standard"): r = note(ws, r, "B", "F", P["standard"], red=True)
r += 1
if P.get("levers"):
    kicker(ws, r, "B", "F", L["p_h2"]); r += 1
    header(ws, r, [("B", L["lv_h"][0]), ("D", L["lv_h"][1]), ("E", L["lv_h"][2]), ("F", L["lv_h"][3])]); ws.merge_cells(f"B{r}:C{r}"); r += 1
    for row in P["levers"]:
        ws.merge_cells(f"B{r}:C{r}")
        for col, v in zip("BDEF", row):
            c = ws[f"{col}{r}"]; c.value = v; c.alignment = al(); c.font = font(9.5, col == "B", RED if col == "B" else TEXT)
        for col in "BCDEF": ws[f"{col}{r}"].border = BOT
        fit(ws, r, [(row[0], 38, 9.5), (row[1], 42, 9.5), (row[2], 38, 9.5), (row[3], 36, 9.5)], minh=32); r += 1
    r += 1
kicker(ws, r, "B", "F", L["p_h3"]); r += 1
header(ws, r, list(zip("BCDEF", L["op_h"]))); r += 1
for i, row in enumerate(P["options"]):
    for col, v in zip("BCDEF", row):
        c = ws[f"{col}{r}"]; c.value = v; c.alignment = al(); c.border = BOT
        if col == "B": c.font = font(10, True, WHITE); c.fill = fill([MRED, RED, DRED][i % 3])
        elif col == "C": c.font = font(10, True, RED); c.fill = fill(PINK)
        else: c.font = font(9.5)
    fit(ws, r, [(row[2], 42, 9.5), (row[3], 38, 9.5), (row[4], 36, 9.5)], minh=48); r += 1
r = note(ws, r, "B", "F", P["note"]); footer(ws, r, "B", "F")

wb.move_sheet("Lists", offset=len(wb.sheetnames)); wl.sheet_state = "hidden"; wb.active = 0
wb.save(OUT)

# ---------------- light style lint (prints warnings, never blocks)
BAN = {"en": ["leverage", "seamless", "holistic", "unlock", "empower", "robust", "cutting-edge", "synergy", "landscape",
              "not only", "journey", "elevate", "delve", "game-changer", "best-in-class", "world-class", "drive growth", "in today's"],
       "vi": ["toàn diện", "tối ưu hóa", "đột phá", "nâng tầm", "hành trình", "trong bối cảnh", "không chỉ", "đóng vai trò",
              "mang lại giá trị", "góp phần", "mạnh mẽ", "một cách hiệu quả", "chìa khóa", "hãy cùng", "vượt trội", "đồng hành", "nhé", "anh/chị"]}[LANG]
txt = json.dumps(S, ensure_ascii=False)
warn = [w for w in BAN if re.search(r"\b" + re.escape(w) + r"\b", txt, re.I)]
if "—" in txt or " – " in txt: warn.append("dash used to join ideas (— or spaced –): use ':' or '.'")
print("saved", OUT, "| questions:", sum(len(s.get("questions", [])) + len(s.get("services", [])) for s in S["sections"]),
      "| core:", sum(1 for s in S["sections"] for q in s.get("questions", []) if q.get("core")))
print("STYLE WARNINGS:", warn if warn else "none")
```

---

## 9. GIAO FILE

- Lưu vào `outputs/Brief_Simple_[Brand]_NEC.xlsx`, gửi bằng SendUserFile kèm 1 dòng: "Mở drive.google.com → Mới → Tải tệp lên → nhấp phải → Mở bằng Google Trang tính. Màu, dropdown, công thức và chế độ tắt lưới được giữ nguyên."
- Không tải lên Drive qua connector khi file có logo (file lớn, connector chậm).
- Khi đối tác chuyển tiếp: nhắc Sao gửi kèm 1 dòng cho đối tác "Please forward to the brand's e-commerce lead; the brand completes all pink cells."

---

## 10. VÍ DỤ ĐÃ CHẠY: SÁCH NGOẠI QUA RADIANCE ASIA (EN)

Kết quả: 27 câu (17 CORE) + bảng PIC 7 dòng, 0 lỗi công thức, 0 cảnh báo văn phong. File mẫu `Brief_Simple_Books_Radiance_NEC.xlsx` và spec đầy đủ `spec_books_radiance_en.json` lưu trong outputs phiên 16/10/2026. Trích một câu và 4 cột SKU để làm chuẩn giọng văn và độ dài:

```json
{"sections": [{"code": "B", "title": "PRODUCT LEGAL STATUS",
  "intro": "Books are a regulated category in Vietnam. NEC operates and sells on your behalf; ownership of stock sits with a licensed Vietnamese entity. Scoping guidance only, not legal advice.",
  "questions": [{"id": "B1", "core": true, "q": "Importer of record in Vietnam",
   "guide": "Select from the list, then name the importer and contract status (exclusive? term?). Only licensed enterprises can import publications for sale.",
   "example": "Licensed Vietnamese importer already appointed: [Importer name]; exclusive for children's titles; 3-year term",
   "why": "→ NEC does not import or take ownership of stock. If no importer is in place, NEC and Radiance Asia map licensed options first.",
   "list": ["Own Vietnam entity with a publication-import licence", "Licensed Vietnamese importer already appointed", "Importer under negotiation", "Not yet: need introductions", "Unsure"]}]}],
 "sku": {"columns": [
  {"h": "Vietnam retail, VND incl. VAT", "w": 15, "type": "money", "key": "price"},
  {"h": "VAT rate", "w": 9, "type": "pct", "key": "vat"},
  {"h": "Landed cost, VND", "w": 14, "type": "money", "key": "cost"},
  {"h": "Gross margin % (auto)", "w": 12, "type": "gm"}]}}
```

---

## 11. KIỂM TRA TRƯỚC KHI GIAO

- [ ] Người điền là Brand: câu hỏi gọi "you / your brand", không viết thay đối tác.
- [ ] Có bảng PIC; P1 PIC chính và P2 người quyết định là CORE; có dòng liên hệ đối tác nếu brief đi qua đối tác.
- [ ] 25–30 câu, 15–18 CORE; mỗi câu có gợi ý, ví dụ có số, "Vì sao NEC hỏi" bắt đầu bằng "→".
- [ ] Phần B pháp lý đúng module ngành; tab 4 có hồ sơ pháp lý tương ứng; ghi "not legal advice".
- [ ] Tab 5 có cột theo ngành, 1 dòng ví dụ, biên lãi tự tính đúng (đã kiểm 1 dòng bằng tay).
- [ ] Tab 3 recalc 0 lỗi; dòng ví dụ ra "Within ceiling".
- [ ] Tab 6: 4 giai đoạn có cổng, đòn bẩy theo ngành, 3 phương án có ghi chú "not a quotation".
- [ ] Thứ tự tab: Start Here · Brief · Targets & Budget · Documents · SKU List · Solution Playbook.
- [ ] Không bảng giá, không địa điểm Ecom Center, không số liệu khách khác ngoài case Credential.
- [ ] Bối cảnh thị trường và pháp lý: mỗi dòng có nguồn; văn bản pháp luật đã tra cứu bản hiện hành.
- [ ] Script không in cảnh báo văn phong; một ngôn ngữ cho cả file.

---

## 12. CẬP NHẬT SKILL

Đề xuất cập nhật khi Sao sửa câu hỏi, thứ tự tab, nhãn, module ngành, hoặc khi brand điền brief cho thấy câu thừa/thiếu. Cuối câu trả lời thêm:
```
ĐỀ XUẤT CẬP NHẬT SKILL growthops-brand-brief-simple → v[x.y]
| Mục | Hiện tại | Mới | Lý do |
```
Khi Sao duyệt: đọc SKILL.md hiện tại, sửa đúng mục, tăng phiên bản, ghi nhật ký, gọi công cụ đề xuất skill (loại cập nhật) kèm toàn bộ SKILL.md mới.

---

## 13. NHẬT KÝ PHIÊN BẢN
- **v1.0 – 16/10/2026.** Khởi tạo từ brief "NEC – Radiance Brief · Foreign Books" (10/2026) theo thứ tự tab Sao đã sắp xếp. Đổi vai người điền thành Brand, thêm bảng PIC, rút còn 25–30 câu, thêm module pháp lý 7 ngành, tab SKU List theo ngành, playbook đơn giản. Script spec-driven hỗ trợ `en`/`vi`. Chạy thử với sách ngoại (EN) và bản VI.