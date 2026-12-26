# Cách dùng tệp dựng kiểu 03 và 08

Tệp này cho máy (Claude) đọc. Lệnh chạy bằng Python của Xưởng (mục `python` trong `.claude/xuong-video.json`).
FFmpeg được tìm trong PATH, rồi tới mục `bin` của tệp đó. Không tệp nào bị ghi đè: đã có tệp ra thì dừng.

## Lệnh

1. Dựng kiểu 03: `python dung_03.py <thư mục dự án>`
2. Dựng kiểu 08: `python dung_08.py <thư mục dự án>`
3. Thêm khi cần: `--ke-hoach <tệp>` (mặc định `ke-hoach.json` trong thư mục dự án), `--ra <video.mp4>`, `--tam <thư mục tạm>`.
4. Nghe lời clip, lấy mốc chữ (kiểu 08): `python nghe_loi.py <thư mục dự án>`
5. Tự kiểm: `python kiem_tra.py <video.mp4> --dai <giây> --nghe`
6. Chốt tiếng lại một video: `python chot_tieng.py <video.mp4>`
7. Bản nhẹ gửi Zalo: `python ban_nhe.py <video.mp4>`

## Thư mục dự án

Đường dẫn trong `ke-hoach.json` tính từ thư mục dự án. `assets:...` là tệp có sẵn trong bộ.

Kiểu 03 (theo `vi-du/ke-hoach-03.json`):
1. `giong/g01.mp3` ... : mỗi cảnh một tệp giọng đọc. Độ dài cảnh theo giọng.
2. `clip/` : clip AI (tiếng của clip bị tắt).
3. `vuon-that.mp4` : video vườn thật.

Kiểu 08 (theo `vi-du/ke-hoach-08.json`):
1. `clip-thu/`, `clip-omni/` (tên thư mục tùy ý, khai trong kế hoạch): clip người mẫu nói, mỗi cảnh một clip.
2. `moc_clip.json` : mốc từng chữ, do `nghe_loi.py` tạo. Chưa có thì `dung_08.py` tự nghe.

## Các mục trong ke-hoach.json

Chung:
1. `nhac` : mã bài trong kho nhạc Xưởng Video (ví dụ `NH0011`) hoặc đường dẫn tệp nhạc. Bỏ trống thì kiểu 03 dùng NH0011, kiểu 08 dùng NH0027. Máy không thấy kho nhạc thì đặt biến môi trường `VDTT_KHO_NHAC` là thư mục `tai-nguyen/nhac` của Xưởng.
2. `ten_ra`, `logo` (`true` thì có logo nhỏ góc dưới bên phải; bản mẫu 03 là `false`, bản mẫu 08 là `true`), `logo_tep` (bỏ trống là logo có sẵn).
3. `the_ket` : `dong_phan_phoi`, `cong_ty`, `ten`, `nhan_so`, `so`.
4. Kiểu 03: `nhac_muc` là độ lớn nhạc nền (0.22 theo bản mẫu), nhạc tự hạ khi có lời. Kiểu 08: `nhac_thap_hon_loi_db` (20).

Mỗi cảnh kiểu 03:
1. `giong`, `nguon` (clip hoặc ảnh), `loai` (`ai` hoặc `that`), `nhan` (`Mô phỏng minh họa` cho cảnh AI, `Cảnh thật` cho cảnh thật).
2. `phu_de` : danh sách `[chữ, số tiếng đọc]`.
3. `tu_giay` : bắt đầu từ giây nào của nguồn. `doan` : `[từ, đến]` đoạn clip được dùng, máy chỉnh tốc độ cho vừa câu đọc.
4. `cat` : `[rộng, cao, x, y]` để bỏ góc có chữ hay dấu hình mờ. Chỉ che dấu khi điều khoản công cụ cho phép.
5. Video thật quay ngang: `cat_x` (mép trái khung dọc), `do_sang` (ví dụ -0.06), `lam_mo`.
6. `the_san_pham` : `binh`, `ten`; `the_y`, `nhan_y` để dời chỗ. `o_anh_chai` : ảnh chai thật trong ô nhỏ.
7. `tieu_de`, `phu_tieu_de`, `chu_lon` : chữ lớn giữa màn hình. `mo_toi` : phủ tối 0–255. `the_ket: true` cho cảnh cuối.
8. `doan_ghep` : ghép nhiều đoạn sạch của một clip, mỗi đoạn `tu`, `den`, `chuyen` (giây bắt đầu, giây xong), `khung_dau`, `khung_cuoi` (`[x, y, rộng]` trên khung gốc).

Mỗi cảnh kiểu 08:
1. Cảnh nói: `id`, `loai: noi`, `clip`, `bat_dau` (giây đầu đoạn dùng), `noi_xong` (giây nói xong chữ cuối), `toi_da` (nếu cuối clip bị lặp lời).
2. `phu_de` : `[chữ, số thứ tự chữ trong mốc bắt đầu khúc đó]`; thêm số thứ 3 là giây chỉnh tay. `{...}` tô vàng, `|` xuống dòng.
3. `chen` : ảnh chai thật, `tu`, `den` (giây theo clip, `den: null` là tới hết cảnh), `kieu`: `can_chai`, `chai_va_bang`, `hai_chai`.
4. `chai` (mục chung): ảnh và khung cắt quanh chai `[trái, trên, phải, dưới]`.
5. Thẻ: `{"loai": "the_so", "dai": 2.5, "chai": ..., "nhan_so": ..., "so": ...}` và `{"loai": "the_ket", "dai": 3.0}`.

Các con số trong hai tệp mẫu (giây cắt, khung cắt, số chữ) chỉ đúng cho clip của bản mẫu. Video mới thì soi clip mới rồi điền lại.
