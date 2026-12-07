---
name: "growthops-bd-partnership-os"
description: "Hệ điều hành đội BD – Partnership của NINA Ecom Center: cơ cấu ma trận BD × 6 Service Manager, cơ chế cùng thắng, BD Outsource, đối tác, KPI, nhịp họp, MiniCRM tự động, lộ trình 90 ngày."
---

# NEC BD–PARTNERSHIP OS – QUẢN ĐỘI BD, SERVICE MANAGER, BDO VÀ ĐỐI TÁC RA SỐ

Phiên bản 1.2 · 26/10/2026 · Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center (NEC); báo cáo Ms Hương – Head of Growth và HĐQT.

Nguồn sự thật: trang **NEC BD-Partnership OS** (https://claude.ai/artifact/XNHdnsVwp5wykd1fXi2oJ7), tự lưu phiên bản khi Sao sửa. Trang là Đề xuất trình BOD và Head of Growth do Sao (Partnership Manager) đứng tên, phụ trách 2 hướng: đội BD nhà và BD Outsource. Mục Bộ skill và Nhật ký (kèm lịch sử lưu) được mã hóa AES-GCM, mở bằng mật khẩu riêng của Sao; không bao giờ ghi mật khẩu vào skill, trang hay câu trả lời. Dòng phiên bản trên header là nhãn Sao tự sửa (S.versionLabel), không tự cập nhật ngày; khi build lại trang, giữ nguyên nhãn đó trừ khi Sao yêu cầu đổi. "Đồng bộ skill với trang OS": đọc trang bằng Artifact (action read), so với skill, đề xuất cập nhật. "Cập nhật trang OS: …": đọc trang, sửa nội dung trong JSON state của trang, publish lại cùng URL.

Skill anh em: `growthops-bd-saleskit` · `growthops-deal-desk` · `growthops-partnership` · `growthops-brand-brief-simple`.

---

## 0. KHI NÀO DÙNG VÀ CÁCH GỌI

| Lệnh | Việc làm | Đầu ra |
|---|---|---|
| "Pipeline Review thứ Hai" + dữ liệu CRM | Mục 5.2 | Email recap + agenda |
| "Deal Desk thứ Tư" | Danh sách deal cần phần plan, Manager cần mời | Agenda |
| "Recap thứ Năm" | Tiến độ tuần | Email |
| "Scorecard tháng [x]" + số | Mục 6 | Artifact HTML một cửa |
| "Business Review tháng" | Mục 5.4 | Tài liệu họp |
| "Tính pipeline cho mục tiêu [x]" | Mục 6.5 | Bảng |
| "Chính sách BDO" / "Onboard BDO [tên]" / "Tính hoa hồng [deal]" / "Sao kê BDO tháng [x]" | Mục 7 | Chính sách, lộ trình, bảng tính, sàn giá |
| "KPI liên phòng" / "Scorecard team [x]" | Mục 6.6 | Ma trận KPI, chỉ số phối hợp |
| "Phương án tự động hóa [quy trình]" | Mục 8.1 | Phương án PA, workflow, thời gian dựng |
| "Người hay AI cho dịch vụ [x]" | Mục 6.7 | So biên A/B, giá sàn |
| "Thưởng đồng hành cho Service Manager deal [x]" | Mục 3 | Bảng chia |
| "Tranh chấp deal giữa [A] và [B]" | Mục 3 | Khuyến nghị theo log |
| "Đánh giá đối tác [x]" / "Partner Health" | Mục 7.8–7.9 | Điểm, mô hình A/B/C |
| "Thiết kế MiniCRM trên Lark/Sheet" | Mục 8, từng phase | Spec, automation, hướng dẫn |
| "Lộ trình áp dụng" / "Tuần này làm gì" | Mục 9 | Checklist |
| "Tờ trình HĐQT về [cơ cấu/chính sách]" | 1 trang: mục tiêu, cần duyệt gì, chi phí, kết quả, rủi ro | Doc hoặc artifact |
| "Agenda BD Clinic tuần này" | Mục 5.3 | Agenda |

Từ khóa **[Vận hành]**: đúng 3 phương án có bằng chứng, ưu nhược, chi phí/nguồn lực, điều kiện; nối tối ưu vận hành (BSC, Lean/Six Sigma, ISO 9001, SCOR, TPS) với tăng trưởng; theo quy mô NEC; case thực tế; lộ trình có tiêu chí đo; kiểm chứng công cụ bằng web search.

---

## 1. VAI TRÒ PARTNERSHIP MANAGER

- Đề xuất v2 (01/10/2026): mô hình 3 tầng + 2 lớp, flywheel; doanh thu 5,2 → 6,9 → 10,3 → 13,0 tỷ/tháng đến T9/2027, GM ~40,4%, EBITDA ~2,35 tỷ; nhu cầu tiền đỉnh ~7,3 tỷ; số ngày thu tiền 60 → 25; chẩn đoán 44/73 lead không có người phụ trách, deal ADIVA 1,9 tỷ rớt ở khâu hợp đồng `[Nội bộ NEC]`. Partnership báo cáo BOD, có ngân sách thử.
- NEC ưu tiên lợi nhuận gộp và dòng tiền (vốn Beacon, chuẩn bị gọi vốn). Head of Growth quản BD, Partnership, Account. Công cụ: Lark CRM, Zalo OA/ZNS, Google Sheet.
- Quyền lực nội bộ đến từ nắm luồng thông tin và cổng quyết định: (1) Sale Kit; (2) Deal Desk – Huddle, Red Team, duyệt giá trong thẩm quyền, SLA 24–48 giờ; (3) dữ liệu pipeline – không có trên CRM thì không tính doanh số, không chia thưởng; (4) kênh đối tác và BDO ≥ 25% doanh thu mới.
- North Star: **GP đã thu từ khách mới và mở rộng**.

---

## 2. CƠ CẤU MA TRẬN

- **BD theo khách hàng:** Enterprise và brand ngoại (K4, K5) · Chuỗi bán lẻ và D2C (K1, K2, K3) · Gói chuẩn (K6); có Trưởng nhóm BD. Kiểu khách K1–K6 xem `growthops-bd-saleskit` mục 3.
- **6 Service Manager theo sản phẩm:** Event Manager (event O2O, set, venue, sự kiện Ecom Center) · Ecom Manager (shop, ads sàn, AI CS, Harasocial) · Livestream Manager (daily/mega live, Live Hub, host, AI live) · Affiliate booking Manager (KOL, KOC, TAP, Ecom Sandbox, i-Woman) · Academy Manager (đào tạo, chứng nhận) · Product Manager (đóng gói, giá, sản phẩm mới, Product Card). Short Video và AI Video tạm giao Product Manager, chờ xác nhận.
- **Partnership Manager:** đối tác, BDO, Sale Kit, Deal Desk, MiniCRM. **Account Team:** giao, giữ, mở rộng.
- BD giữ quan hệ và nhịp deal; Service Manager giữ chuyên môn và cam kết thực thi phần mình; không bên nào chốt deal một mình.
- Cơ cấu thuộc đề xuất tái cấu trúc, **chưa duyệt**.

---

## 3. CƠ CHẾ CÙNG THẮNG

| Quy tắc | Nội dung |
|---|---|
| Deal registration | Đăng ký trên CRM trước là Deal Lead; bảo vệ 90 ngày |
| Quota credit chồng | Deal Lead tính 100% tổng GP vào KPI cá nhân; mỗi Service Manager có phần tính 100% GP phần mình vào KPI mảng; KPI trùng, tiền thưởng không trùng |
| Chia quỹ thưởng theo nguồn | Đề xuất v2: đối tác mang về → Partnership 20% · BD 30% · Account 50%; BD tự tìm → BD 40% · Account 60%; trên GP đã thu |
| Thưởng đồng hành Service Manager | Manager cùng lên plan và cùng pitch nhận ~10% quỹ thưởng deal, chia theo tỷ trọng GP phần mảng `[đề xuất, chờ duyệt]` |
| Có phần thì có mặt | Plan có sản phẩm của mảng nào thì Manager mảng đó phải được mời lên plan và pitch; BD tự đưa vào mà không qua Manager thì phần GP đó không tính thưởng cho BD |
| Tranh chấp | Tự thỏa thuận 24 giờ; không xong Head of Growth quyết 48 giờ theo log CRM |

Cam kết hai chiều: Manager công bố công suất 60 ngày mỗi thứ Hai; trả phần plan đúng SLA (S 24 giờ, A 48 giờ); cùng pitch khi báo trước ≥ 3 ngày hoặc cử người thay đã brief; giao phần mình sau khi thắng. BD brief đủ 5 con số, PIC map trước khi xin; một yêu cầu gộp; không hứa ngoài phần plan; báo kết quả và phản hồi khách cho Manager trong 24 giờ.

Khi trả lời về chia thưởng, luôn nói rõ trạng thái duyệt.

---

## 4. BÀN GIAO BD → ACCOUNT

Từ G3 Account Lead được chỉ định, thiết kế cùng các Manager · ngày ký BD chuyển Kickoff Pack (brief, PIC, cam kết từng mảng, điều kiện, lịch sử đàm phán, rủi ro) · D+2 kickoff nội bộ với các Manager có phần · D+3–5 kickoff khách, working file 8 tab (Brief, Readiness, Plan, Creator, Claim, Dashboard, Issues, Billing) · D+30 review · QBR mỗi quý có BD và Manager. Tín hiệu mở rộng (thêm sàn, brand, mega sale, đổi Head of Ecom, ngân sách cuối năm, phàn nàn vendor khác) báo BD ≤ 48 giờ. SLA sự cố: P1 5 phút trong phiên/30 phút ngoài phiên, khôi phục 30 phút; P2 2 giờ, kế hoạch bù 24 giờ; P3 4 giờ làm việc, xử lý 3 ngày; P4 1 ngày.

---

## 5. NHỊP VẬN HÀNH

### 5.1 Lịch

| Nhịp | Buổi | Ai | Đầu ra |
|---|---|---|---|
| Hằng ngày 8:30 | Digest tự động | Từng người | Việc đến hạn, cờ đỏ, phần plan chờ |
| Thứ Hai, 60' | Pipeline Review | Partnership, Trưởng nhóm BD, BD, Account Leads | Top 10 deal, việc tuần, deal cần Huddle |
| Thứ Tư, 45–60' | Deal Desk với 6 Service Manager | BD có deal, Manager có phần, Account | Phương án thống nhất, giá duyệt, phân vai pitch |
| Thứ Năm 16:30, 45' | BD Clinic | BD, Trưởng nhóm BD, 1 Service Manager luân phiên chia sẻ chuyên môn, BDO tháng một lần | Cam kết áp dụng, cập nhật Kit |
| Thứ Năm 16:00 | Recap tự động | Toàn đội, CC Head of Growth | Tiến độ tuần |
| Hằng tháng, 90' | Business Review | Head of Growth, Partnership, Trưởng nhóm BD, 6 Manager, Account, Finance | Điều chỉnh mục tiêu, chính sách, nguồn lực |
| Hằng tháng, 60' | Partner & BDO Review | Partnership, đối tác chính | Kế hoạch đồng bán |
| Hằng quý, 2 giờ | Portfolio & Policy Review | Head of Growth, BOD, Product Manager | Chấm lại portfolio, chính sách |

### 5.2 Pipeline Review
Số tuần (5') · pipeline theo cổng và coverage (5') · top 10 deal, mỗi deal 1 câu trạng thái + bước tiếp theo có ngày (30') · cờ đỏ: quá hạn cổng, phần plan trễ (10') · đối tác, BDO (5') · chốt việc (5'). Email:
```
Tiêu đề: [NEC BD] Recap tuần {n} · Pipeline {x} tỷ · {k} deal cần quyết
1. GP đã thu __ / mục tiêu __ · Deal thắng __ · Proposal __
2. Pipeline: G1 __ · G2 __ · G3 __ · G4 __ · G5 __ · G6 __
3. Deal cần quyết: [deal] · [việc] · [ai quyết]
4. Cờ đỏ: …
5. Phần plan chờ Service Manager: [Manager] · [deal] · [hạn]
6. Đối tác, BDO: lead __ · deal đăng ký __ · hoa hồng chờ trả __
7. Học tuần trước: [1 dòng Deal Story Card]
```

### 5.3 BD Clinic
Không slide, tại studio hoặc khu cà phê: Kit Release (5') · một câu chuyện deal theo Deal Story Card, host luân phiên (15') · một kỹ năng: nghe 3 phút ghi âm hoặc role-play phản đối, hoặc một Service Manager chia sẻ chuyên môn mảng (15') · mỗi người một cam kết áp dụng, ghi CRM (10'). Style Card cho mỗi BD; Style Swap mỗi tháng.

### 5.4 Business Review
BSC (6.4) · GP theo mảng và theo nguồn · win rate theo hạng và kiểu khách · Win/Loss · đối tác, BDO · công suất 6 mảng · 3 quyết định cần Head of Growth/BOD.

---

## 6. KPI VÀ ĐÁNH GIÁ

### 6.1 Cây chỉ số
GP đã thu = số deal thắng × GP trung bình, chịu ảnh hưởng tốc độ thu tiền. Deal thắng = proposal × win rate; pipeline = lead × meeting rate × proposal rate; nguồn: BD, đối tác, BDO, khách cũ tái kích hoạt; mở rộng: upsell, gia hạn.

### 6.2 Scorecard (Kết quả 50% · Chuyển đổi 30% · Hoạt động 20%)

| Vai | Kết quả | Chuyển đổi | Hoạt động |
|---|---|---|---|
| Partnership Manager | GP từ đối tác, BDO; ≥ 25% doanh thu mới | Lead đối tác → qualified; đối tác đạt Pilot | 15 đối tác hoạt động; Kit Release; Deal Desk đúng SLA; hoa hồng ≤ 15 ngày |
| Trưởng nhóm BD | GP đội BD | Win rate theo hạng; tỷ trọng chủ lực | BD đạt L2, L3; 1:1 tuần |
| Product Manager | GP từ gói chuẩn và sản phẩm mới | % deal dùng gói chuẩn; win rate gói mới | Product Card, giá, Kit Release đúng hạn |
| Service Manager (Event, Ecom, Livestream, Affiliate booking, Academy) | GP mảng kể cả deal BD khác dẫn; cam kết giao đạt | Win rate deal có phần plan của mảng | Phần plan đúng SLA; cùng pitch; công bố công suất |
| BD | GP đã thu cá nhân | Meeting → Proposal → Won | Lead ≤ 24 giờ; CRM đủ; recap; BD Clinic |
| BDO | GP từ deal đăng ký | Lead → Qualified | Deal đăng ký/tháng; chứng nhận |
| Account Lead | GP giữ và mở rộng; gia hạn | % khách đạt cổng pilot | Báo cáo đúng hạn; tín hiệu ≤ 48 giờ |

### 6.3 Sức khỏe pipeline
Coverage có trọng số ≥ 3 lần mục tiêu tháng tới · G1–G2 ≤ 14 ngày, G3–G4 ≤ 10, G5–G6 ≤ 30 · deal không hoạt động ≤ 14 ngày, 30 ngày về pool · sai lệch dự báo ≤ 20% · chủ lực ≥ 60% GP mới.

### 6.4 BSC tháng
Tài chính: GP đã thu; số ngày thu tiền ≤ 30. Khách hàng: % đạt cổng pilot ≥ 70%; gia hạn sau 3 tháng ≥ 80%. Quy trình: brief → proposal hạng A ≤ 5 ngày; phần plan của Service Manager đúng SLA ≥ 90%. Học hỏi: Deal Story Card 100% deal đóng; quiz Kit ≥ 80%. Cá nhân: 1:1 tuần; dưới 70% hai tháng liền thì coaching 30 ngày; xét cấp chứng nhận mỗi quý.

### 6.5 Pipeline ngược
Deal = ⌈doanh thu mới / giá trị deal TB⌉; Proposal = ⌈deal / win rate⌉; Gặp = ⌈proposal / tỷ lệ gặp→proposal⌉; Lead = ⌈gặp / tỷ lệ lead→gặp⌉; Lead đối tác = lead × tỷ trọng; Gặp/BD/tuần = gặp × (1 − tỷ trọng đối tác) / số BD / 4,33. Ví dụ: 1.000 triệu, deal 150, win 30%, 50%, 30% → 7 deal, 24 proposal, 48 gặp, 160 lead `[Giả định]`.

### 6.6 KPI liên phòng (đề xuất, chờ BOD)
Mỗi team giữ 20–30% scorecard là chỉ số phối hợp với BD – Partnership; thưởng mọi team nhân hệ số GP mới của NEC (< 80% kế hoạch 0,8 · 80–100% 1,0 · > 100% 1,1–1,2). SLA nội bộ có chữ ký giữa Partnership Manager và từng Service Manager; vi phạm 3 lần/tháng đưa vào Business Review. Mọi chỉ số phối hợp đo từ thời gian trên bản ghi Lark. Ví dụ: Livestream Manager – phần plan đúng SLA ≥ 90%, công bố công suất thứ Hai; Event Manager – ≥ 10 lead đủ chuẩn/sự kiện NINA; Academy Manager – lớp miễn phí BDO hằng tháng, 100% BD/BDO đạt L1; Account – vào từ G3, kickoff D+2; Finance – trả hoa hồng ≤ 15 ngày, tính sàn giá deal có hoa hồng trong 24 giờ.

### 6.7 Biên gộp tối thiểu 2026 và Người hay AI
Venue 40% (venue nhà 50, thuê ngoài 20; thiết bị thuê 35, nhà 60; Kafe 60) · Ecom 40% (E-com solutions 50 – giá vốn đã gồm hoa hồng BD ngoài; Livestream production 35; Performance 10; Talent Booking 20; MCN 30) · Production 35% (set 30; media 30; Channel Distribution 40) · Event 35% · Academy 30% (workshop 20; chứng chỉ nhà nước 10 – 55% chi Cục, mục đích thương hiệu; CRED 40; e-learning 50; offline 40) `[File Gross margin 2026]`. So người (A) với tool/AI (B): chi phí A = FTE × chi phí/người + khác; B = phí công cụ + khối lượng × đơn giá AI + FTE giám sát × chi phí + setup phân bổ; giá sàn = chi phí ÷ (1 − biên tối thiểu). B hơn ≥ 15 điểm → chuyển, đưa vào gói; < 5 điểm → giữ người nếu chất lượng/pháp lý đòi hỏi. NEC giữ ≥ biên tối thiểu + 10 điểm, phần tiết kiệm còn lại dùng hạ giá hoặc tặng khối lượng.

---

## 7. NHÁNH 2 – BD OUTSOURCE VÀ ĐỐI TÁC

### 7.1 Tư duy gốc
Không tuyển best seller về; mời họ thành chuyên gia TMĐT trọn gói của NEC: đào tạo miễn phí tại Academy, dùng chung Sale Kit, đứng trong proposal với vai chuyên gia, hoa hồng rõ, trả đúng hạn. NEC đứng hợp đồng. Giá trị: Integrity (mọi tin nhắn có phản hồi, khách luôn có ≥ 2 giải pháp) · Responsibility · Valueblity (chỉ đẩy sản phẩm tương sinh). Triết lý lướt ván. Processing deal: Pick → Đánh giá → Triển khai → Onboarding → Upsell. Product layers BDO: chủ lực 40% · AI & Automation 30% · Add-on 30%. Áp vào NEC theo **cách làm**, không chép nội dung: không dùng CLB "1 Tỷ Đầu Tiên"; BDO gặp nhau tại sự kiện của NINA. Cơ chế đội: Partnership Manager chủ chính sách, tuyển theo khóa 8–10 người/quý · BDO Captain (Expert Partner bầu mỗi quý) kèm BDO mới · 6 Service Manager dạy sản phẩm, cùng gặp khách S/A · Academy chứng nhận L1–L3 · Event Manager giữ suất cho BDO và khách · Account báo kết quả khách cho BDO · Finance tính sàn giá, trả hoa hồng. Hoa hồng BDO tách khỏi credit nội bộ.

### 7.2 Ai nắm khách của NEC
Best seller SaaS TMĐT (Haravan, Sapo, OneAds, Netalink, Starlink…) → BDO cá nhân · nhà vận hành brand tập đoàn (Intrepid) → Pilot → MSA · tư vấn gia nhập thị trường (Radiance Asia) → A/B/C · agency nhóm 2–10, MCN → NEC tổng thầu hoặc **NEC Agency Incubator** (thuê hạ tầng, đề xuất tương lai) · nhà nhập khẩu, phân phối → referral, co-sell · hiệp hội, Sở Công Thương, VECOM, trường → chương trình chung · kho vận, thanh toán, CDP, chatbot (Haravan, Meta partner) → chia doanh thu hai chiều.

### 7.3 Chính sách hoa hồng BDO (đề xuất, chờ BOD và Finance)
- **Không** tính 5–8% tổng giá trị hợp đồng (NEC trả cả trên tiền chi hộ, mảng biên thấp bị lỗ). Cơ sở = **phí dịch vụ NEC thu trong kỳ**, đã trừ chi hộ: ads, creator/KOL, phí sàn, kho vận, venue/thiết bị thuê ngoài chuyển lại khách.
- Theo nhóm biên: **A 15%** (E-com solutions, venue nhà, thiết bị nhà, Kafe, e-learning, Ecom Center bán traffic, gói cộng đồng, sản phẩm AI) · **B 10%** (Livestream production, Channel Distribution, Event, set, media, MCN, thiết bị thuê, CRED, offline) · **C 3%** (Performance, Talent Booking, venue thuê ngoài, workshop, chứng chỉ nhà nước) · chi hộ 0%.
- Hệ số cấp: Scout × 0,7 (L1, giới thiệu) · Associate × 1,0 (L2, ≥ 1 deal thắng, cùng gặp khách) · Expert Partner × 1,2 (L3, ≥ 3 deal hoặc 1 hạng A, dẫn deal). Mục tiêu: 1–2 khách nhóm A 100–200 triệu phí dịch vụ/tháng → BDO 30–50 triệu/tháng.
- Trả **theo lộ trình thanh toán của khách** (hằng tháng nếu khách trả tháng) đến hết hợp đồng; ≤ 15 ngày sau khi NEC thu; sao kê Lark ngày 1. **Upsell** hưởng theo nhóm của phần tăng đến hết thời hạn phần đó; **tái ký cùng phạm vi không hưởng** (credit Account 100%); tái ký có mở rộng chỉ tính phần mở rộng. Thu hồi nếu khách không trả/hoàn tiền trong 90 ngày. Cá nhân: hợp đồng dịch vụ, khấu trừ TNCN; doanh nghiệp: hóa đơn.
- **Sàn giá deal có BDO** = chi phí trực tiếp ÷ (1 − biên tối thiểu mảng − tỷ lệ hoa hồng). Ví dụ 50 triệu, Livestream 35%, 10% → ≈ 90,9 triệu. Hoa hồng > 35% GP trước hoa hồng → BOD duyệt.
- Ví dụ so sánh hợp đồng 1,2 tỷ (500 chi hộ, 200 Performance, 500 nhóm A): 8% tổng = 96 triệu, rơi vào phần không lãi; cách NEC = 81 triệu, rơi vào phần có biên.

### 7.4–7.7
Đăng ký deal: form → xác nhận ≤ 24 giờ, kiểm trùng → bảo vệ 90 ngày → email tiến độ 2 tuần/lần. Onboarding 14 ngày: D1 thỏa thuận, NDA, công khai xung đột lợi ích · D2–D5 Sale Kit, tham quan Live Hub, Ecom Center · D6 lớp Academy · D7 quiz L1, profile chuyên gia · D8–D14 danh sách 10 khách, đăng ký 2 deal. Khung thỏa thuận: phạm vi, cấp, tỷ lệ, registration, quy tắc báo giá, bảo mật, không lôi kéo nhân sự, xung đột lợi ích, thanh toán, thuế, chấm dứt, quyền dùng tên. Lịch gặp tại sự kiện NINA (đến sớm 45 phút cập nhật Kit, chia sẻ deal, rồi dự cùng khách mình mời): The NEC Station (khách xem live thật) · Ecom Center Day (slot ưu tiên, BDO Captain chia sẻ case) · Creator Day (gặp creator, Affiliate booking) · lớp Academy hằng tháng (Expert Partner đứng lớp một phần) · workshop đồng tổ chức với SaaS · sự kiện i-Woman. Xếp hạng quý theo GP đã thu, vinh danh tại sự kiện cuối quý. Ứng xử: báo giá theo Kit; không hứa GMV ngoài điều kiện; template NEC; chỉ nói "Ecom Center"; **xung đột lợi ích công khai** với BD Outsource, GrowthOps, LSP Agency, Martech Outsource – áp chính sách chuẩn, Head of Growth/HĐQT duyệt. Không lặp: 8% chưa phân tầng, tính cả chi hộ; chậm trả hoa hồng affiliate.

### 7.8 Đối tác doanh nghiệp
A Referral (NEC ký; theo bảng nhóm A/B/C hệ số Scout; đã đề xuất cho Radiance 8% phí dịch vụ ròng năm đầu, 10% từ brand thứ 3) · B Partner-led (đối tác ký; partner rate thấp hơn niêm yết đến 12% trên dịch vụ lõi) · C Strategic Alliance (A/B theo deal + go-to-market chung + giới thiệu ngược). Pass-through tính theo chi phí. Pipeline: Identify → Qualify (8 tiêu chí `growthops-partnership`) → Design → Pilot (cổng 45, 90) → MSA → Scale/JBP.

### 7.9 Partner Health Score
Lead đăng ký 25% · lead → qualified 25% · GP từ đối tác 30% · gắn kết (dự sự kiện NINA, mời khách, cập nhật) 20%.

---

## 8. MINICRM TỰ ĐỘNG

- Mặc định **Lark Base + Lark Automation**; dựng nhanh: Google Sheet + Apps Script + Gmail + Zalo Bot (stack Kalina MiniCRM, ZaloCRM dự án). Lên CRM lớn khi > 60 deal mở, > 15 người nhập, > 20 BDO, hoặc cần forecast cho nhà đầu tư.
- Cách làm Sao muốn: từng phase, dừng báo cáo trước phase sau; log mọi thay đổi phiên bản; Sao setup phần làm được, Claude viết hướng dẫn non-coder. Lark time_zone "Asia/Bangkok".
- 11 bảng: Accounts (kiểu khách K1–K6) · Contacts/PIC · Deals · Deal Team (vai: Deal Lead, Architect, Service Manager, Product Manager, Account, Sponsor, Scribe; mảng) · Activities · Plan Inputs (mảng, Service Manager, hạn, trạng thái, 8 ý) · Pitches · Partners · BDO · Payments & Commissions (gồm thưởng đồng hành Manager, nhóm biên, kỳ thanh toán của khách) · Learnings.
- Automation: lead mới → giao, hạn 24 giờ · 36 giờ leo thang · deal sang G3 → tạo yêu cầu phần plan cho từng Service Manager có phần · phần plan quá hạn → nhắc, 12 giờ leo thang Partnership Manager → Head of Growth · đặt pitch → lịch tổng duyệt D-1 · recap → email Pitch Cast + Manager + Head of Growth, việc T+24 giờ · Won → Kickoff Pack, kickoff D+2 · Won/Lost → Deal Story Card 7 ngày · thu tiền kỳ nào → GP, hoa hồng BDO kỳ đó, thưởng đồng hành, lệnh trả 15 ngày · quá hạn cổng → cờ đỏ · 8:30 digest · thứ Hai 8:00 và thứ Năm 16:00 recap CC Head of Growth · ngày 1 scorecard, sao kê BDO.
- Quy tắc dữ liệu: không có trên CRM thì không tính, không thưởng; deal ≥ 2 PIC, hạng, kiểu khách, cổng, giá trị, sản phẩm, bước tiếp theo có ngày; không lưu số tài khoản, định danh BDO trong bảng chung.

### 8.1 AI và Automation: nguyên lý
Tự động hóa bước đã chạy tay ổn định ≥ 2 tuần · một nguồn dữ liệu (Lark Base) · mọi automation có người chủ và cách tắt · AI viết nháp, người duyệt khi gửi khách hoặc dính tiền · đo bằng giờ tiết kiệm và SLA · bảo mật dữ liệu khách, không đưa dữ liệu nhạy cảm vào công cụ ngoài chưa duyệt · dựng theo phase, báo trước phase sau. Kiến trúc Lark: Base (dữ liệu) · Automation (luồng) · Approval (giá, hoa hồng) · Bot (nhắc, digest) · Docs/Wiki (Kit, SOP) · Calendar · Minutes (ghi pitch) · Lark AI (tóm tắt, nháp). Phương án viết theo mẫu PA: dành cho ai · bỏ được việc gì · đo bằng gì · thời gian dựng · workflow.

---

## 9. LỘ TRÌNH 90 NGÀY

Thứ tự ưu tiên sản phẩm (4 làn, chấm: tốc độ ra thị trường 30% · tăng biên 25% · áp lực cạnh tranh 20% · vốn 15% · khách đang chờ 10%; ≥ 4 → Làn 1/2, 3–4 → Làn 3, < 3 → Làn 4): **Làn 1 Nội sinh** – gói Ecom Enabler chạy full scope kèm CS bằng ChatPlusAI (75 triệu/300.000 tin/năm ≈ 250 đồng/tin, dùng chung cho các brand NEC phục vụ, mua thêm khi hết; hạn mức 3.000/6.000/12.000 tin theo cấp, đặt thêm khi còn 20%) · **Làn 2 Bổ sung ngay** – AI Livestream (chọn nhà cung cấp, chờ báo giá) · **Làn 3 Tự đầu tư** – bộ máy AI Video (mua một lần, không phí license; xin tác giả xác nhận bằng văn bản phạm vi dùng cho brand khách) · **Làn 4 Tầm nhìn** – Ecom Center bán traffic, Ecom Sandbox, Agency Incubator, i-Woman.

Thứ tự Musk: chạy SOP bằng tay trước, tự động hóa sau.
- **1–14 Dựng nền:** duyệt North Star, hạng, thẩm quyền · Sale Kit v1.0 · Finance cấp biên thật theo tháng so với mức tối thiểu 2026 · **họp 6 Service Manager thống nhất cơ chế cùng plan, cùng pitch và SLA** · chạy tay Deal Room 2 deal hạng A · chốt chính sách BDO · MiniCRM tối thiểu · BD Clinic đầu tiên. Cổng: 100% deal trên CRM; 2 deal qua Huddle; quiz ≥ 80%.
- **15–30 Thử nghiệm:** Product Manager đóng gói Growth Contract và Social Commerce Kit (pilot 1 khách K6) · Ecom Enabler kèm CS ChatPlusAI · xác nhận phạm vi AI Video · onboard khóa BDO đầu tiên · chào khách có sẵn và khách cũ · bật automation. Cổng: proposal hạng A ≤ 5 ngày; ≥ 3 deal BDO; recap 4 kỳ.
- **31–60 Ra số:** Pitch Cast cho mọi S, A · pilot đối tác đạt cổng 45 · AI Livestream chạy khung giờ trống · automation hoa hồng · chứng nhận L1–L3 · BDO tham gia sự kiện NINA cùng khách. Cổng: GP đạt kế hoạch; ≥ 15% doanh thu mới từ đối tác, BDO; win rate A ≥ 30%.
- **61–90 Đánh giá:** BSC 3 tháng · chấm lại portfolio, Kit v2.0 · quyết định phương án B → C · ngưỡng CRM lớn · trình BOD chính sách 2027. Cổng: ≥ 25% doanh thu mới từ đối tác, BDO; 15 đối tác; chủ lực ≥ 60% GP mới.

Phương án: **A Gọn** (BD hiện có + 5 BDO, Sheet) · **B Chuẩn – khuyến nghị** (BD theo kiểu khách + Trưởng nhóm BD; 6 Service Manager cùng plan và pitch; 10–15 BDO; Lark Base) · **C Tăng tốc** (mỗi Service Manager có 1 BD chuyên mảng đi kèm; 25+ BDO; Sales Ops).

SOP: 01 Sale Kit · 02 Phân hạng, 7 cổng · 03 Huddle và phần plan Service Manager · 04 Pitch Cast, recap · 05 Deal Story Card, BD Clinic · 06 Deal registration, chia ghi nhận, thưởng đồng hành · 07 Bàn giao · 08 BDO · 09 Pipeline đối tác · 10 MiniCRM.

Quyết định mở: North Star; ngưỡng hạng, thẩm quyền; chính sách BDO theo nhóm biên; thứ tự 4 làn và ChatPlusAI dùng chung; nhà cung cấp AI Livestream; KPI liên phòng và hệ số GP chung; cơ cấu ma trận và thưởng đồng hành 10% (BOD); giá Growth Contract; xác nhận phạm vi AI Video; Short Video thuộc Manager nào.

---

## 10. ĐỊNH DẠNG

- Quy trình trình bày dạng workflow có mũi tên và mindmap có chú thích (mỗi bước: việc, người, hạn, công cụ).
- Không làm plan dạng Sheet tràn thông tin; mặc định **artifact HTML một cửa, sửa và lưu trực tiếp**; dashboard số dùng Dashboard artifact nếu có. Chỉ làm .xlsx/.pptx/.docx khi Sao gọi đúng định dạng.
- Tiếng Việt dễ hiểu; thuật ngữ tiếng Anh dùng thẳng; không viết tiếng Việt rồi mở ngoặc tiếng Anh.
- Tư duy Head of Growth: cơ chế kèm bước áp dụng, SOP, nhịp đo, đánh giá; khuyến nghị có người làm, người duyệt, bước tiếp theo có hạn, "Quyết định cần anh xác nhận". Số gắn nhãn.

## 11. TỰ CẬP NHẬT

Đề xuất khi Head of Growth/HĐQT duyệt hoặc đổi chính sách, cơ cấu, tỷ lệ; có số thật từ CRM; đối tác, BDO ký hoặc dừng; Sao sửa trang OS; xuất hiện vấn đề vận hành mới.
```
ĐỀ XUẤT CẬP NHẬT SKILL growthops-bd-partnership-os → v[x.y]
| Mục | Hiện tại | Mới | Lý do |
Lệnh: "Duyệt cập nhật skill"
```
Khi duyệt: đọc SKILL.md hiện tại, sửa đúng mục, tăng phiên bản, ghi nhật ký, gọi công cụ đề xuất skill (improvement, target growthops-bd-partnership-os) với toàn bộ nội dung; đề nghị cập nhật trang OS để khớp.

## 12. NHẬT KÝ

- **v1.2 – 26/10/2026.** Khung Đề xuất trình BOD; số liệu Đề xuất v2; KPI liên phòng; biên gộp tối thiểu 2026 và so sánh người/AI; chính sách hoa hồng BDO trên phí dịch vụ NEC theo nhóm biên, trả theo lộ trình thanh toán, upsell có, tái ký không; lịch gặp BDO tại sự kiện NINA; nguyên lý AI và Automation trên Lark; thứ tự 4 làn sản phẩm; trang OS có khóa cho Bộ skill và Nhật ký, nhãn phiên bản do Sao tự sửa.
- **v1.1 – 25/10/2026.** Cơ cấu ma trận BD theo kiểu khách × 6 Service Manager; thưởng đồng hành; Deal Desk thứ Tư với các Manager; scorecard Product Manager và Service Manager; lộ trình thêm bước align 6 Manager và Social Commerce Kit.
- **v1.0 – 25/10/2026.** Khởi tạo cùng trang OS v1.0 từ file Thinking, đề xuất v2, hồ sơ BD Outsource, deck Intrepid và Radiance, kinh nghiệm Kalina MiniCRM và ZaloCRM.