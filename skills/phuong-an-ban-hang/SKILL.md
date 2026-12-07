---
name: "phuong-an-ban-hang"
description: "Viết Phương án bán hàng B2B hoặc Consulting sau khi đã phân tích doanh nghiệp: tệp khách, bản đồ nguồn, sự kiện cửa vào, chẩn đoán, phương án sơ bộ, thuật toán sale, hai P&L, dự báo quý."
---

# Phương án bán hàng

Đây là bước thứ hai trong hệ skill của Sao: `he-nghien-cuu` lấy tín hiệu và bằng chứng, `phan-tich-doanh-nghiep` đọc doanh nghiệp tới tận gốc, rồi skill này biến kết quả phân tích thành một phương án bán hàng chạy được. Dùng khi Sao nói viết phương án bán hàng, bộ định hướng sale, kế hoạch lấy khách, phễu bán hàng, sale cho dịch vụ cao cấp, Consulting, đào tạo doanh nghiệp, hoặc khi Sao đưa thêm input về nguồn khách, sự kiện, giá, đối tác dữ liệu cho một doanh nghiệp đã phân tích.

Viết tiếng Việt dễ hiểu, thuật ngữ tiếng Anh dùng thẳng, không viết tiếng Việt rồi tiếng Anh trong ngoặc. Giao bằng Artifact HTML có công cụ tính, không dùng Sheet.

## Bước 0. Nhận đầu vào

1. Đọc báo cáo phân tích doanh nghiệp đã làm (Artifact, file trong workspace hoặc chat cũ). Nếu chưa có, chạy `phan-tich-doanh-nghiep` trước. Lấy ra: mô hình kinh doanh, sản phẩm và thang giá, phương pháp luận độc quyền, nguồn lực (người, mạng lưới, đối tác dữ liệu, hệ sinh thái), Founder và phong cách, sale cycle, rào cản.
2. Ghi lại input của Sao theo bốn nhóm: tệp khách muốn đánh và tệp loại trừ; nguồn khách và người mở cửa; cơ chế chuyển đổi (sự kiện, gói cửa vào, quyền lợi); nguồn lực đối tác. Input là giả thuyết cần kiểm: con số sai thì đính chính ngay đầu (ví dụ 10.000 CEO là chương trình quốc gia, phần của UEH là 3.000).
3. Kiểm nhanh bằng nguồn công khai: chương trình, cộng đồng, CLB, đối tác được nhắc tới; lịch lễ Tết của quý dự báo; quy định pháp lý liên quan tới dữ liệu và tiếp thị.
4. Hỏi tối đa một câu nếu thiếu điều quyết định; còn lại tự chọn giả định hợp lý và ghi rõ.

## Bước 1. Mười sáu cấu phần bắt buộc

Mỗi cấu phần là một mục của Artifact. Thiếu cấu phần nào thì phải có lý do.

1. **Toàn cảnh.** Phễu mấy tầng, mấy cổng chọn lọc, viết thành đoạn văn: tầng là nơi khách đi qua, cổng là nơi đội ngũ quyết định đầu tư thời gian vào ai. Dải 7 ô tóm tắt tầng và cổng.
2. **Tệp khách.** Bảng đúng tệp và chưa đúng tệp theo chủ sở hữu, quy mô, ngành, giai đoạn. Bảng tệp chưa đánh kèm lý do (MNC là sân Big4, doanh nghiệp nhà nước, quá nhỏ, chính đối tác hoặc chuyên gia của mình).
3. **Bản đồ funnel nguồn khách.** Bản đồ dọc nhiều tầng, được phép dài qua nhiều màn hình:
   - Lớp nội dung làm ấm: kênh mà người quyết định thật sự xem (báo kinh tế, màn hình thang máy tòa văn phòng, email, LinkedIn); ghi rõ kênh chưa ưu tiên và lý do (YouTube dài, TikTok khó lan với nội dung chuyên sâu).
   - Mỗi nguồn khách là một thẻ: là ai, cách tiếp cận cụ thể, người mở cửa, độ ấm, sale cycle tới hợp đồng. Ví dụ: hệ sinh thái trường (referral lãnh đạo, standee ở buổi học có QR), cộng đồng đồng môn của Sao (liên lạc 1:1, không nhắn hàng loạt), CLB doanh nhân (quan hệ ban điều hành trước, mời đồng chủ nhà), dữ liệu LinkedIn, người tự đăng ký từ nội dung, vòng giới thiệu từ khách đã dự.
   - Các tầng và cổng phía dưới hẹp dần thành hình phễu, mỗi tầng có số ước tính tự cập nhật từ mục dự báo.
   - Nguồn dữ liệu liên hệ: từ 01/01/2026 Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 coi số điện thoại là dữ liệu cá nhân, cấm mua bán dữ liệu cá nhân. Không đề xuất cào dữ liệu trái điều khoản nền tảng hay mua danh sách; thay bằng công cụ có nguồn hợp lệ, tin đầu tiên nêu lý do liên hệ và cho từ chối, ghi sự đồng ý trong CRM.
4. **Sự kiện cửa vào** (ví dụ Tiệc trà, Roundtable). Định nghĩa sự kiện là gì bằng một đoạn đầy đủ; các dạng sự kiện và tên gọi tắt nội bộ phải được chú thích; nguyên tắc giữ kín đáo và giá trị; kịch bản theo phút; đặt tên đánh số (Tiệc trà số 1, 2, 3...). Lịch quý xếp theo nhịp của khách (chốt năm, Tết, khai xuân, triển khai) và có vùng nghỉ lễ. Mỗi buổi đủ sáu trường: ngày, tên chủ đề, mô tả vì sao chủ đề này, người dẫn, phần dữ liệu của đối tác, khách ưu tiên, câu hỏi khách mang về.
5. **Kho chủ đề.** 6 tới 8 nhóm chủ đề nóng (Tài chính và dòng tiền, AI, Automation, Data, Gọi vốn và M&A, Thừa kế và quản trị gia đình, Lãnh đạo và tổ chức, Kênh bán), mỗi nhóm 4 tiêu đề kèm một câu vì sao doanh chủ đến, cơ quan liên quan và người dẫn phù hợp. Kèm 4 câu hỏi chọn chủ đề: có nỗi đau, có người dẫn, có dữ liệu, dẫn tới chẩn đoán một cơ quan.
6. **Chẩn đoán.** Dựa trên phương pháp luận độc quyền của doanh nghiệp (ví dụ UPWARDS™: U và P cho chẩn đoán). Ngồi 1:1, không gửi biểu mẫu tự điền, giải thích vì sao. Quy trình hai buổi (doanh chủ, rồi đội quản lý) và việc giữa hai buổi. Sáu lớp chẩn đoán (mục đích và chiến lược, dữ liệu kinh doanh, thị trường và khách hàng, tổ chức và văn hóa, vận hành và công nghệ, lãnh đạo và kế thừa), mỗi lớp có người phụ trách, 3 câu hỏi mở đầu, bằng chứng cần thu. Thang trưởng thành 5 mức. Bản đồ sức khỏe 8 cơ quan với quy tắc yếu cục bộ hay toàn diện và hai ví dụ bấm chuyển. Bảng ai ngồi theo nhóm điểm: người nghiêm túc có Founder và chuyên gia từ buổi đầu.
7. **Phương án sơ bộ.** Phí tượng trưng (mức, khoảng dao động, khấu trừ vào gói nếu ký trong N ngày) và ba tác dụng của khoản phí. Cấu trúc hội đồng theo vai trò: Engagement Partner, trưởng hội đồng chọn theo loại vấn đề, thành viên, Engagement Manager viết, chuyên viên dữ liệu. Bảng chọn trưởng hội đồng theo loại vấn đề kèm dữ liệu đi kèm. Lịch 7 ngày. Cách giữ khách không nguội trong lúc chờ (mời dự sự kiện kế tiếp, tin nhắn ngày 3). Hai thẻ: phương án có gì (câu hỏi then chốt, bản đồ sức khỏe, nút thắt, hướng giải, lộ trình, đội hình, phí) và chưa có gì (cách làm chi tiết, công cụ, kế hoạch tuần). Muốn đi tiếp thì ký và tạm ứng.
8. **Kinh nghiệm dựa trên cách các hãng Corporate Consulting lớn đang làm.** Tiêu đề viết đúng như vậy. Các điểm: ký NDA hai chiều trước khi khách đưa số liệu (sớm hơn thường nghĩ), trình bày trực tiếp và chỉ để lại bản tóm tắt, viết theo lối trả lời trước có giả thuyết, phí chẩn đoán được khấu trừ là thông lệ, phương án có hiệu lực 30 ngày, tạm ứng 30 tới 50% kèm cam kết của khách (đầu mối, quyền số liệu, ban chỉ đạo), rút kinh nghiệm mỗi phương án thua. Kết bằng trình tự giấy tờ: NDA, thư xác nhận phí, Engagement Letter kèm phạm vi và tạm ứng, thanh toán khi bàn giao, hợp đồng triển khai.
9. **Thuật toán sale.** Xem phần Thuật toán bên dưới. Có bảng biến, công thức viết bằng chữ và bảng điều kiện chặn (không dùng font monospace với tiếng Việt), bảng nhóm điểm và quyết định ở từng cổng, công cụ chấm điểm có hồ sơ mẫu, biểu đồ tương quan từng biến.
10. **Vai trò đối tác dữ liệu** (ví dụ GCOMM). Có mặt ở mọi tầng: thu hút ở sự kiện, mặt bằng ngành ở chẩn đoán, gói dữ liệu ở phương án (nên một phần phí tượng trưng trả cho họ), gói nghiên cứu riêng ở Blueprint và đo định kỳ khi triển khai. Bảng gói nghiên cứu đề xuất và cách phối hợp một hợp đồng.
11. **Dự báo quý theo thuật toán.** Xem phần Dự báo bên dưới.
12. **Hai P&L.** P&L 1 cho chuỗi sự kiện: tách lãi gộp trực tiếp (phí tham dự, tài trợ trừ ăn uống, phòng, quà) khỏi chi phí tìm khách (dữ liệu, thù lao người dẫn, truyền thông, điều phối); tính chi phí tìm khách trên mỗi ca chẩn đoán và mỗi hợp đồng. P&L 2 cho giải bài: phí phương án và hợp đồng đầu tiên trừ chi phí chẩn đoán miễn phí, thù lao hội đồng, dữ liệu đối tác, phần viết của đội, tỷ lệ chi trả khi làm hợp đồng. Thanh cơ cấu một khoản phí tượng trưng. Đoạn gộp hai P&L tự đổi chữ theo số (lãi hay lỗ, phần trực tiếp đã hòa vốn chưa). Số lượng lấy thẳng từ dự báo.
13. **Chính sách bán hàng và thanh toán.** Phí sự kiện, ghế miễn phí, chẩn đoán, phí phương án, hiệu lực, tạm ứng, retainer, cơ chế giới thiệu của chuyên gia mà không biến họ thành người bán.
14. **Vai trò và KPI tuần.** Ai giữ khâu nào, Sao giữ khâu nào (viết là "Tôi" khi viết ở vai Sao); KPI tuần; danh sách trường CRM cần có để thuật toán chạy và chỉnh trọng số.
15. **Mẫu lời mời theo nguồn.** Mỗi nguồn một mẫu có nút sao chép: lãnh đạo hệ sinh thái giới thiệu, đồng môn nhắn 1:1, mời CLB đồng chủ nhà, tin đầu tiên trên LinkedIn có câu cho từ chối.
16. **Rủi ro và Nguồn.** Rủi ro kèm dấu hiệu và cách xử lý (sự kiện thành giao lưu, chấm điểm cảm tính, nghẽn chẩn đoán, khách nguội, phương án bị mang đi, vi phạm dữ liệu, lẫn vai với đối tác). Nguồn có link và câu ghi rõ đâu là ước tính.

## Thuật toán sale

Mục tiêu: một con số duy nhất là xác suất ký hợp đồng đầu tiên trong 6 tháng, để quyết định ở ba cổng mời, chẩn đoán, viết phương án.

- Mười biến chấm 1 tới 5, mỗi biến có mô tả mức 1, 3, 5 và một việc làm để tăng: Nỗi đau 1,2; Khả năng giải 0,9; Quy mô và ngân sách 0,8; Thẩm quyền 1,0; Độ nghiêm túc 1,1; Độ thân 0,7; Sự kiện kích hoạt 0,7; Chất lượng nguồn 0,4; Sẵn sàng dữ liệu 0,35; Tương tác thực tế 0,5. Tổng trọng số 7,65. Trước sự kiện, Độ nghiêm túc và Tương tác để mức 3.
- Điểm tổng = −6,32 + tổng (trọng số × điểm ÷ 5); xác suất = hàm logistic của điểm tổng, nhân hệ số chặn: Thẩm quyền ≤ 2 nhân 0,5; Nỗi đau ≤ 1 nhân 0,4; Ngân sách ≤ 1 nhân 0,4; Khả năng giải ≤ 1 nhân 0,3. Kiểm tra: mọi biến mức 3 khoảng 15%, mức 4 khoảng 45%, mức 5 khoảng 79%.
- Nhóm: A từ 40%, B 25 tới dưới 40%, C 12 tới dưới 25%, D dưới 12%. Quyết định: A giữ ghế mọi buổi đúng chủ đề, từ buổi hai miễn phí, chẩn đoán ngay có Founder; B tối đa 2 buổi, chẩn đoán sau buổi hai; C một buổi khi còn ghế; D chỉ nhận bản tin, chấm lại sau 90 ngày. Viết phương án khi vẫn nhóm A sau chẩn đoán và Thẩm quyền, Độ nghiêm túc từ mức 4.
- Công cụ: 4 tới 5 hồ sơ mẫu theo nguồn, thanh trượt cho 10 biến, khung kết quả có xác suất, thanh đo có vạch ngưỡng, nhóm, giá trị kỳ vọng bằng xác suất nhân giá hợp đồng, cảnh báo điều kiện chặn, quyết định ba cổng, ba việc tăng xác suất nhiều nhất (tính bằng chênh xác suất khi tăng một mức).
- Biểu đồ tương quan: một ô nhỏ cho mỗi biến, đường xác suất khi biến đó đi 1 tới 5 và giữ nguyên biến khác, chấm vị trí hiện tại, ghi mức tăng từ 1 lên 5. Tên biến đặt bằng HTML trên SVG để không đè chữ.
- Ghi rõ trọng số là khởi điểm; sau 40 tới 50 khách đi hết phễu thì chạy lại hồi quy logistic trên dữ liệu CRM.

## Dự báo theo thuật toán

- Bảng nguồn có ô nhập số lượng và phần trăm nhóm A, B, C (D tự tính) và tỷ lệ ký kịp trong quý suy ra từ sale cycle. Nguồn giới thiệu tính theo số khách đã dự nhân tỷ lệ giới thiệu, lặp vài vòng.
- Mỗi nhóm có tỷ lệ riêng: nhận lời dự, số buổi mỗi người, vào chẩn đoán, nhận phương án, ký hợp đồng. Mặc định khởi điểm: A 65%, 1,8 buổi, 60%, 70%, 55%; B 45%, 1,2, 35%, 50%, 40%; C 25%, 1, 12%, 30%, 25%. Kịch bản thận trọng nhân 0,75, bứt phá nhân 1,2, trần 95%.
- Giới hạn năng lực: ghế bằng số buổi nhân ghế mỗi buổi, xếp A rồi B rồi C; số ca chẩn đoán có trần, xếp theo cùng thứ tự. Hiển thị nhu cầu so với chỗ có, phần bị cắt, cần thêm bao nhiêu buổi, bao nhiêu ca phải chờ quý sau.
- Đầu ra: doanh thu ký trong quý (phí phương án cộng hợp đồng đã trừ phí), tiền về (phí cộng tạm ứng), pipeline quý sau, thanh phễu sáu tầng, bảng theo nhóm điểm, bảng tỷ lệ trong phần mở rộng. Số đầu trang, số trên bản đồ funnel và hai P&L cùng lấy từ một hàm tính.

## Văn phong

- Viết thành đoạn văn đàng hoàng, có chủ ngữ vị ngữ, giải thích vì sao, không viết kiểu gạch đầu dòng vắn tắt gãy gọn. Gạch đầu dòng chỉ dùng cho danh sách thật.
- Mọi tên gọi tắt nội bộ (ví dụ trà dữ liệu, Signature) phải có chú thích lần đầu xuất hiện.
- Khi viết cho người trong tổ chức: ở vai Sao, xưng tôi; chỗ thiếu dữ liệu thành giả định hoặc đề xuất, không viết đang chờ dữ liệu. Khi lời khuyên khác input của Sao (ví dụ NDA ký sớm hơn, không cào dữ liệu), viết thẳng là đề xuất của tôi và lý do.
- Mọi con số ước tính có câu ghi giả định và việc cần kiểm lại với ai.

## Trình bày và kiểm tra

- Một trang HTML tự chứa, dùng bộ màu và font của doanh nghiệp (theo báo cáo phân tích), nền xanh cho bảng và mục trọng tâm, lớp phủ xanh mờ, mục xen kẽ nền nhạt và nền navy. Hero: tiêu đề là luận điểm, đoạn dẫn, 4 con số từ mô hình, lịch quý dạng lưới tuần bằng HTML (cuộn ngang trên điện thoại), danh sách sự kiện đánh số bên dưới.
- Mục lục dính trên cùng. Bảng dài xếp dọc trên điện thoại. Thanh trượt có nhãn, nút nhóm dùng aria-pressed.
- Ưu tiên HTML thay vì chữ trong SVG để tránh đè chữ. Trước khi publish chạy Chrome headless ở 1280px, 390px và chế độ tối; dò chữ đè bằng cách so khung của các nút chữ hiển thị (bỏ phần tử bị ẩn như details đóng); kiểm không lỗi script, không cuộn ngang; chụp từng mục và xem lại bằng mắt.
- Publish thành Artifact riêng tư. Không ghi đè link đang public bằng nội dung nội bộ: nếu link đã public, báo Sao chuyển về riêng tư hoặc tạo Artifact mới.
- Sau khi publish, trả lời Sao ngắn: kết quả dự báo chính, điểm nghẽn năng lực, những chỗ lời khuyên khác input của Sao, việc cần kiểm lại.

## Nối với hệ skill

- Trước: `he-nghien-cuu` cho tín hiệu thị trường và người cần gặp; `phan-tich-doanh-nghiep` cho báo cáo gốc.
- Sau: dựng thành công cụ vận hành thật (CRM chấm điểm, nhắc việc theo cổng) bằng `kien-truc-he-thong-van-hanh` và `build-app-van-hanh`; mẫu tin Zalo bằng `crm-zalo` hoặc `zalo-zbs-template`.
- Ví dụ tham chiếu: Phương án bán hàng TCP, Business Consulting qua Tiệc trà và hội đồng C-Sherpa, quý 1/2027.