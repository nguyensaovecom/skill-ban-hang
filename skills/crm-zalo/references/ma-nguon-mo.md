# Tự xây hay dựa trên CRM mã nguồn mở

Đọc file này khi quyết định nền của CRM. Mọi repo nhắc ở đây phải đi qua `kiem-tra-repo` trước khi clone hay cài.

## Mục lục
1. Ba hướng đi
2. Bảng quyết định
3. Twenty
4. Các lựa chọn khác
5. Giấy phép và việc làm dịch vụ cho khách
6. Cách nối Zalo vào một CRM có sẵn
7. Khuyến nghị cho Sao

## 1. Ba hướng đi

| Hướng | Là gì | Được | Mất |
|---|---|---|---|
| A. Tự xây lõi gọn | Dựng lõi CRM theo `mo-hinh-crm.md` trên stack mặc định của `build-app-van-hanh` | Vừa khít nhu cầu, Zalo là trung tâm, nhẹ, toàn quyền, không vướng giấy phép | Tự làm mọi thứ, kể cả phần tẻ nhạt như phân quyền, nhập xuất, tìm kiếm |
| B. Dựa trên CRM mã nguồn mở | Tự chạy một CRM có sẵn, thêm lớp Zalo và automation bên ngoài | Có ngay giao diện, đối tượng tùy biến, pipeline, phân quyền, API | Phải trông một hệ thống nặng hơn, học mô hình của nó, ràng buộc giấy phép, Zalo chỉ là phần gắn thêm |
| C. Lark Base làm lõi | Bảng, view, automation, Base app của Lark | Nhanh nhất, không code, đội đang dùng Lark thì không phải mở thêm gì | Giới hạn số dòng và automation, khó làm logic phức tạp, phụ thuộc Lark |

## 2. Bảng quyết định

| Câu hỏi | Nghiêng về A | Nghiêng về B | Nghiêng về C |
|---|---|---|---|
| Quy mô đội sale | Dưới 30 người | Trên 30 người, nhiều nhóm | Dưới 15 người |
| Zalo quan trọng tới đâu | Là kênh gần như duy nhất | Một trong nhiều kênh | Kênh chính nhưng khối lượng nhỏ |
| Nhu cầu CRM chuẩn như email, lịch, nhiều pipeline, báo cáo tùy biến | Ít | Nhiều | Vừa |
| Ai trông hệ thống | Có Claude và một người kỹ thuật bán thời gian | Có người kỹ thuật vận hành server | Không có ai kỹ thuật |
| Làm sản phẩm bán cho nhiều khách | Phù hợp, toàn quyền về giấy phép | Phải xét kỹ giấy phép | Không phù hợp |
| Thời gian tới bản dùng được | 3 tới 6 tuần | 2 tới 4 tuần cho phần CRM, cộng thời gian nối Zalo | 1 tới 2 tuần |
| Khối lượng dữ liệu | Tới vài triệu bản ghi | Lớn | Nhỏ, theo giới hạn gói Lark |

Các mốc thời gian là ước lượng để so sánh giữa các hướng, không phải cam kết.

Cách kết hợp hay dùng: bắt đầu bằng C để chạy thử quy trình trong vài tuần và học tình huống thật, rồi chuyển sang A khi quy trình đã ổn. Hoặc dùng B làm nơi sale và quản lý thao tác, còn n8n lo toàn bộ phần Zalo và đồng hồ nhắc việc.

## 3. Twenty

Repo `twentyhq/twenty`. Ghi nhận ngày 10/11/2026, cần kiểm lại trước khi dùng.

- **Là gì.** CRM mã nguồn mở, tự mô tả là lựa chọn mở thay cho Salesforce, thiết kế cho AI. Khoảng 58 nghìn sao trên GitHub.
- **Công nghệ.** TypeScript, NestJS, PostgreSQL, Redis, hàng đợi BullMQ ở phía server. React ở phía giao diện.
- **Tự chạy.** Docker Compose. Cần một máy chủ có PostgreSQL và Redis, tức là nặng hơn stack Cloudflare mặc định và cần người trông.
- **Khả năng.** Đối tượng và trường tùy biến, view, workflow, agent và chat AI có sẵn, API. Có mô hình app viết bằng code: khai báo đối tượng, trường, view, agent, hàm logic bằng `twenty-sdk`, tạo khung bằng `npx create-twenty-app`. Repo có kèm skill cho các công cụ code bằng AI.
- **Giấy phép.** Phần lớn theo AGPLv3. Một số tệp đánh dấu Enterprise theo giấy phép thương mại riêng. Một số gói theo MIT, gồm bộ công cụ phát triển app như twenty CLI, twenty-sdk, create-twenty-app, thư viện giao diện twenty-ui và các app mẫu.

Hợp khi: khách cần một CRM đầy đủ kiểu doanh nghiệp, có người vận hành server, và Zalo là một trong vài kênh.

Chưa hợp khi: doanh nghiệp nhỏ muốn thứ nhẹ, Zalo là gần như toàn bộ, không có ai trông máy chủ.

Việc cần làm trước khi chọn Twenty:

1. Chạy `kiem-tra-repo`. Repo rất lớn nên phần đọc bằng mắt tập trung vào script cài, Docker Compose, phần gọi mạng ra ngoài và telemetry.
2. Dựng thử trên môi trường tách biệt, không dùng dữ liệu thật.
3. Kiểm ba điểm quyết định: API và webhook có đủ để n8n ghi và nghe sự kiện deal không, mô hình app có cho thêm thực thể danh tính kênh, hội thoại, sự đồng ý không, và tiếng Việt hiển thị ra sao.
4. Đọc tệp LICENSE hiện hành và xét mục 5.

Sao có gửi một video giới thiệu một repo CRM mã nguồn mở. Nội dung video chưa đọc được khi viết file này, nên Twenty ở đây là ứng viên được chọn vì phổ biến nhất, chưa chắc là repo trong video. Khi Sao cho biết tên repo, đánh giá repo đó theo đúng khung của mục này.

## 4. Các lựa chọn khác

Nêu để so sánh, chưa kiểm tra chi tiết. Tra hiện trạng và giấy phép trước khi cân nhắc.

| Tên | Đặc điểm sơ bộ |
|---|---|
| EspoCRM | PHP, nhẹ, tự chạy dễ, lâu đời |
| SuiteCRM | PHP, đầy đủ kiểu doanh nghiệp, nặng |
| Odoo CRM | Một phần của bộ ERP Odoo, hợp khi cần cả kho, kế toán |
| Atomic CRM | Bộ khung CRM bằng React, gọn, hợp làm điểm xuất phát để tự xây |
| Chatwoot | Không phải CRM mà là hộp thư đa kênh mã nguồn mở, đáng xem cho phần hộp thư chung |

## 5. Giấy phép và việc làm dịch vụ cho khách

Phần này là đọc hiểu để biết chỗ cần hỏi, không phải tư vấn pháp lý.

- **AGPLv3**: nếu sửa mã và cho người khác dùng qua mạng, phải công bố mã đã sửa cho những người dùng đó theo cùng giấy phép. Chạy nguyên bản cho nội bộ một công ty thì đơn giản. Sửa lõi rồi đem làm dịch vụ cho nhiều khách thì phải xét kỹ.
- Cách giảm ràng buộc: không sửa lõi. Viết phần riêng thành app theo mô hình app của Twenty, hoặc thành dịch vụ bên ngoài nói chuyện với CRM qua API. Phần Zalo, bộ máy gửi tin, n8n nằm ngoài và thuộc về mình.
- Tệp đánh dấu Enterprise không dùng được nếu không có giấy phép thương mại.
- Trước khi Sao đóng gói một giải pháp dựa trên mã AGPL để bán cho khách của GrowthOps, nên có ý kiến của người làm luật.
- Hướng A không có các ràng buộc này, và là lý do chính để chọn A khi mục tiêu là làm sản phẩm.

## 6. Cách nối Zalo vào một CRM có sẵn

Dùng khi đi hướng B. CRM giữ khách hàng, deal, pipeline. Lớp Zalo nằm ngoài:

```
Zalo ──► n8n ──► bảng riêng: danh tính kênh, hội thoại, tin nhắn, sự đồng ý, log sự kiện
                  │
                  ├─ gọi API của CRM: tìm hoặc tạo khách, tạo lead, ghi hoạt động, đổi bước deal
                  └─ nghe webhook của CRM: deal đổi bước, task tới hạn ──► bộ máy gửi tin ──► Zalo
```

- Bảng danh tính kênh, hội thoại, sự đồng ý đặt ở database riêng hoặc thành đối tượng tùy biến trong CRM, tùy CRM cho phép tới đâu.
- CRM là nguồn sự thật của khách hàng và deal. Lớp ngoài là nguồn sự thật của tin nhắn và sự đồng ý.
- Mã khách của CRM lưu trong bảng danh tính kênh để nối hai bên.
- Chống vòng lặp: thay đổi do n8n ghi vào CRM không được kích hoạt lại chính luồng đó.
- Máy trạng thái theo sự kiện vẫn chạy ở n8n: sự kiện Zalo vào, n8n quyết định chuyển bước, rồi gọi API của CRM để đổi.

## 7. Khuyến nghị cho Sao

Mục tiêu Sao nêu là một CRM mà kênh gửi chính là Zalo, có nối Zalo và Zalobot, và Sao làm giải pháp cho nhiều khách qua GrowthOps.

Với mục tiêu đó, điểm xuất phát hợp lý là hướng A: tự xây lõi gọn theo `mo-hinh-crm.md`, n8n lo lớp Zalo, PWA và bot cho sale. Lý do: Zalo là trung tâm chứ không phải phần gắn thêm, không vướng AGPL khi nhân bản cho nhiều khách, chạy trên hạ tầng nhẹ không cần người trông server, và khớp với những gì Sao đã làm ở các dự án ZaloCRM trước.

Dùng Twenty hoặc một CRM mã nguồn mở khác làm nguồn tham khảo về mô hình dữ liệu, cách tổ chức pipeline và giao diện, và chọn hướng B cho khách nào thật sự cần một CRM doanh nghiệp đầy đủ.

Đây là khuyến nghị ban đầu dựa trên mục tiêu đã nêu. Năm quyết định phải chốt sớm trong SKILL.md có thể đổi kết luận này.
