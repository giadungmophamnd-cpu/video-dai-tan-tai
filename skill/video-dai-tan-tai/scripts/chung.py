# Phần dùng chung của bộ Video Đại Tấn Tài: tìm FFmpeg, đọc kế hoạch, vẽ chữ, đo và chốt tiếng.
import json, os, re, shutil, subprocess, sys

sys.dont_write_bytecode = True
for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

from PIL import Image, ImageDraw, ImageFont

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(SKILL, 'assets')
W, H, FPS, SR = 1080, 1920, 30, 48000
VANG, XANH = (255, 214, 0, 255), (14, 70, 32, 235)
VIEN_VANG = (245, 196, 60, 255)
NOI_SUY = 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1'
PHU_KHUNG = f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1'


def dung(thong_bao):
    sys.exit('DUNG LAI: ' + thong_bao)


# ---------- tìm FFmpeg: PATH trước, rồi mục 'bin' trong .claude/xuong-video.json ----------
def _cau_hinh_xuong(moc):
    for goc in moc:
        p = os.path.abspath(goc)
        while True:
            for con in ('.claude', '.agents', ''):
                if con == '' and os.path.basename(p) not in ('.claude', '.agents'):
                    continue
                f = os.path.join(p, con, 'xuong-video.json')
                if os.path.isfile(f):
                    yield f
            cha = os.path.dirname(p)
            if cha == p:
                break
            p = cha


def tim_cong_cu(ten, du_an=None):
    co = shutil.which(ten)
    if co:
        return co
    for f in _cau_hinh_xuong([x for x in (du_an, os.getcwd(), SKILL) if x]):
        try:
            with open(f, encoding='utf-8-sig') as fh:
                ds = json.load(fh).get('bin', [])
        except (OSError, ValueError):
            continue
        for thu_muc in ds:
            co = shutil.which(ten, path=thu_muc)
            if co:
                return co
    dung(f'không tìm thấy {ten}. Kiểm Xưởng Video đã cài chưa (tệp .claude/xuong-video.json, mục bin).')


FF = FP = None


def nap_cong_cu(du_an=None):
    global FF, FP
    FF, FP = tim_cong_cu('ffmpeg', du_an), tim_cong_cu('ffprobe', du_an)
    return FF, FP


def chay(a, **k):
    r = subprocess.run(a, capture_output=True, **k)
    if r.returncode:
        e = r.stderr if isinstance(r.stderr, str) else r.stderr.decode('utf-8', 'replace')
        print(e[-3000:])
        dung('FFmpeg báo lỗi (xem dòng trên).')
    return r


def ffm(*a, **k):
    return chay([FF, '-y', '-v', 'error', *a], **k)


def dai(p):
    r = chay([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], text=True)
    return float(r.stdout.strip())


def kich_co(p):
    r = chay([FP, '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], text=True)
    w, h = r.stdout.strip().split(',')[:2]
    return int(w), int(h)


# ---------- kế hoạch và đường dẫn ----------
def doc_ke_hoach(du_an, ten=None):
    du_an = os.path.abspath(du_an)
    if not os.path.isdir(du_an):
        dung('không có thư mục dự án: ' + du_an)
    p = ten or 'ke-hoach.json'
    if not os.path.isabs(p):
        p = os.path.join(du_an, p)
    if not os.path.isfile(p):
        dung(f'không có tệp kế hoạch: {p} (chép từ scripts/vi-du rồi sửa).')
    with open(p, encoding='utf-8-sig') as f:
        return du_an, json.load(f)


def duong(du_an, ten, phai_co=True):
    """'assets:...' lấy trong bộ; đường dẫn khác tính từ thư mục dự án."""
    if ten.startswith('assets:'):
        p = os.path.join(ASSETS, ten[7:])
    else:
        p = ten if os.path.isabs(ten) else os.path.join(du_an, ten)
    p = os.path.normpath(p)
    if phai_co and not os.path.isfile(p):
        dung('thiếu tệp: ' + p)
    return p


def chuan_bi_ra(du_an, ke, tham_so_ra, tham_so_tam, ma):
    ra = os.path.abspath(tham_so_ra or os.path.join(du_an, ke.get('ten_ra', f'video_{ma}.mp4')))
    tam = os.path.abspath(tham_so_tam or os.path.join(du_an, f'tam_bo_dung_{ma}'))
    if os.path.exists(ra):
        dung('đã có tệp, không ghi đè: ' + ra + ' (đổi tên bằng --ra).')
    os.makedirs(tam, exist_ok=True)
    os.makedirs(os.path.dirname(ra), exist_ok=True)
    return ra, tam


def dua_vao_cho(thu, ra):
    """Chuyển bản đạt tới chỗ cần ghi, không ghi đè."""
    if os.path.exists(ra):
        dung('đã có tệp, không ghi đè: ' + ra)
    shutil.move(thu, ra)


# ---------- nhạc: lấy từ kho nhạc Xưởng Video trên máy, không kèm trong bộ ----------
def _kho_nhac(du_an):
    """Các thư mục kho nhạc có thật, theo thứ tự ưu tiên."""
    chi_dinh = os.environ.get('VDTT_KHO_NHAC')
    if chi_dinh:
        return [chi_dinh] if os.path.isdir(chi_dinh) else []
    moc = [x for x in (du_an, os.getcwd(), SKILL) if x]
    ds = []
    for f in _cau_hinh_xuong(moc):   # mục 'xuong' trong xuong-video.json
        try:
            with open(f, encoding='utf-8-sig') as fh:
                xuong = json.load(fh).get('xuong')
        except (OSError, ValueError):
            continue
        if xuong:
            ds.append(os.path.join(xuong, 'tai-nguyen', 'nhac'))
    for goc in moc:   # đi lên từng cấp, tìm workspace/xuong-video
        p = os.path.abspath(goc)
        while True:
            ds.append(os.path.join(p, 'workspace', 'xuong-video', 'tai-nguyen', 'nhac'))
            cha = os.path.dirname(p)
            if cha == p:
                break
            p = cha
    return [d for d in dict.fromkeys(ds) if os.path.isdir(d)]


def tim_nhac(du_an, gia_tri, ma_mac_dinh):
    """'nhac' trong kế hoạch: bỏ trống, mã bài (NH0011) hoặc đường dẫn tệp."""
    gia_tri = gia_tri or ma_mac_dinh
    if not re.fullmatch(r'NH\d{4}', gia_tri, re.IGNORECASE):
        return duong(du_an, gia_tri)
    ma = gia_tri.upper()
    for kho in _kho_nhac(du_an):
        for goc, thu_muc, tep in os.walk(kho):
            thu_muc.sort()
            for t in sorted(tep):
                if t.upper().startswith(ma + '_') and t.lower().endswith(('.mp3', '.m4a', '.wav')):
                    return os.path.join(goc, t)
    dung(f'không tìm thấy bài nhạc {ma} trong kho nhạc của Xưởng Video. Cần cài (hoặc cập nhật) Xưởng Video '
         'trên máy này, hoặc ghi đường dẫn một tệp nhạc vào mục "nhac" trong ke-hoach.json.')


# ---------- vẽ chữ ----------
def font(kieu, co):
    ten = {'dam': 'Bold', 'rat_dam': 'ExtraBold', 'den': 'Black'}[kieu]
    return ImageFont.truetype(os.path.join(ASSETS, 'phong', f'BeVietnamPro-{ten}.ttf'), co)


def anh_trong():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def chu_vien(d, xy, s, f, fill='white', vien=6):
    d.text(xy, s, font=f, fill=fill, anchor='mm', stroke_width=vien, stroke_fill='black')


def ve_logo_goc(im, duong_logo, tam=(924, 1788), r=112):
    """Logo tròn trên đĩa trắng ở góc dưới bên phải."""
    from PIL import ImageFilter
    cx, cy = tam
    bong = anh_trong()
    ImageDraw.Draw(bong).ellipse([cx - r - 2, cy - r + 4, cx + r + 2, cy + r + 10], fill=(0, 0, 0, 110))
    im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 255))
    lg = Image.open(duong_logo).convert('RGBA')
    lg = lg.crop(lg.getbbox())
    n = 2 * r - 12
    im.alpha_composite(lg.resize((n, n), Image.LANCZOS), (cx - n // 2, cy - n // 2))
    return im


def ve_the_ket(im, duong_logo, tk, y_logo=300):
    d = ImageDraw.Draw(im)
    lg = Image.open(duong_logo).convert('RGBA')
    lg = lg.crop(lg.getbbox()).resize((430, 430), Image.LANCZOS)
    im.alpha_composite(lg, ((W - 430) // 2, y_logo))
    y = y_logo + 515
    chu_vien(d, (W / 2, y), tk['dong_phan_phoi'], font('dam', 46), vien=5)
    chu_vien(d, (W / 2, y + 80), tk['cong_ty'], font('rat_dam', 50))
    chu_vien(d, (W / 2, y + 185), tk['ten'], font('den', 90), fill=VANG, vien=8)
    y += 290
    d.rounded_rectangle([130, y, W - 130, y + 180], radius=32, fill=XANH, outline=VANG, width=5)
    d.text((W / 2, y + 50), tk['nhan_so'], font=font('rat_dam', 44), fill=VANG, anchor='mm')
    d.text((W / 2, y + 122), tk['so'], font=font('den', 82), fill='white', anchor='mm')
    return im


def ghi_noi_tiep(tam, ten, muc, tong):
    """muc = [(ảnh chữ, giây bắt đầu, giây kết thúc)] -> lớp phụ đề trong suốt."""
    trong = os.path.join(tam, 'sub_trong.png')
    anh_trong().save(trong)
    ds, t0 = [], 0.0
    for k, (im, a, b) in enumerate(muc):
        a, b = round(max(a, t0) * FPS) / FPS, round(b * FPS) / FPS
        if b <= a:
            continue
        if a > t0 + 0.01:
            ds.append(('sub_trong.png', a - t0))
        p = f'sub{k:02d}.png'
        im.save(os.path.join(tam, p))
        ds.append((p, b - a))
        t0 = b
    ds.append(('sub_trong.png', max(tong - t0, 0.1)))
    lst = os.path.join(tam, ten + '.txt')
    with open(lst, 'w', encoding='utf-8') as f:
        for p, du in ds:
            f.write(f"file '{p}'\nduration {du:.4f}\n")
        f.write(f"file '{ds[-1][0]}'\n")
    ra = os.path.join(tam, ten + '.mov')
    ffm('-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'fps={FPS},format=rgba', '-c:v', 'qtrle', ra)
    return ra


# ---------- tiếng ----------
def do_tieng(p):
    """(độ lớn LUFS, đỉnh thật dBTP) của một tệp."""
    r = subprocess.run([FF, '-hide_banner', '-nostats', '-i', p, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    tom = r[r.rfind('Summary'):]
    i = re.search(r'I:\s+(-?[\d.]+)', tom)
    dinh = re.search(r'Peak:\s+(-?[\d.]+|-inf)', tom)
    if not i or not dinh:
        dung('không đo được tiếng của ' + p)
    return float(i.group(1)), float(dinh.group(1))


def doc_tieng(p, ss=None, t=None):
    import numpy as np
    a = [FF, '-v', 'error'] + (['-ss', f'{ss:.4f}'] if ss is not None else []) + ['-i', p] + (['-t', f'{t:.4f}'] if t else [])
    r = chay(a + ['-vn', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'])
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def ghi_wav(x, p):
    import numpy as np
    ffm('-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_f32le', p, input=x.astype(np.float32).tobytes())
    return p


def lufs(x, tam):
    return do_tieng(ghi_wav(x, os.path.join(tam, 'do.wav')))[0]


def tron_nhac(loi, duong_nhac, tong, tam, thap_hon=20.0, nhich=(), tat_dan=1.6):
    """Đặt nhạc thấp hơn lời 'thap_hon' dB; ở đoạn thẻ không lời (nhich) nhạc lên thêm 8 dB."""
    import numpy as np
    n = round(tong * SR)
    nh = doc_tieng(duong_nhac, 0.0, tong + 0.5)
    if len(nh) < n:   # nhạc ngắn hơn video: lặp lại
        nh = np.tile(nh, (n // max(len(nh), 1) + 1, 1))
    nh = nh[:n]
    i_loi, i_nhac = lufs(loi, tam), lufs(nh, tam)
    g = i_loi - thap_hon - i_nhac
    tt = np.arange(n) / SR
    db = np.full(n, g)
    for a, b in nhich:
        len_ = np.clip((tt - a + 0.2) / 0.4, 0, 1)
        if b < tong - 0.01:
            len_ = np.minimum(len_, np.clip((b + 0.2 - tt) / 0.4, 0, 1))
        db = np.maximum(db, g + 8 * len_)
    env = 10 ** (db / 20) * np.clip(tt / 0.4, 0, 1) * np.clip((tong - tt) / tat_dan, 0, 1)
    print(f'loi {i_loi:.1f} LUFS; nhac thap hon loi {thap_hon:.0f} dB (chinh {g:.1f} dB)')
    return (loi + nh * env[:, None]).astype(np.float32)


def chot_tieng(hinh, wav, ra, tam, loc='', bit='192k', tong=None, g0=None, lim0=0.79, nen=(2, 80), khoang=(-14.3, -13.7)):
    """Ghép tiếng vào hình, chốt -14 LUFS, đỉnh thật <= -1,6 dBTP (đo sau khi nén AAC)."""
    g, lim = (-14.0 - do_tieng(wav)[0] if g0 is None else g0), lim0
    duoi, tren = khoang
    for lan in range(10):
        thu = os.path.join(tam, f'chot{lan}.mp4')
        af = (loc + ',' if loc else '') + (f'volume={g:.2f}dB,aresample=192000,'
                                          f'alimiter=limit={lim:.3f}:attack={nen[0]}:release={nen[1]}:level=false,aresample={SR}')
        a = ['-i', hinh, '-i', wav, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', bit]
        a += ['-t', f'{tong:.4f}'] if tong else ['-shortest']
        ffm(*a, '-movflags', '+faststart', thu)
        i, dinh = do_tieng(thu)
        print(f'chot lan {lan}: {i} LUFS, dinh {dinh} dBTP')
        if dinh <= -1.6 and duoi <= i <= tren:
            dua_vao_cho(thu, ra)
            return i, dinh
        if dinh > -1.6:
            lim = max(0.3, lim * 10 ** ((-1.8 - dinh) / 20))
        if not duoi <= i <= tren:
            g += -14.0 - i
        os.remove(thu)
    dung('chốt tiếng chưa đạt sau 10 lần.')


# ---------- máy nghe lời (mốc từng chữ) ----------
def nghe_cac_clip(cac_clip, tam):
    """{mã: đường dẫn clip} -> {mã: [[chữ, giây đầu, giây cuối, độ chắc], ...]}"""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        dung('máy chưa có thư viện nghe lời (faster-whisper). Chạy bằng Python của Xưởng.')
    m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=max(2, (os.cpu_count() or 4) - 2))
    out = {}
    for i, f in cac_clip.items():
        wav = os.path.join(tam, f'nghe_{i}.wav')
        ffm('-i', f, '-vn', '-ac', '1', '-ar', '16000', wav)
        segs, _ = m.transcribe(wav, language='vi', word_timestamps=True, vad_filter=False, beam_size=5)
        out[i] = [[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for s in segs for w in s.words]
        print(f'canh {i}:', ' '.join(f'[{k}]{t[0]}' for k, t in enumerate(out[i])), flush=True)
    return out
