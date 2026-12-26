# QUY TRÌNH CHUẨN LÀM VIDEO CHO ĐẠI TẤN TÀI

> Chỗ ghi [CẦN BÁC XÁC NHẬN] hoặc [CẦN HỎI ANH THUYÊN] là chỗ chưa có nguồn chắc, cần người có quyền chốt trước khi dùng. Chỗ ghi [BÁC DUYỆT Ở BẢN LỜI] là phương án bác đã đồng ý; câu chữ cụ thể bác duyệt ở bản lời trước mỗi video.
> Kế hoạch, dàn cảnh và lời mẫu trong bộ này chỉ là bản nháp. Trước mỗi video, máy sửa lời theo luật của bác rồi gửi bác bản lời đó. Bác duyệt rồi mới tạo video. Bác chưa duyệt thì không tạo.

Bác chỉ cần nhớ một việc: **chọn kiểu video, đưa nguyên liệu, gõ một câu.** Mọi luật của bác đã gài sẵn trong câu đó.

Mấy chữ hay gặp trong tài liệu này:
- **Skill**: bộ kỹ năng có sẵn trong máy (trong Xưởng Video), mỗi skill làm một loại việc. Bác không cần nhớ tên, câu dán đã ghi sẵn.
- **KOL**: người mẫu AI, người dẫn do máy tạo ra, không phải người thật.
- **9:16**: video dọc (như TikTok, Reels). **16:9**: video ngang (như YouTube).
- **Bộ Video Đại Tấn Tài**: bộ 8 kiểu video và luật của bác, anh Thuyên đóng gói để cài vào máy bác.

---

## 1. TÁM KIỂU VIDEO (mỗi kiểu một tệp trong bộ Video Đại Tấn Tài)

1. `01_chuyen-gia-chia-se.md`: bác đứng ở vườn giảng một chuyện nhà nông (ví dụ vị cay của cải bẹ xanh hữu cơ).
2. `02_huong-dan-thuc-hanh.md`: chỉ cách làm từng bước (ví dụ phun 3 lần cho cải ngọt).
3. `03_minh-hoa-ai.md`: vẽ bằng AI những thứ mắt thường không thấy (đội quân bảo vệ cây, vi sinh vật trong đất). Có sẵn dàn cảnh cho 4 cơ chế bác hỏi.
4. `04_thu-nghiem-so-sanh.md`: chia đôi màn hình "Có xử lý sản phẩm Đại Tấn Tài" và "Đối chứng".
5. `05_phong-van-khach-hang.md`: chủ vườn kể kết quả, bác hỏi.
6. `06_phong-su-hanh-trinh.md`: kể lại một chuyến đi, một mô hình, nhiều người nói.
7. `07_quang-cao-san-pham.md`: video ngắn giới thiệu một sản phẩm.
8. `08_nguoi-mau-ai-cam-san-pham.md`: người mẫu AI cầm chai sản phẩm, nói giới thiệu và mời mua.

Mỗi tệp có cùng 6 mục: (a) dùng khi nào, (b) nguyên liệu bác cần đưa, (c) khổ, độ dài, các phần, (d) MỘT câu bác chép dán, (e) skill Xưởng dùng, (f) lỗi hay gặp.

Hai điều chung cho cả 8 kiểu:
1. **Độ dài không cố định.**
   - Kiểu dựng từ video thô bác quay (01, 02, 04, 05, 06, 07): độ dài theo video thô bác gửi. Máy giữ đủ ý, chỉ bỏ chỗ vấp, chỗ lặng và đoạn vướng luật. Muốn ngắn hơn thì bác nói rõ trong câu dán, máy bỏ ý theo lời bác.
   - Kiểu video AI (03, 08): dài khoảng như bản mẫu bác đã duyệt. Kiểu 03 khoảng 1 phút 26 giây. Kiểu 08 khoảng 1 phút 18 giây. Số cảnh theo bảng lời bác duyệt.
2. **Công cụ tạo ảnh, clip AI không cố định.** Dùng công cụ tạo video bác đang có, ví dụ Google Flow (Veo, Omni), Muse, Kling hay công cụ khác. Câu dán và câu lệnh tiếng Anh trong bộ viết chung, công cụ nào cũng dùng được. Độ dài mỗi clip theo công cụ (thường 5–10 giây).

---

## 2. LÀM MỘT LẦN DUY NHẤT (trước video đầu tiên)

1. Cài bộ Video Đại Tấn Tài vào máy bác bằng một câu lệnh (Windows). Mở thư mục Claude của bác, bấm vào thanh địa chỉ của thư mục, gõ `powershell` rồi bấm Enter, dán câu sau và bấm Enter:

```
irm https://raw.githubusercontent.com/giadungmophamnd-cpu/video-dai-tan-tai/main/cai.ps1 | iex
```

2. Luật video của bác nằm sẵn trong bộ này, bác không cần dán. Mỗi câu làm video (mục (d) của từng kiểu) đều gọi bộ Video Đại Tấn Tài, nên lần nào máy cũng đọc lại luật trước khi làm.

Luật đang có trong bộ (để bác đọc và soát):

LUẬT VIDEO ĐẠI TẤN TÀI
1. Luôn có dòng "Phân phối tại Việt Nam". Không ghi "Phân phối chính hãng".
2. Không dùng chữ: thuốc, diệt, 100%, nhất, số 1, vaccine, vắc xin, dư lượng, thần dược. Không nêu tên bệnh. Không nói về sức khỏe người ăn. Không ghi giá. Không so sánh, không chê sản phẩm người khác.
   Ngoại lệ duy nhất cho tên bệnh và con số công dụng: chỉ được dùng câu nằm trong danh sách "Câu bác đã cho dùng" (kiểu 08, mục c), và dùng đúng nguyên văn, không thêm bớt chữ. Câu có tên bệnh mà không có trong danh sách thì không dùng, hỏi tôi. [BÁC DUYỆT Ở BẢN LỜI]
3. Công dụng chỉ lấy đúng theo tờ rơi tôi gửi. Câu nào tờ rơi không có thì hỏi tôi, không tự viết.
4. Không nhắc và không để lọt hình phân gà Nhật hay bao bì hàng hãng khác. Không dùng hình chai in cờ Pháp.
5. Từ phải dùng: "ức chế" (không "đẩy lùi"), "tấn công" (không "rình"), "KHÔNG QUÂN" cho PROTECTOR (không "phòng không"), "ổ trứng sâu" (không "con sâu"). Thẻ kết: "liên hệ hotline và Zalo" (không "nhắn Zalo").
6. Nói tới đâu chữ hiện tới đó. Bước đã nói giữ lại trên màn. Bước chưa nói KHÔNG hiện trước, kể cả chữ mờ. Không dùng khung danh sách hiện sẵn các bước mờ rồi sáng dần.
7. Chữ thuyết minh phải khớp đúng hình đang chiếu.
8. Bảng chữ không che hình chính (lá, cây, trái). Hai dải mờ chỉ có khi video gốc quay dọc được đặt vào khung ngang; khi đó ghi chữ thuyết minh lên hai dải mờ, không che hình giữa. Mặc định vẫn giữ khổ theo video gốc (luật 16), không ép khổ: lần trước bác đã chê viền mờ khi video bị ép sang khổ khác. [CẦN HỎI ANH THUYÊN] khi nào thì làm bản ngang có hai dải mờ.
9. Không cắt mất chữ cuối câu của lời nói.
10. Cảnh AI luôn có nhãn "Mô phỏng minh họa". Cây, lá, trái AI phải giống ảnh thật tôi gửi và giống nhau từ đầu tới cuối video. Không để AI vẽ chai sản phẩm, trừ một trường hợp tôi đã đồng ý: người mẫu AI (kiểu 08) được cầm chai do AI vẽ trong cảnh rộng. Cảnh cận nhãn và lúc nhắc tên sản phẩm luôn dùng ảnh chai thật. [BÁC DUYỆT Ở BẢN LỜI]
11. Video so sánh: chia đôi màn hình, một bên "Có xử lý sản phẩm Đại Tấn Tài", một bên "Đối chứng", không làm mờ hay che vùng hình chính; có thể thêm khung "Kết luận: hiệu quả và giới hạn".
12. Lời của ai thì chỉ hiện trên hình người đó. Không để lời công ty hiện trên mặt nông dân như thể nông dân nói.
13. Có tên, mặt bà con nông dân thì hỏi tôi người đó đã đồng ý chưa.
14. Hình ẩn dụ tôi thích: đội quân bảo vệ cây (Công binh DETOXAMIN, Bộ binh WINNER, Hậu cần là bộ phun lá, KHÔNG QUÂN PROTECTOR); mầm bệnh màu đen chuyển động cắn phá rễ; vi sinh vật phát sáng trong đất quanh rễ; màng chắn trắng phủ lên ổ trứng sâu làm ung trứng.
15. Lời viết theo kiểu nông dân Nam Bộ, gần gũi, dễ hiểu. Giọng miền Nam.
16. Chuyển cảnh mượt, không chèn tiếng "vút", "bụp". Khổ video giữ theo video gốc (quay dọc ra dọc, quay ngang ra ngang).
17. Không tự đăng. Làm xong gửi tôi xem.
18. Độ dài: video dựng từ video thô tôi quay thì dài theo video thô (giữ đủ ý, chỉ bỏ chỗ vấp, chỗ lặng); video AI (kiểu 03, 08) dài khoảng như bản mẫu tôi đã duyệt. Không ép vào một số giây cố định. [CẦN BÁC XÁC NHẬN]
19. Công cụ tạo ảnh, clip AI: dùng công cụ tôi đang có, công cụ nào cũng được. Mỗi lần chỉ tạo một clip, báo tôi sẽ tốn bao nhiêu lượt và chờ tôi đồng ý. Công cụ báo chặn theo khu vực hay chính sách thì dừng và báo tôi, không tìm cách lách. [CẦN BÁC XÁC NHẬN]

---

## 3. BẢY BƯỚC CHO MỖI VIDEO

1. **Chọn kiểu.** Mở tệp kiểu ở mục 1.
2. **Gom nguyên liệu một lượt** theo mục (b) của tệp kiểu: video quay, ảnh thật cây trồng, tờ rơi, ảnh chai không in cờ, tên người xuất hiện và người đó đã đồng ý chưa. Chép hết vào thư mục `anh-video-cua-toi` trong Xưởng. Thiếu thứ nào máy sẽ hỏi, mất thêm một vòng.
3. **Gõ một câu.** Chép câu ở mục (d), điền chỗ `<...>`, dán vào Claude (mở ở thư mục Claude của bác).
4. **Duyệt lời trước khi tạo (bắt buộc).** Lời mẫu trong tệp kiểu chỉ là nháp. Máy sửa lời theo luật của bác rồi gửi bác bản lời, kèm nguồn từng câu. Câu D1–D4 (kiểu 08) nếu dùng thì giữ đúng nguyên văn. Bác soát theo mục A của bảng kiểm ở dưới, gom mọi chỗ sửa trong một tin, đánh số. Xong gõ "Duyệt lời". Bác chưa gõ "Duyệt lời" thì máy không tạo ảnh, clip và không dựng video. Video có cảnh AI thì máy gửi thêm ảnh mẫu, bác xem cây, lá, trái có giống thật không rồi gõ "Duyệt ảnh".
5. **Máy dựng.** Máy bác 8 GB RAM: đóng bớt tab Chrome và phần mềm khác trong lúc dựng. Video có clip AI: máy tạo từng clip một, báo số lượt sẽ tốn và chờ bác đồng ý trước mỗi lần tạo.
6. **Tự soát theo bảng kiểm** ở mục 4. Lỗi nào ghi kèm giây, gửi hết trong một tin bằng câu sửa dưới đây.
7. **Lưu.** Video ưng ý thì gõ: "Lưu kiểu video này của tôi, tên là <tên ngắn>". Lần sau chỉ cần: "Làm video theo kiểu <tên ngắn>, nguyên liệu là <...>". Xưởng của bác đã có sẵn lệnh "Lưu kiểu video này của tôi" từ bản 0.4.0.

Câu sửa gom một lần:

```
Sửa video <tên video>. Giữ nguyên bản cũ, lưu bản mới thành bản tiếp theo. Chỉ sửa đúng các chỗ sau, phần khác giữ y nguyên:
1. Giây <..>: <lỗi, ví dụ: chữ "bước 3" hiện trước khi nói>
2. Giây <..>: <lỗi>
Sửa xong cho tôi xem lại đúng các đoạn đã sửa.
```

Máy không tự đăng. Bác tự đăng và bật nhãn "Nội dung AI" của Facebook, YouTube, TikTok cho video có cảnh AI hoặc người mẫu AI.

---

## 4. BẢNG KIỂM TRƯỚC KHI ĐĂNG

**A. Lời và chữ**
1. Có "Phân phối tại Việt Nam".
2. Không có: thuốc, diệt, 100%, nhất, số 1, vaccine, vắc xin, dư lượng, thần dược.
3. Không tên bệnh (trừ câu trong danh sách bác đã cho dùng, đúng nguyên văn). Không nói sức khỏe người ăn. Không giá. Không chê sản phẩm khác.
4. Công dụng đúng tờ rơi (hoặc câu bác đã duyệt riêng).
5. Đúng từ: "ức chế", "tấn công", "KHÔNG QUÂN", "ổ trứng sâu", thẻ kết "liên hệ hotline và Zalo".

**B. Chữ trên màn hình**
6. Nói tới đâu chữ hiện tới đó; chưa nói thì chưa hiện, kể cả chữ mờ.
7. Chữ khớp hình đang chiếu.
8. Chữ không che lá, cây, trái. Video dọc đặt trong khung ngang (có dải mờ hai bên) thì chữ nằm trên dải mờ.

**C. Hình**
9. Cảnh AI có nhãn "Mô phỏng minh họa"; cây, lá, trái giống ảnh thật và giống nhau suốt video.
10. Không chai in cờ Pháp, không bao bì hàng hãng khác (soi cả góc hình).
11. Video so sánh: nhãn "Có xử lý" và "Đối chứng" đặt đúng ruộng.
12. Lời ai hiện trên hình người đó.
13. Cảnh AI: luôn có nhãn AI; dấu hình mờ của công cụ chỉ được che khi điều khoản công cụ cho phép; ngón tay đúng số, không ngón thừa; mặt người mẫu không đổi giữa các cảnh; cận nhãn chai là ảnh chai thật.

**D. Tiếng**
14. Không mất chữ cuối câu. Đầu video không bị nhỏ tiếng. Chuyển cảnh không có tiếng lạ.
15. Không lặp chữ (nhất là chữ cuối câu). Nghe lại bằng máy chép lời và bằng tai.

**E. Người và nhãn**
16. Người xuất hiện đã đồng ý. Video người mẫu AI có nhãn "Nhân vật AI" suốt video. Bật nhãn "Nội dung AI" khi đăng.

---

## 5. KIỂM XƯỞNG ĐÃ ĐỦ CÔNG CỤ CHƯA

Không ai ngồi đoán máy bác đang có gì: bác dán từng câu, máy tự kiểm.

**Câu 1. Xưởng đang là bản mấy**

```
Em kiểm giúp tôi Xưởng Video AI trên máy này: đang là bản mấy, tài nguyên bản mấy, đã cài những skill nào. Chỉ đọc, không sửa gì. Trả lời bằng lời dễ hiểu, đánh số, không dùng bảng.
```

Để so: lúc đóng bộ này, Xưởng mới nhất là bản 0.6.1, tài nguyên v4. Máy bác báo thấp hơn thì làm câu 2 rồi câu 3.

**Câu 2. Xem bản mới có gì (chưa cập nhật)**

```
Xưởng có gì mới? Em xem trước bản mới giúp tôi, kể ngắn có gì mới, tải khoảng bao nhiêu MB, thứ gì của tôi được giữ nguyên. Chưa cập nhật, chờ tôi OK.
```

**Câu 3. Cập nhật**

```
Cập nhật xưởng
```

Máy chạy skill `cap-nhat-xuong`, xem trước, hỏi OK rồi mới làm; video, ảnh, mẫu riêng của bác giữ nguyên. Xong thì đóng hẳn Claude, mở lại ở thư mục Claude của bác.

**Câu 4. Kiểm tài khoản và công cụ**

```
Em kiểm thật lúc này (không tin kết quả cũ) các thứ sau, báo từng thứ: đủ hay thiếu, thiếu thì để làm phần nào, cách chuẩn bị từng bước ngắn, có tốn phí không, và cách làm tạm được ngay:
1. Tiện ích Claude in Chrome đã cài và kết nối chưa.
2. Công cụ tạo video AI tôi đang dùng: đã đăng nhập chưa, tạo được ảnh và clip khổ dọc không, clip có tiếng nói không, mỗi clip dài bao nhiêu giây, tốn bao nhiêu lượt, còn bao nhiêu lượt, có bị báo chặn theo khu vực hay chính sách không. Chỉ xem, chưa tạo gì.
3. Giọng đọc: giọng AI33 hoặc giọng khác cho video minh họa AI, video chia sẻ kiến thức và video giới thiệu doanh nghiệp.
4. Khóa Google Vertex cho ảnh bìa vẽ AI.
5. Máy bao nhiêu RAM, skill nào sẽ chạy chậm.
6. Đã có gói ảnh, video ngành nông nghiệp chưa.
Làm theo tệp CHUAN_BI_THEM.md của Xưởng. Không đăng nhập hộ, không mua, không nhập mật khẩu.
```

Để bác biết trước (theo tệp "Cần chuẩn bị thêm" của Xưởng):
1. Một tài khoản công cụ tạo video AI (ví dụ Google Flow, Muse...): cần cho video người mẫu AI (08), video minh họa AI (03) và video giới thiệu doanh nghiệp. Công cụ nào cũng được, miễn tạo được ảnh và clip khổ dọc. Có thể tốn phí theo gói của công cụ đó, và mỗi clip tốn lượt.
   - Gặp báo chặn theo khu vực hay theo chính sách thì dừng, báo, không tìm cách lách. Có thể đổi sang tài khoản khác hoặc công cụ khác bác đang có.
   - Công cụ có thể ngừng tạo video ở một số nơi; gặp thì dừng, đổi công cụ, không lách.
2. Claude in Chrome: cần khi công cụ tạo video chạy trên trang web, không tốn thêm phí (theo gói Claude).
3. Khóa Google Vertex: chỉ cần khi muốn ảnh bìa vẽ AI, tốn phí theo số ảnh. Làm tạm: lấy một khung hình trong video làm bìa.
4. Máy 8 GB RAM: vẫn chạy; riêng cắt livestream dài thì chậm, nên chia đoạn 20–30 phút.
5. Giọng đọc: giọng AI33 hoặc giọng khác, chọn một giọng cho cả video.
   - Video minh họa AI (03): bản mẫu dùng giọng AI33 ghép riêng, clip AI tắt tiếng.
   - Video người mẫu AI (08): bản mẫu dùng tiếng nói có sẵn trong clip (công cụ tạo clip có tiếng). Công cụ không có tiếng thì ghép giọng đọc riêng.
   - Video chia sẻ kiến thức có giọng đọc miễn phí, lời đọc được gửi qua mạng tới dịch vụ giọng của Microsoft. Video giới thiệu doanh nghiệp dùng giọng ElevenLabs (cần khóa riêng của bác) hoặc giọng bác tự thu.
   - [CẦN HỎI ANH THUYÊN] phí ElevenLabs, và giọng AI33 có dùng được trên máy bác không.
6. Gói ngành "Nông nghiệp, chăn nuôi & thú cưng": ở bản v4 khoảng 25 MB. Gõ "Xem kho ngành", rồi "Tải gói ngành nông nghiệp" nếu muốn.

**Câu 5. Kiểm máy cho video người mẫu AI (một lần)**

```
Kiểm máy cho video người mẫu AI giúp tôi: FFmpeg, thư viện Python cho phần dựng, máy nghe lời tiếng Việt (để soát lời từng clip), và công cụ tạo video AI tôi đang dùng (như Câu 4). Chỉ kiểm, chưa tạo gì, không đăng nhập hộ. Thiếu gì thì báo và hướng dẫn từng bước. Việc nào cần quyền quản trị thì hỏi tôi trước.
```

---

## 6. HAI LƯU Ý ĐÃ PHÁT HIỆN

1. Khung "danh sách các bước" có sẵn trong Xưởng hiện sẵn mọi bước ở dạng mờ rồi mới sáng dần. Như vậy trái luật số 6 của bác. Câu lệnh nào trong bộ này cũng đã dặn máy không dùng kiểu đó. [CẦN HỎI ANH THUYÊN] có làm cho bác một kiểu riêng chỉ hiện từng bước khi nói tới hay không.
2. Tám video mẫu anh Thuyên làm cho bác (01 đến 08) được dựng bằng tệp dựng riêng, không có sẵn trong Xưởng của bác.
   - Kiểu 03 và 08: bác đã duyệt bản mẫu, nên cách dựng của hai bản mẫu này được ghi rõ ở mục (e) của tệp kiểu. Tệp dựng của hai bản mẫu đã có sẵn trong bộ: `scripts/dung_03.py` và `scripts/dung_08.py` (cách dùng trong `scripts/CACH_DUNG.md`).
   - Các kiểu còn lại: mỗi tệp kiểu đã ghi skill Xưởng gần nhất để bác tự làm, chỗ nào Xưởng chưa làm được như bản mẫu thì có ghi [CẦN HỎI ANH THUYÊN].
   - Trong lúc chờ, bác làm xong video đầu tiên của mỗi kiểu thì lưu luôn thành "kiểu video của tôi".

Câu lệnh nghiên cứu thị trường và đối thủ: xem `PHU_LUC_NGHIEN_CUU_THI_TRUONG.md`.
