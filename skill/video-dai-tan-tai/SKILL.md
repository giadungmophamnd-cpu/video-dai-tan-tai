---
name: video-dai-tan-tai
description: Bộ 8 kiểu video và luật video của Công ty Đại Tấn Tài. Dùng khi người dùng nói "dạng 1" đến "dạng 8" (hoặc "dạng X", ví dụ "làm dạng 4"), "kiểu 1" đến "kiểu 8", "kiểu 01" đến "kiểu 08" (hoặc "kiểu 0X"), có hay không kèm "trong bộ Video Đại Tấn Tài"; khi người dùng nói "làm video Đại Tấn Tài", "làm video theo bộ Đại Tấn Tài", hoặc nhờ sửa, dựng, kiểm một video của Đại Tấn Tài.
---

# Bộ Video Đại Tấn Tài

Trả lời và báo cáo bằng tiếng Việt đơn giản, đánh số, không dùng bảng.

## Luôn làm theo thứ tự này

1. Đọc toàn bộ `references/QUY_TRINH_CHUAN.md` (luật video, bảy bước, bảng kiểm). Đọc lại mỗi lần làm video, không làm theo trí nhớ.
2. Đọc tệp kiểu tương ứng trong `references/kieu-video/`. Kế hoạch mẫu và lời mẫu trong bộ chỉ là nháp. Trước khi tạo video phải gửi bác bản lời đã sửa theo luật, bác duyệt rồi mới tạo; chưa duyệt thì không tạo. Các tệp kiểu:
   1. `01_chuyen-gia-chia-se.md`
   2. `02_huong-dan-thuc-hanh.md`
   3. `03_minh-hoa-ai.md`
   4. `04_thu-nghiem-so-sanh.md`
   5. `05_phong-van-khach-hang.md`
   6. `06_phong-su-hanh-trinh.md`
   7. `07_quang-cao-san-pham.md`
   8. `08_nguoi-mau-ai-cam-san-pham.md`
3. Cách gọi kiểu: «dạng N», «kiểu N», «kiểu 0N» cùng nghĩa, đều ứng với tệp kiểu số N ở trên (ví dụ «dạng 4», «kiểu 4», «kiểu 04» đều là `04_thu-nghiem-so-sanh.md`). Người dùng nói số ngoài 1–8 hoặc chưa nói kiểu nào thì hỏi lại, kèm danh sách 8 kiểu, mỗi kiểu một dòng:
   1. Chuyên gia chia sẻ
   2. Hướng dẫn thực hành
   3. Minh họa AI
   4. Thử nghiệm so sánh
   5. Phỏng vấn khách hàng
   6. Phóng sự hành trình
   7. Quảng cáo sản phẩm
   8. Người mẫu AI cầm sản phẩm giới thiệu và bán hàng
4. Nghiên cứu thị trường, đối thủ: `references/PHU_LUC_NGHIEN_CUU_THI_TRUONG.md`.

## Luật không được bỏ

1. Lời và công dụng chỉ lấy theo tờ rơi và câu người dùng đã duyệt. Thiếu thì hỏi.
2. Kế hoạch mẫu và lời mẫu trong bộ chỉ là nháp. Trước khi tạo video phải gửi bác bản lời đã sửa theo luật, bác duyệt rồi mới tạo; chưa duyệt thì không tạo. Có cảnh AI thì người dùng duyệt cả ảnh mẫu. Tạo clip AI: mỗi lần một clip, báo số lượt sẽ tốn, chờ đồng ý.
3. Không tự đăng. Không ghi đè, không xóa video và tư liệu có sẵn.
4. Công cụ báo chặn theo khu vực hay chính sách thì dừng và báo, không lách.

## Tệp dựng (kiểu 03 và 08)

1. Cách dùng: đọc `scripts/CACH_DUNG.md` trước khi chạy.
2. Chạy bằng Python của Xưởng: đường dẫn ở mục `python` trong `.claude/xuong-video.json`.
3. Mỗi video một thư mục dự án có `ke-hoach.json` riêng, chép từ `scripts/vi-du/` rồi sửa. Không sửa tệp trong `scripts/`.
4. Tài nguyên có sẵn (logo, ảnh chai, phông) ở `assets/`; nguồn và giấy phép ở `assets/NGUON.md`. Nhạc không nằm trong bộ: tệp dựng lấy bài NH0011 (kiểu 03), NH0027 (kiểu 08) từ kho nhạc của Xưởng Video trên máy.
5. Kiểu 01, 02, 04, 05, 06, 07 chưa có tệp dựng trong bộ: làm theo mục (e) của tệp kiểu.

## Lỗi hay gặp khi dựng

1. Kiểu 03: clip AI có thể hiện chấm sẫm, hạt đen hay con vật nhỏ bám trên lá, trái. Bộ không tự xóa được (bản mẫu phải lọc riêng từng điểm ảnh cho một clip). Soi từng clip ở cỡ thật, chỉ dùng đoạn sạch (`doan` hoặc `doan_ghep` trong kế hoạch), không đủ thì tạo lại cảnh.
