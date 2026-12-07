---
name: zalo-zbs-template
description: Viết, kiểm tra và gửi duyệt mẫu tin ZBS/ZNS Zalo OA đúng quy định kiểm duyệt của Zalo, và dựng mẫu tin trên CNV CDP (hub.cnvcdp.com). Dùng skill này BẤT CỨ KHI NÀO người dùng nhắc tới mẫu tin ZBS, ZNS, Zalo OA, tin nhắn chăm sóc khách hàng qua Zalo, Tag 1/Tag 2/Tag 3, mẫu tin bị Zalo từ chối, lỗi CT_7/CT_13/IMG_14/IMG_17/VAR/CTA/PROMO, hoặc khi dựng kịch bản CDP có bước gửi tin Zalo — kể cả khi họ không nói rõ chữ "ZBS". Skill chứa quy định kiểm duyệt đầy đủ, format nội dung đã được Zalo duyệt, cách xử lý từng mã lỗi và quy trình thao tác trên CNV CDP.
---

# Mẫu tin ZBS Zalo OA — quy cách viết & gửi duyệt

Zalo kiểm duyệt mẫu tin rất chặt và trả lỗi theo mã. Phần lớn thời gian lãng phí trong dự án ZBS đến từ việc gửi duyệt rồi bị trả về nhiều vòng. Skill này gói lại quy định của Zalo cùng format nội dung đã thực chiến qua nhiều vòng duyệt, để viết đúng ngay từ lần đầu.

Nguyên tắc bao trùm: **Zalo coi mẫu tin là một thông báo giao dịch/dịch vụ, không phải một mẩu quảng cáo.** Mọi quy định bên dưới đều xuất phát từ đó — tin phải định danh được người nhận, nói đúng một việc, và mọi thứ mang tính chào mời đều phải có minh chứng công khai.

## Bước 0 — Trước khi viết bất cứ chữ nào

Xác định 3 thứ, vì chúng quyết định toàn bộ phần còn lại:

1. **Tag (Cấp độ)** — xem `references/tag-rules.md`. Chọn sai Tag là lý do bị từ chối phổ biến nhất.
2. **Tham số định danh** — mỗi tin phải nhận diện được người nhận. Tag 1 và Tag 2 bắt buộc tên khách hàng + ít nhất 1 tham số dạng mã (mã đơn hàng / mã khách hàng / mã hợp đồng / mã lịch hẹn). Nếu không có tên khách hàng thì cần tối thiểu 3 tham số định danh.
3. **Có yếu tố ưu đãi / quà tặng / sự kiện không?** Nếu có, cần một **đường link công khai** mô tả chương trình đó trước khi gửi duyệt (xem phần "Bài minh chứng").

## Format nội dung — dùng mặc định cấu trúc này

Cấu trúc dưới đây qua được kiểm duyệt ổn định vì nó tách bạch phần "câu chuyện" và phần "dữ liệu":

```
TIÊU ĐỀ:      MỘT CỤM VIẾT HOA NGẮN, KHÔNG CHỨA THAM SỐ
              vd: THÔNG BÁO CỘNG ĐIỂM

VĂN BẢN 1:    1–2 câu, nêu đúng việc đang thông báo. Không tham số, không link, không số điện thoại.
              vd: Kính gửi quý khách, Kalina Catering đã cộng điểm thành viên cho đơn hàng đã hoàn tất của quý công ty.

BẢNG:         TOÀN BỘ tham số nằm ở đây, mỗi dòng một nhãn tiếng Việt rõ nghĩa
              Tên khách hàng    <customer_name>
              Mã khách hàng     <customer_id>
              Hạng thành viên   <rank>
              Mã đơn hàng       <order_code>
              Điểm được cộng    <point>

VĂN BẢN 2:    1–2 câu đóng, nêu cách khách sử dụng quyền lợi / cách liên hệ.
              vd: Điểm được dùng để đổi ưu đãi cho các sự kiện tiếp theo. Quý khách vui lòng
                  quan tâm Zalo OA ... để tra cứu số dư điểm.

NÚT:          Quan tâm OA (hoặc URL/SĐT — link và SĐT CHỈ được đặt ở nút, không đặt trong nội dung)
```

Vì sao đưa hết tham số xuống bảng: nhãn ở cột trái chính là "tiền tố làm rõ" mà Zalo yêu cầu ở quy định VAR. Khi tham số nằm lẫn trong câu văn, người kiểm duyệt phải tự suy ra ý nghĩa và rất hay đánh rớt. Bảng cũng làm tin dễ đọc trên điện thoại.

## Quy tắc viết câu

- **Không dùng "anh/chị"** để xưng hô. Dùng "quý khách", "khách hàng", "bạn", hoặc biến giới tính. Đây là lỗi CT_7, dính rất nhiều mẫu.
- Tiếng Việt có dấu, đúng chính tả, không viết tắt, không icon, không ký tự đặc biệt.
- Không đặt link hay số điện thoại trong nội dung — chỉ ở nút thao tác (CTA).
- Không dùng từ khẳng định tuyệt đối: "nhất", "duy nhất", "tốt nhất", "số một", "cam kết", "chắc chắn" — trừ khi có minh chứng.
- Ngắn. Mỗi khối văn bản 1–2 câu. Zalo đánh rớt tin dài dòng vì khó xác định mục đích.

## Tham số

- Đặt tên không dấu, không khoảng trắng, nối bằng `_`, bọc trong `<>`: `<customer_name>`, `<order_code>`.
- Mỗi tham số phải có nhãn tiếng Việt rõ nghĩa ở bảng.
- **Không dùng tham số kiểu "Tên sản phẩm / Thương hiệu" để chứa tên doanh nghiệp khách hàng** — Zalo từ chối với lý do "vui lòng không sử dụng Doanh nghiệp `<company_name>`". Muốn định danh doanh nghiệp thì dùng **mã khách hàng** kiểu Mã số.
- Bảng đối chiếu kiểu tham số của CNV CDP nằm ở `references/cnv-cdp-workflow.md`.

## Bài minh chứng cho ưu đãi (rất hay bị bỏ sót)

Nếu tin nhắc tới ưu đãi, quà tặng, sự kiện, chương trình thành viên, khoá học, học bổng — Zalo yêu cầu **đường link công khai chứa thông tin đó**, dán vào ô **Ghi chú cho kiểm duyệt**. Không có link là bị trả về, kể cả khi nội dung đã ghi đủ thể lệ.

Bài viết cần có, tối thiểu:

1. Tên chương trình và đối tượng áp dụng
2. **Thể lệ** — khách tham gia bằng cách nào
3. **Quyền lợi** — được gì, giá trị bao nhiêu
4. **Điều kiện áp dụng** — giá trị đơn tối thiểu, số lần, phạm vi
5. **Thời hạn** — ngày kết thúc cụ thể
6. **Cách thức liên hệ / đăng ký**

Kèm theo, nội dung tin phải nói rõ **phương thức liên hệ**, ví dụ "quý khách quan tâm Zalo OA ... hoặc phản hồi tin nhắn này để được hỗ trợ đăng ký". Thiếu câu này Zalo cũng trả về.

Hướng dẫn đăng bài trên Haravan: `references/haravan-blog.md`.

## Hình ảnh

- Tỉ lệ **16:9**, khuyến nghị 1200x675, dung lượng **dưới 500KB**, định dạng JPG/PNG/GIF.
- **Chỉ dùng ảnh gốc chụp ngang.** Ảnh dọc khi ép về 16:9 sẽ bị cắt mất chủ thể và dính lỗi IMG_17 "hình ảnh phải hiển thị toàn bộ, không bị cắt xén".
- Ảnh phải **liên quan trực tiếp** tới nội dung tin (IMG_14). Tin về teabreak thì dùng ảnh bàn teabreak, đừng dùng ảnh món tráng miệng cho có.
- Tin chúc mừng sinh nhật / lễ tết **bắt buộc có hình ảnh** kèm quà tặng hợp lệ.

## Checklist trước khi bấm Gửi duyệt

Chạy hết checklist này; mỗi dòng tương ứng một mã lỗi thật đã gặp:

- [ ] Không còn chữ "anh/chị" ở tiêu đề lẫn nội dung *(CT_7)*
- [ ] Có tên khách hàng + ít nhất 1 tham số dạng mã *(CT_13 / CT_T1 / CT_T2)*
- [ ] Mọi tham số nằm trong bảng, có nhãn tiếng Việt rõ nghĩa *(VAR_1)*
- [ ] Không có link / số điện thoại trong nội dung *(CTA_1)*
- [ ] Ảnh ngang 16:9, dưới 500KB, liên quan nội dung *(IMG_14, IMG_17)*
- [ ] Tag chọn đúng mục đích tin *(CT_T1/T2/T3)*
- [ ] Nếu có ưu đãi: đủ thể lệ + điều kiện + thời hạn trong nội dung *(CT_T3)*
- [ ] Nếu có ưu đãi: đã dán link bài minh chứng vào Ghi chú kiểm duyệt
- [ ] Nếu có ưu đãi: nội dung có nêu cách liên hệ / đăng ký
- [ ] Nếu phát mã giảm giá cụ thể: dùng **Mẫu ZBS Voucher**, không dùng ZBS Tuỳ chỉnh *(PROMO_1)*
- [ ] Ghi chú kiểm duyệt mô tả rõ: tin gửi khi nào, cho ai, vì sao

## Khi mẫu tin bị từ chối

Mở chi tiết mẫu tin, đọc nguyên văn dòng "Lý do bị từ chối" — Zalo ghi rất cụ thể và thường gộp nhiều lỗi trong một dòng, phân tách bằng dấu `;`. Xử lý **từng vế một**, đừng chỉ sửa vế đầu.

Tra ý nghĩa mã lỗi và cách xử lý ở `references/error-codes.md`.

Mẫu đang ở trạng thái *Đang duyệt* thì hệ thống khoá, không sửa được. Chỉ có 2 lựa chọn: chờ Zalo trả kết quả, hoặc tạo mẫu mới đã chuẩn hoá và bỏ mẫu cũ.

## Thao tác trên CNV CDP

Quy trình dựng mẫu, các bẫy giao diện, cách xử lý khi cửa sổ trình duyệt bị ẩn: `references/cnv-cdp-workflow.md`.

## Tài liệu tham chiếu

| File | Nội dung |
|---|---|
| `references/tag-rules.md` | Phân loại Tag 1/2/3, trường hợp sử dụng, yêu cầu riêng từng Tag |
| `references/error-codes.md` | Bảng mã lỗi Zalo và cách sửa cụ thể |
| `references/haravan-blog.md` | Cách viết & đăng bài minh chứng trên Haravan, lấy link |
| `references/cnv-cdp-workflow.md` | Dựng mẫu trên hub.cnvcdp.com, kiểu tham số, chi phí, bẫy giao diện |
| `references/content-examples.md` | Bộ mẫu nội dung thật cho các kịch bản trước bán / sau bán |
