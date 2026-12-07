---
name: "bo-may-video-growthops"
description: "Mở lại bộ máy sản xuất video ngắn của NINA Ecom Center và làm tiếp đúng chỗ đang dở. Dùng khi Sao gõ /bo-may-video-growthops, 'làm tiếp video NEC', 'AI Video Gen'."
---

# Bộ máy video ngắn - NINA Ecom Center

Bộ máy (bản quyền tác giả Ngô Hữu Hải) đã cài sẵn trên máy Windows của Sao. Skill này chỉ giúp mở lại nhanh; mọi quy trình nằm trong chính folder bộ máy. Không tách, in lại hay phát hành lại nội dung của bộ.

## Vị trí
- Folder bộ máy: `D:\AI Video Gen\Bo may video - NINA Ecom Center`
- Thành phẩm đưa lên Google Drive folder "AI Video Gen": https://drive.google.com/drive/folders/1dwc5sIvJYc4DC_NqFWdWpEDpn74cPf0P

## Khi được gọi
1. Kiểm tra cuộc trò chuyện đã nối với máy tính và có folder `D:\AI Video Gen` chưa (get_device_info). Chưa có thì xin quyền truy cập đúng folder này (device_request_folder_access). Không có công cụ máy tính thì nhắc Sao mở cuộc trò chuyện trong ứng dụng Claude trên máy tính.
2. Đọc `BAT DAU TAI DAY.md` và `00_He thong/tien_do.md` trong folder bộ máy, rồi làm theo đúng hướng dẫn ở đó (mục "Mỗi lần được mở lại": báo giai đoạn hiện tại, việc đang chờ duyệt, việc nên làm tiếp).
3. Chạy lệnh `may.py` trong `07_Cong cu dung` bằng công cụ chạy lệnh trên máy (device_bash).

## Khi công cụ chạy lệnh trên máy báo lỗi (Workspace unavailable)
- Chép đúng các file cần cho bước đang làm lên môi trường cloud (device_stage_files), giữ nguyên cấu trúc thư mục, chạy `may.py` ở đó, rồi chép kết quả về đúng chỗ (device_commit_files, kèm expectedMtimeMs).
- Cài thư viện: `pip install --break-system-packages -r requirements.txt` và `edge-tts` khi cần.
- Giọng Edge trên cloud cần trỏ chứng chỉ proxy: trước khi gọi edge_tts, đặt `certifi.where = lambda: '/root/.ccr/ca-bundle.crt'`.
- Báo Sao một dòng là đang chạy qua cloud, file quay thô lớn sẽ chậm hơn.

## Đã chốt
- Nguồn giọng: Microsoft Edge miễn phí (`giong.nguon = edge`), giọng cụ thể chốt ở Giai đoạn 3.
- Trả lời bằng tiếng Việt dễ hiểu, dùng thẳng thuật ngữ tiếng Anh cần thiết, không viết tiếng Việt kèm tiếng Anh trong ngoặc.