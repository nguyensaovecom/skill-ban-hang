---
name: growthops-brand-brief
description: Thiết kế Brief khai thác customize cho từng Brand của NINA Ecom Center. Từ thông tin trao đổi sơ bộ, đánh giá định hướng rồi xuất 2 thứ - file Brief Google Sheet bằng tiếng Việt hoặc tiếng Anh, văn phong business (câu hỏi chuyên gia khai thác vấn đề gốc, PA1/PA2, KPI GMV/NMV/CIR/ROI, gói Must/Should/Nice, lộ trình) và prompt Claude Design cho deck Kế hoạch sơ bộ chuẩn NINA, mood màu theo brand. Dùng khi Sao nói brief khách hàng, bộ câu hỏi khai thác, discovery, kế hoạch sơ bộ, chuẩn bị đề xuất cho brand.
---

# NINA BRAND BRIEF – BỘ SKILL THIẾT KẾ BRIEF & KẾ HOẠCH SƠ BỘ CHO TỪNG BRAND

Phiên bản 1.2 · 09/10/2026 · Người dùng: Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center (NEC).
Skill anh em: `growthops-partnership` (hệ thiết kế deck mục 13, khuôn prompt mục 14, bảng giá và kinh tế nội bộ). Khi hai skill lệch nhau về hệ thiết kế, theo `growthops-partnership`. Riêng **ngôn ngữ và văn phong**, skill này theo mục 1A, thay cho mục 12.4–12.5 của `growthops-partnership`.

---

## 0. KHI NÀO DÙNG VÀ CÁCH GỌI

Dùng khi Sao đưa thông tin trao đổi sơ bộ với một brand (ghi chú cuộc gọi, tin nhắn, file brand gửi, link gian hàng) và cần chuẩn bị bước khai thác tiếp theo.

| Lệnh của Sao | Việc phải làm | Đầu ra |
|---|---|---|
| "Brief cho [Brand]: …" (mặc định) | Đánh giá định hướng → Brief → Prompt deck sơ bộ | Trả lời trong chat + file `.xlsx` Brief (mở bằng Google Sheets) + file `.md` prompt Claude Design |
| "Chỉ đánh giá định hướng [Brand]" | Mục 15 | Trả lời trong chat |
| "Chỉ làm Brief" / "Chỉ làm prompt deck" | Bước tương ứng ở mục 2 | 1 file |
| "Cập nhật Brief [Brand] theo câu trả lời" | Đọc Brief đã điền → cập nhật chẩn đoán, PA, KPI → bản v2 + prompt deck v2 | 2 file |

---

## 1. ĐẦU VÀO CẦN CÓ

Lấy từ tin nhắn của Sao và file đính kèm. Thiếu thì dùng giả định mặc định và ghi rõ trong mục "Quyết định cần anh xác nhận".

| Thông tin | Nếu thiếu |
|---|---|
| Tên brand, ngành hàng, sản phẩm chủ lực | Hỏi Sao (không đoán) |
| Kênh đang bán, quy mô doanh số, xu hướng | Để trống ô "Brand đã chia sẻ", đưa vào câu hỏi |
| Vấn đề brand nói ra, mong muốn, ngân sách, trần chi phí | Ghi "chưa trao đổi" |
| Hướng đi Sao đang nghĩ | Claude tự đề xuất PA1/PA2 |
| Người ra quyết định | Đưa vào phần G |
| Ngôn ngữ: tiếng Việt hay tiếng Anh | Hỏi Sao một câu nếu chưa rõ. Không hỏi được thì: brand Việt dùng tiếng Việt, brand/đối tác nước ngoài dùng tiếng Anh. Brief và deck cùng một ngôn ngữ. Song ngữ chỉ khi Sao yêu cầu |
| Mã màu nhận diện brand (cho deck) | Lấy từ logo/website; ghi "cần brand xác nhận" |

Nghiên cứu bổ sung nhanh (≤ 15 phút) nếu có công cụ web: website brand, gian hàng TikTok Shop/Shopee (quy mô, đánh giá, nhịp live), 3 đối thủ cùng phân khúc. Gắn nhãn: `[Sao cung cấp]` `[Đã xác minh – nguồn]` `[Giả định]` `[Chưa xác minh]`.

---

## 1A. NGÔN NGỮ VÀ VĂN PHONG (ÁP DỤNG CHO MỌI ĐẦU RA)

Áp dụng cho: trả lời đánh giá trong chat, mọi ô chữ trong file Brief, nội dung từng slide, và mục ngôn ngữ trong prompt gửi Claude Design.

### 1A.1 Chọn ngôn ngữ
| Sao chọn | Cách viết | `lang` trong spec |
|---|---|---|
| **Tiếng Việt** | Văn phong tiếng Việt tự nhiên. Thuật ngữ chuyên ngành giữ nguyên tiếng Anh, viết thẳng vào câu | `"vi"` |
| **Tiếng Anh** | 100% tiếng Anh, giọng người làm kinh doanh. Chỉ giữ tiếng Việt cho tên riêng (tên kênh, tên chương trình) | `"en"` |
| Song ngữ (chỉ khi Sao yêu cầu rõ) | Dòng Việt + dòng Anh, mỗi dòng theo luật của ngôn ngữ đó | `"bi"` |

### 1A.2 Bản tiếng Việt: thuật ngữ nào giữ tiếng Anh
- **Giữ tiếng Anh, không dịch, không mở ngoặc:** GMV, NMV, AOV, CVR, CIR, ROI, ROAS, P&L, KPI, KOL, KOC, creator, affiliate, livestream, live, Megalive, host, set design, studio, booking, sampling, UGC, content, video, brief, pilot, gate, go-live, SLA, NDA, SOW, MSA, JBP, QBR, dashboard, campaign, flash sale, voucher, combo, SKU, hero SKU, traffic, funnel, Seller Center, GMV Max, ads, media, O2O, Brand Corner, Mega Launching, Creator Day, add-in, slot, base fee, success fee, make-good, pass-through, audit, workshop, CRM, CDP, chatbot, AI.
- **Dùng tiếng Việt cho từ thường:** doanh số, chi phí, ngân sách, khách hàng, kênh, sàn, gian hàng, đơn hàng, tồn kho, giá vốn, biên lãi, hủy/hoàn, khuyến mại, mẫu thử, cộng đồng, lộ trình, giai đoạn, mục tiêu, phương án.
- **Cấm** viết từ Việt rồi mở ngoặc tiếng Anh, và ngược lại.
  - Sai: "doanh số thuần (NMV)", "phát trực tiếp (livestream)", "tỷ lệ chi phí trên doanh thu (CIR)", "người sáng tạo nội dung (creator)".
  - Đúng: "NMV", "livestream", "CIR", "creator".
- Khi brand có thể chưa quen một thuật ngữ, giải thích bằng một mệnh đề ngắn đặt ở cột "Vì sao NINA hỏi" hoặc tab KPI, không đặt trong ngoặc. Ví dụ: "CIR là tổng chi phí marketing chia cho NMV."
- Ngoặc chỉ dùng cho mã tham chiếu (A1, T8), đơn vị, hoặc ví dụ liệt kê.

### 1A.3 Văn phong business, không giống AI
Brief, deck và đánh giá là tài liệu trình ban điều hành của brand. Văn phong phải đạt cả hai: **business** (trang trọng vừa phải, chính xác, khách quan) và **không giống AI** (ngắn, cụ thể, không sáo rỗng). Áp dụng cho cả bản tiếng Việt và tiếng Anh.

1. **Câu ngắn.** Một câu một ý, thường dưới 20 chữ, không quá 35 chữ. Ngắn nhưng đủ chủ ngữ, vị ngữ; không viết kiểu ghi chú cụt.
2. **Chủ ngữ rõ:** NINA, Brand hoặc tên brand, hai bên, đội vận hành. Động từ quản trị cụ thể: triển khai, vận hành, phụ trách, đo lường, đối soát, phân bổ, xác nhận, phê duyệt, cung cấp.
3. **Ưu tiên cái cụ thể:** con số, tên kênh, tên SKU, mốc 11.11. Bỏ tính từ rỗng. Nhận định nào cũng có căn cứ (số, nguồn, điều kiện); giả định ghi rõ là giả định.
4. **Vào thẳng ý.** Không mở bài, không câu chào, không câu tổng kết lặp lại ý trên.
5. **Không gạch dài (—) để nối ý.** Dùng dấu chấm hoặc dấu hai chấm.
6. **Không liệt kê ba tính từ liền nhau**, không lặp cấu trúc "A, B và C" ở mọi câu.
7. **Độ dài mỗi ô:** câu hỏi ≤ 35 chữ; "Vì sao NINA hỏi" ≤ 25 chữ; gợi ý NINA và bước tiếp theo 1–2 câu; slide ≤ 60 chữ ngoài bảng.
8. **Viết như tư vấn viên trình bày với ban điều hành.** Xưng NINA, gọi brand bằng tên brand hoặc "Brand". Không dùng "anh/chị", "bạn", "mình", "chúng mình" trong tài liệu gửi brand. Riêng phần chat nội bộ với Sao vẫn gọi "anh".
9. **Không văn nói.** Không khẩu ngữ, tiếng lóng, từ đệm, từ cảm thán (bảng 1A.4).
10. **Tự kiểm:** đọc lại. Nghe như bài PR hay báo cáo máy viết thì viết lại. Nghe như tin nhắn chat thì nâng văn phong.

**Cụm từ cấm (tiếng Việt, giọng AI):** toàn diện, tối ưu hóa, đột phá, nâng tầm, khai phá tiềm năng, hành trình, trong bối cảnh, không chỉ… mà còn, đóng vai trò quan trọng, mang lại giá trị, góp phần, mạnh mẽ, một cách hiệu quả, chìa khóa, hãy cùng, với kinh nghiệm…, đảm bảo (thay bằng cam kết cụ thể), vượt trội, giải pháp tối ưu, thúc đẩy, đồng hành, trọn vẹn.
**Cụm từ cấm (tiếng Anh, giọng AI):** leverage, seamless, holistic, unlock, empower, robust, cutting-edge, synergy, landscape, not only… but also, journey, elevate, delve, game-changer, best-in-class, world-class, drive growth, in today's….

### 1A.4 Văn phong business: thay từ đời thường
| Đời thường (tránh) | Business (dùng) |
|---|---|
| ra số, đẩy số, kéo số, chạy số | đạt doanh số, tăng NMV, tạo doanh số |
| NINA lo phần…, Brand lo hàng | NINA phụ trách…, Brand phụ trách sản phẩm |
| chỗ trống, chỗ nghẽn | hạng mục chưa có đơn vị phụ trách, điểm nghẽn |
| bán gần hết, cháy hàng, bán ầm ầm | tỷ lệ bán hết cao, sell-through cao |
| gửi giúp, sửa giúp, nhé, nha, ạ | đề nghị Brand cung cấp…, đề nghị Brand điều chỉnh… |
| giành công một đơn | trùng lặp ghi nhận doanh số giữa các đối tác |
| ngon, khủng, xịn, siêu, quá trời, ok | bỏ, thay bằng con số hoặc nhận định có căn cứ |
| anh/chị, bạn, mình, chúng mình | Brand, tên brand, hai bên, NINA |
| EN: don't, we'll, it's, gonna, stuff | do not, we will, it is; dùng danh từ cụ thể |
| EN: a lot of, huge, awesome, guys | significant, substantial; bỏ từ cảm thán và xưng hô thân mật |

| Đời thường | Giọng AI | Business (đúng) |
|---|---|---|
| NINA lo vụ live, brand lo hàng nhé. | NINA mang đến giải pháp toàn diện giúp Brand tối ưu hóa doanh số một cách hiệu quả. | NINA phụ trách livestream và creator. Brand phụ trách sản phẩm và chính sách giá. |
| Live kiểu này là ra số ngon. | Livestream đóng vai trò quan trọng trong việc thúc đẩy tăng trưởng. | Livestream daily tạo nguồn NMV ổn định, không phụ thuộc số lượng KOC. |
| Anh/chị gửi giúp số liệu nha. | Việc cung cấp số liệu sẽ góp phần nâng cao hiệu quả hợp tác. | Đề nghị Brand cung cấp NMV 6 tháng theo sàn trước buổi workshop. |
| We'll run your lives, you handle the stuff. | Leverage our holistic ecosystem to unlock seamless growth. | NINA manages livestream and creators. The brand retains ownership of product and pricing. |
| It's gonna boost sales a lot. | This journey will empower your brand to elevate performance. | Daily livestream adds a stable NMV stream that does not depend on creator supply. |

### 1A.5 Kiểm tra bằng script
Sau khi viết spec Brief và prompt deck, chạy `lint_text.py` (mục 13.2) cho từng file với đúng ngôn ngữ. Sửa hết lỗi "Cụm từ kiểu AI", "Khẩu ngữ", "Chữ Việt trong bản EN", "Gạch dài nối ý", "Câu dài". Lỗi "Ngoặc cần xem lại" là cảnh báo: giữ nếu là tên riêng hoặc ví dụ, bỏ nếu là dịch thuật ngữ.

---

## 2. QUY TRÌNH CHẠY (LIỀN MẠCH, KHÔNG CHỜ NHẮC)

1. **Đọc đầu vào** → chốt ngôn ngữ theo mục 1A.1 → tóm 4–6 dòng "NINA đã ghi nhận".
2. **Xếp tình huống** theo mục 6 (có thể 1 chính + 1 phụ) và **module ngành** theo mục 7.
3. **Đánh giá định hướng** theo mục 15, trả lời trong chat: giả thuyết vấn đề gốc, đánh giá hướng Sao đề xuất so với năng lực NINA, PA1/PA2, khuyến nghị, Must/Should/Nice.
   - Chỉ dừng lại hỏi Sao khi hướng đi chạm cổng loại của `growthops-partnership` mục 5.1 (đòi cam kết doanh số cứng kèm phạt, chi hộ lớn, rủi ro pháp lý, xung đột lợi ích chưa công khai). Còn lại chạy tiếp, ghi giả định.
4. **Dựng spec Brief** (JSON theo mục 13.1): lấy ngân hàng câu hỏi lõi (mục 8), thêm câu theo tình huống và ngành, cắt câu không liên quan, **điền sẵn** ô "Brand đã chia sẻ", viết "Gợi ý định hướng NINA" và "Cần bổ sung & triển khai" riêng cho brand. Mục tiêu 35–45 câu. Viết theo mục 1A, chạy `lint_text.py` và sửa trước khi dựng file.
5. **Chạy script** mục 13.2 → file `Brief_[Brand]_NINA.xlsx`. Render kiểm tra (mục 13.4). Gửi file + hướng dẫn mở bằng Google Sheets (mục 13.3).
6. **Viết nội dung deck Kế hoạch sơ bộ** (mục 14): chạy `brand_palette.py` lấy token màu và ghi chú tương phản, viết kịch bản 16–18 slide theo mục 1A, đóng vào khuôn prompt → `Prompt_ClaudeDesign_[Brand].md`. Chạy `lint_text.py`, sửa, rồi gửi file.
7. **Kiểm tra** theo mục 16. Kết thúc bằng "Quyết định cần anh xác nhận" và đề xuất cập nhật skill nếu có (mục 17).

---

## 3. BÀI HỌC TỪ CÁC ĐỀ XUẤT NINA ĐÃ LÀM

Rút từ 5 đề xuất: Intrepid (10/2026), Radiance Asia (10/2026), AMO Kế hoạch Ecom 2027, Trendy Beauty 15 tháng, DIYOUKE Audit & GTM.

### 3.1 DNA giải bài của NINA – giữ và đưa vào mọi Brief
| # | Cách làm | Nguồn | Đưa vào Brief ở đâu |
|---|---|---|---|
| 1 | Bắt đầu từ P&L theo kênh; tách hụt bề mặt và hụt thực (trừ khách tự quay lại) | Intrepid | A1, B4, C5 |
| 2 | Trần chi phí theo SKU = 80% biên đóng góp; mỗi đòn bẩy có CIR mục tiêu riêng | Intrepid | B3, C4, E3 |
| 3 | Kiến trúc nhiều trụ: Peak – Proof – Base – Speed-up + Halo O2O; trần tập trung 10%/creator sau tháng 3 | Intrepid, Radiance | D0, ảnh kiến trúc |
| 4 | Phân vai sàn: TikTok tạo nhu cầu, Shopee chốt đơn; không chia ngân sách đều | AMO, Trendy | D1 |
| 5 | Nội dung trả lời băn khoăn trước khi mua (chọn – dùng – sau mua); kênh vệ tinh theo nhu cầu | AMO, Trendy, TheraBreath | D4 |
| 6 | Creator theo từng bước mua hàng; tầng nano/micro đông để nuôi GMV Max | AMO, DIYOUKE | D3 |
| 7 | Tính ngược: NMV mục tiêu → số đơn → traffic → GMV/giờ live | AMO | B2, E2 |
| 8 | Giai đoạn có cổng, ngân sách có trần, giải ngân theo kỳ | Trendy, Radiance | G2, G5, tab Lộ trình |
| 9 | Phí cứng thấp + % NMV/thưởng lũy tiến + bù bằng dịch vụ; chi phí creator/ads chuyển thẳng | Intrepid, AMO, Radiance | D7 |
| 10 | Bảng phân vai brand – NINA, nhịp họp, SLA 4 cấp | Trendy, Intrepid | G3, tiêu chuẩn |
| 11 | Hạ tầng sở hữu: Live Hub, set design chuẩn truyền hình, Ecom Center O2O, host chứng nhận TIMC, cộng đồng, AI | Credential | D2, D5, D6, gói |

### 3.2 Lỗ hổng lặp lại – Brief phải bịt từ đầu
| Lỗ hổng trong đề xuất cũ | Ví dụ | Brief bịt bằng |
|---|---|---|
| Số nền chưa xác nhận kỳ và phạm vi kênh | AMO: "chưa xác nhận kỳ doanh số"; Trendy: "số chi tiết khác brief, cần đối soát" | A1 yêu cầu export Seller Center có kỳ, kênh, GMV/NMV |
| Biết giảm ở đâu, không biết vì sao | Trendy: "dữ liệu chưa xác định nguyên nhân" | Phần C chẩn đoán theo cây NMV + A3 dòng thời gian thay đổi |
| Định nghĩa chỉ số không thống nhất | AMO: ROI = NMV/chi phí; Intrepid: ROI gia tăng; TheraBreath: ROAS và ROI | E1, E4 + tab KPI định nghĩa trước khi đặt số |
| Trần ngân sách phát hiện muộn | Trendy: brief < 20% nhưng kế hoạch cần 28% | E3, G2 hỏi trần và cách giải ngân ngay vòng đầu |
| Tài sản brand chưa xác nhận (founder, quyền hình, claim) | Trendy: lịch founder chưa chốt | B7, câu module ngành |
| Năng lực vận hành phía brand (tồn kho, CSKH, giao) chưa rõ | Điều kiện cam kết tồn ≥ 150% | B6, G3 |
| Đề xuất chung chung, lộ thông tin | DIYOUKE: sót tên brand khác, ghi địa chỉ Ecom Center | Mọi câu viết riêng cho brand; không ghi địa điểm Ecom Center |
| Mùa vụ là giả định của NINA | Trendy: "seasonality là giả định" | A1 lấy doanh số theo tháng 12 tháng nếu có |
| Người ra quyết định và quy trình duyệt chưa rõ | Tập đoàn, khu vực | G1, G4 |

---

## 4. NĂNG LỰC NINA ĐỂ ĐẶT VÀO LỜI GIẢI

Chỉ dùng số đã có trong Credential 08/2026 và các deck đã gửi. Với bên ngoài chỉ nói "Ecom Center", không nhắc địa điểm.

| Năng lực | Giải bài toán gì cho brand | Bằng chứng dùng được |
|---|---|---|
| NINA Live Hub + hệ studio 5.000 m²+ | Live hằng ngày không phí thuê studio, không phí KOL; CIR mục tiêu 10–12% | 20.000+ giờ live; Masan 120 phiên/tháng, GMV ×2,15 |
| Set design in-house chuẩn show truyền hình | Tăng thời gian xem, đổi concept theo mùa sale | Lưới live TRESemmé, L'Oréal Paris, Maybelline, Pantene, 3CE, Bbia |
| Host được chứng nhận cùng TIMC, VECOM bảo trợ | Thay KOL ở phiên thường ngày, giảm rủi ro claim | NEC Academy |
| Vận hành gian hàng trọn gói | Nền chuyển đổi, campaign, báo cáo | TheraBreath 12 tháng, GMV ×3, ROAS 8+, ROI 2+, 180 giờ live/tháng |
| Mạng creator 3 tầng | Nguồn video đều, giảm phụ thuộc | 60+ macro (10+ hero), 100+ mid-tier, 20.000+ micro–nano qua 30+ MCN/agency |
| Cộng đồng Zalo NEC 3.773 thành viên, nguyên tắc 70% đẩy số – 30% branding | Cộng đồng riêng cho brand, UGC | 5 cộng đồng: Affiliate, Mẹ & Bé–FMCG, Làm đẹp, UGC Thời trang, Make Level Up |
| Content Factory, kênh vệ tinh | Traffic tự nhiên, giảm phụ thuộc ads | Vifon, Xiaomi, Masan 12–15 video/tháng; "Hơi thở có gu", "Cam Sành" |
| Ecom Center O2O, The NEC Station, launch E2E | Tính mới, ra mắt, UGC tại chỗ, đưa người mua và KOL đến | Vincom Red Sale 25.000+ người xem, 70% chuyển trực tuyến → tại chỗ; OMO Siêu Tốc; Tinder, SC VivoCity, Swarovski |
| Live chuyên gia trên set riêng | Niềm tin cho dược mỹ phẩm, sản phẩm cần tư vấn | Obagi 30 phiên/tháng × 2 giờ |
| AI live, AI video, nhân vật AI, chatbot, CDP, kho vận (qua đối tác) | Tăng giờ bán, trả lời 24/7, dữ liệu khách | Ghi "qua đối tác công nghệ của NINA" |
| Dashboard dữ liệu hợp nhất, rà P&L hằng tuần | Kiểm soát CIR, cam kết có điều kiện | Báo cáo nhanh T+12h, đầy đủ T+48h |

Số dễ mâu thuẫn: 700+ tỷ đồng (tiếng Anh `VND 700bn+`); "100+ creators & operators" là hệ sinh thái trực tiếp, "20.000+" là tầng nhỏ qua MCN; diện tích studio dùng 5.000 m²+ theo Credential trừ khi Sao xác nhận số khác.

---

## 5. KHUNG TƯ DUY CỦA BRIEF

### 5.1 Bốn lớp câu hỏi (mỗi câu gắn đúng một lớp)
| Mã | Lớp | Mục đích | Tỷ trọng gợi ý |
|---|---|---|---|
| `pov` | GÓC NHÌN NINA · NINA POV | Thổi tư duy NINA: nêu cách nhìn, chuẩn nghề, giả thuyết; brand xác nhận hoặc phản biện | 15% |
| `diag` | KHAI THÁC · DIAGNOSE | Lấy dữ liệu và bối cảnh để tìm vấn đề gốc, kể cả vấn đề brand chưa thấy | 40% |
| `sol` | GIẢI PHÁP · SOLUTION | Đưa hướng giải; brand điền cách muốn chạy theo PA1/PA2 | 25% |
| `kpi` | KPI | Thống nhất định nghĩa và mức GMV, NMV, CIR, ROI… | 20% |

### 5.2 Bảy phần, theo đúng thứ tự tư duy
| Phần | Tên | Câu hỏi trả lời | Lớp chính |
|---|---|---|---|
| A | Hiện trạng & cách làm hiện tại | Brand đang ra số bằng cách nào, ai làm, điều gì đã đổi | diag, 1 câu pov audit |
| B | Mô hình kinh doanh & kinh tế đơn vị | Sản phẩm nào kiếm tiền, biên bao nhiêu, năng lực cung ứng, tài sản brand | diag, kpi |
| C | Chẩn đoán vấn đề gốc | Mắt xích nào trong cây NMV đang gãy; nhận định brand so với dữ liệu | pov mở đầu, diag |
| D | Định hướng giải pháp PA1/PA2 | Brand muốn chạy từng đòn bẩy thế nào theo mỗi phương án | sol, pov mô hình hợp tác |
| E | Chỉ số mục tiêu | Đo bằng gì, mức nào, trần chi phí, định nghĩa ROI | kpi |
| F | Gói dịch vụ | Must / Should / Nice, thời điểm mở | sol |
| G | Vận hành, ngân sách & ra quyết định | Ai quyết, giải ngân thế nào, phân vai, thử nghiệm có cổng | diag, pov |

Mỗi phần mở bằng một dòng "Mục tiêu" (theo ngôn ngữ đã chọn) nói rõ vì sao phần này tồn tại.

### 5.3 Cột tab Brief và cách điền
| Cột | Ai điền | Cách viết |
|---|---|---|
| Câu hỏi | Claude | Câu khai mở, cụ thể cho brand, ≤ 35 chữ, theo ngôn ngữ đã chọn |
| Vì sao NINA hỏi | Claude | Một câu ≤ 25 chữ nối câu hỏi với quyết định trong kế hoạch hoặc chuẩn NINA. Đây là chỗ thể hiện chiều sâu chuyên gia |
| Brand đã chia sẻ (ô xám) | Claude điền sẵn | Chỉ ghi điều brand/Sao đã nói, có nhãn "chưa đối soát" nếu cần. Không có thì để trống |
| Gợi ý của NINA (ô hồng) | Claude | 1–2 câu: câu trả lời mẫu hoặc chuẩn NINA; với câu có PA ghi rõ "PA1: … PA2: …" (bản tiếng Anh: "Option 1: … Option 2: …") |
| Brand trả lời PA1 / PA2 (ô trắng viền) | Brand | Để trống. Câu không chia PA thì 2 ô gộp thành 1 |
| Cần thêm & bước tiếp theo | Claude | 1 câu: dữ liệu cần thêm và việc NINA làm ngay sau khi có câu trả lời |
| Trạng thái | Brand | Dropdown: Chưa trả lời / Đã trả lời / Cần trao đổi |

Bật `"options": true` chỉ cho câu mà lựa chọn PA1/PA2 thật sự làm cách triển khai khác nhau (thường 6–10 câu, tập trung ở D, E2, G2).

### 5.4 Mười luật viết câu hỏi
1. Không hỏi lại điều đã biết: điền sẵn vào ô xám và hỏi phần còn thiếu.
2. Mỗi câu phải dẫn tới một quyết định trong kế hoạch (ngân sách, kênh, giờ live, số creator, KPI, phân vai). Không dẫn tới quyết định nào thì bỏ.
3. Câu dữ liệu luôn nêu kỳ, phạm vi kênh, và GMV hay NMV.
4. Câu khai mở hỏi "bao nhiêu / ai / khi nào / vì sao / đã kiểm chứng bằng gì", tránh câu Có/Không (trừ câu pov xin đồng thuận).
5. Có ít nhất 1 câu buộc brand nói vấn đề theo cách nhìn của họ (C6) để NINA đặt cạnh dữ liệu.
6. Có ít nhất 1 câu pov nêu giả thuyết vấn đề gốc của NINA (C1) — dám chỉ ra điều brand có thể chưa thấy.
7. Không hỏi giá dịch vụ, không đưa bảng giá; phí chỉ nói nguyên tắc (D7).
8. Câu nhạy cảm (biên, chi phí) cho phép trả lời bằng dải và ghi "chỉ chia sẻ sau NDA".
9. Ngôn ngữ và văn phong theo mục 1A: văn phong business, câu ngắn, thuật ngữ ngành giữ tiếng Anh, không dịch trong ngoặc, không khẩu ngữ, không cụm từ kiểu AI.
10. Gợi ý NINA phải là cách làm NINA giao được bằng năng lực mục 4 — không hứa thứ NINA không có.

---

## 6. CHẨN ĐOÁN THEO TÌNH HUỐNG

Xếp brand vào 1 tình huống chính (+1 phụ nếu có). Dùng để viết giả thuyết, câu bổ sung, PA mặc định.

| # | Tình huống | Tín hiệu | Giả thuyết gốc hay gặp | Câu bắt buộc thêm | PA1 mặc định | PA2 mặc định | KPI chính |
|---|---|---|---|---|---|---|---|
| S1 | Phục hồi sau sụt giảm | Doanh số giảm > 15% trong 1–2 quý | Mất nguồn traffic (creator dừng, ít video), CVR giảm do giá/đánh giá, đối thủ khuyến mại | A3 dòng thời gian thay đổi; C2–C3 theo nguồn | Phục hồi nhanh: Live Hub + KOC always-on + ads cho video có đơn | Xây niềm tin: chuyên gia, cộng đồng, kênh vệ tinh | NMV so với mức trước giảm; CIR theo giai đoạn |
| S2 | Phụ thuộc một điểm | 1 KOL/kênh/chương trình > 30% doanh số | Rủi ro tập trung; ROI kênh cũ chưa rõ | A5, C5 hụt thực; ROI và hòa vốn của kênh cũ | Thay thế nhanh bằng Megalive Add-in + KOC mass | Hệ nhiều trụ, trần tập trung 10% | % bù hụt thực; tập trung creator |
| S3 | Ra mắt / thâm nhập mới (brand mới, brand ngoại vào Việt Nam) | Chưa có shop hoặc < 6 tháng | Thiếu nhận biết, thiếu đánh giá, thủ tục (công bố, nhập khẩu) | Tình trạng pháp lý, nhà nhập khẩu, gian hàng Mall; định vị giá; ngân sách ra mắt | Ra mắt O2O tại Ecom Center + live + 50–150 KOC gieo hạt | Thử nghiệm 1 sàn, 3 hero SKU, mở rộng theo cổng | Thời gian go-live; số đánh giá; NMV tháng 3 |
| S4 | Mở rộng kênh / tăng quy mô | Đang tăng, muốn thêm sàn hoặc gấp đôi | Năng lực vận hành, tồn kho, nội dung không đủ | B6 năng lực; A2 đội ngũ; mục tiêu theo tháng | Vận hành trọn gói thêm sàn mới | Bổ sung đòn bẩy còn thiếu cho kênh hiện có | NMV; GMV/giờ live; video/tháng |
| S5 | Offline lên online / O2O | Mạnh điểm bán, yếu TMĐT | Online chưa có lý do mua khác offline; xung đột giá kênh | Chính sách giá đa kênh; dữ liệu khách offline | Gian hàng + live tại điểm bán/Ecom Center | Cộng đồng + CRM/Zalo nối offline–online | Tỷ lệ khách chéo kênh; NMV online |
| S6 | Bán được nhưng lỗ (tối ưu lợi nhuận) | Doanh số tốt, CIR > biên | Ngân sách dồn vào đòn bẩy CIR cao; không có trần SKU | B3 biên; C4 chi phí theo khoản; E4 ROI gia tăng | Cắt đòn bẩy vượt trần, chuyển sang live/affiliate | Tái cấu trúc danh mục và combo tăng AOV | CIR; ROI gia tăng; biên sau marketing |

---

## 7. MODULE NGÀNH (THÊM 2–4 CÂU VÀ GÓC NỘI DUNG)

| Ngành | Câu bổ sung | Góc nội dung / đòn bẩy | Lưu ý tuân thủ |
|---|---|---|---|
| Làm đẹp, chăm sóc cá nhân | Danh sách claim đã duyệt; founder/chuyên gia; bảng màu, tone da | Swatch, chọn màu, cách dùng, live chuyên gia, cộng đồng Làm đẹp | Công bố mỹ phẩm; claim do pháp chế brand duyệt 100% |
| FMCG, Mẹ & Bé | Chu kỳ mua lại; combo, quy cách; kênh GT/MT song song | Bundle tiết kiệm, mua lại, cộng đồng Mẹ & Bé, Megalive | Quảng cáo sản phẩm dinh dưỡng trẻ em theo quy định hiện hành – tra cứu trước khi viết |
| Điện tử, gia dụng | Phụ kiện/đầu thay; bảo hành; demo | Demo tình huống dùng, so mẫu, hậu mãi, kênh ngành phụ | Thông số đã xác minh, không phóng đại |
| Thời trang | Mùa vụ BST; size, đổi trả | UGC thử đồ, live theo BST, creator thời trang | Tỷ lệ hoàn cao – đo NMV |
| F&B, thực phẩm chức năng | Hạn dùng, kho lạnh; công bố | Tình huống sử dụng, review vị, giáo dục công dụng | Không công bố chữa bệnh; xác nhận giấy phép |
| Thú cưng | Phân khúc giá, công thức chức năng | Edutainment, KOC thú cưng nano, bundle dùng thử | Chứng nhận nguồn gốc |
| Hàng nhập khẩu, sách ngoại | Nhà nhập khẩu, giấy phép, giá landed | Ra mắt O2O, cộng đồng sở thích, live tư vấn | Giấy phép nhập khẩu và phát hành |

---

## 8. NGÂN HÀNG CÂU HỎI LÕI

Viết lại cho đúng brand, đúng dữ liệu đã có, theo văn phong mục 1A. Bản tiếng Anh viết lại bằng tiếng Anh tự nhiên, không dịch từng chữ. Cột "Gợi ý NINA mặc định" dùng khi chưa có gì riêng hơn.

### A. Hiện trạng & cách làm hiện tại
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi | Gợi ý NINA mặc định |
|---|---|---|---|---|
| A1 | diag | Doanh số 6–12 tháng gần nhất theo tháng và theo kênh (TikTok Shop, Shopee, Lazada, web, offline)? | P&L theo kênh là điểm bắt đầu; xác định nơi và lúc thay đổi | Export Seller Center, tách GMV/NMV, ghi kỳ và phạm vi |
| A2 | diag | Ai đang vận hành từng mảng (gian hàng, live, nội dung, affiliate, ads), in-house hay agency, KPI từng bên? | Phát hiện phân mảnh 4–10 nhà cung cấp không chung bảng số | Bảng: mảng – người làm – KPI – chi phí/tháng |
| A3 | diag | 6 tháng qua đã thay đổi gì: creator, giá, hết hàng, agency, chính sách sàn, đối thủ? | Dữ liệu nói "ở đâu", sự kiện nói "vì sao" | Ghi theo dòng thời gian tuần để đối chiếu đường doanh số |
| A4 | diag | Livestream: giờ/tháng mỗi sàn, host, GMV/giờ, khung giờ, set? | Live là trụ nền rẻ nhất khi làm đúng | Gửi 3 phiên tốt nhất và 3 phiên kém nhất |
| A5 | diag | Top 5 creator chiếm bao nhiêu % GMV? Bao nhiêu creator có đơn mỗi tháng? | Đo phụ thuộc; chuẩn ≤ 10%/creator sau tháng 3 | Top 5 > 40% → mở rộng tầng KOC trước khi booking KOL |
| A6 | diag | Quảng cáo: ngân sách theo sàn, công cụ (GMV Max, Shopee Ads), ROAS, ai tối ưu? | Ads chỉ nên khuếch đại nội dung đã có đơn | Rà ROAS theo SKU và nội dung |
| A7 | pov | NINA đề xuất audit nhanh 14 ngày; brand cấp quyền chỉ xem Seller Center và tài khoản quảng cáo sau NDA? | Không có dữ liệu gốc, mọi con số là giả định | NDA → quyền xem → bản đồ điểm nghẽn sau 14 ngày |

### B. Mô hình kinh doanh & kinh tế đơn vị
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi | Gợi ý NINA mặc định |
|---|---|---|---|---|
| B1 | diag | SKU nào tạo 80% doanh số? SKU nào muốn đẩy mà chưa bán được? | Tập trung hero SKU thay vì dàn đều | 3–5 hero SKU cho 90 ngày, mỗi SKU một câu chuyện nội dung |
| B2 | kpi | Giá niêm yết, giá sàn khuyến mại, AOV, tỷ lệ hủy/hoàn từng sàn? | Tính ngược số đơn, traffic, GMV/giờ live | NINA tính ngược từ NMV mục tiêu |
| B3 | kpi | Biên đóng góp của hero SKU (sau giá vốn, phí sàn, vận chuyển, trước marketing)? | Trần CIR theo SKU = 80% biên | Cho phép gửi dải, sau NDA |
| B4 | diag | Khách chính là ai, mua vì sao, chu kỳ mua lại, tỷ lệ khách quay lại? | Tách hụt thực và doanh số gia tăng thật | NINA đo từ dữ liệu đơn 6 tháng nếu brand chưa có |
| B5 | diag | Khác biệt so với 3 đối thủ trực tiếp trên sàn? | Nội dung phải trả lời "vì sao chọn brand này" | Đối chiếu dữ liệu ngành và nội dung top đối thủ |
| B6 | diag | Tồn kho khả dụng, lead time, kho, CSKH, đổi trả: ai phụ trách, công suất/ngày? | Điều kiện cam kết: tồn ≥ 150% mục tiêu | Chốt số đơn tối đa/ngày mùa sale |
| B7 | diag | Tài sản brand: founder/chuyên gia, chứng nhận, claim đã duyệt, quyền hình ảnh, cộng đồng, điểm bán? | Tài sản niềm tin rẻ và khó sao chép nhất | Lập danh mục tài sản dùng được ngay |

### C. Chẩn đoán vấn đề gốc
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi | Gợi ý NINA mặc định |
|---|---|---|---|---|
| C1 | pov | Giả thuyết của NINA: [vấn đề gốc riêng của brand]. Brand có đồng ý? | Đặt sai vấn đề thì giải đúng cũng vô ích | Nêu cách kiểm chứng bằng dữ liệu |
| C2 | diag | Traffic theo nguồn (tự nhiên, video, live, affiliate, ads, tìm kiếm) thay đổi thế nào? Video mới gắn giỏ mỗi tuần? | Thuật toán cần nguồn video đều | Chuẩn phục hồi: 400+ video/tháng tầng KOC |
| C3 | diag | CVR trang sản phẩm và trong live; khách rơi ở bước nào? | CVR giảm → vấn đề ở trang, giá, đánh giá | Rà trang hero SKU trong audit |
| C4 | diag | CIR hiện tại theo kênh; khoản nào chi mà không ra đơn? | Cắt chi phí đốt trước khi xin thêm ngân sách | CIR theo đòn bẩy: Live Hub 10–12%, affiliate 12–15%, chuyên gia 18–22%, Megalive 22–28% |
| C5 | kpi | Dừng marketing 1 tháng thì còn giữ bao nhiêu % doanh số? | Hụt thực = hụt bề mặt × (1 − tỷ lệ tự quay lại) | Ước tính sơ bộ, đối chiếu B4 |
| C6 | diag | Theo brand, vấn đề lớn nhất là gì, kiểm chứng bằng dữ liệu nào? | Đặt nhận định brand cạnh dữ liệu | Không gợi ý – để brand nói |

### D. Định hướng giải pháp (PA1 / PA2)
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi | Gợi ý NINA mặc định |
|---|---|---|---|---|
| D0 | pov | Kiến trúc nhiều trụ Peak – Proof – Base – Speed-up + Halo: 90 ngày đầu ưu tiên trụ nào? | Thay một điểm phụ thuộc bằng hệ thống | Base trước, Proof song song |
| D1 | sol | Phân vai sàn và tỷ lệ ngân sách giữa các sàn? | Hành vi mua khác nhau | TikTok tạo cầu, Shopee chốt đơn |
| D2 | sol | Live tại NINA Live Hub (host chứng nhận, set riêng) hay host brand + NINA vận hành? | CIR thấp nhất, giảm rủi ro claim | Giờ/tháng và khung giờ theo PA |
| D3 | sol | Creator: tầng KOC rộng hay ít KOL lớn; Megalive Add-in hay Slot? | Nano/micro tạo phần lớn GMV ở brand dẫn đầu | Add-in trước, Slot khi có ưu đãi độc quyền |
| D4 | sol | Chủ đề nội dung brand muốn sở hữu; có mở kênh vệ tinh? | Mỗi nội dung trả lời một băn khoăn | 12–15 video/tháng tại studio NINA |
| D5 | sol | Cộng đồng riêng và O2O tại Ecom Center: bắt đầu ngay hay sau giai đoạn đầu? | Cộng đồng cần 2–3 tháng; O2O tạo tính mới | Chốt cách quy thuộc doanh số cộng đồng |
| D6 | sol | Mức tích hợp dữ liệu và công nghệ: dashboard, AI live, chatbot, CRM/Zalo? | Dashboard chung là điều kiện cam kết | Must: dashboard + báo cáo T+12h |
| D7 | pov | Phí cứng thấp + % NMV/thưởng lũy tiến + bù bằng dịch vụ thay gói phí cố định cao? | Chia sẻ rủi ro bằng cấu trúc phí | Bảng phí gửi sau NDA |

### E. Chỉ số mục tiêu
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi | Gợi ý NINA mặc định |
|---|---|---|---|---|
| E1 | kpi | Chỉ số chính là GMV hay NMV, trước/sau hủy hoàn, trước/sau VAT? | Một con số duy nhất cho hai bên | NMV sau hủy/hoàn, trước VAT, đo trên Seller Center |
| E2 | kpi | Mục tiêu NMV theo tháng 6–12 tháng; mốc bắt buộc? | Quyết định giờ live, creator, ngân sách | Chỉ chốt sau đối soát A1, B2 |
| E3 | kpi | Trần CIR (% NMV), đã gồm phí agency chưa, chấp nhận trần tạm thời cao hơn? | Chốt trần từ đầu để kế hoạch không lệch | Trần theo giai đoạn, giải ngân theo cổng |
| E4 | kpi | ROI định nghĩa thế nào; mức tối thiểu? | ROI tổng và ROI gia tăng khác nhau rất xa | Báo cả hai: ROAS tuần, ROI gia tăng quý |
| E5 | kpi | Chỉ số vận hành cần theo dõi? | Tín hiệu sớm trước doanh số | Chọn trong tab KPI |
| E6 | kpi | Thời gian hòa vốn chấp nhận; điều kiện mở thêm ngân sách? | Đặt cổng đánh giá | Cổng 45 và 90 ngày |

### F. Gói dịch vụ
| ID | Lớp | Câu hỏi | Gợi ý |
|---|---|---|---|
| F1 | sol | Brand đồng ý nhóm Must-have là phạm vi tối thiểu? | Xác nhận từng dòng ở tab Gói |
| F2 | sol | Should/Nice bắt đầu khi nào? (options) | Mở theo cổng |

### G. Vận hành, ngân sách & ra quyết định
| ID | Lớp | Câu hỏi | Vì sao NINA hỏi |
|---|---|---|---|
| G1 | diag | Ai quyết cuối, ai duyệt ngân sách, ai duyệt claim; duyệt mất bao lâu? | Tốc độ duyệt quyết định go-live (chuẩn 14 ngày) |
| G2 | diag | Dải ngân sách 6–12 tháng và cách giải ngân? (options) | Ngân sách có trần, giải ngân theo kỳ |
| G3 | diag | Brand giữ việc gì, NINA giữ việc gì? | Một đầu mối cho mỗi việc |
| G4 | diag | Thời điểm bắt đầu; đơn vị khác đang cân nhắc; tiêu chí chọn? | Tập trung đúng tiêu chí quyết định |
| G5 | pov | Thử nghiệm 60–90 ngày có cổng trước hợp đồng 12 tháng? | Rủi ro thấp, bằng chứng rõ |
| G6 | diag | (Tập đoàn/đa quốc gia) Trụ sở khu vực duyệt gì, quy trình mua sắm, hồ sơ nhà cung cấp cần có? | Dự trù 4–12 tuần mua sắm, đề xuất thử nghiệm dưới ngưỡng đấu thầu |

---

## 9. TỪ ĐIỂN KPI VÀ MỨC NINA KHUYẾN NGHỊ

Tab KPI chia 3 nhóm. Mức NINA là benchmark từ kế hoạch đã làm, luôn ghi "minh họa, chốt sau đối soát". Cột "Hiện tại" điền sẵn nếu brand đã nói.

| Nhóm | KPI | Định nghĩa · công thức | Mức NINA khuyến nghị |
|---|---|---|---|
| Doanh số | GMV | Tổng giá trị đơn trước hủy/hoàn | Theo dõi, không dùng để tính thưởng |
| | NMV | GMV × (1 − hủy/hoàn); đo backend sàn — chỉ số chính | NMV/GMV ≈ 80–82% |
| | AOV | NMV ÷ số đơn thuần | Tăng bằng combo, quà theo ngưỡng |
| | Hủy/hoàn | 1 − NMV ÷ GMV | ≤ 18–20% |
| | Đơn, traffic | Đơn = NMV ÷ AOV; Traffic = Đơn ÷ CVR | CVR shop 2–3% (giả định lập kế hoạch) |
| Hiệu quả chi phí | CIR | (Phí NINA + media + creator) ÷ NMV; chưa gồm phí sàn, VAT, giá vốn | Phục hồi/ra mắt ≤ 26–30%; ổn định ≤ 16–22% |
| | Trần CIR theo SKU | 80% × biên đóng góp | Vượt trần → cắt |
| | CIR theo đòn bẩy | Chi phí đòn bẩy ÷ NMV đòn bẩy | Live Hub 10–12%; affiliate 12–15%; chuyên gia & cộng đồng 18–22%; Event O2O 15–25%; Megalive 22–28% |
| | ROAS | NMV từ ads ÷ chi ads | Theo SKU; case TheraBreath 8+ |
| | ROI tổng | NMV ÷ tổng chi phí marketing | Dùng khi brand quen cách này (AMO 2,4×) — phải ghi rõ không phải lợi nhuận |
| | ROI gia tăng | (NMV gia tăng × biên − chi phí) ÷ chi phí | Dương từ tháng 3–4; > 1 ở trạng thái ổn định |
| Vận hành & tín hiệu sớm | GMV/giờ live | GMV live ÷ giờ live | Đặt sau 2 tuần chạy thử |
| | Creator hoạt động | Creator có ≥ 1 video gắn giỏ/tháng | 150–300/brand/tháng |
| | Ra video 7 ngày | Creator có video ÷ creator nhận mẫu | ≥ 70% |
| | Video/tháng | Tổng video gắn giỏ | Phục hồi 400+; ≥ 30% video đạt 10.000 view |
| | Tập trung creator | GMV creator lớn nhất ÷ GMV | ≤ 10% sau tháng 3 |
| | Uptime live | Giờ phát ổn định ÷ giờ kế hoạch | ≥ 99,5% |
| | Báo cáo | Sau phiên lớn | Nhanh T+12h, đầy đủ T+48h |
| | Go-live | Từ ký SOW đến phát sóng | 7–14 ngày |
| Phục hồi (S1, S2) | % bù hụt thực | NMV phục hồi ÷ hụt thực | Cổng 1 ≥ 55%, cổng 2 ≥ 80% |

---

## 10. MENU GÓI DỊCH VỤ VÀ LUẬT XẾP MỨC

| Dịch vụ NINA | Tiêu chuẩn | Thường ở mức |
|---|---|---|
| Vận hành gian hàng (TikTok Shop, Shopee, Lazada) | Audit 14 ngày, báo cáo tuần, đo CVR và đơn thuần | Must |
| Brand Live tại NINA Live Hub | Set riêng 7 ngày, host TIMC, uptime ≥ 99,5% | Must |
| TAP/Affiliate always-on | 150–300 creator, 70% video trong 7 ngày | Must |
| Content Factory – video bán hàng | Hook 3 giây, 12–15 video/tháng | Must |
| Kiểm soát P&L & tăng trưởng | Dashboard ngày, CIR tuần, họp thứ Hai | Must |
| Quản lý quảng cáo (GMV Max, Shopee Ads) | Khuếch đại nội dung có đơn | Should |
| Creator chuyên gia & cộng đồng riêng (Ecom Sandbox) | Quy thuộc bằng mã creator, order ID | Should |
| Megalive Add-in/Slot mùa sale | Giữ lịch 28 ngày, dry-run D-2, phương án B | Should |
| Kênh vệ tinh | Theo nhu cầu cụ thể | Should/Nice |
| O2O tại Ecom Center: Brand Corner, Mega Launching, Creator Day, The NEC Station | Sự kiện E2E, live đa sàn tại chỗ | Nice (Must với S3, S5) |
| AI live, AI video, nhân vật AI, chatbot | Qua đối tác, thử 30 ngày | Nice |
| NEC Academy đào tạo đội brand | Chứng nhận TIMC | Nice |
| CRM, Zalo OA/Mini App, CDP, kho vận | Qua đối tác tích hợp | Nice (Should với S5) |

Luật xếp: **Must** = thiếu thì không ra được KPI chính của tình huống. **Should** = tăng tốc hoặc giảm CIR sau khi Must chạy ổn. **Nice** = tạo khác biệt, dấu ấn thương hiệu, hoặc chuẩn bị giai đoạn sau. Mỗi brand 4–6 Must, 3–4 Should, 2–4 Nice. Không đưa giá vào Brief.

---

## 11. LỘ TRÌNH MẪU VÀ CỔNG

| Giai đoạn | Thời gian | Trọng tâm | Cổng |
|---|---|---|---|
| 01 Audit & thống nhất | Tuần 0–2 | NDA, quyền dữ liệu, audit 14 ngày, P&L nền | Chốt vấn đề gốc, định nghĩa KPI, phương án |
| 02 Khởi động / Phục hồi / Ra mắt | Tháng 1–3 | Must-have chạy đủ; với S3 là ra mắt O2O | Ngày 45: nguồn video và live ổn định · Ngày 90: NMV ≥ 80% kế hoạch, CIR trong trần |
| 03 Củng cố | Tháng 4–6 | Should-have; chuyên gia, cộng đồng | CIR về vùng mục tiêu; tập trung creator ≤ 10% |
| 04 Tăng trưởng | Tháng 7–12 | Dồn ngân sách vào đòn bẩy CIR thấp; mùa sale; JBP | Ký thỏa thuận khung 12 tháng |

Điều chỉnh mốc theo mùa sale gần nhất (9.9, 10.10, 11.11, 12.12, Tết). Trong spec, `roadmap_img` là bản rút gọn cho hình (tối đa 4–5 giai đoạn, mỗi ô ≤ 10 từ).

---

## 12. TIÊU CHUẨN NINA VÀ THỦ THUẬT NGHỀ

### 12.1 Tiêu chuẩn NINA follow (dùng cho slide tiêu chuẩn và cột "Tiêu chuẩn")
- Quy trình 14 ngày từ brief đến go-live; set live riêng trong 7 ngày.
- SLA 4 cấp: P1 (sập live, sai giá/voucher, claim sai) phản hồi 5 phút trong phiên; P2 (creator trễ, NMV tuần < 80% lộ trình) 2 giờ, kế hoạch bù 24 giờ; P3 4 giờ làm việc; P4 1 ngày làm việc.
- Uptime live ≥ 99,5%, đường truyền dự phòng; dry-run D-2 cho Megalive.
- 100% claim được brand duyệt; quyền dùng UGC 90 ngày.
- Bảng số hằng ngày; báo cáo nhanh T+12h, đầy đủ T+48h; họp thứ Hai, tổng kết tháng, QBR cấp lãnh đạo.
- Đo bằng NMV từ backend sàn; tệp làm việc chung 8 thẻ: yêu cầu, sẵn sàng, kế hoạch, creator, claim, bảng số, sự cố, thanh toán.
- Cam kết luôn có điều kiện: giá & voucher đã duyệt, tồn ≥ 150% mục tiêu, đủ mẫu, ngân sách ads theo SOW, quyền xem dashboard.

### 12.2 Thủ thuật trong cách làm của NINA (chọn 5–7 cái hợp brand cho deck)
1. Hook 3 giây, giọng tự nhiên, không dàn dựng quá mức – văn hóa TikTok.
2. Tầng KOC nano/micro đông và đều để nuôi dữ liệu cho GMV Max (case ngành: tầng nano tạo phần lớn GMV chiến dịch của brand dẫn đầu).
3. Set live đổi concept theo mùa sale để giữ người xem lâu hơn.
4. Megalive: Add-in trước, chỉ mua Slot khi có ưu đãi độc quyền.
5. Rà CIR theo đòn bẩy mỗi tuần, cắt khi vượt 80% điểm hòa vốn.
6. Trần tập trung: không creator nào > 10% doanh số brand sau tháng 3.
7. Kênh vệ tinh theo nhu cầu (TheraBreath "Hơi thở có gu", Xiaomi "Cam Sành").
8. Hero SKU + phụ kiện/đầu thay/combo để tăng AOV và mua lại.
9. Gói dùng thử giá vào cửa + combo giá trị cao cho live.
10. Host chứng nhận thay KOL ở phiên thường ngày, giảm rủi ro claim.
11. O2O tại Ecom Center: ra mắt + live đa sàn + UGC trong cùng một ngày.
12. Mẫu thử → video trong 7 ngày; không có video thì không gửi đợt sau.
13. Giải ngân ngân sách theo cổng, có trần, không giải ngân cả kỳ.
14. Tính ngược từ mục tiêu NMV ra đơn, traffic, GMV/giờ live để biết khối lượng việc.

---

## 13. FILE BRIEF (GOOGLE SHEET)

### 13.1 Spec JSON
Claude viết file `spec_[brand].json` theo khung sau. `brand.lang` là `"vi"`, `"en"` hoặc `"bi"`. Với `"vi"` hoặc `"en"`, mọi trường văn bản là **chuỗi thường** bằng ngôn ngữ đó (kể cả `tagline`, `src`, `time`, tên trụ, tên giai đoạn). Chỉ với `"bi"` mới dùng `{"vi": "...", "en": "..."}`. Ví dụ dưới viết theo dạng `"bi"`.

```json
{
  "brand": {"name": "Tên Brand", "category": "Ngành", "lang": "vi | en | bi", "colors": {"primary": "#HEX", "secondary": "#HEX"}},
  "meta": {"date": "10/2026", "version": "v1", "prepared_by": "Nguyễn Toàn Sao – Partnership Manager, NINA Ecom Center",
           "contact": "contact@ninanguyen.com.vn · www.ninanguyen.com.vn",
           "tagline": "Một câu nêu bài toán riêng của brand (tiếng Việt)",
           "purpose": {"vi": "...", "en": "..."}},
  "snapshot": {
    "heard": [{"vi": "...", "en": "...", "src": "Sao cung cấp"}],
    "hypothesis": [{"vi": "...", "en": "..."}],
    "focus_nodes": ["traffic", "cvr", "aov", "return", "margin", "cost"],
    "options": [{"name": {}, "goal": {}, "focus": {}, "fit": {}, "tradeoff": {}, "services": {}}, {"...PA2": ""}],
    "recommend": {"vi": "...", "en": "..."},
    "pillars": [{"name": "PEAK · Đỉnh mùa sale", "role": "≤ 60 ký tự", "share": "~30%"}]
  },
  "sections": [{"code": "A", "title": {}, "intro": {},
    "questions": [{"id": "A1", "layer": "pov|diag|sol|kpi", "q": {}, "why": {}, "known": {} , "suggest": {}, "options": false, "next": {}}]}],
  "kpis": [{"group": {}, "items": [{"kpi": "NMV", "def": {}, "formula": "", "baseline": "", "nina": {}, "cond": {}, "freq": ""}]}],
  "packages": [{"tier": "must|should|nice", "service": {}, "short": "≤ 6 từ, tên ngắn cho hình tháp", "why": {}, "standard": {}, "deliverable": {}}],
  "pyramid": {"must": "tùy chọn: câu thay cho hình tháp", "should": "", "nice": ""},
  "roadmap_img": [{"name": "Audit", "time": "Tuần 0–2", "focus": "≤ 10 từ", "gate": "≤ 8 từ", "key": false}],
  "roadmap": [{"phase": {}, "time": "", "work": {}, "gate": {}, "brand": {}}],
  "data_checklist": [{"core": true, "item": {}, "use": {}, "owner": "Brand", "due": ""}]
}
```

- `focus_nodes`: ô tô đỏ trong cây chẩn đoán = giả thuyết điểm nghẽn.
- `pillars`: bỏ trống để dùng kiến trúc mặc định; `share` có thể để "" nếu chưa muốn nêu tỷ trọng.
- Hình tháp gói dịch vụ lấy chữ theo thứ tự: `pyramid[tier]` nếu có, rồi `short` của các gói cùng mức, rồi `service`. Luôn điền `short` (≤ 6 từ) để hình không bị cắt chữ.
- `data_checklist`: 5 dòng `core: true` đầu tiên luôn là 5 số liệu nền: (1) GMV/NMV 6 tháng theo kênh; (2) phần từ creator/kênh chủ lực; (3) chi phí kênh đó; (4) biên đóng góp hero SKU; (5) ngân sách và trần CIR quý tới.
- File sinh ra gồm 7 tab: 00 Hướng dẫn · 01 Tóm tắt · 02 Brief · 03 KPI · 04 Gói dịch vụ · 05 Lộ trình · 06 Dữ liệu. Tên tab, tiêu đề cột, nhãn, dropdown và chữ trong hình đều tự đổi theo `lang`.

### 13.2 Script dựng file
Lần đầu trong phiên: ghi 3 script dưới đây ra thư mục làm việc (ví dụ `nina_brief/`), nguyên văn. Script tự tải font Be Vietnam Pro và Unbounded qua npm (`@fontsource`), không có mạng thì dùng Inter. Cần `openpyxl`, `Pillow`, `fontTools` (`pip install --break-system-packages openpyxl pillow fonttools` nếu thiếu).

Chạy:
- `python3 nina_brief/lint_text.py spec_[brand].json vi` (hoặc `en`) → sửa đến khi sạch lỗi.
- `python3 nina_brief/build_brief.py spec_[brand].json Brief_[Brand]_NINA.xlsx`
- `python3 nina_brief/lint_text.py Prompt_ClaudeDesign_[Brand].md vi` (hoặc `en`) cho prompt deck.

Script tạo: màu NINA (#E60012, #B3151B, #EE515D, #FBE3E3, #FEF4F5, xám, đen), font Be Vietnam Pro, **tắt đường lưới mọi tab**, toàn bộ chữ theo một ngôn ngữ (hoặc song ngữ khi `lang` = `bi`), pill màu theo 4 lớp câu hỏi, dropdown trạng thái/lựa chọn, cố định hàng tiêu đề, khổ in ngang vừa chiều rộng, và 5 hình minh họa (banner, cây chẩn đoán, kiến trúc tăng trưởng, lộ trình & cổng, tháp gói dịch vụ lấy từ đúng các gói của brand). Mọi nhãn cố định trong file viết theo văn phong business.

```python
#!/usr/bin/env python3
"""NINA Brand Brief builder -> .xlsx (Google Sheets ready, NINA identity, gridlines off).
Usage: python3 build_brief.py spec.json out.xlsx
Language: spec["brand"]["lang"] = "vi" (Vietnamese, English industry terms kept) | "en" (full English) | "bi" (both).
"""
import json, sys, os, math, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.drawing.image import Image as XImg
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont

# ---------- NINA tokens ----------
RED, DRED, MRED, PINK, BLUSH = "E60012", "B3151B", "EE515D", "FBE3E3", "FEF4F5"
GREY, MGREY, SUB, INK, WHITE, LINE = "F0F0F0", "A0A0A0", "6B6B6B", "111111", "FFFFFF", "E2E2E2"
FN = "Be Vietnam Pro"
LANG = "vi"

def lb(vi, en, sep=" · "):
    """label in the chosen language; bilingual mode joins both"""
    if LANG == "en": return en
    if LANG == "vi": return vi
    return vi if vi == en else f"{vi}{sep}{en}"

def T(x):
    if isinstance(x, dict):
        return (x.get("en") if LANG == "en" else x.get("vi")) or x.get("vi") or x.get("en") or ""
    return x or ""

def bi(x):
    """cell text: one language, or VI + small grey italic EN in bilingual mode"""
    if LANG != "bi" or not isinstance(x, dict) or not x.get("en"):
        return T(x)
    return CellRichText(TextBlock(InlineFont(rFont=FN, sz=10, color=INK), x.get("vi", "")),
                        TextBlock(InlineFont(rFont=FN, sz=9, i=True, color=SUB), "\n" + x["en"]))

def plain(x):
    if LANG == "bi" and isinstance(x, dict) and x.get("en"):
        return x.get("vi", "") + "\n" + x["en"]
    return T(x)

def layers():
    return {"pov": (lb("GÓC NHÌN NINA", "NINA POV", "\n"), RED, WHITE),
            "diag": (lb("KHAI THÁC", "DIAGNOSE", "\n"), INK, WHITE),
            "sol": (lb("GIẢI PHÁP", "SOLUTION", "\n"), PINK, DRED),
            "kpi": ("KPI", GREY, INK)}

def tiers():
    return {"must": ("MUST-HAVE\n" + lb("Nền tảng bắt buộc", "Core scope", " / "), RED, WHITE),
            "should": ("SHOULD-HAVE\n" + lb("Tăng tốc tăng trưởng", "Growth accelerator", " / "), MRED, WHITE),
            "nice": ("NICE-TO-HAVE\n" + lb("Tạo khác biệt", "Differentiator", " / "), PINK, DRED)}

def dv_list(vi, en):
    items = vi if LANG == "vi" else en if LANG == "en" else [f"{a} · {b}" if a != b else a for a, b in zip(vi, en)]
    return '"' + ",".join(items) + '"', items[0]

# ---------- fonts for images ----------
FDIR = os.path.expanduser("~/.cache/nina-fonts")

def ensure_fonts():
    want = {k: f"{FDIR}/{k}.ttf" for k in ["bvp-400", "bvp-700", "unb-700"]}
    if all(os.path.exists(p) for p in want.values()):
        return want
    os.makedirs(FDIR, exist_ok=True)
    try:
        subprocess.run(["npm", "pack", "@fontsource/be-vietnam-pro", "@fontsource/unbounded"], cwd=FDIR,
                       capture_output=True, timeout=120)
        for t in glob.glob(f"{FDIR}/*.tgz"):
            subprocess.run(["tar", "xzf", t, "--one-top-level"], cwd=FDIR, capture_output=True)
        from fontTools.ttLib import TTFont
        from fontTools.merge import Merger
        for key, fam, w in [("bvp-400", "be-vietnam-pro", "400"), ("bvp-700", "be-vietnam-pro", "700"),
                            ("unb-700", "unbounded", "700")]:
            parts = []
            for sub in ["latin", "latin-ext", "vietnamese"]:
                src = glob.glob(f"{FDIR}/**/{fam}-{sub}-{w}-normal.woff", recursive=True)[0]
                f = TTFont(src); f.flavor = None
                q = f"{FDIR}/{fam}-{sub}-{w}.ttf"; f.save(q); parts.append(q)
            Merger().merge(parts).save(want[key])
    except Exception as e:  # fallback: Inter / DejaVu
        print("font fallback:", e)
        fb = (glob.glob("/usr/share/fonts/**/Inter-Regular.otf", recursive=True) +
              glob.glob("/usr/share/fonts/**/DejaVuSans.ttf", recursive=True))[0]
        fbb = (glob.glob("/usr/share/fonts/**/Inter-Bold.otf", recursive=True) +
               glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf", recursive=True))[0]
        return {"bvp-400": fb, "bvp-700": fbb, "unb-700": fbb}
    return want

F = None
def font(k, s): return ImageFont.truetype(F[k], s)

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def wrap(d, text, fnt, maxw):
    text = str(text).replace("≥", ">=" if LANG == "en" else "từ ").replace("≤", "<=" if LANG == "en" else "tối đa ").replace("  ", " ")
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=fnt) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out

def text_block(d, xy, text, fnt, fill, maxw, gap=4):
    x, y = xy
    for ln in wrap(d, text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=fill); y += fnt.size + gap
    return y

def save_png(im, path, colors=24):
    im = im.convert("RGB").quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    im.save(path, optimize=True); return path

# ---------- illustrations ----------
def img_banner(path, kicker, title, sub, w=1400, h=250):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.ellipse((w - 330, -260, w + 330, 400), fill=hexc(RED))
    d.text((48, 40), kicker.upper(), font=font("bvp-700", 22), fill=hexc(RED))
    d.text((48, 78), title, font=font("unb-700", 52), fill=hexc(INK))
    text_block(d, (48, 160), sub, font("bvp-400", 22), hexc(SUB), w - 520)
    d.rectangle((48, h - 14, 48 + 64, h - 9), fill=hexc(RED))
    d.text((w - 250, 100), "NINA", font=font("unb-700", 44), fill="white")
    d.text((w - 250, 156), "ECOM CENTER", font=font("bvp-700", 20), fill="white")
    return save_png(im, path)

def img_tree(path, focus, w=1400, h=440):
    """NMV driver tree. focus: node keys to highlight (traffic, cvr, aov, return, margin, cost)."""
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    b7, b4, u = font("bvp-700", 24), font("bvp-400", 18), font("unb-700", 30)
    d.text((40, 24), lb("CÂY CHẨN ĐOÁN", "DIAGNOSTIC TREE"), font=font("bvp-700", 20), fill=hexc(RED))
    def box(x, y, bw, bh, key, t1, t2):
        hot = key in focus
        d.rounded_rectangle((x, y, x + bw, y + bh), 16, fill=hexc(RED if hot else GREY), outline=hexc(RED), width=0 if hot else 2)
        c1, c2 = ("white", "white") if hot else (hexc(INK), hexc(SUB))
        d.text((x + 18, y + 14), t1, font=b7, fill=c1)
        text_block(d, (x + 18, y + 50), t2, b4, c2, bw - 30)
    box(40, 70, 300, 120, "nmv", "NMV", lb("Doanh số sau hủy/hoàn", "Net sales after returns"))
    d.text((356, 108), "=", font=u, fill=hexc(INK))
    nodes = [("traffic", "Traffic", lb("Lượt truy cập gian hàng", "Store visits")),
             ("cvr", "CVR", lb("Tỷ lệ chuyển đổi", "Conversion rate")),
             ("aov", "AOV", lb("Giá trị đơn trung bình", "Average order value")),
             ("return", lb("1 − Hủy/hoàn", "1 − Returns"), lb("Tỷ lệ đơn thành công", "Fulfilled order rate"))]
    x = 400
    for i, (k, a, b) in enumerate(nodes):
        box(x, 70, 210, 120, k, a, b)
        if i < 3: d.text((x + 220, 108), "×", font=u, fill=hexc(INK))
        x += 250
    box(40, 250, 300, 120, "profit", lb("Lợi nhuận gia tăng", "Incremental profit"), lb("Phần lợi nhuận NINA tạo thêm", "Additional profit generated by NINA"))
    d.text((356, 288), "=", font=u, fill=hexc(INK))
    box(400, 250, 210, 120, "nmv2", "NMV", "")
    d.text((620, 288), "×", font=u, fill=hexc(INK))
    box(650, 250, 250, 120, "margin", lb("Biên lãi", "Margin"), lb("Sau giá vốn, phí sàn", "After COGS, platform fees"))
    d.text((910, 288), "−", font=u, fill=hexc(INK))
    box(950, 250, 400, 120, "cost", "CIR", lb("Phí dịch vụ, media và creator trên NMV", "Service, media and creator costs as a share of NMV"))
    d.text((40, 400), lb("Ô đỏ: điểm nghẽn theo giả thuyết của NINA, cần Brand xác nhận", "Red: bottlenecks hypothesised by NINA, pending brand confirmation"),
           font=font("bvp-400", 18), fill=hexc(SUB))
    return save_png(im, path)

def img_pillars(path, pillars, w=1400, h=520):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("KIẾN TRÚC TĂNG TRƯỞNG", "GROWTH ARCHITECTURE"), font=font("bvp-700", 20), fill=hexc(RED))
    d.ellipse((30, 60, 960, 500), outline=hexc(MGREY), width=2)
    fills = [DRED, RED, MRED, PINK, BLUSH]; y = 100
    for i, p in enumerate(pillars):
        bw = 520 + i * 70; x = 495 - bw // 2; bh = 64
        f = fills[min(i, len(fills) - 1)]; c = "white" if f in (DRED, RED, MRED) else hexc(DRED)
        d.rounded_rectangle((x, y, x + bw, y + bh), 14, fill=hexc(f))
        d.text((x + 22, y + 8), T(p["name"]), font=font("bvp-700", 22), fill=c)
        d.text((x + 22, y + 36), wrap(d, T(p.get("role", "")), font("bvp-400", 16), bw - 140)[0], font=font("bvp-400", 16), fill=c)
        if p.get("share"):
            s = p["share"]; d.text((x + bw - 22 - d.textlength(s, font=font("unb-700", 26)), y + 16), s, font=font("unb-700", 26), fill=c)
        y += bh + 12
    text_block(d, (1000, 120), lb("NGUYÊN TẮC", "RULES"), font("bvp-700", 20), hexc(RED), 370)
    text_block(d, (1000, 160), lb("• Từ tháng thứ 4, không creator nào vượt 10% GMV\n• Mỗi trụ có trần CIR riêng\n• Ngân sách được phân bổ lại hằng tuần về trụ có CIR thấp",
                                  "• From month 4, no creator exceeds 10% of GMV\n• Each pillar has its own CIR cap\n• Budget is reallocated weekly to the lowest-CIR pillar"),
               font("bvp-400", 19), hexc(INK), 370, gap=8)
    text_block(d, (1000, 400), lb("Tỷ trọng mang tính minh họa, sẽ điều chỉnh theo dữ liệu thực tế của Brand", "Shares are illustrative and will be calibrated to the brand's actual data"),
               font("bvp-400", 15), hexc(SUB), 370)
    return save_png(im, path)

def img_timeline(path, phases, w=1400, h=360):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("LỘ TRÌNH & CỔNG ĐÁNH GIÁ", "ROADMAP & GATES"), font=font("bvp-700", 20), fill=hexc(RED))
    n = len(phases); seg = (w - 80) / n; y = 120
    d.line((40, y, w - 40, y), fill=hexc(RED), width=4)
    for i, p in enumerate(phases):
        x = 40 + seg * i; r = 13; filled = p.get("key", i == n - 1)
        d.ellipse((x + 10 - r, y - r, x + 10 + r, y + r), fill=hexc(RED) if filled else "white", outline=hexc(RED), width=4)
        d.text((x, 60), T(p.get("time", "")), font=font("bvp-700", 18), fill=hexc(SUB))
        d.text((x, 150), T(p["name"]).upper(), font=font("bvp-700", 22), fill=hexc(INK))
        yy = text_block(d, (x, 184), T(p.get("focus", "")), font("bvp-400", 16), hexc(SUB), seg - 30)
        gy = max(yy + 6, 262)
        d.rounded_rectangle((x, gy, x + seg - 24, gy + 70), 12, fill=hexc(BLUSH), outline=hexc(PINK))
        text_block(d, (x + 12, gy + 8), lb("Cổng: ", "Gate: ") + T(p.get("gate", "")), font("bvp-700", 15), hexc(DRED), seg - 50, gap=3)
    return save_png(im, path)

def img_pyramid(path, S=None, w=1400, h=420):
    """Service tiers. Text per tier: spec["pyramid"][tier] if given, else service names from spec["packages"]."""
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("MỨC GÓI DỊCH VỤ", "SERVICE TIERS"), font=font("bvp-700", 20), fill=hexc(RED))
    S = S or {}
    lead = {"must": lb("Nền tảng bắt buộc: ", "Core scope: "), "should": lb("Tăng tốc: ", "Accelerators: "),
            "nice": lb("Tạo khác biệt: ", "Differentiators: ")}
    generic = {"must": lb("vận hành gian hàng, livestream hằng ngày, content, affiliate, kiểm soát P&L",
                          "store operations, daily livestream, content, affiliate, P&L control"),
               "should": lb("ads, cộng đồng riêng, Megalive, kênh vệ tinh", "ads, brand community, Megalive, satellite channels"),
               "nice": lb("O2O, AI, Academy, CRM", "O2O, AI, Academy, CRM")}
    def tier_text(k):
        custom = (S.get("pyramid") or {}).get(k)
        if custom: return T(custom)
        names = [T(p.get("short") or p["service"]) for p in S.get("packages", []) if p.get("tier") == k]
        return lead[k] + ("; ".join(names) if names else generic[k])
    rows = [("nice", "Nice-to-have"), ("should", "Should-have"), ("must", "Must-have")]
    cx = 430; fills = {"must": RED, "should": MRED, "nice": PINK}; f20 = font("bvp-400", 18)
    for i, (k, a) in enumerate(rows):
        y0, y1 = 70 + i * 110, 70 + (i + 1) * 110 - 8
        h0, h1 = 60 + i * 120, 60 + (i + 1) * 120
        d.polygon([(cx - h0, y0), (cx + h0, y0), (cx + h1, y1), (cx - h1, y1)], fill=hexc(fills[k]))
        c = "white" if k != "nice" else hexc(DRED)
        tw = d.textlength(a, font=font("bvp-700", 22)); d.text((cx - tw / 2, y0 + 36), a, font=font("bvp-700", 22), fill=c)
        d.line((cx + h1 + 14, y0 + 50, 880, y0 + 50), fill=hexc(MGREY), width=2)
        lines = wrap(d, tier_text(k), f20, 480)
        if len(lines) > 4: lines = lines[:4]; lines[-1] = lines[-1].rstrip(" ,;") + " …"
        yy = y0 + 50 - (len(lines) * (f20.size + 4)) / 2
        for ln in lines:
            d.text((900, yy), ln, font=f20, fill=hexc(INK)); yy += f20.size + 4
    return save_png(im, path)

# ---------- sheet helpers ----------
thin = Side(style="thin", color=LINE)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
BOT = Border(bottom=Side(style="thin", color=LINE))
_in = Side(style="thin", color=MGREY)
BOXIN = Border(left=_in, right=_in, top=_in, bottom=_in)

def setw(ws, widths):
    for col, wd in widths.items(): ws.column_dimensions[col].width = wd

def cell(ws, ref, val, size=10, bold=False, color=INK, fill=None, h="left", v="top", wrap=True, italic=False, border=None):
    c = ws[ref]; c.value = val
    c.font = Font(name=FN, size=size, bold=bold, color=color, italic=italic)
    c.alignment = Alignment(horizontal=h, vertical=v, wrap_text=wrap)
    if fill: c.fill = PatternFill("solid", fgColor=fill)
    if border: c.border = border
    return c

def fill_row(ws, row, c1, c2, color):
    for ci in range(c1, c2 + 1): ws.cell(row=row, column=ci).fill = PatternFill("solid", fgColor=color)

def est_h(texts_widths, line=13.5, pad=10):
    lines = 1
    for txt, wd in texts_widths:
        if not txt: continue
        n = sum(max(1, math.ceil(len(p) / max(wd * 1.15, 1))) for p in str(txt).split("\n"))
        lines = max(lines, n)
    return min(409, lines * line + pad)

def sheet_base(wb, title, widths):
    ws = wb.create_sheet(title); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = RED; ws.column_dimensions["A"].width = 2.5
    setw(ws, widths); return ws

def heads(ws, r, cols):
    for col, (vi, en) in cols:
        cell(ws, f"{col}{r}", lb(vi, en, "\n"), 9, True, WHITE, INK, "left", "center")
    ws.row_dimensions[r].height = 34 if LANG == "bi" else 24

def header(ws, last_col, kicker, title, sub, row=2):
    cell(ws, f"B{row}", kicker.upper(), 9, True, RED, wrap=False)
    cell(ws, f"B{row+1}", title, 18, True, INK, wrap=False)
    cell(ws, f"B{row+2}", sub, 10, False, SUB, wrap=False, italic=True)
    for ci in range(2, last_col + 1):
        ws.cell(row=row + 3, column=ci).border = Border(bottom=Side(style="medium", color=RED))
    ws.row_dimensions[row + 1].height = 30
    return row + 5

def place(ws, png, anchor, width_px):
    img = XImg(png); r = width_px / img.width; img.width = int(img.width * r); img.height = int(img.height * r)
    ws.add_image(img, anchor); return img.height

def reserve(ws, start_row, px_height):
    rows = math.ceil(px_height / 20) + 1
    for r in range(start_row, start_row + rows): ws.row_dimensions[r].height = 15
    return start_row + rows

def footer(ws, row, brand):
    cell(ws, f"B{row}", f"NINA Ecom Center × {brand} · Confidential", 8, False, MGREY, wrap=False, italic=True)

def status_dv(ws):
    f, first = dv_list(["Chưa trả lời", "Đã trả lời", "Cần trao đổi"], ["Open", "Answered", "Discuss"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv); return dv, first

# ---------- tabs ----------
def tab_guide(wb, S, imgs):
    b = S["brand"]["name"]; ws = wb.active; ws.title = lb("00 HƯỚNG DẪN", "00 GUIDE")
    ws.sheet_view.showGridLines = False; ws.sheet_properties.tabColor = RED
    setw(ws, {"A": 2.5, "B": 24, "C": 40, "D": 40, "E": 40})
    h = place(ws, imgs["banner"], "B2", 1180); r = reserve(ws, 2, h)
    cell(ws, f"B{r}", lb("MỤC ĐÍCH", "PURPOSE"), 9, True, RED); r += 1
    ws.merge_cells(f"B{r}:E{r}"); cell(ws, f"B{r}", bi(S["meta"]["purpose"]))
    ws.row_dimensions[r].height = est_h([(plain(S["meta"]["purpose"]), 140)]); r += 2
    cell(ws, f"B{r}", lb("4 LOẠI CÂU HỎI", "4 QUESTION TYPES"), 9, True, RED); r += 1
    desc = {"pov": lb("NINA nêu góc nhìn chuyên môn về bài toán. Brand xác nhận hoặc phản biện.", "NINA sets out its professional view of the problem. The brand confirms or challenges it."),
            "diag": lb("Thu thập số liệu và bối cảnh để xác định vấn đề gốc.", "Gathers data and context to identify the root cause."),
            "sol": lb("Phương án NINA đề xuất. Brand lựa chọn PA1, PA2 hoặc kết hợp.", "Options proposed by NINA. The brand selects Option 1, Option 2 or a combination."),
            "kpi": lb("Thống nhất định nghĩa và mức mục tiêu: GMV, NMV, CIR, ROI.", "Aligns definitions and target levels: GMV, NMV, CIR, ROI.")}
    for k, (name, f, fc) in layers().items():
        cell(ws, f"B{r}", name, 9, True, fc, f, "center", "center")
        ws.merge_cells(f"C{r}:E{r}"); cell(ws, f"C{r}", desc[k], v="center", border=BOT)
        ws.row_dimensions[r].height = 30 if LANG != "bi" else 34; r += 1
    r += 1
    cell(ws, f"B{r}", lb("CÁCH ĐIỀN", "HOW TO FILL IN"), 9, True, RED); r += 1
    steps = [lb("Ô xám: thông tin NINA ghi nhận từ buổi trao đổi sơ bộ. Đề nghị Brand điều chỉnh nếu chưa chính xác.", "Grey cells: information captured in the initial meeting. Please correct any inaccuracies."),
             lb("Ô hồng: định hướng đề xuất của NINA, để Brand tham khảo trước khi trả lời.", "Pink cells: NINA's recommended direction, for reference before responding."),
             lb("Ô trắng có viền: phần Brand điền. Với câu có PA1/PA2, Brand ghi cách triển khai mong muốn cho từng phương án.", "White boxed cells: brand input. Where two options are given, describe the preferred approach for each."),
             lb("Cập nhật trạng thái ở cột cuối và cung cấp số liệu tại tab 06 trước buổi workshop.", "Update the status in the last column and provide the data listed in tab 06 before the workshop.")]
    for i, s in enumerate(steps, 1):
        cell(ws, f"B{r}", f"{i:02d}", 14, True, RED, v="center")
        ws.merge_cells(f"C{r}:E{r}"); cell(ws, f"C{r}", s, v="center", border=BOT)
        ws.row_dimensions[r].height = 28 if LANG != "bi" else 34; r += 1
    r += 1
    cell(ws, f"B{r}", lb("CÁC TAB", "TABS"), 9, True, RED); r += 1
    for t, d_ in [(lb("01 TÓM TẮT", "01 SNAPSHOT"), lb("Ghi nhận ban đầu, vấn đề gốc, hai phương án", "Key observations, root cause, strategic options")),
                  ("02 BRIEF", lb("Bộ câu hỏi khai thác 7 phần", "Seven-part discovery questionnaire")),
                  ("03 KPI", lb("Định nghĩa chỉ số và mức mục tiêu", "KPI definitions and target levels")),
                  (lb("04 GÓI DỊCH VỤ", "04 SCOPE"), "Must / Should / Nice-to-have"),
                  (lb("05 LỘ TRÌNH", "05 ROADMAP"), lb("Giai đoạn, mốc chính, cổng đánh giá", "Phases, milestones and gates")),
                  (lb("06 DỮ LIỆU", "06 DATA"), lb("Danh mục số liệu cần cung cấp", "Data requirements"))]:
        cell(ws, f"B{r}", t, 10, True, INK, border=BOT); ws.merge_cells(f"C{r}:E{r}")
        cell(ws, f"C{r}", d_, 10, False, SUB, border=BOT); ws.row_dimensions[r].height = 22; r += 1
    r += 1
    m = S["meta"]
    cell(ws, f"B{r}", lb("LIÊN HỆ", "CONTACT"), 9, True, RED); r += 1
    ws.merge_cells(f"B{r}:E{r}"); cell(ws, f"B{r}", f"{T(m.get('prepared_by',''))} · {m.get('contact','')} · {m.get('date','')} · {m.get('version','v1')}", 10)
    footer(ws, r + 2, b)

def tab_snapshot(wb, S, imgs):
    b = S["brand"]["name"]; sn = S["snapshot"]
    ws = sheet_base(wb, lb("01 TÓM TẮT", "01 SNAPSHOT"), {"B": 26, "C": 46, "D": 46, "E": 24})
    r = header(ws, 5, lb("Tóm tắt", "Snapshot"), lb(f"NINA × {b}: ghi nhận ban đầu và định hướng đề xuất", f"NINA × {b}: initial observations and recommended direction"),
               lb("Đề nghị Brand xem tab này trước khi điền Brief", "Please review this tab before completing the brief"))
    def block(title, items, fillc):
        nonlocal r
        cell(ws, f"B{r}", title, 9, True, RED); r += 1
        for i, it in enumerate(items, 1):
            cell(ws, f"B{r}", f"{i:02d}", 13, True, RED)
            ws.merge_cells(f"C{r}:D{r}"); cell(ws, f"C{r}", bi(it), fill=fillc, border=BOX)
            cell(ws, f"E{r}", T(it.get("src", "")), 8, False, SUB, italic=True)
            ws.row_dimensions[r].height = est_h([(plain(it), 88)]); r += 1
        r += 1
    block(lb("NINA ĐÃ GHI NHẬN", "KEY OBSERVATIONS"), sn["heard"], GREY)
    block(lb("VẤN ĐỀ GỐC (GIẢ THUYẾT)", "ROOT CAUSE (HYPOTHESIS)"), sn["hypothesis"], BLUSH)
    h = place(ws, imgs["tree"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    cell(ws, f"B{r}", lb("HAI PHƯƠNG ÁN", "STRATEGIC OPTIONS"), 9, True, RED); r += 1
    o1, o2 = sn["options"]
    p1, p2 = lb("PA1", "Option 1"), lb("PA2", "Option 2")
    cell(ws, f"C{r}", f"{p1} · {T(o1['name'])}", 11, True, WHITE, RED, v="center")
    cell(ws, f"D{r}", f"{p2} · {T(o2['name'])}", 11, True, WHITE, INK, v="center")
    ws.row_dimensions[r].height = 30; r += 1
    for key, vi, en in [("goal", "Mục tiêu", "Goal"), ("focus", "Trọng tâm triển khai", "Focus"), ("fit", "Phù hợp khi", "Best suited when"),
                        ("tradeoff", "Đánh đổi", "Trade-off"), ("services", "Hạng mục chính", "Core services")]:
        cell(ws, f"B{r}", lb(vi, en), 10, True, DRED, PINK, v="center")
        cell(ws, f"C{r}", bi(o1.get(key, "")), border=BOX); cell(ws, f"D{r}", bi(o2.get(key, "")), border=BOX)
        ws.row_dimensions[r].height = est_h([(plain(o1.get(key, "")), 44), (plain(o2.get(key, "")), 44)]); r += 1
    cell(ws, f"B{r}", lb("Khuyến nghị của NINA", "NINA recommendation"), 10, True, WHITE, RED, v="center")
    ws.merge_cells(f"C{r}:D{r}"); cell(ws, f"C{r}", bi(sn.get("recommend", "")), fill=BLUSH, border=BOX)
    ws.row_dimensions[r].height = est_h([(plain(sn.get("recommend", "")), 90)]); r += 1
    cell(ws, f"B{r}", lb("Lựa chọn của Brand", "Brand decision"), 10, True, INK, GREY, v="center")
    cell(ws, f"C{r}", "", border=BOXIN); ws.row_dimensions[r].height = 26
    f, _ = dv_list(["PA1", "PA2", "Kết hợp", "Cần trao đổi"], ["Option 1", "Option 2", "Hybrid", "Discuss"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv); dv.add(f"C{r}")
    r += 2
    h = place(ws, imgs["pillars"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    footer(ws, r, b); ws.freeze_panes = "B7"

def tab_brief(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, "02 BRIEF", {"B": 6, "C": 13, "D": 44, "E": 34, "F": 28, "G": 38, "H": 26, "I": 26, "J": 34, "K": 15})
    r = header(ws, 11, "Discovery brief", lb(f"NINA × {b}: bộ câu hỏi khai thác", f"NINA × {b}: discovery questionnaire"),
               lb("Hiện trạng → mô hình kinh doanh → gốc vấn đề → giải pháp → KPI → gói dịch vụ → vận hành",
                  "Current state → business model → root cause → solution → KPI → scope → governance"))
    p1, p2 = lb("PA1", "Option 1"), lb("PA2", "Option 2")
    heads(ws, r, [("B", ("#", "#")), ("C", ("Loại câu hỏi", "Type")), ("D", ("Câu hỏi", "Question")), ("E", ("Vì sao NINA hỏi", "Why we ask")),
                  ("F", ("Brand đã chia sẻ", "What we know")), ("G", ("Định hướng của NINA", "NINA's direction")),
                  ("H", (f"Brand trả lời · PA1", f"Brand answer · Option 1")), ("I", (f"Brand trả lời · PA2", f"Brand answer · Option 2")),
                  ("J", ("Thông tin cần bổ sung & bước tiếp theo", "Additional input & next step")), ("K", ("Trạng thái", "Status"))])
    hdr = r; r += 1
    dv, first = status_dv(ws); L = layers()
    for sec in S["sections"]:
        ws.merge_cells(f"B{r}:K{r}")
        cell(ws, f"B{r}", f"{lb('PHẦN', 'PART')} {sec['code']} · {T(sec['title']).upper()}", 11, True, WHITE, RED, v="center")
        fill_row(ws, r, 2, 11, RED); ws.row_dimensions[r].height = 26; r += 1
        if sec.get("intro"):
            ws.merge_cells(f"B{r}:K{r}"); cell(ws, f"B{r}", bi(sec["intro"]), fill=BLUSH)
            fill_row(ws, r, 2, 11, BLUSH); ws.row_dimensions[r].height = est_h([(plain(sec["intro"]), 250)]); r += 1
        for q in sec["questions"]:
            name, f, fc = L[q["layer"]]
            cell(ws, f"B{r}", q["id"], 10, True, RED)
            cell(ws, f"C{r}", name, 8, True, fc, f, "center", "center")
            cell(ws, f"D{r}", bi(q["q"]), border=BOT)
            cell(ws, f"E{r}", bi(q.get("why", "")), 9, color=SUB, border=BOT)
            cell(ws, f"F{r}", bi(q.get("known", "")), 9, color=SUB, fill=GREY, border=BOX)
            cell(ws, f"G{r}", bi(q.get("suggest", "")), fill=BLUSH, border=BOX)
            if q.get("options"):
                cell(ws, f"H{r}", "", border=BOXIN); cell(ws, f"I{r}", "", border=BOXIN)
            else:
                ws.merge_cells(f"H{r}:I{r}"); cell(ws, f"H{r}", "", border=BOXIN); ws[f"I{r}"].border = BOXIN
            cell(ws, f"J{r}", bi(q.get("next", "")), 9, border=BOT)
            cell(ws, f"K{r}", first, 9, color=SUB, border=BOX, v="center"); dv.add(f"K{r}")
            ws.row_dimensions[r].height = est_h([(plain(q["q"]), 44), (plain(q.get("why", "")), 36), (plain(q.get("known", "")), 30),
                                                (plain(q.get("suggest", "")), 38), (plain(q.get("next", "")), 36)])
            r += 1
        r += 1
    footer(ws, r, b); ws.freeze_panes = f"E{hdr+1}"

def tab_kpi(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, "03 KPI", {"B": 20, "C": 40, "D": 30, "E": 18, "F": 18, "G": 24, "H": 30, "I": 14})
    r = header(ws, 9, "KPI", lb(f"NINA × {b}: thống nhất định nghĩa trước khi đặt mục tiêu", f"NINA × {b}: definitions first, targets second"),
               lb("Mức NINA đưa ra là benchmark tham chiếu, không phải cam kết", "NINA levels are reference benchmarks, not commitments"))
    heads(ws, r, [("B", ("KPI", "KPI")), ("C", ("Định nghĩa", "Definition")), ("D", ("Công thức", "Formula")), ("E", ("Hiện tại", "Today")),
                  ("F", ("Mục tiêu của Brand", "Brand target")), ("G", ("Mức NINA đề xuất", "NINA benchmark")), ("H", ("Điều kiện / ghi chú", "Conditions / notes")),
                  ("I", ("Tần suất đo", "Cadence"))])
    hdr = r; r += 1
    for grp in S["kpis"]:
        ws.merge_cells(f"B{r}:I{r}"); cell(ws, f"B{r}", T(grp["group"]).upper(), 10, True, DRED, PINK, v="center")
        fill_row(ws, r, 2, 9, PINK); ws.row_dimensions[r].height = 22; r += 1
        for k in grp["items"]:
            cell(ws, f"B{r}", T(k["kpi"]), 10, True, INK, border=BOT)
            cell(ws, f"C{r}", bi(k.get("def", "")), border=BOT)
            cell(ws, f"D{r}", T(k.get("formula", "")), 9, color=SUB, border=BOT)
            cell(ws, f"E{r}", T(k.get("baseline", "")), 9, color=SUB, fill=GREY, border=BOX)
            cell(ws, f"F{r}", "", border=BOXIN)
            cell(ws, f"G{r}", bi(k.get("nina", "")), 9, fill=BLUSH, border=BOX)
            cell(ws, f"H{r}", bi(k.get("cond", "")), 9, color=SUB, border=BOT)
            cell(ws, f"I{r}", T(k.get("freq", "")), 9, color=SUB, border=BOT)
            ws.row_dimensions[r].height = est_h([(plain(k.get("def", "")), 40), (T(k.get("formula", "")), 30),
                                                (plain(k.get("nina", "")), 24), (plain(k.get("cond", "")), 30)])
            r += 1
    r += 1
    ws.merge_cells(f"B{r}:I{r}")
    cell(ws, f"B{r}", lb("Mức NINA đề xuất lấy từ các kế hoạch NINA đã làm. NINA chỉ chốt mục tiêu sau khi đối soát dữ liệu Seller Center và biên lợi nhuận của Brand.",
                         "NINA's benchmarks come from past NINA plans. Final targets are set only after reconciling the brand's Seller Center data and margins."),
         9, color=SUB, italic=True)
    ws.row_dimensions[r].height = 30
    footer(ws, r + 2, b); ws.freeze_panes = f"C{hdr+1}"

def tab_scope(wb, S, imgs):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("04 GÓI DỊCH VỤ", "04 SCOPE"), {"B": 16, "C": 30, "D": 44, "E": 40, "F": 28, "G": 18})
    r = header(ws, 7, lb("Gói dịch vụ", "Scope"), f"NINA × {b}: Must / Should / Nice-to-have",
               lb("Brand xác nhận từng hạng mục", "The brand confirms each line item"))
    h = place(ws, imgs["pyramid"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    heads(ws, r, [("B", ("Mức", "Tier")), ("C", ("Dịch vụ", "Service")), ("D", ("Vì sao Brand cần", "Why the brand needs it")),
                  ("E", ("Tiêu chuẩn NINA", "NINA standard")), ("F", ("Sản phẩm bàn giao", "Deliverable")), ("G", ("Brand xác nhận", "Brand decision"))])
    r += 1
    f, _ = dv_list(["Đồng ý", "Cân nhắc", "Chưa cần"], ["Yes", "Maybe", "Not now"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv)
    TI = tiers()
    for p in S["packages"]:
        name, fl, fc = TI[p["tier"]]
        cell(ws, f"B{r}", name, 8, True, fc, fl, "center", "center")
        cell(ws, f"C{r}", bi(p["service"]), border=BOT); cell(ws, f"D{r}", bi(p.get("why", "")), border=BOT)
        cell(ws, f"E{r}", bi(p.get("standard", "")), 9, color=SUB, border=BOT)
        cell(ws, f"F{r}", bi(p.get("deliverable", "")), 9, color=SUB, border=BOT)
        cell(ws, f"G{r}", "", border=BOXIN, v="center"); dv.add(f"G{r}")
        ws.row_dimensions[r].height = max(34, est_h([(plain(p["service"]), 30), (plain(p.get("why", "")), 44),
                                                    (plain(p.get("standard", "")), 40), (plain(p.get("deliverable", "")), 28)]))
        r += 1
    footer(ws, r + 1, b)

def tab_roadmap(wb, S, imgs):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("05 LỘ TRÌNH", "05 ROADMAP"), {"B": 22, "C": 16, "D": 46, "E": 40, "F": 30})
    r = header(ws, 6, lb("Lộ trình", "Roadmap"), lb(f"NINA × {b}: lộ trình và các mốc chính", f"NINA × {b}: roadmap and key milestones"),
               lb("Ngân sách chỉ mở rộng khi đạt cổng đánh giá", "Budget is released only when each gate is met"))
    h = place(ws, imgs["timeline"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    heads(ws, r, [("B", ("Giai đoạn", "Phase")), ("C", ("Thời gian", "Timing")), ("D", ("Hạng mục triển khai", "Workstreams")),
                  ("E", ("Cổng đánh giá", "Gate")), ("F", ("Đầu vào từ Brand", "Brand inputs"))])
    r += 1
    for p in S["roadmap"]:
        cell(ws, f"B{r}", bi(p["phase"]), 10, True, DRED, PINK)
        cell(ws, f"C{r}", T(p.get("time", "")), 10, True, INK, border=BOT)
        cell(ws, f"D{r}", bi(p.get("work", "")), border=BOT); cell(ws, f"E{r}", bi(p.get("gate", "")), fill=BLUSH, border=BOX)
        cell(ws, f"F{r}", bi(p.get("brand", "")), 9, color=SUB, border=BOT)
        ws.row_dimensions[r].height = est_h([(plain(p.get("work", "")), 46), (plain(p.get("gate", "")), 40), (plain(p.get("brand", "")), 30)])
        r += 1
    footer(ws, r + 1, b)

def tab_data(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("06 DỮ LIỆU", "06 DATA"), {"B": 6, "C": 46, "D": 44, "E": 18, "F": 16, "G": 18})
    r = header(ws, 7, lb("Dữ liệu cần cung cấp", "Data requirements"), lb(f"NINA × {b}: cung cấp trước buổi workshop", f"NINA × {b}: required before the workshop"),
               lb("NINA ký NDA trước khi nhận số liệu", "NINA signs an NDA before receiving any data"))
    heads(ws, r, [("B", ("#", "#")), ("C", ("Dữ liệu", "Data")), ("D", ("Mục đích sử dụng", "Purpose")),
                  ("E", ("Đầu mối", "Owner")), ("F", ("Hạn", "Due")), ("G", ("Trạng thái", "Status"))])
    r += 1
    dv, first = status_dv(ws)
    for i, it in enumerate(S["data_checklist"], 1):
        cell(ws, f"B{r}", f"{i:02d}", 10, True, RED)
        cell(ws, f"C{r}", bi(it["item"]), fill=BLUSH if it.get("core") else None, border=BOT)
        cell(ws, f"D{r}", bi(it.get("use", "")), 9, color=SUB, border=BOT)
        cell(ws, f"E{r}", T(it.get("owner", "")), 9, border=BOX); cell(ws, f"F{r}", T(it.get("due", "")), 9, border=BOX)
        cell(ws, f"G{r}", first, 9, color=SUB, border=BOX); dv.add(f"G{r}")
        ws.row_dimensions[r].height = est_h([(plain(it["item"]), 44), (plain(it.get("use", "")), 42)]); r += 1
    r += 1
    ws.merge_cells(f"B{r}:G{r}")
    cell(ws, f"B{r}", lb("Dòng hồng: 5 số liệu nền NINA cần trước khi đề xuất mục tiêu.", "Pink rows: the five baseline figures NINA requires before proposing targets."),
         9, color=SUB, italic=True)
    ws.row_dimensions[r].height = 24
    footer(ws, r + 2, b)

def build(spec_path, out):
    global F, LANG
    S = json.load(open(spec_path, encoding="utf-8"))
    LANG = S["brand"].get("lang", "vi")
    if LANG not in ("vi", "en", "bi"): LANG = "vi"
    F = ensure_fonts()
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), "_brief_img"); os.makedirs(tmp, exist_ok=True)
    b = S["brand"]["name"]
    default_pillars = [
        {"name": lb("PEAK · Đỉnh mùa sale", "PEAK · Sale peaks"), "role": lb("Megalive, campaign lớn", "Megalive, major campaigns"), "share": "~30%"},
        {"name": lb("PROOF · Niềm tin", "PROOF · Trust"), "role": lb("Creator chuyên gia, cộng đồng riêng, review", "Expert creators, own community, reviews"), "share": "~20%"},
        {"name": lb("BASE · Nền doanh số", "BASE · Revenue base"), "role": lb("Livestream hằng ngày, gian hàng, affiliate", "Daily livestream, store ops, affiliate"), "share": "~40%"},
        {"name": lb("SPEED-UP · Tăng tốc", "SPEED-UP · Acceleration"), "role": "KOC mass, flash deal", "share": "~10%"},
        {"name": "HALO · O2O Ecom Center", "role": lb("Ra mắt, Creator Day, sự kiện", "Launches, Creator Day, events"), "share": ""}]
    imgs = {
        "banner": img_banner(f"{tmp}/banner.png", "Discovery brief", f"NINA × {b}",
                             T(S["meta"].get("tagline", "")) or lb("Xác định vấn đề gốc trước khi lập kế hoạch", "Identify the root cause before planning")),
        "tree": img_tree(f"{tmp}/tree.png", S["snapshot"].get("focus_nodes", [])),
        "pillars": img_pillars(f"{tmp}/pillars.png", S["snapshot"].get("pillars") or default_pillars),
        "timeline": img_timeline(f"{tmp}/timeline.png", S["roadmap_img"]),
        "pyramid": img_pyramid(f"{tmp}/pyramid.png", S),
    }
    wb = openpyxl.Workbook()
    tab_guide(wb, S, imgs); tab_snapshot(wb, S, imgs); tab_brief(wb, S); tab_kpi(wb, S)
    tab_scope(wb, S, imgs); tab_roadmap(wb, S, imgs); tab_data(wb, S)
    for ws in wb.worksheets:
        ws.sheet_view.zoomScale = 90
        ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.print_options.horizontalCentered = True
    wb.save(out)
    print(f"saved {out} · lang={LANG} · {os.path.getsize(out)/1024:.0f} KB")

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
```

```python
#!/usr/bin/env python3
"""Map a brand's colours onto the NINA deck token roles. Usage: python3 brand_palette.py "#1F2B3A" ["#F2C14E"]"""
import sys, colorsys

def rgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def hx(c): return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02X}" for v in c)
def mix(a, b, t): return [a[i] * (1 - t) + b[i] * t for i in range(3)]
def lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = map(f, c); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)

def dark_tone(h, l, s, W):
    """Darker tone of the brand hue that carries white text at >= 4.5:1.
    Saturated light colours (coral, yellow) are toned down first so Dark never turns neon."""
    d = colorsys.hls_to_rgb(h, max(0.08, l * 0.72), s)
    if contrast(d, W) >= 4.5:
        return d
    s2, l2 = min(s, 0.65), l * 0.72
    while l2 > 0.08:
        d = colorsys.hls_to_rgb(h, l2, s2)
        if contrast(d, W) >= 4.5:
            return d
        l2 -= 0.01
    return d

def palette(primary, accent=None):
    p = rgb(primary); W = [1, 1, 1]
    h, l, s = colorsys.rgb_to_hls(*p)
    dark = dark_tone(h, l, s, W)
    midc = colorsys.hls_to_rgb(h, min(0.85, l + (1 - l) * 0.30), s)
    out = {
        "Primary (thay Đỏ NINA #E60012)": hx(p),
        "Dark (thay Đỏ đậm #B3151B)": hx(dark),
        "Mid (thay Đỏ trung #EE515D)": hx(midc),
        "Light (thay Hồng nhạt #FBE3E3)": hx(mix(p, W, 0.86)),
        "Blush (thay Hồng rất nhạt #FEF4F5)": hx(mix(p, W, 0.95)),
        "Panel Grey": "#F0F0F0", "Mid Grey": "#A0A0A0", "Secondary text": "#6B6B6B", "Text": "#111111", "White": "#FFFFFF",
    }
    if accent: out["Accent (chỉ để nhấn số lớn/nhãn, tối đa 5% diện tích)"] = accent.upper()
    cw, cd = contrast(p, W), contrast(dark, W)
    if cw >= 4.5: tip = "từ 4.5: chữ trắng dùng được mọi cỡ trên nền Primary"
    elif cw >= 3: tip = "3–4.5: chữ trắng chỉ dùng cỡ từ 24 px đậm; chữ nhỏ đặt trên nền Dark"
    else: tip = "dưới 3: không đặt chữ trắng trên Primary, dùng chữ #111111"
    notes = [f"Tương phản chữ trắng trên Primary = {cw:.1f}:1 ({tip}).",
             f"Tương phản chữ trắng trên Dark = {cd:.1f}:1. Dùng Dark cho nền có chữ trắng: hàng tiêu đề bảng, thẻ kết luận, trang kết."]
    if cw < 4.5:
        notes.append("Nhãn mục và tiêu đề slide: chữ #111111, gạch nhấn Primary bên dưới.")
    if s < 0.15: notes.append("Primary gần trung tính (đen/xám): dùng Accent của brand cho ô số và vòng tròn đầu trang, Primary cho chữ.")
    return out, notes

if __name__ == "__main__":
    o, n = palette(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print("| Vai trò màu | Mã |\n|---|---|")
    for k, v in o.items(): print(f"| {k} | `{v}` |")
    print(); [print("- " + x) for x in n]
```

```python
#!/usr/bin/env python3
"""Soát văn phong cho spec Brief (.json) hoặc prompt deck (.md).
Usage: python3 lint_text.py FILE [vi|en]
Báo: dịch trong ngoặc, cụm từ kiểu AI, khẩu ngữ (văn nói, không phải văn business), gạch dài nối ý, câu quá dài, chữ Việt lọt vào bản tiếng Anh.
"""
import sys, re, json

BAN_VI = ["toàn diện", "tối ưu hóa", "đột phá", "nâng tầm", "khai phá", "tiềm năng to lớn", "hành trình", "trong bối cảnh",
          "không chỉ", "đóng vai trò", "mang lại giá trị", "góp phần", "mạnh mẽ", "một cách hiệu quả", "chìa khóa",
          "hãy cùng", "với kinh nghiệm", "đảm bảo", "vượt trội", "hàng đầu thị trường", "giải pháp tối ưu", "đa dạng hóa",
          "thúc đẩy", "tạo nên sự khác biệt", "đồng hành", "trọn vẹn", "bền vững và"]
BAN_EN = ["leverage", "seamless", "holistic", "unlock", "empower", "robust", "cutting-edge", "synergy", "landscape",
          "not only", "journey", "elevate", "delve", "game-changer", "best-in-class", "world-class", "state-of-the-art",
          "drive growth", "at the end of the day", "in today's"]
# Văn nói, tiếng lóng, xưng hô thân mật: không hợp văn bản business
CASUAL_VI = [r"\bra số\b(?! liệu)", r"\bđẩy số\b", r"\bkéo số\b", r"\bchạy số\b", r"\bngon\b", r"\bkhủng\b", r"\bxịn\b",
             r"\bổn áp\b", r"\bnhé\b", r"\bnha\b", r"\bạ\b", r"\bokela\b", r"\bok\b", r"\btoang\b", r"\bquá trời\b",
             r"\bnhiều lắm\b", r"\bsiêu (tốt|nhiều|cao|rẻ|đỉnh)\b", r"\bbá đạo\b", r"\bđỉnh của chóp\b", r"\bmấy (cái|bên|KOC|creator|SKU)\b",
             r"\b(chúng|tụi|bọn) mình\b", r"\banh/chị\b", r"\bbạn ơi\b", r"\blo (phần|hàng|bán|việc|khâu)\b",
             r"\bbán (ầm ầm|đắt như tôm tươi|sập sàn)\b", r"\bcháy hàng\b", r"\bgiành công\b", r"\bchỗ (trống|nghẽn)\b"]
CASUAL_EN = [r"\b\w+(n't|'ll|'re|'ve|'m)\b", r"\b(it|that|there|here|what|let|who)'s\b", r"\b(gonna|wanna|gotta|kinda|sorta)\b",
             r"\b(awesome|cool|stuff|guys|hey|okay|ok)\b", r"\b(a lot of|lots of|tons of|pretty much|big time|no-brainer)\b",
             r"\bsuper (good|easy|fast|cheap)\b", r"\bhuge\b"]
VI_CHARS = re.compile(r"[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
PAREN_EN = re.compile(r"(\S+)\s*\(([A-Za-z][A-Za-z0-9 &/\-\.]{2,40})\)")
SKIP_KEYS = {"id", "layer", "tier", "code", "primary", "secondary", "contact", "lang"}

def texts_from(path, lang):
    if path.endswith(".json"):
        S = json.load(open(path, encoding="utf-8")); out = []
        def walk(x, k=""):
            if isinstance(x, dict):
                for kk, v in x.items():
                    if kk in SKIP_KEYS: continue
                    if kk in ("vi", "en") and lang in ("vi", "en") and kk != lang: continue
                    walk(v, kk)
            elif isinstance(x, list):
                for v in x: walk(v, k)
            elif isinstance(x, str) and x.strip():
                out.append(x)
        walk(S); return out
    lines, code = [], False
    for ln in open(path, encoding="utf-8"):
        if ln.strip().startswith("`" * 3): code = not code; continue
        if not code and ln.strip() and not ln.lstrip().startswith(("|---", "#")): lines.append(ln.strip())
    return lines

def main():
    path = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else "vi"
    issues = []
    for t in texts_from(path, lang):
        low = t.lower()
        for b in (BAN_VI if lang == "vi" else BAN_EN):
            if b in low: issues.append(("Cụm từ kiểu AI", b, t))
        for pat in (CASUAL_VI if lang == "vi" else CASUAL_EN):
            m0 = re.search(pat, t, re.I)
            if m0: issues.append(("Khẩu ngữ", m0.group(0), t))
        if lang == "vi":
            for m in PAREN_EN.finditer(t):
                inner = m.group(2)
                if VI_CHARS.search(m.group(1)) and not re.fullmatch(r"[A-Z]{1,2}\d{1,2}", inner):
                    issues.append(("Ngoặc cần xem lại", m.group(0), t))
        if lang == "en" and VI_CHARS.search(t):
            issues.append(("Chữ Việt trong bản EN", "", t))
        if " — " in t or " – " in t:
            issues.append(("Gạch dài nối ý", "—", t))
        for s in re.split(r"(?<=[\.\!\?;])\s+| · ", t):
            if len(s.split()) > 35: issues.append(("Câu dài > 35 chữ", str(len(s.split())), s))
    seen = set()
    for kind, hit, t in issues:
        key = (kind, t[:80])
        if key in seen: continue
        seen.add(key); print(f"[{kind}] {hit} :: {t[:140]}")
    print(f"\nTổng: {len(seen)} điểm cần sửa" if seen else "Không có lỗi văn phong.")

if __name__ == "__main__":
    main()
```

### 13.3 Giao file để thành Google Sheet
- Gửi `.xlsx` bằng SendUserFile kèm 1 dòng hướng dẫn: "Mở drive.google.com → Mới → Tải tệp lên → nhấp phải tệp → Mở bằng Google Trang tính (hoặc bật Cài đặt Drive › Chuyển đổi tệp tải lên). Màu, hình, dropdown, chế độ tắt lưới được giữ nguyên."
- **Không** tải lên Drive qua connector `create_file`: file có hình nặng ~100 KB, connector phải mang toàn bộ nội dung base64 trong lệnh gọi, rất chậm và dễ hỏng (thử thực tế: chỉ ổn với file ≤ 10 KB). Chỉ dùng connector khi Sao yêu cầu bản không hình.
- Nếu Sao gửi lại Brief đã điền (xlsx, Google Sheet link qua Drive `read_file_content`, hoặc ảnh chụp), chạy lệnh "Cập nhật Brief".

### 13.4 Kiểm tra trước khi gửi
- `soffice --headless --convert-to pdf` rồi `pdftoppm -r 60` xem 2–3 trang: tab Tóm tắt, trang đầu tab Brief, tab Gói.
- Không ô nào bị cắt chữ; hình không đè chữ; câu PA có 2 ô trả lời, câu thường 1 ô gộp.
- Tên brand đúng ở mọi tab; không sót tên brand khác (lỗi từng gặp ở DIYOUKE).

---

## 14. DECK KẾ HOẠCH SƠ BỘ (PROMPT CLAUDE DESIGN)

### 14.1 Nguyên tắc
- Deck đi kèm Brief; là điểm chạm đầu tiên của brand với NINA → phải **đọng lại NINA**: bố cục, lưới, font, thành phần, logo NINA, khối chữ N 3D, dòng `→`, nhãn mục viết hoa giữ 100% theo `growthops-partnership` mục 13 và deck NEC x Intrepid.
- **Chỉ đổi mood & tone màu theo brand**: chạy `brand_palette.py "#PRIMARY" ["#ACCENT"]`, thay đúng vai trò màu (Primary thay Đỏ NINA, Dark thay Đỏ đậm, Mid thay Đỏ trung, Light thay Hồng nhạt, Blush thay Hồng rất nhạt). Script luôn trả Dark đạt từ 4.5:1 với chữ trắng. Khi chữ trắng trên Primary dưới 4.5:1, prompt phải ghi: ô đặc Primary dùng chữ #111111; chữ trắng chỉ đặt trên nền Dark (hàng tiêu đề bảng, thẻ kết luận, trang kết). Không dựng lại theo bộ nhận diện đầy đủ của brand (font, họa tiết, phong cách ảnh của brand không dùng).
- Khối chữ N 3D giữ màu đồng đỏ gốc – chữ ký NINA. Logo brand chỉ ở bìa và trang kết, cạnh logo NINA.
- **Ngôn ngữ theo mục 1A**, không theo mục 12.4 của `growthops-partnership`. Văn phong business cho cả hai bản. Bản tiếng Việt: câu tiếng Việt, thuật ngữ ngành giữ tiếng Anh, không dịch trong ngoặc, không khẩu ngữ. Bản tiếng Anh: 100% tiếng Anh, plain business English, không contraction.
- **Không diễn giải số**: không bảng tính, không ngân sách, không báo giá, không mô hình P&L. Được nêu sự thật brand đã chia sẻ (dạng chữ) và mức chỉ số định hướng có nhãn "Mức định hướng – chốt sau Brief".
- Bắt buộc có 5 nội dung: chiến lược dành riêng cho brand · tiêu chuẩn NINA follow · các mốc sẽ đi qua · chỉ số mục tiêu cần đạt · thủ thuật trong cách làm của NINA.

### 14.2 Mạch 16–18 trang
| # | Trang | Đầu | Bố cục | Nội dung |
|---|---|---|---|---|
| 01 | Bìa | — | L01 | NINA × [BRAND] · tên kế hoạch sơ bộ · tháng · "Gửi kèm Brief khai thác" |
| 02 | Điều NINA ghi nhận | A | L03 | 4 ô sự thật (chữ) + khối "Dữ liệu cho biết ở đâu, Brief tìm vì sao" |
| 03 | Vấn đề gốc NINA nhận định | B | L04 + cây chỉ số | Cây NMV, ô điểm nghẽn tô Primary, 2–3 giả thuyết |
| 04 | Chương 01 | — | L02 | CHIẾN LƯỢC DÀNH RIÊNG CHO [BRAND] |
| 05 | Kiến trúc tăng trưởng | A | L06 | Tháp trụ theo vai trò (không %), thẻ trần tập trung |
| 06 | Hai hướng đi + khuyến nghị | B | L33 | Thẻ PA1, PA2, thanh khuyến nghị |
| 07 | Phân vai kênh | A | L19 | Vai từng sàn/kênh |
| 08 | Đòn bẩy riêng của brand | A | L15 | Nội dung/tài sản đặc thù (founder, chuyên gia, O2O…) |
| 09 | Chương 02 | — | L02 | CÁCH NINA LÀM VÀ TIÊU CHUẨN NINA GIỮ |
| 10 | Tiêu chuẩn NINA | B | L40 | 4 thẻ tiêu chuẩn đo được (mục 12.1) |
| 11 | Thủ thuật NINA | A | L17 | 5–7 thủ thuật (mục 12.2) chọn đúng bài toán |
| 12 | Lộ trình & mốc | B | L22 | 4 giai đoạn, cổng là nút đặc |
| 13 | Chỉ số mục tiêu | B | L38 | 1 chỉ số chính · 3 chỉ số hiệu quả · 4 tín hiệu sớm, nhãn định hướng |
| 14 | Gói dịch vụ | A | L33 | Must / Should / Nice |
| 15 | Năng lực đã chứng minh | A | L14 hoặc L13 | 2–3 case đúng ngành, dòng "→ Ý nghĩa với [Brand]" |
| 16 | Cách hai bên làm việc | B | L29 | Ma trận vai trò + nhịp họp |
| 17 | Bước tiếp theo | A | L23 | Điền Brief · NDA + 5 số liệu · workshop tại Live Hub · kế hoạch chi tiết + thử nghiệm |
| 18 | Trang kết | — | Kết | Cảm ơn · Right market. Right time. Right team. · liên hệ Sao |

Rút xuống 16 trang khi brand nhỏ: gộp 07 vào 05, bỏ 16.

### 14.3 Khuôn prompt
Dùng khuôn `growthops-partnership` 14.2 (tiếng Việt) hoặc 14.3 (tiếng Anh), sửa các điểm sau:
1. Tiêu đề: `PROMPT CHO CLAUDE DESIGN – KẾ HOẠCH SƠ BỘ NINA × [BRAND]`.
2. Mục 0 thêm: "Bộ nhận diện [Brand]: logo chính thức, mã màu, ảnh sản phẩm/founder (nếu có)".
3. Mục 1 ghi rõ: deck sơ bộ, gửi kèm Brief; không bảng tính, không báo giá; mục tiêu là brand điền Brief và đồng ý workshop.
4. Mục 2 "Hệ thiết kế": chép đủ 13.1–13.5 của `growthops-partnership`, **thay bảng màu bằng bảng token từ `brand_palette.py`** kèm ghi chú tương phản; ghi câu "Chỉ thay mood & tone màu; mọi dấu hiệu NINA giữ nguyên"; Đầu kiểu A dùng vòng tròn màu Primary của brand, logo NINA trắng đè lên.
5. Mục 5 "Ngôn ngữ": **thay toàn bộ** bằng luật mục 1A của skill này. Bản tiếng Việt ghi nguyên văn: "Câu viết tiếng Việt tự nhiên. Thuật ngữ ngành giữ tiếng Anh, viết thẳng: GMV, NMV, CIR, ROI, KOC, KOL, creator, affiliate, livestream, host, set design, booking, content, campaign, voucher, SKU, dashboard, go-live, SLA. Không viết từ Việt rồi mở ngoặc tiếng Anh. Văn phong business: trang trọng vừa phải, chính xác, khách quan; xưng NINA, gọi brand bằng tên brand; không khẩu ngữ, tiếng lóng, từ đệm (nhé, nha, ạ, ok, ra số, đẩy số, lo phần…). Câu ngắn, không dùng các cụm: toàn diện, tối ưu hóa, đột phá, nâng tầm, hành trình, trong bối cảnh, không chỉ… mà còn." Bản tiếng Anh: "100% English, plain business English, short sentences, active voice. No contractions (don't, we'll, it's) and no casual words (gonna, stuff, awesome, a lot of, huge). Avoid: leverage, seamless, holistic, unlock, empower, synergy, journey." Thêm nhãn "Mức định hướng, chốt sau Brief" / "Indicative, finalised after the brief".
6. Mục 7: kịch bản từng slide theo khuôn 9 mục (nhãn mục, đầu, bố cục, thông điệp, nội dung, hình, icon, nhãn số liệu, kết luận `→`).
7. Mục 9 thêm kiểm tra: chỉ màu trong bảng token · không chữ trắng trên nền dưới 4.5:1 · không bảng tính/báo giá · khối N giữ màu gốc · không dịch thuật ngữ trong ngoặc · văn phong business, không khẩu ngữ · không cụm từ kiểu AI.
Ví dụ hoàn chỉnh: bản chạy thử Trendy Beauty v1.1 (`Prompt_ClaudeDesign_Trendy_Beauty_v1.1.md` và `spec_trendy_beauty_vi.json`, giao 08/10/2026). Từ v1.2, viết lại các câu theo văn phong business ở mục 1A.4 thay vì chép nguyên giọng của ví dụ.

---

## 15. ĐỊNH DẠNG "ĐÁNH GIÁ ĐỊNH HƯỚNG" TRONG CHAT

Viết theo mục 1A (mặc định tiếng Việt, thuật ngữ ngành giữ tiếng Anh). Ngắn, dùng bảng khi so sánh:
1. **NINA đã ghi nhận** – 4–6 gạch đầu dòng có nhãn nguồn.
2. **Tình huống & vấn đề gốc (giả thuyết)** – mã tình huống mục 6, 2–3 giả thuyết, mắt xích nghi gãy trong cây NMV, điều brand có thể chưa thấy.
3. **Đánh giá hướng anh đề xuất** – bảng 5 tiêu chí, mỗi tiêu chí Phù hợp / Cần chỉnh / Không phù hợp + lý do:
   (a) giải đúng vấn đề gốc; (b) NINA giao được bằng năng lực sẵn có; (c) biên NINA tốt (ưu tiên live, hạ tầng, cộng đồng, Ecom Center – biên cao; booking và video lẻ biên mỏng chỉ bán kèm); (d) kiểm soát được CIR của brand; (e) có cổng đo được.
   Nếu có phương án tốt hơn: nêu thẳng, vì sao, đánh đổi.
4. **PA1 / PA2 và khuyến nghị** – bảng 5 dòng: mục tiêu, trọng tâm, phù hợp khi, đánh đổi, gói chính.
5. **Must / Should / Nice** – mỗi mức 1 dòng.
6. **KPI cần chốt** – 3–5 chỉ số và định nghĩa đề xuất.
7. **Rủi ro & điều kiện** – tối đa 4.
8. **Quyết định cần anh xác nhận** – các giả định đã dùng, tối đa 5.

---

## 16. KIỂM TRA CHẤT LƯỢNG TRƯỚC KHI GIAO
- [ ] Mọi câu viết riêng cho brand; tên brand đúng, không sót brand khác.
- [ ] Ô "Brand đã chia sẻ" chỉ chứa điều brand/Sao đã nói, có nhãn nguồn; không bịa số.
- [ ] Đủ 4 lớp câu hỏi; có C1 (giả thuyết NINA) và C6 (nhận định của brand).
- [ ] Có câu chốt GMV/NMV, trần CIR, định nghĩa ROI trước khi đặt số.
- [ ] Câu PA1/PA2 có gợi ý cho cả hai phương án và cách triển khai.
- [ ] Must/Should/Nice khớp tình huống; không có giá.
- [ ] Lộ trình có cổng đo được; data checklist có đủ 5 số liệu nền.
- [ ] Không nhắc địa điểm Ecom Center; không lộ số liệu khách khác ngoài case đã công bố trong Credential.
- [ ] File Brief đã render kiểm tra; deck prompt có bảng token màu brand, không có bảng tính/báo giá.
- [ ] Brief và deck cùng một ngôn ngữ đã chọn; bản tiếng Việt giữ thuật ngữ ngành bằng tiếng Anh, không dịch trong ngoặc; bản tiếng Anh không lọt chữ Việt (trừ tên riêng).
- [ ] Văn phong business cho cả bản VI và EN: không khẩu ngữ, không xưng anh/chị/bạn/mình trong tài liệu gửi brand, không contraction trong bản EN.
- [ ] Không cụm từ kiểu AI, không gạch dài nối ý, câu ≤ 35 chữ; `lint_text.py` sạch lỗi "Cụm từ kiểu AI" và "Khẩu ngữ" cho cả spec và prompt.
- [ ] Prompt deck có ghi chú tương phản; không đặt chữ trắng trên nền dưới 4.5:1.

---

## 17. CƠ CHẾ TỰ CẬP NHẬT SKILL
Đề xuất cập nhật khi: Sao sửa câu hỏi, đổi cách xếp gói, chê/duyệt một Brief hoặc deck; brand trả lời Brief cho thấy câu hỏi thiếu hoặc thừa; có case, benchmark, tiêu chuẩn mới; `growthops-partnership` đổi hệ thiết kế.
Cuối câu trả lời thêm khối:
```
ĐỀ XUẤT CẬP NHẬT SKILL growthops-brand-brief → v[x.y]
| Mục | Hiện tại | Mới | Lý do, nguồn |
Lệnh: "Duyệt cập nhật skill" để lưu.
```
Khi Sao duyệt: đọc SKILL.md hiện tại, sửa đúng mục, tăng phiên bản, thêm dòng nhật ký, gọi công cụ đề xuất skill (loại cập nhật cho `growthops-brand-brief`) kèm **toàn bộ** SKILL.md mới. Giữ nguyên 3 script trừ khi sửa lỗi.

---

## 18. NHẬT KÝ PHIÊN BẢN
- **v1.2 – 09/10/2026.** Thêm văn phong business cho cả VI và EN (mục 1A.3, 1A.4): bảng thay từ đời thường, cấm xưng anh/chị/bạn/mình trong tài liệu gửi brand, cấm contraction trong bản EN. `lint_text.py` thêm nhóm lỗi "Khẩu ngữ". `brand_palette.py` tính lại màu Dark để chữ trắng luôn đạt từ 4.5:1 và không ra màu chói với primary sáng (lỗi gặp ở Ullala: coral #FF6666 ra Dark #FF0202). `build_brief.py`: hình tháp gói lấy đúng gói của brand (trường `short`, `pyramid`), mọi nhãn cố định viết lại theo văn phong business. Chạy thử với Ullala.
- **v1.1 – 08/10/2026.** Thêm mục 1A ngôn ngữ và văn phong: Sao chọn tiếng Việt (thuật ngữ ngành giữ tiếng Anh, không dịch trong ngoặc) hoặc tiếng Anh (100%); văn phong ngắn, không giống AI, có danh sách cụm từ cấm và ví dụ. Script dựng Brief hỗ trợ `lang` vi/en/bi cho mọi nhãn, tab, dropdown, hình. Thêm `lint_text.py` soát văn phong. Deck prompt dùng luật 1A thay mục 12.4 của `growthops-partnership`.
- **v1.0 – 08/10/2026.** Khởi tạo từ: deck NEC x Intrepid, NEC x Radiance Asia, AMO × NINA Kế hoạch Ecom 2027, Trendy Beauty Ecommerce Proposal v3, DIYOUKE Ecom Audit & GTM; Credential NINA Ecom Center 08/2026; skill `growthops-partnership` v1.0. Chạy thử với Trendy Beauty. Kiểm chứng: xlsx → Google Sheets giữ hình và dropdown; connector Drive chỉ ổn với file nhỏ.
