---
name: "phan-tich-doanh-nghiep"
description: "Bước 1 của hệ skill: phân tích sâu doanh nghiệp từ website, nguồn công khai và input của Sao, đủ các phần theo prompt chuẩn, xuất Artifact theo brand; sau đó nối sang phuong-an-ban-hang."
---

# Phân tích doanh nghiệp

Dùng khi Sao gửi một website hoặc tên doanh nghiệp và muốn hiểu họ đến tận gốc: mô hình kinh doanh, họ có giải quyết vấn đề gốc rễ không, thị trường, đối thủ, tài chính, Founder, văn hóa, liên kết hệ sinh thái, cách họ sẽ thắng. Viết tiếng Việt dễ hiểu, thuật ngữ tiếng Anh dùng thẳng, không viết tiếng Việt rồi tiếng Anh trong ngoặc.

Đây là bước 1 trong quy trình của Sao: `he-nghien-cuu` khi cần tín hiệu hoặc nghiên cứu sâu, rồi skill này, rồi `phuong-an-ban-hang` khi Sao bảo viết phương án bán hàng. Vai đảm nhận: chuyên gia nghiên cứu mô hình kinh doanh, chiến lược kinh doanh, thị trường ngành, nguồn lực kinh doanh, đối thủ ngành, đối tác ngành và background của ban lãnh đạo.

## Nguyên tắc nền

1. Phân bốn lớp bằng chứng: Dữ kiện công khai, Thông tin nội bộ (Sao hoặc người trong cuộc cung cấp), Suy luận, Giả thuyết. Không bịa số; số ước tính luôn ghi giả định. Nguồn công khai luôn đếm thiếu mạng lưới và hợp tác (ca TCP: web cho thấy 9 C-Sherpa, thực tế 52), nên khi Sao bổ sung thông tin nội bộ thì cập nhật kết luận theo đó.
2. Input của Sao là giả thuyết cần kiểm, không phải kết luận. Cuối báo cáo có bảng "Kiểm lại nhận định đầu vào": nhận định, bằng chứng, kết luận đúng, đúng một phần, sai.
3. Lần theo năm dòng chảy: dòng tiền (ai trả, bao nhiêu, ai được chia), dòng người (một người giữ mấy vai ở mấy pháp nhân), dòng tri thức (IP sinh ra và thuộc về ai), dòng khách (đi qua cửa nào trước khi mua món đắt nhất), dòng bằng chứng (lời hứa nào có số đo).
4. Chỉ dùng thông tin công khai về công việc của cá nhân. Không đào đời tư.
5. Lỗi nhỏ trên website (mô tả mâu thuẫn, ngày sai, chữ mẫu template còn sót) là tín hiệu năng lực vận hành, ghi lại; nếu báo cáo gửi cho người trong tổ chức đó thì chỉ giữ điểm có ý nghĩa chiến lược và viết tế nhị.
6. Điều doanh nghiệp chưa làm cũng là dữ liệu (khoảng lặng chiến lược): liệt kê lý do có thể có, đặt vào tính cách Founder, rồi đề xuất thời điểm.

## Checklist đầu ra theo prompt chuẩn của Sao

Một báo cáo chỉ được coi là xong khi trả lời đủ các ý sau. Trước khi publish, rà từng ý và ghi mục nào trả lời ý nào.

1. Các model phân tích phù hợp với ngành của doanh nghiệp (lõi cộng mô-đun ngành bên dưới), không chỉ văn bản.
2. Doanh nghiệp đã giải quyết vấn đề gốc rễ hay chưa: cây gốc rễ, mỗi gốc chấm Đã chạm, Một phần, Chưa chạm.
3. Tiềm năng tăng trưởng của thị trường: TAM, SAM, SOM, tốc độ, động lực.
4. Định hướng có đang win không, và cách doanh nghiệp sẽ win: phán quyết rõ, rồi đóng gói 5 tới 7 key win.
5. Văn hóa doanh nghiệp và tố chất nhân sự cần cho phát triển và tăng trưởng.
6. Mô hình kinh doanh và cấu trúc liên kết với các đơn vị hậu thuẫn, các viện, các công ty trong mạng lưới: sơ đồ, dòng tiền, dòng người, dòng tri thức, dòng khách.
7. Cấu trúc tài chính, giải mã định hướng vàng, năng lực khai thác, giá trị dài hạn bền vững.
8. Tầm nhìn và tư duy chiến lược của Founder, phong cách lãnh đạo.
9. Cách dùng nguồn lực, thế mạnh và rào cản kinh tế để grow: VRIO, 7 Powers, rào cản bảo vệ và kìm hãm, lộ trình.
10. Kiểm lại từng input của Sao.
11. Artifact báo cáo theo bộ nhận diện của doanh nghiệp, có sơ đồ, bảng, công cụ tính.
12. Artifact thứ hai về tư duy đọc doanh nghiệp: điều Sao còn thiếu trong cách phân tích.
13. Cập nhật skill này khi rút ra cách làm mới.

Khi Sao bổ sung input ở các lượt sau (số liệu nội bộ, đối tác, phong cách Founder, mảng B2C và B2B, phương pháp luận), cập nhật đúng mục và giữ checklist đủ.

## Thu thập

1. Website: trang chủ, about, từng trang sản phẩm, giá, đội ngũ, sự kiện, blog, chân trang (MST, địa chỉ, bản quyền). Khi WebFetch gặp trang chờ xác minh bot, tải bằng curl trong shell vào thư mục riêng, chờ vài giây rồi thử lại trang nào chỉ khoảng 12KB, trích chữ bằng script Python chạy với `-I`, grep giá (triệu, .000, học phí), đối tác, ngày.
2. Bộ nhận diện: grep mã màu hex xuất hiện nhiều nhất, biến `--e-global-color-*` hoặc biến theme, `font-family`. Ghi màu chủ đạo, màu hỗ trợ, màu nhấn, font.
3. Dòng thời gian: MST và dải số, ngày đăng tài nguyên trong URL uploads, sự kiện, bài báo, thay đổi chức vụ của Founder ở công ty cũ.
3b. Tài sản nội dung: tải playlist YouTube bằng curl, trích `ytInitialData` bằng Python để lấy danh sách tập, số mùa, khách mời; đếm sách, sự kiện. Danh sách tập cho biết mạng lưới thật rộng tới đâu và phủ những ngành nào.
4. Con người: hồ sơ nghề nghiệp công khai của từng lãnh đạo, giảng viên, cố vấn; lập bản đồ ai giữ vai trò ở pháp nhân nào.
5. Hệ sinh thái: thông cáo, lễ ra mắt, ký kết; với mỗi liên kết ghi bằng chứng và mức Mạnh, Vừa, Chưa rõ. Riêng quan hệ vốn: nếu không thấy công bố thì ghi rõ là chưa rõ.
6. Thị trường: ít nhất hai nguồn về quy mô và tăng trưởng; nguồn vênh nhau thì nói ra. Dựng TAM, SAM, SOM, phần SAM và SOM gắn nhãn Giả thuyết.
7. Đối thủ: 5 đến 7 nhóm, mỗi nhóm có ví dụ thật và thế mạnh. Thêm mô hình tham chiếu ở ngành khác khi hợp (ví dụ Vistage cho peer advisory, chuyên gia cố vấn cá nhân, Big4, MBB cho tư vấn).

## Khung phân tích

Lõi cho mọi ngành:
- Business Model Canvas từ những gì doanh nghiệp đang làm công khai.
- Thang giá: liệt kê giá công bố theo nấc khách hàng; kiểm giá có đi theo độ cao giá trị không.
- Cây gốc rễ: ngọn là vấn đề thị trường, gốc là các nguyên nhân sâu; mỗi gốc chấm Đã chạm, Một phần, Chưa chạm kèm bằng chứng còn thiếu.
- Năm áp lực cạnh tranh, kèm hàm ý cho doanh nghiệp.
- Bản đồ định vị hai trục lấy từ chính điểm khác biệt doanh nghiệp tuyên bố.
- VRIO cho nguồn lực, 7 Powers chấm 0 tới 5.
- Rào cản kinh tế: cái bảo vệ họ và cái kìm hãm họ.
- Founder: hành trình nghề nghiệp và học thuật, điều mỗi chặng mang vào công ty, tư duy chiến lược đọc từ cách công ty được dựng, điểm mù.
- Bản đồ năng lực đội ngũ và khoảng trống vị trí.
- Văn hóa: giá trị cốt lõi và biểu hiện thật, rủi ro khi đẩy quá; Competing Values Framework hiện tại so với cần để grow.
- Tố chất nhân sự: vị trí cần có, năng lực cốt lõi, chỉ số đánh giá, vài câu hỏi tuyển chọn.
- Tài chính: khi không công bố, dựng mô hình doanh thu theo dòng từ giá công bố cộng giả định, có ba kịch bản Thận trọng, Cơ sở, Bứt phá và thanh trượt; ghi tỷ lệ chi trả, chi phí cố định giả định. Từ đó giải mã định hướng vàng: dòng nào nuôi thương hiệu, dòng nào sinh lời.
- Vòng quay tăng trưởng và tài sản dài hạn tích lũy được.
- Hai mảng B2C và B2B: bảng so sánh khách, sản phẩm, người quyết định, ticket, chu kỳ chốt, vai trò chiến lược, rủi ro; phương án riêng cho từng mảng; một mô hình kinh doanh chung cho cả hai.
- Chuỗi giá trị hai chiều: sơ đồ B2C chảy vào B2B qua keycontact và CRM–CDP, cộng các dòng chảy ngược B2B về B2C (lãnh đạo khách vào chương trình cá nhân, nhân sự khách học lớp mở, F1 của doanh chủ, alumni chuyển việc).
- Leadtime và mốc chín muồi: với mỗi đường chuyển đổi, ghi khoảng thời gian, mốc chín, tín hiệu nhận biết, hành động nên làm; vẽ thành biểu đồ dải ngang; nói rõ là ước tính để CRM đo lại.
- Chiều sâu CRM–CDP theo năm tầng: danh bạ và giao dịch, hành vi và hành trình, tài khoản và quan hệ, leadtime và dự báo, chuyển hóa và kết quả; điểm Account Heat cho B2B.
- Phương pháp luận độc quyền: bảng từng giai đoạn, đặt cạnh khung quốc tế (ADKAR, Kolb, GROW, Kotter, strengths-based), chấm khả năng làm trụ cột, và kiểm xem nó có làm được ba vai: khung bài học, khung hợp đồng chia giai đoạn, khung thang đo.
- Với mô hình Expert-as-a-Service hoặc tư vấn: bản đồ định vị mô hình tư vấn; vai trò người đứng giữa (Engagement Lead); cách vắt giải pháp từ chuyên gia; ba mô hình triển khai (thuần tư vấn, tư vấn kèm PMO, trọn gói) và nguyên tắc tách hai hợp đồng Audit và Blueprint với Triển khai.
- Đòn bẩy gần nhất: một cơ chế pilot cụ thể (ví dụ không tính phí khác miễn phí: giữ giá niêm yết, nghĩa vụ hai chiều, chia commission trên phần lợi nhuận tăng thêm so với baseline, có trần), kèm bảng điều khoản, rủi ro, máy tính ước tính.
- Ngành chu kỳ dài: giải ở ba tầng: chiến lược (danh mục ba tốc độ tiền, cửa vào trả phí nhỏ, membership, lịch ngân sách khách), chính sách bán hàng và thanh toán (bảng sản phẩm, cách thu, tác dụng dòng tiền), gợi ý thực thi.
- Founder: thêm phong cách lãnh đạo và văn hóa họ tạo ra, nối sang năng lực nhân bản và vai trò cần tuyển.
- Key win: 5 tới 7 nước đi, mỗi nước có vì sao thắng và một chỉ số; nước quyết định được làm nổi.
- Lộ trình ba chặng 0–6, 6–18, 18–36 tháng, Ansoff để xếp ưu tiên.
- Rủi ro theo khả năng và tác động, kèm giảm thiểu.
- Danh sách câu hỏi cần kiểm khi gặp trực tiếp.

Mô-đun theo ngành, thêm vào lõi:
- Giáo dục, đào tạo: Kirkpatrick bốn tầng, 70-20-10, hành trình người học từ nội dung miễn phí tới hợp đồng doanh nghiệp, quyền lực của chuyên gia giảng dạy, chứng nhận do ai cấp, giấy phép đào tạo. Thang đo chuyển hóa sau khóa học ở mốc ngày 0, 30, 60, 90, 180, nhiều người chấm, chống học qua loa; mục đích chính là dữ liệu cho tổ chức ra chiến lược đào tạo mới, không chỉ để truyền thông.
- Tư vấn, dịch vụ chuyên gia: mô hình triển khai, hợp đồng tách giai đoạn, success fee và baseline, người đứng giữa.
- SaaS: ARR, NRR, churn, CAC payback, mức tích hợp.
- Agency, dịch vụ: tỷ lệ giờ tính phí, khách lặp lại, phụ thuộc vài khách lớn.
- Thương mại điện tử, bán lẻ: AOV, CAC, LTV, cơ cấu kênh, biên gộp sau phí sàn.
- FMCG: độ phủ phân phối, thang giá SKU, sức mạnh thương hiệu.

## Trình bày

- Giao bằng Artifact là một trang HTML tự chứa, publish lên, không dùng Sheet.
- Văn phong trình bày đàng hoàng: viết thành đoạn văn có giải thích, không viết vắn tắt gãy gọn kiểu ghi chú; tên gọi tắt nội bộ phải có chú thích lần đầu.
- Dùng bộ màu và font của chính doanh nghiệp. Không dùng logo, không bắt chước giao diện website của họ. Nền: các mục trọng tâm nền navy của brand, các mục còn lại nền xanh nhạt; bảng và thẻ đặt trên tấm xanh mờ, có lớp phủ radial-gradient xanh mờ phía sau để báo cáo dài không khô.
- Chọn giọng theo người đọc. Phân tích độc lập: gắn nhãn bằng chứng, ghi rõ không phải tài liệu do doanh nghiệp phát hành. Báo cáo Sao viết cho người trong tổ chức (ví dụ cố vấn của Sao): viết ở vai Sao, xưng tôi, theo văn phong của Sao; chỗ thiếu dữ liệu biến thành đề xuất hoặc câu hỏi, không viết kiểu đang chờ dữ liệu; chủ đề nhạy cảm như cơ cấu hợp tác, lợi ích hệ sinh thái đặt thành mục “Những điều tôi muốn hiểu rõ hơn”; mục về Founder gọi là “Tìm hiểu về Founder và đội ngũ”.
- Bản có thông tin nội bộ không ghi đè lên link đã công khai: xuất bản thành Artifact riêng tư mới.
- Phần tư duy và phương pháp đọc doanh nghiệp tách thành Artifact thứ hai, không nằm trong báo cáo gửi người khác.
- Màn hình đầu: tiêu đề là kết luận, đoạn kết luận ngắn, 6 con số chính, một hình lớn mang ý tưởng từ chính thế giới của doanh nghiệp (ví dụ thang sản phẩm vẽ thành tuyến leo núi).
- Mỗi tiêu đề mục nêu luận điểm của mục. Thứ tự gợi ý: Kết luận, Tìm hiểu về Founder và đội ngũ, Hệ sinh thái, Hai mảng B2C và B2B, Chuỗi giá trị và leadtime, CRM–CDP, Thang đo kết quả, Phương pháp luận, Mô hình dịch vụ cao cấp hoặc Consulting, Đòn bẩy gần nhất, Vòng quay tiền, Tài chính, Thị trường và đối thủ, Key win, Văn hóa và nhân sự, Lộ trình grow, Rủi ro và điều muốn hiểu rõ hơn, Nguồn. Bỏ mục không hợp với doanh nghiệp đang phân tích.
- Sơ đồ vẽ bằng SVG trực tiếp, nhãn mũi tên ghi hành động cụ thể, nét liền là dữ kiện, nét đứt là liên hệ cần kiểm. Bảng chữ dài dùng kiểu xếp dọc trên điện thoại.
- Trước khi publish, mở trang bằng Chrome headless ở 1280px, 400px và chế độ tối; chụp từng sơ đồ; sửa nhãn đè nhau, chữ tràn khung, khoảng trống; kiểm không có lỗi script và không cuộn ngang. Dò chữ đè tự động bằng cách so khung của các nút chữ đang hiển thị, bỏ phần tử ẩn. Ưu tiên nhãn bằng HTML thay vì chữ trong SVG; không dùng font monospace cho tiếng Việt có dấu.
- Sau khi publish, trả lời Sao ngắn: kết luận chính, phán quyết về input của Sao, những gì chưa kiểm được và nên hỏi trực tiếp.

## Chuyển sang Phương án bán hàng

Khi Sao bảo viết phương án bán hàng, bộ định hướng sale hoặc kế hoạch lấy khách cho doanh nghiệp vừa phân tích, nạp `phuong-an-ban-hang` và mang theo: bộ nhận diện, thang sản phẩm và giá, phương pháp luận độc quyền, nguồn lực và đối tác (chuyên gia, đối tác dữ liệu, hệ sinh thái), sale cycle và leadtime, Founder và phong cách, rào cản. Phương án bán hàng là Artifact riêng, không gộp vào báo cáo phân tích.