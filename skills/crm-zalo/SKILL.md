---
name: "crm-zalo"
description: Chuyên đề thiết kế và xây CRM lấy Zalo làm kênh gửi chính, nối Zalo Bot, Zalo OA, ZBS và Zalo cá nhân. Dùng skill này BẤT CỨ KHI NÀO Sao nhắc tới CRM, MiniCRM, ZaloCRM, quản lý lead, pipeline, deal, chăm sóc khách hàng, chăm lại khách cũ, gửi tin Zalo cho khách, Zalobot, Zalo OA, kịch bản chăm sóc, phân công sale, nhắc follow, báo cáo sale, hoặc cân nhắc dùng CRM mã nguồn mở như Twenty, kể cả khi chỉ nói làm hệ thống quản lý khách. Skill chứa mô hình dữ liệu CRM, máy trạng thái lead và deal, ma trận kênh Zalo và luật gửi tin, bộ máy gửi tin có kiểm soát, chỉ số sale, và cách chọn giữa tự xây với mã nguồn mở. Luôn đi cùng kien-truc-he-thong-van-hanh và build-app-van-hanh, và gọi kiem-tra-repo trước khi cài repo CRM nào.
---

# CRM kênh Zalo

## Định nghĩa sản phẩm

Một CRM mà nhân sự gần như không phải mở để nhập liệu. Khách và nhân sự trò chuyện trên Zalo như bình thường. Hệ thống nghe các sự kiện từ Zalo, tự ghi hồ sơ, tự chuyển trạng thái deal, tự nhắc việc, và gửi tin chăm sóc qua đúng kênh Zalo được phép. Quản lý nhận con số qua chat và mở dashboard khi cần đào sâu.

Ba điều làm nó khác một CRM thông thường:

1. **Zalo là kênh chính, không phải tích hợp phụ.** Mọi khách hàng có danh tính Zalo, mọi tương tác Zalo là sự kiện của CRM.
2. **Trạng thái đổi theo sự kiện thật.** Deal sang bước mới vì có tin nhắn, có báo giá gửi đi, có tiền về, không phải vì sale kéo thẻ.
3. **Gửi tin có kỷ luật.** Mỗi tin đi qua một bộ máy kiểm quyền gửi, sự đồng ý, tần suất và khung giờ. Đây là thứ giữ cho tài khoản và thương hiệu không bị khóa.

## Vị trí trong bộ skill

Skill này là chuyên đề. Phương pháp chung nằm ở `kien-truc-he-thong-van-hanh`: chẩn đoán gốc, bản đồ tình huống, chấm điểm automation, hub dữ liệu, cây chỉ số, n8n, Lark. Phần dựng nằm ở `build-app-van-hanh`. Skill này cung cấp những gì đặc thù của CRM và Zalo để hai skill kia không phải nghĩ lại từ đầu.

Thứ tự làm một dự án CRM:

1. Chạy 7 bước của skill kiến trúc, dùng các file của skill này làm điểm xuất phát cho mô hình dữ liệu, máy trạng thái, kênh và chỉ số.
2. Quyết định tự xây hay dựa trên mã nguồn mở theo `references/ma-nguon-mo.md`.
3. Viết Blueprint và Build Brief.
4. Build theo `build-app-van-hanh`.

## Năm quyết định phải chốt sớm

Hỏi Sao hoặc khách năm điều này trước khi thiết kế, vì chúng đổi hẳn kiến trúc:

1. **Bán cho ai.** B2B chu kỳ dài, B2C khối lượng lớn, hay cả hai. Quyết định mô hình deal và mức tự động.
2. **Zalo nào.** Sale đang dùng Zalo cá nhân, doanh nghiệp có OA chưa, có dùng được Zalo Bot không. Quyết định kênh nào làm xương sống. Xem `references/kenh-zalo.md`.
3. **Dữ liệu gốc ở đâu.** Đã có Haravan, KiotViet, CNV, Lark Base hay bắt đầu từ số không. Quyết định nguồn sự thật của khách hàng và đơn hàng.
4. **Một doanh nghiệp hay nhiều.** Xây cho một công ty, hay làm sản phẩm bán cho nhiều khách của GrowthOps. Quyết định có tách dữ liệu theo từng khách ngay từ đầu không.
5. **Ai trông hệ thống.** Quyết định độ phức tạp chấp nhận được.

## Khi nào đọc file nào

| Việc | File |
|---|---|
| Thực thể, định danh khách, máy trạng thái lead và deal, phân công, chỉ số sale | `references/mo-hinh-crm.md` |
| Chọn kênh Zalo, luật gửi tin, sự đồng ý, bộ máy gửi tin, kịch bản chăm sóc | `references/kenh-zalo.md` |
| Tự xây hay dùng mã nguồn mở, đánh giá Twenty và các lựa chọn khác | `references/ma-nguon-mo.md` |

## Kiến trúc tham chiếu

```
Khách trên Zalo
   │  Zalo Bot · Zalo OA và ZBS · Zalo cá nhân của sale
   ▼
n8n: nhận sự kiện, chuẩn hóa, chống trùng, ghi log thô
   ▼
Lõi CRM: định danh khách → hồ sơ → máy trạng thái deal → đồng hồ nhắc việc
   │                    │
   │                    └─ Agent trên Claude: hiểu tin, tóm tắt, soạn nháp, chấm lead
   ▼
Bộ máy gửi tin: kiểm quyền, đồng ý, tần suất, khung giờ → chọn kênh → gửi → ghi kết quả
   ▼
Sale và quản lý: thẻ việc và thẻ duyệt trên chat nội bộ, PWA, dashboard
```

Lõi CRM đặt ở database của hub hoặc Lark Base tùy quy mô, theo bảng chọn nơi lưu trữ của skill kiến trúc. Chat nội bộ của đội sale có thể là nhóm Zalo có bot, hoặc Lark nếu đội đã dùng Lark.

## Lằn ranh riêng của CRM Zalo

- **Không gửi tin hàng loạt cho người chưa đồng ý.** Tin quảng cáo tới người chưa cho phép vừa vi phạm quy định về tin rác và dữ liệu cá nhân, vừa làm khóa tài khoản.
- **Kênh chính thức làm xương sống.** Zalo cá nhân qua API không chính thức chỉ là luồng phụ, trên tài khoản đã chấp nhận rủi ro, theo đúng điều kiện trong skill kiến trúc.
- **Sale là người nói chuyện, hệ thống là người nhớ.** Không dùng bot giả làm người thật trong hội thoại bán hàng. Tin tự động phải nhận ra được là tin tự động khi ngữ cảnh đòi hỏi.
- **Hội thoại là dữ liệu cá nhân.** Lưu có mục đích, có thời hạn, có phân quyền, và khách biết.
- **Đo sale để giúp sale.** Chỉ số hành động trả về cho chính người sale trước, quản lý sau. Dữ liệu hành động cho biết tương quan, không dùng làm căn cứ duy nhất để thưởng phạt.

## Bộ skill liên kết

Năm skill làm việc như một bộ. Khi skill này được gọi, hoặc Sao nhắc tới một skill trong bộ, xem việc đang làm có chạm tới các skill còn lại không và nạp chúng bằng công cụ Skill mà không cần Sao nhắc.

| Skill | Nạp khi |
|---|---|
| `kien-truc-he-thong-van-hanh` | Luôn nạp khi thiết kế hoặc đổi phạm vi CRM. Chứa phương pháp, hub dữ liệu, chỉ số, n8n và hai node Zalo, Lark, PWA |
| `build-app-van-hanh` | Khi bắt đầu dựng |
| `kiem-tra-repo` | Trước khi clone hoặc cài Twenty, node cộng đồng, hay bất kỳ repo nào |
| `brief-app` | Sao bắt đầu một dự án mới hoặc đưa ý tưởng còn thô: thu brief qua bảng chọn và trang Phiếu Brief App trước khi làm |

Skill có sẵn nên dùng kèm: `zalo-zbs-template` khi soạn và gửi duyệt mẫu tin ZBS, `cnv-cdp-loyalty` khi khách dùng CNV, `growthops-bd-partnership-os` khi CRM phục vụ đội BD của NEC.

Nếu một skill trong bộ không có trong danh sách skill của phiên, nói với Sao là skill đó chưa được cài và làm phần còn lại.
