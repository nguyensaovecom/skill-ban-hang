# Mô hình dữ liệu, máy trạng thái và chỉ số của CRM

## Mục lục
1. Thực thể lõi
2. Định danh khách hàng xuyên kênh
3. Máy trạng thái lead
4. Máy trạng thái deal
5. Phân công và sở hữu
6. Task và đồng hồ nhắc việc
7. Từ điển sự kiện tối thiểu
8. Chỉ số sale
9. Biến thể theo mô hình bán

## 1. Thực thể lõi

| Thực thể | Là gì | Trường chính |
|---|---|---|
| Khách hàng | Một người hoặc một hộ mua | mã, tên, số điện thoại chuẩn hóa, nguồn đầu tiên, người sở hữu, nhãn, trạng thái đồng ý nhận tin |
| Tổ chức | Công ty của khách B2B | mã, tên, mã số thuế, ngành, quy mô, người sở hữu |
| Liên hệ | Người thuộc một tổ chức | mã, tổ chức, vai trò trong quyết định mua |
| Danh tính kênh | Một tài khoản của khách trên một kênh | mã khách, loại kênh, mã người dùng trên kênh, kênh nào của doanh nghiệp, thời điểm liên kết |
| Lead | Một lần quan tâm chưa đủ chuẩn | mã, khách, nguồn, chiến dịch, nhu cầu, trạng thái, người sở hữu |
| Deal | Một cơ hội bán đã đủ chuẩn | mã, khách hoặc tổ chức, giá trị, bước, xác suất, ngày dự kiến chốt, người sở hữu, lý do thua |
| Hội thoại | Một luồng trò chuyện với khách trên một kênh | mã, danh tính kênh, người phụ trách, tin cuối, ai đang nợ trả lời |
| Tin nhắn | Một tin vào hoặc ra | mã, hội thoại, chiều, loại, nội dung, người gửi, mẫu tin, trạng thái gửi |
| Hoạt động | Cuộc gọi, cuộc gặp, ghi chú | mã, đối tượng liên quan, loại, kết quả, người làm |
| Task | Việc cần làm có hạn | mã, đối tượng liên quan, người sở hữu, hạn, trạng thái, sinh bởi luật nào |
| Báo giá | Đề xuất giá gửi khách | mã, deal, phiên bản, tổng tiền, trạng thái |
| Đơn hàng hoặc hợp đồng | Kết quả của deal thắng | mã, deal, giá trị, trạng thái thanh toán |
| Sản phẩm, gói dịch vụ | Thứ đem bán | mã, tên, giá, nhóm |
| Mẫu tin | Nội dung tin đã chuẩn hóa | mã, kênh, loại, nội dung, biến, trạng thái duyệt |
| Kịch bản chăm sóc | Chuỗi tin theo sự kiện | mã, điều kiện vào, các bước, điều kiện dừng |
| Sự đồng ý | Bản ghi khách cho phép hoặc từ chối | mã khách, kênh, loại tin, trạng thái, thời điểm, nguồn |
| Nhân sự, nhóm | Người dùng nội bộ | mã, vai, nhóm, danh tính kênh nội bộ |

Mọi bảng có mã nội bộ không đổi, thời điểm tạo và sửa, người tạo và sửa, và không xóa cứng. Nếu làm sản phẩm cho nhiều doanh nghiệp, mọi bảng có thêm mã doanh nghiệp và mọi truy vấn lọc theo mã đó.

Lead và deal tách nhau khi phễu có bước sàng lọc rõ. Với bán lẻ đơn giản, gộp thành một thực thể cơ hội để giảm phức tạp.

## 2. Định danh khách hàng xuyên kênh

Đây là phần khó nhất của CRM Zalo và phải thiết kế đầu tiên.

Vấn đề: cùng một người có nhiều mã khác nhau. Mã người dùng với Zalo Bot, mã người dùng với từng OA, tài khoản Zalo cá nhân mà sale kết bạn, số điện thoại trên đơn hàng. Các mã Zalo này không tự khớp với nhau và phần lớn không kèm số điện thoại.

Cách giải:

- Bảng danh tính kênh giữ mọi mã ngoài, mỗi dòng trỏ về một khách.
- Khóa gộp chính là số điện thoại đã chuẩn hóa về một định dạng duy nhất. Khóa phụ là email.
- Thu số điện thoại một cách tự nhiên và có sự đồng ý: khách bấm chia sẻ số trong OA, điền form, đặt hàng, hoặc sale nhập khi khách đọc.
- Chưa có số điện thoại thì tạo khách tạm gắn với danh tính kênh. Khi có số, gộp vào khách đã có.
- Mỗi lần gộp ghi sự kiện kèm hai mã cũ, để gỡ được khi gộp nhầm.
- Không tự gộp khi chỉ trùng tên. Trùng tên thì đề xuất cho người quyết.
- Một số điện thoại dùng chung cho nhiều người trong một hộ hoặc một công ty là có thật. Cho phép đánh dấu ngoại lệ.

Tra tài liệu hiện hành của từng kênh Zalo để biết mã người dùng có phạm vi thế nào và có cách nào lấy số điện thoại hợp lệ.

## 3. Máy trạng thái lead

| Trạng thái | Nghĩa | Sự kiện đưa vào | Đồng hồ |
|---|---|---|---|
| Mới | Vừa vào, chưa ai chạm | Tin đầu tiên từ khách, form, nhập từ nguồn khác | Quá 15 phút trong giờ làm thì nhắc người sở hữu, quá 2 giờ thì báo trưởng nhóm |
| Đã liên hệ | Đã có phản hồi đầu tiên từ phía mình | Tin ra hoặc cuộc gọi ra được ghi nhận | Quá 2 ngày không có tương tác thì tạo task follow |
| Đang tìm hiểu | Khách đã trả lời, đang trao đổi nhu cầu | Khách trả lời sau phản hồi đầu tiên | Quá 3 ngày im lặng thì nhắc |
| Đủ chuẩn | Có nhu cầu, có khả năng mua, đúng đối tượng | Sale xác nhận bằng một nút, hoặc đủ các trường bắt buộc | Tự tạo deal |
| Không đủ chuẩn | Sai đối tượng, không nhu cầu | Sale chọn lý do | Đưa vào nhóm nuôi dưỡng nếu phù hợp |
| Mất liên lạc | Hết số lần follow theo luật mà không phản hồi | Hệ thống tự chuyển | Đưa vào kịch bản chăm lại sau một khoảng |

Các ngưỡng thời gian là điểm khởi đầu. Chốt lại theo thực tế của từng doanh nghiệp và ghi vào Build Brief.

## 4. Máy trạng thái deal

Mẫu cho bán B2B dịch vụ. Mỗi bước có sự kiện bằng chứng để hệ thống tự chuyển.

| Bước | Sự kiện bằng chứng để vào | Điều kiện | Tự động khi vào |
|---|---|---|---|
| Khám phá nhu cầu | Lead đủ chuẩn | Có người sở hữu | Tạo task hẹn trao đổi |
| Đã hẹn | Có lịch hẹn được tạo | Có thời điểm và người tham gia | Nhắc trước giờ hẹn, gửi xác nhận cho khách |
| Đã gặp | Lịch hẹn qua và sale xác nhận đã diễn ra, hoặc có biên bản | | Tạo task gửi báo giá, agent tóm tắt nội dung |
| Đã gửi báo giá | Báo giá được gửi qua hệ thống | Báo giá ở trạng thái đã duyệt nội bộ | Bắt đầu đồng hồ follow báo giá |
| Thương lượng | Khách phản hồi về báo giá | | Nếu có yêu cầu giảm giá vượt ngưỡng thì tạo thẻ duyệt |
| Chờ ký hoặc chờ cọc | Khách xác nhận đồng ý | | Tạo task chuẩn bị hợp đồng |
| Thắng | Hợp đồng ký hoặc tiền cọc về | Có chứng từ | Tạo đơn hoặc dự án, bàn giao sang triển khai, báo nhóm |
| Thua | Khách từ chối, hoặc quá hạn theo luật | Bắt buộc chọn lý do thua | Đưa vào kịch bản chăm lại nếu lý do cho phép |

Luật chung:

- Deal không nhảy cóc về phía trước nếu thiếu bằng chứng của bước giữa, trừ khi quản lý cho phép và có ghi lý do.
- Mỗi bước có thời gian tối đa. Quá thì nhắc người sở hữu, quá nữa thì báo quản lý. Deal đứng yên là tín hiệu cần can thiệp.
- Lý do thua chọn từ danh sách cố định: giá, thời điểm, chọn bên khác, không còn nhu cầu, không liên lạc được, khác. Danh sách này là nguồn của báo cáo thắng thua.
- Mở lại deal thua tạo một deal mới liên kết với deal cũ, không sửa lịch sử.
- Xác suất theo bước lấy từ tỷ lệ chuyển đổi thật trong dữ liệu sau vài tháng, không lấy từ cảm giác.

Khi không bắt được bằng chứng tự động, dùng thao tác nhẹ nhất: một nút trên thẻ việc trong chat.

## 5. Phân công và sở hữu

- Mỗi lead và deal luôn có đúng một người sở hữu. Không có trạng thái vô chủ quá vài phút.
- Luật chia lead: xoay vòng, theo khu vực, theo nguồn, theo tải đang giữ, hoặc theo ai nhận trước. Chọn một luật chính và ghi rõ.
- Người sở hữu vắng mặt hoặc quá tải thì luật tự chuyển sang người kế tiếp.
- Chuyển giao giữa hai người tạo bản tóm tắt bàn giao tự sinh, người nhận xác nhận.
- Khách cũ quay lại thì về người sở hữu cũ nếu còn làm việc, trừ khi luật nói khác.
- Tranh chấp sở hữu có người phân xử được chỉ định và có log.

## 6. Task và đồng hồ nhắc việc

- Task sinh từ luật, không trông vào trí nhớ của sale. Mỗi lần chuyển trạng thái sinh task tiếp theo.
- Mỗi sáng sale nhận danh sách việc hôm nay qua chat, xếp theo mức ưu tiên: khách đang chờ trả lời, việc quá hạn, việc tới hạn hôm nay.
- Task đóng tự động khi hành động tương ứng xảy ra. Sale gửi tin cho khách thì task follow tự đóng.
- Nhắc theo ba nấc: nhắc người sở hữu, nhắc lại, leo thang cho trưởng nhóm. Chỉ nhắc trong giờ làm việc.
- Chống nhắc dồn dập: gom các nhắc của cùng một người vào một tin theo nhịp.
- Trường ai đang nợ trả lời trên mỗi hội thoại là nguồn của danh sách khách đang chờ, chỉ số quan trọng nhất hằng ngày.

## 7. Từ điển sự kiện tối thiểu

```
lead.created            lead.assigned           lead.first_response_sent
lead.qualified          lead.disqualified       lead.lost_contact
deal.created            deal.stage_changed      deal.won            deal.lost
quote.sent              quote.viewed            quote.accepted
message.received        message.sent            message.delivery_failed
conversation.assigned   conversation.waiting_customer   conversation.waiting_staff
task.created            task.completed          task.overdue        task.escalated
approval.requested      approval.granted        approval.rejected
customer.identity_linked   customer.merged      customer.unmerged
consent.granted         consent.revoked
sequence.entered        sequence.step_sent      sequence.exited
payment.received
```

Mỗi sự kiện theo mẫu chung của hub trong skill kiến trúc, có người thực hiện, đối tượng, kênh, và giá trị trước sau.

## 8. Chỉ số sale

Cây chỉ số: doanh thu = số lead đủ chuẩn × tỷ lệ chốt × giá trị deal trung bình, cộng doanh thu từ khách cũ.

| Nhóm | Chỉ số | Tính từ |
|---|---|---|
| Kết quả | Doanh thu thắng, số deal thắng, giá trị trung bình | deal.won |
| Phễu | Tỷ lệ chuyển đổi từng bước, thời gian ở mỗi bước, độ dài chu kỳ bán | deal.stage_changed |
| Pipeline | Giá trị đang mở theo bước, độ phủ so với chỉ tiêu, deal đứng yên | trạng thái deal |
| Tốc độ | Thời gian phản hồi đầu tiên, tỷ lệ phản hồi trong ngưỡng | lead.created, lead.first_response_sent |
| Kỷ luật | Số khách đang chờ trả lời, task quá hạn, tỷ lệ follow đúng hạn | conversation, task |
| Hoạt động | Số hội thoại, số báo giá gửi, số cuộc hẹn theo người | message, quote, hoạt động |
| Nguồn | Lead, tỷ lệ đủ chuẩn, tỷ lệ chốt và doanh thu theo nguồn và chiến dịch | lead, deal |
| Thắng thua | Tỷ lệ thắng, lý do thua theo tỷ trọng | deal.won, deal.lost |
| Kênh Zalo | Tỷ lệ gửi thành công, tỷ lệ phản hồi theo mẫu tin, tỷ lệ rút đồng ý | message, consent |
| Khách cũ | Tỷ lệ mua lại, khách lâu không tương tác, hiệu quả kịch bản chăm lại | payment, sequence |

Ai nhận gì:

- Sale: việc hôm nay, khách đang chờ, tiến độ chỉ tiêu của mình, đẩy mỗi sáng và khi có khách mới.
- Trưởng nhóm: khách đang chờ quá ngưỡng, deal đứng yên, pipeline theo người, đẩy đầu ngày và cảnh báo tức thời.
- Chủ doanh nghiệp: doanh thu và pipeline so với kế hoạch, tỷ lệ chốt, ba cảnh báo lớn nhất, đẩy hằng ngày và hằng tuần.

Thời gian phản hồi đầu tiên và số khách đang chờ là hai chỉ số sớm có tác động rõ nhất tới tỷ lệ chốt. Làm hai chỉ số này trước mọi thứ khác.

## 9. Biến thể theo mô hình bán

| | B2B chu kỳ dài | B2C khối lượng lớn |
|---|---|---|
| Thực thể chính | Tổ chức, liên hệ, deal | Khách hàng, đơn hàng |
| Phễu | Nhiều bước, có báo giá và hợp đồng | Ngắn, từ hỏi tới đặt hàng |
| Mức tự động | Hệ thống nhắc và soạn, người làm phần chính | Tự động nhiều: trả lời câu hỏi thường gặp, xác nhận đơn, chăm sau bán |
| Kênh Zalo chính | Zalo của sale kèm bot nhóm nội bộ, OA cho thông báo | OA, ZBS, Zalo Bot |
| Chỉ số trọng tâm | Pipeline, tỷ lệ chốt, chu kỳ | Thời gian phản hồi, tỷ lệ chuyển đổi, mua lại |
| Agent hữu ích nhất | Tóm tắt cuộc gặp, soạn báo giá, chấm deal | Lễ tân hiểu ý định, soạn trả lời, phân loại |
