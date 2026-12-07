# Phân loại Tag (Cấp độ) mẫu tin ZBS

Chọn Tag theo **mục đích thật của tin**, không theo mong muốn tiết kiệm chi phí. Zalo đối chiếu nội dung với Tag; lệch là trả về.

## Tag 1 — GIAO DỊCH (TRANSACTION)

Tin gắn với một giao dịch cụ thể đã hoặc đang xảy ra.

**Bắt buộc:** tên khách hàng + ít nhất 1 tham số định danh (mã đơn hàng, mã đăng ký, mã hoá đơn, mã lịch hẹn, ngày mua). Không có tên khách hàng thì cần ≥3 tham số định danh.

**Dùng cho:**
- Mã xác thực, OTP
- Xác nhận đơn hàng, lịch hẹn, đăng ký dịch vụ
- Xác nhận tham gia chương trình khuyến mãi (bắt buộc nêu cách khách đã đăng ký)
- Nhắc hẹn: tái khám, bảo dưỡng, thanh toán — **không** bao gồm nhắc tái tục/gia hạn
- Thông báo trạng thái giao dịch, thanh toán, biến động số dư
- Yêu cầu thanh toán → bắt buộc dùng **Mẫu Yêu cầu thanh toán**; số tài khoản phải đứng tên doanh nghiệp sở hữu OA

## Tag 2 — CHĂM SÓC KHÁCH HÀNG (CUSTOMER_CARE)

Cập nhật hoạt động, chính sách, quyền lợi. **Không** được upsell hay cross-sell.

**Bắt buộc:** tên khách hàng + ít nhất 1 tham số định danh. Không có tên thì ≥3 tham số.

**Dùng cho:**
- Thông báo cập nhật: tích luỹ điểm, tiến độ học tập, chuyển đổi kênh/app
  - Chuyển đổi kênh bắt buộc có thông báo công khai trên website
  - Chuyển sang Zalo OA thì **không** được đặt CTA mời quan tâm OA
- Yêu cầu cập nhật chính sách, cập nhật tài khoản, cảnh báo rủi ro
- Khảo sát nhu cầu / đánh giá dịch vụ — nếu có quà hoặc voucher thì phải nêu thể lệ, điều kiện, hạn sử dụng
- Quyền lợi khách hàng thân thiết:
  - Chúc mừng sinh nhật: bắt buộc có hình ảnh + quà tặng/ưu đãi theo chính sách loyalty **công khai**, và dán link chính sách vào ghi chú kiểm duyệt
  - Thông báo quyền lợi tài khoản: chính sách phải công khai trên website
  - Thông báo trả thưởng: nêu rõ khách đã tham gia chương trình nào, đính kèm chi tiết
  - Tặng voucher sau giao dịch: dùng **Mẫu Voucher**

## Tag 3 — HẬU MÃI (PROMOTION)

Quảng bá, upsell, cross-sell, mời mua, gửi ưu đãi.

**Bắt buộc:** tên khách hàng. Nội dung phải nêu rõ **thể lệ + điều kiện + hạn sử dụng**. Kèm **link công khai** của chương trình trong ghi chú kiểm duyệt và **cách thức liên hệ/đăng ký** trong nội dung.

**CTA số điện thoại:** dùng đầu số 1800/1900. Đầu số khác phải chứng minh là hotline doanh nghiệp.

**Cấm từ ngữ:** "nhất", "duy nhất", "tốt nhất", "số một", "cam kết", "chắc chắn sẽ khỏi" nếu không có minh chứng.

**Dùng cho:**
- Giới thiệu sản phẩm/dịch vụ mới, mã giảm giá, chương trình khuyến mãi
- Quảng bá kênh — chỉ được quảng bá Zalo OA và Zalo Mini App
- Mời tái tục/gia hạn → bắt buộc **Mẫu Yêu cầu thanh toán**
- Chúc mừng Lễ Tết: bắt buộc có hình ảnh + quà tặng/ưu đãi hợp lệ. Mẫu lễ tết không kèm ưu đãi **không được hỗ trợ**.
  - Dịp được công nhận: Tết Dương lịch, Tết Nguyên Đán, 14/2, 8/3, 29/4, 30/4, 1/5, Ngày của Mẹ, 1/6, Ngày của Cha, 2/9, Trung thu, 20/10, Halloween, 20/11, Black Friday, Giáng sinh

## Ngành nghề có yêu cầu riêng

Một số ngành phải nộp giấy phép mới được dùng Tag 3, hoặc bị cấm hoàn toàn. Nếu khách thuộc các nhóm này, kiểm tra kỹ trước khi hứa tiến độ:

- **Bắt buộc giấy phép cho Tag 3:** thẩm mỹ viện, spa/xăm hình, mỹ phẩm, thực phẩm chức năng, thuốc/khám chữa bệnh/thiết bị y tế
- **Rượu bia dưới 15 độ:** nội dung bắt buộc thêm "Sản phẩm không dành cho người dưới 18 tuổi"
- **Phong thuỷ/tử vi:** cấm nội dung mê tín, thần thánh hoá sản phẩm
- **Cấm Tag 3 hoàn toàn:** rượu bia ≥15 độ, sữa thay thế cho trẻ dưới 24 tháng, thuốc kê đơn, sản phẩm người lớn, thuốc lá, vũ khí, tiền ảo, quyền chọn nhị phân, đa cấp, timeshare, cờ bạc/cá cược, hàng giả, mê tín dị đoan
