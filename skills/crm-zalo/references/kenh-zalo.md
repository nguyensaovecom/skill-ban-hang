# Kênh Zalo, luật gửi tin và bộ máy gửi tin

Chính sách, hạn mức và giá của Zalo đổi thường xuyên. File này cho khung quyết định. Trước khi cam kết với khách, tra tài liệu hiện hành của từng kênh. Chi tiết hai node Zalo cho n8n nằm ở `n8n.md` của skill kiến trúc. Soạn mẫu tin ZBS thì nạp skill `zalo-zbs-template`.

## Mục lục
1. Bốn kênh Zalo
2. Chọn kênh theo việc
3. Sự đồng ý
4. Bộ máy gửi tin
5. Kịch bản chăm sóc
6. Hộp thư chung cho đội sale
7. Chat nội bộ của đội sale
8. Rủi ro và phương án dự phòng
9. Việc cần xác nhận trước khi build

## 1. Bốn kênh Zalo

| Kênh | Bản chất | Mạnh ở | Giới hạn chính |
|---|---|---|---|
| Zalo Bot | Bot trên Zalo Bot Platform, API chính thức | Dựng nhanh, miễn phí, hợp cho bot nội bộ và trả lời tự động | Người dùng phải tự bắt đầu trò chuyện với bot. Trong nhóm chỉ nhận tin khi được nhắc tên hoặc được trả lời. Chat nhóm còn thử nghiệm |
| Zalo OA | Trang chính thức của doanh nghiệp, API chính thức | Danh tính thương hiệu, hội thoại tư vấn với người đã quan tâm, nhiều tính năng | Chỉ nhắn được cho người đã quan tâm hoặc đã tương tác, trong khung thời gian quy định. Một số tính năng cần gói trả phí và OA đã xác thực |
| ZBS, tên cũ là ZNS | Tin theo mẫu gửi tới số điện thoại, qua OA | Chạm được khách chưa quan tâm OA, hợp cho xác nhận đơn, nhắc lịch, chăm sóc | Trả phí theo tin. Mẫu phải được Zalo duyệt theo phân loại. Nội dung bị kiểm soát chặt |
| Zalo cá nhân | Tài khoản của sale, qua API không chính thức | Là nơi sale và khách thật sự nói chuyện. Đọc được mọi tin, gửi dưới tên người thật | Vi phạm điều khoản Zalo, có thể bị khóa vĩnh viễn. Chỉ dùng theo điều kiện trong skill kiến trúc |

Zalo Mini App là lựa chọn thêm khi cần giao diện cho khách ngay trong Zalo, ví dụ tra đơn, tích điểm, đặt lịch.

## 2. Chọn kênh theo việc

| Việc | Kênh ưu tiên | Dự phòng |
|---|---|---|
| Khách hỏi lần đầu | OA, hoặc Zalo Bot cho mô hình nhỏ | Form trên web |
| Sale tư vấn một một | OA có chia hội thoại cho nhân viên | Zalo cá nhân của sale, hệ thống chỉ ghi nhận |
| Xác nhận đơn, báo giao hàng, nhắc lịch hẹn | ZBS | Tin tư vấn OA nếu trong khung thời gian |
| Chăm sau bán, xin đánh giá | ZBS loại chăm sóc, hoặc tin OA | |
| Chăm lại khách cũ | ZBS theo mẫu phù hợp, có đồng ý | Sale nhắn tay theo danh sách hệ thống đề xuất |
| Khuyến mãi, quảng bá | Tin truyền thông của OA tới người quan tâm, mẫu ZBS loại được phép | Không dùng Zalo cá nhân |
| Thông báo và thẻ việc cho đội sale | Zalo Bot nhắn riêng, hoặc Lark | Nhóm Zalo có bot |
| Lệnh và truy vấn nội bộ | Zalo Bot nhắn riêng | Lark bot |
| Ghi nhận hội thoại sale với khách | OA API | Zalo cá nhân qua node không chính thức, có điều kiện |

Quy tắc xương sống: thiết kế sao cho nếu Zalo cá nhân bị cắt ngay hôm nay, CRM vẫn chạy được các luồng chính qua OA, ZBS và Zalo Bot.

Thực tế ở nhiều doanh nghiệp Việt Nam, sale bán hàng trên Zalo cá nhân và khách quen với điều đó. Lộ trình thường là: bắt đầu bằng ghi nhận nhẹ, ví dụ sale báo cho bot bằng lệnh ngắn hoặc chuyển tiếp tin, song song đưa điểm chạm đầu tiên của khách mới về OA, rồi chuyển dần hội thoại sang OA có chia cho từng nhân viên.

## 3. Sự đồng ý

- Mỗi khách có trạng thái đồng ý theo từng kênh và từng loại tin: giao dịch, chăm sóc, quảng cáo.
- Ghi nguồn của sự đồng ý: quan tâm OA, đánh dấu trên form, đồng ý khi đặt hàng, nói với sale.
- Tin giao dịch gắn với đơn hàng hoặc dịch vụ khách đang dùng thì gửi được trên cơ sở giao dịch đó. Tin quảng cáo cần đồng ý riêng.
- Mọi tin quảng cáo có cách từ chối rõ ràng. Từ chối có hiệu lực ngay trên mọi kịch bản.
- Khách chặn hoặc bỏ quan tâm là một sự kiện rút đồng ý, hệ thống tự cập nhật.
- Lưu bằng chứng đồng ý đủ lâu để trả lời khi có khiếu nại.

Việt Nam có quy định về chống tin nhắn rác và Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 hiệu lực từ 01/01/2026. Skill này không thay tư vấn pháp lý. Trong Blueprint luôn có mục về sự đồng ý và khuyên khách xác nhận với pháp chế.

## 4. Bộ máy gửi tin

Mọi tin ra, dù do người bấm hay do kịch bản, đi qua một cửa duy nhất. Không có đường tắt.

Trình tự kiểm cho mỗi tin:

1. **Có quyền gửi không.** Người hoặc luồng gửi có được nhắn cho khách này không.
2. **Có đồng ý không.** Loại tin này, kênh này, khách này.
3. **Kênh có cho phép không.** Còn trong khung thời gian tương tác không, mẫu đã duyệt chưa, khách có danh tính trên kênh đó không.
4. **Có đúng lúc không.** Trong khung giờ được gửi, không vào giờ nghỉ, không vào ngày khách đã chọn tránh.
5. **Có dồn dập không.** Giới hạn số tin tự động mỗi khách theo ngày và tuần. Khách đang trò chuyện với sale thì tạm dừng tin tự động.
6. **Có trùng không.** Cùng nội dung, cùng khách, trong khoảng ngắn thì bỏ.
7. **Hạn mức kênh.** Còn hạn mức gửi của OA và của mẫu không, tốc độ gửi có trong ngưỡng không.
8. **Ngân sách.** Tin trả phí có trong trần chi phí ngày không.

Qua hết thì chọn kênh theo bảng ưu tiên, gửi, ghi kết quả. Không qua thì ghi lý do bị chặn. Tỷ lệ bị chặn theo lý do là một chỉ số cần theo dõi.

Sau khi gửi:

- Ghi trạng thái: đã gửi, đã nhận, đã xem nếu kênh cho biết, lỗi.
- Lỗi tạm thời thì thử lại có giới hạn. Lỗi vĩnh viễn như khách chặn thì cập nhật hồ sơ và không thử lại.
- Gửi lỗi qua kênh chính thì thử kênh dự phòng nếu luật cho phép.
- Khách trả lời thì dừng kịch bản tự động và giao hội thoại cho người.

Với Zalo cá nhân, nếu được dùng: tốc độ gửi rất thấp, có độ trễ ngẫu nhiên, không gửi cho người chưa từng trò chuyện, và có công tắc tắt toàn bộ ngay lập tức.

Có một công tắc dừng khẩn cấp cho toàn bộ tin tự động, và một công tắc cho từng kịch bản.

## 5. Kịch bản chăm sóc

Mỗi kịch bản có: điều kiện vào, các bước kèm khoảng chờ, điều kiện dừng, kênh và mẫu tin cho từng bước, chỉ số đo.

| Kịch bản | Vào khi | Các bước mẫu | Dừng khi |
|---|---|---|---|
| Chào khách mới | Khách quan tâm OA hoặc nhắn lần đầu | Chào, hỏi nhu cầu, báo có người hỗ trợ | Khách trả lời, chuyển cho sale |
| Follow báo giá | Báo giá đã gửi | Ngày 2 hỏi thăm, ngày 5 gợi ý trao đổi, ngày 10 hỏi lần cuối | Khách phản hồi, deal đổi bước |
| Nhắc lịch hẹn | Có lịch hẹn | Trước 1 ngày, trước 2 giờ | Hẹn bị hủy hoặc đổi |
| Sau mua | Đơn hoàn tất | Cảm ơn và hướng dẫn, ngày 3 hỏi thăm, ngày 7 xin đánh giá | Khách khiếu nại, chuyển cho người |
| Mua lại theo chu kỳ | Tới chu kỳ dùng hết ước tính | Nhắc, gợi ý đặt lại | Khách đặt hàng |
| Chăm lại khách cũ | Quá số ngày không tương tác | Hỏi thăm có giá trị, đề nghị phù hợp | Khách phản hồi hoặc từ chối |
| Sinh nhật, dịp đặc biệt | Tới ngày | Một tin chúc | |

Luật viết kịch bản:

- Mỗi tin phải có lý do để khách muốn nhận. Tin chỉ để nhắc mình tồn tại thì bỏ.
- Tối đa ba tới bốn tin cho một kịch bản. Sau đó dừng hẳn hoặc chuyển cho người.
- Một khách chỉ ở trong một kịch bản bán hàng tại một thời điểm. Có thứ tự ưu tiên giữa các kịch bản.
- Sale thấy được khách của mình đang ở kịch bản nào và dừng được bằng một thao tác.
- Mẫu tin ZBS đi qua quy trình duyệt của Zalo. Tính thời gian duyệt vào kế hoạch.
- Đo từng bước: tỷ lệ gửi được, tỷ lệ phản hồi, tỷ lệ rút đồng ý. Bước nào làm tăng rút đồng ý thì sửa hoặc bỏ.

## 6. Hộp thư chung cho đội sale

Khi hội thoại với khách đi qua OA, CRM cần một hộp thư chung:

- Mỗi hội thoại có một người phụ trách. Hội thoại mới được chia theo luật phân công.
- Hiện rõ ai đang nợ trả lời và đã chờ bao lâu.
- Bên cạnh hội thoại là hồ sơ khách, deal đang mở, lịch sử mua, task.
- Agent gợi ý câu trả lời và tóm tắt hội thoại dài. Sale sửa rồi gửi.
- Chuyển hội thoại cho người khác kèm ghi chú nội bộ mà khách không thấy.
- Mẫu trả lời nhanh dùng chung cho cả đội.
- Dùng tốt trên điện thoại, vì sale trả lời trên điện thoại. Dựng dạng PWA.

Nếu doanh nghiệp đã dùng công cụ hộp thư OA có sẵn, cân nhắc giữ công cụ đó và chỉ kéo sự kiện về CRM, thay vì dựng lại.

## 7. Chat nội bộ của đội sale

Bot nội bộ là giao diện chính của CRM với sale và quản lý:

- Nhắn riêng cho từng sale: việc hôm nay, khách mới được giao, nhắc follow, khách đang chờ.
- Thẻ việc có nút: nhận, đã xử lý, hẹn lại, chuyển người.
- Thẻ duyệt cho quản lý: giảm giá, ngoại lệ.
- Lệnh ngắn: tra khách theo số điện thoại, xem pipeline, ghi chú nhanh vào một deal.
- Bản tin theo vai đầu ngày và cuối ngày.

Zalo Bot nhắn riêng hợp cho việc này hơn bot trong nhóm, vì trong nhóm bot chỉ nhận tin khi được nhắc tên. Nếu đội đã dùng Lark, thẻ tương tác của Lark làm việc này tốt hơn.

## 8. Rủi ro và phương án dự phòng

| Rủi ro | Dấu hiệu | Phương án |
|---|---|---|
| Tài khoản Zalo cá nhân bị khóa | Mất kết nối, đăng nhập lại bị từ chối | Luồng chính đã ở OA và ZBS. Hồ sơ và lịch sử nằm ở CRM, không nằm ở Zalo |
| OA bị hạn chế vì khiếu nại | Tỷ lệ chặn và báo xấu tăng | Theo dõi tỷ lệ rút đồng ý, dừng kịch bản gây phản ứng |
| Mẫu ZBS bị từ chối | Trạng thái duyệt | Soạn theo skill `zalo-zbs-template`, có mẫu thay thế |
| Zalo đổi chính sách hoặc API | Lỗi lạ, thông báo từ Zalo | Lớp kênh tách khỏi lõi CRM, đổi kênh không đổi lõi. Kiểm tài liệu mỗi phiên |
| Chi phí ZBS vượt dự tính | Chi phí ngày | Trần chi phí, ưu tiên tin trong khung miễn phí |
| Gửi nhầm hàng loạt | | Chạy thử trên nhóm nhỏ, duyệt trước khi gửi lô lớn, công tắc dừng |

Kênh ngoài Zalo làm dự phòng cho thông báo quan trọng: SMS hoặc email.

## 9. Việc cần xác nhận trước khi build

Tra tài liệu hiện hành và ghi kết quả vào Build Brief:

- Khung thời gian OA được nhắn tư vấn sau tương tác cuối của khách, và hạn mức tin theo gói OA.
- Phân loại mẫu ZBS hiện hành, giá mỗi tin, thời gian duyệt.
- Cách lấy số điện thoại của người dùng OA một cách hợp lệ.
- Phạm vi mã người dùng của OA và của Zalo Bot, có khớp giữa các kênh không.
- Zalo Bot: bot của khách đã vào nhóm được chưa, hạn mức gửi.
- OA của khách đã xác thực chưa, đang ở gói nào.
- Khách đang dùng công cụ bên thứ ba nào cho OA, ví dụ CNV, và công cụ đó có API hoặc webhook không.
