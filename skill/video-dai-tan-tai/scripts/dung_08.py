# Dựng video kiểu 08 «Người mẫu AI cầm sản phẩm»: 1080x1920, 30 khung/giây, nối cắt thẳng, giữ tiếng gốc của clip.
# Cách chạy: python dung_08.py <thư mục dự án> [--ke-hoach ke-hoach.json] [--ra video.mp4] [--tam thư-mục-tạm]
# Mọi thứ riêng của từng video nằm trong ke-hoach.json (mẫu: vi-du/ke-hoach-08.json).
import argparse, json, os, re, subprocess

import numpy as np
import chung as c
from chung import W, H, FPS, SR, VANG, XANH, Image, ImageDraw
from PIL import ImageFilter


def vung_tieng(wav):
    """Các đoạn có tiếng nói (cửa sổ 20 ms), giây theo clip."""
    r = c.chay([c.FF, '-v', 'error', '-i', wav, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'])
    x = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768
    n = 320
    k = len(x) // n
    db = 20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9)
    on = db > max(np.percentile(db, 10) + 12, db.max() - 35)
    d, s = [], None
    for j, v in enumerate(on):
        if v and s is None:
            s = j
        if not v and s is not None:
            d.append((s, j))
            s = None
    if s is not None:
        d.append((s, k))
    g = []
    for a, b in d:
        if g and a - g[-1][1] < 4:
            g[-1] = (g[-1][0], b)
        else:
            g.append((a, b))
    return [(a * 0.02, b * 0.02) for a, b in g if b - a >= 3]


# ---------- phụ đề: {…} là từ khóa tô vàng, | là chỗ xuống dòng ----------
def tach(s):
    out, key = [], False
    for tk in re.findall(r'\{|\}|[^\s{}]+', s):
        if tk == '{':
            key = True
        elif tk == '}':
            key = False
        else:
            out.append([tk, key])
    gop = []
    for w, k in out:
        if gop and re.fullmatch(r'[,.:!?]+', w):
            gop[-1].append(w)
        else:
            gop.append([w, k])
    return gop


def ve_phu_de(s, f, rong=940, y0=1480, cao_dong=80):
    im = c.anh_trong()
    d = ImageDraw.Draw(im)
    txt = lambda ws: ' '.join(w[0] + (w[2] if len(w) > 2 else '') for w in ws)
    tu = tach(s)
    dong = [tu]
    if '|' in s:
        dong = [tach(p) for p in s.split('|')]
    elif f.getlength(txt(tu)) > rong:
        tot = None
        for k in range(1, len(tu)):
            a, b = tu[:k], tu[k:]
            m = max(f.getlength(txt(a)), f.getlength(txt(b)))
            diem = m - (60 if txt(a).endswith(',') else 0)
            if m <= rong and (tot is None or diem < tot[0]):
                tot = (diem, [a, b])
        if tot:
            dong = tot[1]
    sp = f.getlength(' ')
    for j, dg in enumerate(dong):
        y = y0 + (j - (len(dong) - 1) / 2) * cao_dong
        x = W / 2 - f.getlength(txt(dg)) / 2
        for w in dg:
            phan_mau = [(w[0], VANG if w[1] else (255, 255, 255, 255))]
            if len(w) > 2:
                phan_mau.append((w[2], (255, 255, 255, 255)))
            for phan, mau in phan_mau:
                d.text((x, y), phan, font=f, fill=mau, anchor='lm', stroke_width=7, stroke_fill='black')
                x += f.getlength(phan)
            x += sp
    return im


# ---------- ảnh chai thật ----------
class Chai:
    def __init__(self, du_an, khai):
        self.ds = {}
        for ten, v in khai.items():
            im = Image.open(c.duong(du_an, v['anh'])).convert('RGB')
            self.ds[ten] = (im, v.get('khung'))

    def nen(self, ten):
        im = self.ds[ten][0]
        k = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(28))
        return Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), 0.35).convert('RGBA')

    def the(self, ten, cao):
        im, khung = self.ds[ten]
        if khung:
            im = im.crop(tuple(khung))
        w = round(cao * im.width / im.height)
        if w > 900:
            w, cao = 900, round(900 * im.height / im.width)
        im = im.resize((w, cao), Image.LANCZOS).convert('RGBA')
        mn = Image.new('L', (w, cao), 0)
        ImageDraw.Draw(mn).rounded_rectangle([0, 0, w - 1, cao - 1], radius=30, fill=255)
        out = Image.new('RGBA', (w + 16, cao + 16), (0, 0, 0, 0))
        ImageDraw.Draw(out).rounded_rectangle([0, 0, w + 15, cao + 15], radius=38, fill=(255, 255, 255, 255))
        out.paste(im, (8, 8), mn)
        return out


def dat(nen, the, cx, top, z):
    w, h = the.size
    w2, h2 = round(w * z), round(h * z)
    nen.alpha_composite(the.resize((w2, h2), Image.LANCZOS), (round(cx - w2 / 2), round(top + h / 2 - h2 / 2)))


def bang_chu(d, bang):
    x0, y0, x1 = 568, 430, 1046
    cao = 220 + 135 * len(bang['dong'])
    d.rounded_rectangle([x0, y0, x1, y0 + cao], radius=28, fill=XANH, outline=VANG, width=4)
    for k, s in enumerate(bang['tieu_de']):
        d.text(((x0 + x1) / 2, y0 + 62 + k * 52), s, font=c.font('den', 40), fill=VANG, anchor='mm')
    d.line([(x0 + 40, y0 + 160), (x1 - 40, y0 + 160)], fill=(245, 196, 60, 200), width=3)
    for k, s in enumerate(bang['dong']):
        y = y0 + 240 + k * 135
        d.ellipse([x0 + 34, y - 11, x0 + 56, y + 11], fill=VANG)
        d.text((x0 + 76, y), s, font=c.font('rat_dam', 46), fill='white', anchor='lm')


def ham_chen(chai, chen):
    """Trả hàm vẽ cảnh chèn ảnh chai thật theo kiểu khai trong kế hoạch."""
    kieu = chen['kieu']
    if kieu == 'can_chai':
        nen, the = chai.nen(chen['chai']), chai.the(chen['chai'], 1240)

        def ve(u):
            im = nen.copy()
            dat(im, the, W / 2, 130, 1 + 0.04 * u)
            return im
    elif kieu == 'chai_va_bang':
        nen, the = chai.nen(chen['chai']), chai.the(chen['chai'], 1030)

        def ve(u):
            im = nen.copy()
            dat(im, the, 290, 300, 1 + 0.03 * u)
            bang_chu(ImageDraw.Draw(im), chen['bang'])
            return im
    elif kieu == 'hai_chai':
        a, b = chen['chai']
        nen = Image.blend(chai.nen(a), chai.nen(b), 0.5)
        ta, tb = chai.the(a, 930), chai.the(b, 930)

        def ve(u):
            im = nen.copy()
            z = 1 + 0.03 * u
            dat(im, ta, 280, 270, z)
            dat(im, tb, 800, 270, z)
            d = ImageDraw.Draw(im)
            for cx, s in zip((280, 800), chen['ten']):
                c.chu_vien(d, (cx, 1270), s, c.font('den', 50))
            c.chu_vien(d, (540, 740), '+', c.font('den', 110), fill=VANG, vien=7)
            return im
    else:
        c.dung('không biết kiểu chèn: ' + kieu)
    return ve


def ghi_khung(p, khung, fmt, codec):
    g = subprocess.Popen([c.FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', fmt, '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', *codec, p], stdin=subprocess.PIPE)
    mode = 'RGBA' if fmt == 'rgba' else 'RGB'
    for im in khung:
        g.stdin.write(im.convert(mode).tobytes())
    g.stdin.close()
    g.wait()
    if g.returncode:
        c.dung('lỗi ghi ' + p)
    return p


def khung_chen(ve, dai, mo_vao, mo_ra):
    n = round(dai * FPS)
    for k in range(n):
        tt = k / FPS
        im = ve(k / max(n - 1, 1))
        al = 1.0
        if mo_vao:
            al = min(al, tt / mo_vao)
        if mo_ra:
            al = min(al, (dai - tt) / mo_ra)
        al = max(0.0, min(1.0, al))
        if al < 1:
            a = np.array(im)
            a[..., 3] = (a[..., 3] * al).astype(np.uint8)
            im = Image.fromarray(a)
        yield im


DAC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p']


def lam_tron(x):
    return round(x * FPS) / FPS


def main():
    ap = argparse.ArgumentParser(description='Dựng video kiểu 08 Người mẫu AI')
    ap.add_argument('du_an')
    ap.add_argument('--ke-hoach')
    ap.add_argument('--ra')
    ap.add_argument('--tam')
    ts = ap.parse_args()
    du_an, ke = c.doc_ke_hoach(ts.du_an, ts.ke_hoach)
    c.nap_cong_cu(du_an)
    ra, tam = c.chuan_bi_ra(du_an, ke, ts.ra, ts.tam, '08')
    logo = c.duong(du_an, ke.get('logo_tep', 'assets:anh/logo-dai-tan-tai-xoa-nen.png'))
    nhac = c.tim_nhac(du_an, ke.get('nhac'), 'NH0027')
    canhs = ke['canh']
    if canhs[0].get('loai', 'noi') != 'noi':
        c.dung('cảnh đầu tiên phải là cảnh người mẫu nói.')
    noi = {str(x['id']): x for x in canhs if x.get('loai', 'noi') == 'noi'}
    clip = {i: c.duong(du_an, x['clip']) for i, x in noi.items()}

    # đoạn dùng của từng clip: độ dài là bội của 1/6 giây (khớp cả 24 và 30 khung/giây)
    duoi = ke.get('duoi_sau_chu_cuoi', 0.5)
    A, L, B = {}, {}, {}
    for i, x in noi.items():
        a = round(x['bat_dau'] * 24) / 24
        het = round(c.dai(clip[i]), 2)
        b0 = min(x['noi_xong'] + duoi, x.get('toi_da', het), het)
        L[i] = int(np.floor((b0 - a) * 6 + 1e-6)) / 6
        A[i], B[i] = a, a + L[i]

    T, t, thu_tu = {}, 0.0, []
    for k, x in enumerate(canhs):
        ma = str(x.get('id', f'{x["loai"]}{k}'))
        T[ma] = t
        t += L[ma] if ma in noi else x['dai']
        thu_tu.append((ma, x))
    tong = t
    print('Tong', round(tong, 3), 'giay')

    # mốc chữ: dùng moc_clip.json nếu có, chưa có thì cho máy nghe
    moc_tep = c.duong(du_an, ke.get('moc_chu', 'moc_clip.json'), phai_co=False)
    if os.path.isfile(moc_tep):
        with open(moc_tep, encoding='utf-8-sig') as f:
            moc = json.load(f)
        for i in noi:
            c.ffm('-i', clip[i], '-vn', '-ac', '1', '-ar', '16000', os.path.join(tam, f'nghe_{i}.wav'))
    else:
        print('Chua co moc chu: may nghe tung clip (lan dau co the lau).')
        moc = c.nghe_cac_clip(clip, tam)
        with open(os.path.join(tam, 'moc_clip.json'), 'w', encoding='utf-8') as f:
            json.dump(moc, f, ensure_ascii=False, indent=1)

    fsub = c.font('rat_dam', 60)
    muc = []
    for i, x in noi.items():
        ds = x.get('phu_de', [])
        if not ds:
            continue
        vt = vung_tieng(os.path.join(tam, f'nghe_{i}.wav'))
        tu = moc.get(i, [])
        bd = []
        for k, muc_pd in enumerate(ds):
            w = muc_pd[1]
            if len(muc_pd) > 2:          # mốc chỉnh tay (giây theo clip)
                st = muc_pd[2]
            elif w >= len(tu):
                c.dung(f'cảnh {i}: không có chữ số {w} trong mốc chữ; ghi thêm giây làm số thứ 3.')
            elif k == 0:
                co = [r0 for r0, r1 in vt if r1 > A[i] + 0.05]
                st = (min(co) if co else tu[w][1]) - 0.12
            else:
                ws, we = tu[w][1], tu[w][2]
                gan = [r0 for r0, r1 in vt if ws - 0.02 <= r0 <= we]
                st = (gan[0] if gan else ws) - 0.05
            bd.append(max(st, A[i]))
        for k, muc_pd in enumerate(ds):
            kt = bd[k + 1] if k + 1 < len(ds) else min(x['noi_xong'] + 0.3, B[i])
            muc.append((ve_phu_de(muc_pd[0], fsub), T[i] + bd[k] - A[i], T[i] + kt - A[i]))

    chai = Chai(du_an, ke.get('chai', {}))

    # từng cảnh (hình)
    seg = {}
    khung_cuoi_truoc = None
    clip_truoc = None
    for ma, x in thu_tu:
        p = os.path.join(tam, f'c_{ma}.mp4')
        if ma in noi:
            a = ['-ss', f'{A[ma]:.4f}', '-i', clip[ma]]
            fc = f'[0:v]{c.PHU_KHUNG},fps={FPS},format=yuv420p[v0]'
            out = '[v0]'
            chen = x.get('chen')
            if chen:
                s = lam_tron(chen['tu'] - A[ma])
                e = L[ma] if chen.get('den') is None else lam_tron(chen['den'] - A[ma])
                mo = ghi_khung(os.path.join(tam, f'chen_{ma}.mov'),
                               khung_chen(ham_chen(chai, chen), e - s, 0.15, 0.15 if chen.get('den') is not None else 0),
                               'rgba', ['-c:v', 'qtrle'])
                a += ['-i', mo]
                fc += (f';[1:v]format=rgba,setpts=PTS-STARTPTS+{s:.4f}/TB[ch];'
                       f'[v0][ch]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v0b]')
                out = '[v0b]'
            c.ffm(*a, '-filter_complex', fc, '-map', out, '-an', '-frames:v', str(round(L[ma] * FPS)), *DAC, '-r', str(FPS), p)
            r = c.chay([c.FF, '-v', 'error', '-ss', f'{(round(L[ma] * FPS) - 1.5) / FPS:.4f}', '-i', p, '-frames:v', '1', '-f', 'rawvideo',
                        '-pix_fmt', 'rgb24', '-'])
            khung_cuoi_truoc = Image.frombytes('RGB', (W, H), r.stdout[:W * H * 3])
            clip_truoc = ma
        elif x['loai'] == 'the_so':
            nen, the = chai.nen(x['chai']), chai.the(x['chai'], 1000)
            n = round(x['dai'] * FPS)

            def kh_so():
                for k in range(n):
                    im = nen.copy()
                    dat(im, the, W / 2, 190, 1 + 0.03 * k / max(n - 1, 1))
                    d = ImageDraw.Draw(im)
                    y = 1290
                    d.rounded_rectangle([70, y, W - 70, y + 290], radius=34, fill=XANH, outline=VANG, width=5)
                    d.text((W / 2, y + 72), x['nhan_so'], font=c.font('rat_dam', 60), fill=VANG, anchor='mm')
                    d.text((W / 2, y + 190), x['so'], font=c.font('den', 118), fill='white', anchor='mm')
                    im = im.convert('RGB')
                    tt = k / FPS
                    yield Image.blend(khung_cuoi_truoc, im, tt / 0.3) if tt < 0.3 else im
            ghi_khung(p, kh_so(), 'rgb24', DAC)
        elif x['loai'] == 'the_ket':
            tren = c.anh_trong()
            c.ve_the_ket(tren, logo, ke['the_ket'], y_logo=330)
            n = round(x['dai'] * FPS)
            r = c.chay([c.FF, '-v', 'error', '-ss', f'{B[clip_truoc]:.4f}', '-i', clip[clip_truoc], '-vf',
                        f'{c.PHU_KHUNG},fps={FPS}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
            fr = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W, 3)
            if not len(fr):   # clip đã hết: giữ khung cuối đã dùng
                fr = np.array(khung_cuoi_truoc)[None]

            def kh_ket():
                for k in range(n):
                    u = min(1.0, k / FPS / 0.45)
                    u = u * u * (3 - 2 * u)
                    im = Image.fromarray(fr[min(k, len(fr) - 1)])
                    if u > 0:
                        im = im.filter(ImageFilter.GaussianBlur(26 * u))
                    im = Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), 0.5 * u).convert('RGBA')
                    a = np.array(tren)
                    a[..., 3] = (a[..., 3] * u).astype(np.uint8)
                    im.alpha_composite(Image.fromarray(a))
                    yield im
            ghi_khung(p, kh_ket(), 'rgb24', DAC)
        else:
            c.dung('không biết loại cảnh: ' + x['loai'])
        seg[ma] = p
        print('xong canh', ma, flush=True)

    a = []
    for ma, _ in thu_tu:
        a += ['-i', seg[ma]]
    fc = ''.join(f'[{j}:v]' for j in range(len(thu_tu))) + f'concat=n={len(thu_tu)}:v=1:a=0[v]'
    hinh = os.path.join(tam, 'hinh.mp4')
    c.ffm(*a, '-filter_complex', fc, '-map', '[v]', *DAC, '-r', str(FPS), hinh)
    sub = c.ghi_noi_tiep(tam, 'sub', muc, tong)

    # lớp cố định: nhãn «Nhân vật AI» + logo góc dưới phải (đè lên dấu hình mờ: chỉ khi điều khoản công cụ cho phép)
    lop = c.anh_trong()
    d = ImageDraw.Draw(lop)
    f = c.font('dam', 36)
    s = ke.get('nhan_ai', 'Nhân vật AI')
    d.rounded_rectangle([48, 190, 48 + f.getlength(s) + 44, 252], radius=31, fill=(0, 0, 0, 150))
    d.text((70, 221), s, font=f, fill=(255, 255, 255, 240), anchor='lm')
    if ke.get('logo', True):
        c.ve_logo_goc(lop, logo)
    lop_p = os.path.join(tam, 'lop_co_dinh.png')
    lop.save(lop_p)

    # tiếng: mỗi cảnh về cùng -20 LUFS, lọc và nén nhẹ, nhạc thấp hơn lời 20 dB
    N = round(tong * SR)
    loi = np.zeros((N, 2), np.float32)
    for i in noi:
        x = c.doc_tieng(clip[i], A[i], L[i])
        n = round(L[i] * SR)
        x = np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))
        x = x * 10 ** ((-20.0 - c.lufs(x, tam)) / 20)
        m = int(0.012 * SR)
        r_ = np.linspace(0, 1, m)[:, None]
        x[:m] *= r_
        x[-m:] *= r_[::-1]
        s_ = round(T[i] * SR)
        loi[s_:s_ + n] = x[:N - s_]
    p_loi = os.path.join(tam, 'loi.wav')
    c.ffm('-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af',
          'highpass=f=70,acompressor=threshold=-26dB:ratio=2.5:attack=8:release=160:makeup=1', '-c:a', 'pcm_f32le', p_loi,
          input=loi.tobytes())
    loi = c.doc_tieng(p_loi)[:N]
    loi = np.pad(loi, ((0, N - len(loi)), (0, 0)))
    nhich = [(T[ma], T[ma] + x['dai']) for ma, x in thu_tu if ma not in noi]
    tron = c.tron_nhac(loi, nhac, tong, tam, ke.get('nhac_thap_hon_loi_db', 20), nhich=nhich)
    wav = c.ghi_wav(tron, os.path.join(tam, 'tieng.wav'))

    tho = os.path.join(tam, 'ghep_tho.mp4')
    c.ffm('-i', hinh, '-i', sub, '-loop', '1', '-i', lop_p, '-filter_complex',
          '[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=0:0:shortest=1,format=yuv420p[v]', '-map', '[v]', '-an',
          '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-r', str(FPS),
          '-frames:v', str(round(tong * FPS)), tho)
    i_, dinh = c.chot_tieng(tho, wav, ra, tam, tong=tong)
    with open(os.path.join(tam, 'moc_dung.json'), 'w', encoding='utf-8') as fh:
        json.dump({'A': A, 'B': B, 'L': L, 'T': T, 'TONG': tong, 'phu_de': [(a, b) for _, a, b in muc]}, fh, indent=1)
    print(f'XONG {ra} | {c.dai(ra):.3f} giay | {i_} LUFS | dinh {dinh} dBTP')


if __name__ == '__main__':
    main()
