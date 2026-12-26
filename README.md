# Bộ Video Đại Tấn Tài

Bộ này giúp Claude làm video cho Đại Tấn Tài: 8 kiểu video, luật video, và cách dựng của hai bản mẫu 03 và 08.

## Cài vào máy (Windows)

Máy cần có sẵn Claude và Xưởng Video. Nhạc nền của kiểu 03 và 08 lấy từ kho nhạc của Xưởng Video, không kèm trong bộ này.

1. Mở thư mục Claude của bác.
2. Bấm vào thanh địa chỉ của thư mục, gõ `powershell` rồi bấm Enter. Một cửa sổ chữ hiện ra.
3. Dán đúng câu dưới đây rồi bấm Enter:

```
irm https://raw.githubusercontent.com/giadungmophamnd-cpu/video-dai-tan-tai/main/cai.ps1 | iex
```

4. Đợi tới khi thấy chữ "ĐÃ CÀI XONG".
5. Đóng hẳn Claude, mở lại ở đúng thư mục đó.

## Dùng

Gõ cho Claude, ví dụ:

```
Làm video dạng 4 trong bộ Video Đại Tấn Tài
```

Nói «dạng 4», «kiểu 4» hay «kiểu 04» đều được. 8 kiểu:

1. Chuyên gia chia sẻ
2. Hướng dẫn thực hành
3. Minh họa AI
4. Thử nghiệm so sánh
5. Phỏng vấn khách hàng
6. Phóng sự hành trình
7. Quảng cáo sản phẩm
8. Người mẫu AI cầm sản phẩm giới thiệu và bán hàng

Câu đầy đủ của từng kiểu nằm ở mục (d) trong tệp kiểu đó.

## Cập nhật

1. Chạy lại đúng câu cài ở trên.
2. Bản cũ được cất vào thư mục `.claude\skills-sao-luu`, có ghi ngày giờ. Không có gì bị xóa.
3. Video, ảnh và mẫu riêng của bác không bị đụng tới.

## Máy Mac

Chưa có câu cài cho máy Mac. Nhờ người hỗ trợ chép thư mục `skill/video-dai-tan-tai` vào `.claude/skills/` trong thư mục Claude của bác.

## Lưu ý

Logo và ảnh sản phẩm trong bộ là của Công ty Đại Tấn Tài, người khác không được dùng.
