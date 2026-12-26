# Dựng video kiểu 03 «Minh họa AI»: 1080x1920, 30 khung/giây, giọng đọc + clip AI tắt tiếng + nhạc nhỏ.
# Cách chạy: python dung_03.py <thư mục dự án> [--ke-hoach ke-hoach.json] [--ra video.mp4] [--tam thư-mục-tạm]
# Mọi thứ riêng của từng video nằm trong ke-hoach.json (mẫu: vi-du/ke-hoach-03.json).
import argparse, os, re, subprocess

import chung as c
from chung import W, H, FPS, VANG, XANH, VIEN_VANG, Image, ImageDraw

X = 0.4   # giây hòa hình giữa các cảnh


def khoang_lang(p):
    r = subprocess.run([c.FF, '-hide_banner', '-i', p, '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(s, e))


def ngat_dong(s, f, rong):
    tu = s.split()
    if f.getlength(s) <= rong:
        return [s]
    tot = None
    for k in range(1, len(tu)):
        a, b = ' '.join(tu[:k]), ' '.join(tu[k:])
        m = max(f.getlength(a), f.getlength(b))
        if m > rong:
            continue
        diem = m - (60 if a.endswith(',') else 0) + (200 if len(tu) - k < 2 else 0)
        if tot is None or diem < tot[0]:
            tot = (diem, [a, b])
    if tot:
        return tot[1]
    dong, cur = [], ''
    for w in tu:
        thu = (cur + ' ' + w).strip()
        if f.getlength(thu) <= rong:
            cur = thu
        else:
            dong.append(cur)
            cur = w
    return [d for d in dong + [cur] if d]


def nhan(d, s, y, nen):
    f = c.font('dam', 34)
    d.rounded_rectangle([60, y, 60 + f.getlength(s) + 40, y + 60], radius=30, fill=nen)
    d.text((80, y + 11), s, font=f, fill=(255, 255, 255, 235))


def the_san_pham(d, the, y):
    ten, binh = the['ten'], the['binh']
    fb, fn = c.font('dam', 30), c.font('den', 54 if len(ten) == 1 else 44)
    hang = 64 if len(ten) == 1 else 54
    rong = max([fb.getlength(binh)] + [fn.getlength(s) for s in ten]) + 56
    d.rounded_rectangle([60, y, 60 + rong, y + 72 + hang * len(ten)], radius=22, fill=(14, 70, 32, 225), outline=VIEN_VANG, width=4)
    d.text((88, y + 14), binh, font=fb, fill=VIEN_VANG)
    for k, s in enumerate(ten):
        d.text((88, y + 52 + k * hang), s, font=fn, fill='white')


def lop_canh(du_an, ke, canh, logo, p):
    """Lớp chữ cố định của một cảnh."""
    im = c.anh_trong()
    d = ImageDraw.Draw(im)
    if canh.get('mo_toi'):
        d.rectangle([0, 0, W, H], fill=(0, 0, 0, canh['mo_toi']))
    if canh.get('nhan'):
        that = canh['nhan'].startswith('Cảnh thật')
        nhan(d, canh['nhan'], canh.get('nhan_y', 250), (20, 90, 40, 170) if that else (0, 0, 0, 150))
    if canh.get('the_san_pham'):
        the_san_pham(d, canh['the_san_pham'], canh.get('the_y', 330))
    if canh.get('o_anh_chai'):   # ảnh chai thật trong ô nhỏ bên phải
        a = Image.open(c.duong(du_an, canh['o_anh_chai'])).convert('RGB')
        a.thumbnail((300, 460), Image.LANCZOS)
        x, y = W - a.width - 60, canh.get('o_anh_y', 330)
        d.rounded_rectangle([x - 8, y - 8, x + a.width + 8, y + a.height + 8], radius=18, fill=(255, 255, 255, 255))
        im.paste(a, (x, y))
    if canh.get('tieu_de'):
        for k, s in enumerate(canh['tieu_de']):
            c.chu_vien(d, (W / 2, 700 + k * 120), s, c.font('den', 96), vien=8)
        d.rounded_rectangle([140, 905, W - 140, 925], radius=10, fill=VIEN_VANG)
        c.chu_vien(d, (W / 2, 1010), canh.get('phu_tieu_de', ''), c.font('rat_dam', 70), fill=VIEN_VANG, vien=7)
    for k, (s, mau) in enumerate(canh.get('chu_lon', [])):
        c.chu_vien(d, (W / 2, 1180 + k * 110), s, c.font('den', 84), fill=VIEN_VANG if mau == 'vang' else 'white', vien=9)
    if canh.get('the_ket'):
        d.rectangle([0, 0, W, H], fill=(0, 0, 0, 120))
        c.ve_the_ket(im, logo, ke['the_ket'])
    if ke.get('logo', False):
        c.ve_logo_goc(im, logo)
    im.save(p)
    return p


def loc_hinh(canh, nguon, can, la_anh):
    """Chuỗi lọc đưa nguồn về 1080x1920."""
    buoc = []
    ss = float(canh.get('tu_giay', 0))
    if not la_anh:
        doan = canh.get('doan')
        con = c.dai(nguon) - ss
        if doan:
            a, b = doan
        elif con < can:   # clip ngắn hơn câu đọc: chạy chậm có nội suy, không lặp đoạn
            a, b = ss, ss + con
        else:
            a = b = None
        if a is not None:
            k = (can + 0.1) / (b - a)
            if k > 1.35:
                print(f'CHU Y: {os.path.basename(nguon)} phai chay cham x{k:.2f} (nen duoi 1,35; can them clip).')
            buoc += [f'trim={a - ss}:{b - ss}', 'setpts=PTS-STARTPTS', f'setpts={k:.4f}*PTS', c.NOI_SUY]
    if canh.get('cat'):   # cắt bỏ góc có chữ / dấu hình mờ của công cụ
        w, h, x, y = canh['cat']
        buoc.append(f'crop={w}:{h}:{x}:{y}')
    if canh.get('loai') == 'that':
        x = canh.get('cat_x')
        buoc.append("crop='min(iw,ih*9/16)':'min(ih,iw*16/9)'" + (f':{x}:0' if x is not None else ''))
        buoc.append(f'scale={W}:{H}:flags=lanczos')
        if canh.get('lam_mo'):
            buoc.append('boxblur=28:2')
        else:
            buoc.append('unsharp=5:5:0.7')
        if canh.get('do_sang'):
            buoc.append(f"eq=brightness={canh['do_sang']}")
        buoc.append('setsar=1')
    else:
        buoc.append(c.PHU_KHUNG)
    return ','.join(buoc)


def dung_canh(du_an, canh, lop, dai_canh, ra):
    nguon = c.duong(du_an, canh['nguon'])
    la_anh = nguon.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))
    a = ['-loop', '1'] if la_anh else []
    a += ['-ss', f"{float(canh.get('tu_giay', 0)):.3f}", '-i', nguon, '-loop', '1', '-i', lop]
    fc = f'[0:v]{loc_hinh(canh, nguon, dai_canh, la_anh)},fps={FPS}[v];[v][1:v]overlay=0:0:shortest=0,format=yuv420p[o]'
    c.ffm(*a, '-filter_complex', fc, '-map', '[o]', '-an', '-t', f'{dai_canh:.3f}', '-c:v', 'libx264',
          '-preset', 'medium', '-crf', '16', '-r', str(FPS), ra)
    return ra


def khung_luc(doan, s):
    """Khung cắt [x, y, rộng] tại giây gốc s (chuyển êm từ khung đầu sang khung cuối)."""
    a, b = doan['chuyen']
    k0, k1 = doan['khung_dau'], doan['khung_cuoi']
    u = 0.0 if s <= a else 1.0 if s >= b else (s - a) / (b - a)
    u = u * u * (3 - 2 * u)
    return [p + (q - p) * u for p, q in zip(k0, k1)]


def dung_canh_ghep(du_an, canh, lop, dai_canh, tam, i):
    """Cảnh ghép từ nhiều đoạn sạch của một clip, khung cắt chuyển động, nối hòa hình."""
    nguon = c.duong(du_an, canh['nguon'])
    sw, sh = c.kich_co(nguon)
    ds = canh['doan_ghep']
    tong_goc = sum(d['den'] - d['tu'] - 1 / 24 for d in ds)
    can = dai_canh + 0.05 + X * (len(ds) - 1)
    k = min(can / tong_goc, canh.get('cham_toi_da', 1.35))
    ra_doan = []
    for j, d in enumerate(ds):
        goc = os.path.join(tam, f'c{i:02d}_goc{j}.mp4')
        c.ffm('-i', nguon, '-an', '-vf', f"trim={d['tu']}:{d['den']},setpts=PTS-STARTPTS,setpts={k:.4f}*PTS,{c.NOI_SUY}",
              '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-r', str(FPS), goc)
        ra = os.path.join(tam, f'c{i:02d}_{j}.mp4')
        doc = subprocess.Popen([c.FF, '-v', 'error', '-i', goc, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        ghi = subprocess.Popen([c.FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                                '-i', '-', '-vf', 'unsharp=5:5:0.4,format=yuv420p', '-c:v', 'libx264', '-crf', '16',
                                '-preset', 'medium', ra], stdin=subprocess.PIPE)
        n, buf_cu = 0, None
        # đoạn cuối: đủ khung cho tổng độ dài, thiếu thì giữ khung cuối và đẩy máy chậm
        n_het = int(round((can - sum(x for _, x in ra_doan)) * FPS)) + 1 if j == len(ds) - 1 else None
        while n_het is None or n < n_het:
            buf = doc.stdout.read(sw * sh * 3)
            if len(buf) < sw * sh * 3:
                if n_het is None or buf_cu is None:
                    break
                buf = buf_cu
            buf_cu = buf
            x, y, rong = khung_luc(d, d['tu'] + (n / FPS) / k)
            im = Image.frombytes('RGB', (sw, sh), buf).resize((W, H), Image.LANCZOS, box=(x, y, x + rong, y + rong * 16 / 9))
            ghi.stdin.write(im.tobytes())
            n += 1
        doc.stdout.read()
        doc.wait()
        ghi.stdin.close()
        ghi.wait()
        if doc.returncode or ghi.returncode:
            c.dung(f'lỗi dựng cảnh {i}.')
        ra_doan.append((ra, n / FPS))
    a = []
    for p, _ in ra_doan:
        a += ['-i', p]
    a += ['-loop', '1', '-i', lop]
    fc, prev, t = '', '[0:v]', 0.0
    for j in range(1, len(ds)):
        t += ra_doan[j - 1][1] - X
        fc += f'{prev}[{j}:v]xfade=transition=fade:duration={X}:offset={t:.3f}[x{j}];'
        prev = f'[x{j}]'
    fc += f'{prev}[{len(ds)}:v]overlay=0:0:shortest=0,format=yuv420p[o]'
    ra = os.path.join(tam, f'c{i:02d}.mp4')
    c.ffm(*a, '-filter_complex', fc, '-map', '[o]', '-an', '-t', f'{dai_canh:.3f}', '-c:v', 'libx264', '-preset', 'medium',
          '-crf', '16', '-r', str(FPS), ra)
    return ra


def tron_tieng(giong, nhac, luc, tong, muc_nhac, ra):
    n = len(giong)
    a = []
    for p in giong + [nhac]:
        a += ['-i', p]
    fc = ''
    for i, s in enumerate(luc):
        ms = int(round(s * 1000))
        fc += f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[g{i}];'
    fc += ''.join(f'[g{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,apad=whole_dur={tong:.3f}[gi];'
    fc += '[gi]asplit[gi1][gi2];'
    fc += (f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tong:.3f},volume={muc_nhac},'
           f'afade=t=in:d=0.8,afade=t=out:st={tong - 2.5:.3f}:d=2.5[nh];')
    fc += '[nh][gi1]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=400[nhd];'
    fc += f'[gi2][nhd]amix=inputs=2:normalize=0,atrim=0:{tong:.3f},loudnorm=I=-14:TP=-1.5:LRA=9[am]'
    c.ffm(*a, '-filter_complex', fc, '-map', '[am]', '-ar', '48000', ra)


def main():
    ap = argparse.ArgumentParser(description='Dựng video kiểu 03 Minh họa AI')
    ap.add_argument('du_an')
    ap.add_argument('--ke-hoach')
    ap.add_argument('--ra')
    ap.add_argument('--tam')
    ts = ap.parse_args()
    du_an, ke = c.doc_ke_hoach(ts.du_an, ts.ke_hoach)
    c.nap_cong_cu(du_an)
    ra, tam = c.chuan_bi_ra(du_an, ke, ts.ra, ts.tam, '03')
    logo = c.duong(du_an, ke.get('logo_tep', 'assets:anh/logo-dai-tan-tai-xoa-nen.png'))
    nhac = c.tim_nhac(du_an, ke.get('nhac'), 'NH0011')
    canhs = ke['canh']
    n_canh = len(canhs)

    giong = [c.duong(du_an, x['giong']) for x in canhs]
    dv = [c.dai(p) for p in giong]
    lead, tail, duoi = ke.get('im_truoc', 0.35), ke.get('im_sau', 0.45), ke.get('duoi_ket', 2.2)
    slot = [d + lead + tail for d in dv]
    slot[-1] = dv[-1] + lead + duoi
    moc_canh, t = [], 0.0
    for s in slot:
        moc_canh.append(t)
        t += s
    tong = t
    print('Tong', round(tong, 3), 'giay;', n_canh, 'canh')

    seg = []
    for i, canh in enumerate(canhs):
        dai_canh = slot[i] + (X if i < n_canh - 1 else 0)
        lop = lop_canh(du_an, ke, canh, logo, os.path.join(tam, f'lop{i:02d}.png'))
        if canh.get('doan_ghep'):
            seg.append(dung_canh_ghep(du_an, canh, lop, dai_canh, tam, i + 1))
        else:
            seg.append(dung_canh(du_an, canh, lop, dai_canh, os.path.join(tam, f'c{i + 1:02d}.mp4')))
        print('xong canh', i + 1, flush=True)

    a = []
    for p in seg:
        a += ['-i', p]
    fc, prev = '', '[0:v]'
    for i in range(1, n_canh):
        fc += f'{prev}[{i}:v]xfade=transition=fade:duration={X}:offset={moc_canh[i]:.3f}[x{i}];'
        prev = f'[x{i}]'
    hinh = os.path.join(tam, 'hinh.mp4')
    if n_canh > 1:
        c.ffm(*a, '-filter_complex', fc.rstrip(';'), '-map', prev, '-c:v', 'libx264', '-crf', '16', '-r', str(FPS), hinh)
    else:
        hinh = seg[0]

    # phụ đề
    fsub = c.font('rat_dam', 58)
    muc = []
    for i, canh in enumerate(canhs):
        v0 = moc_canh[i] + lead
        ds = [p if isinstance(p, list) else [p, len(p.split())] for p in canh.get('phu_de', [])]
        if not ds:
            continue
        tong_tieng = sum(n for _, n in ds)
        lg = khoang_lang(giong[i])
        ranh, dem = [0.0], 0
        for _, n in ds[:-1]:
            dem += n
            uoc = dv[i] * dem / tong_tieng
            gan = [(x + y) / 2 for x, y in lg if abs((x + y) / 2 - uoc) < 0.7]
            ranh.append(min(gan, key=lambda m: abs(m - uoc)) if gan else uoc)
        ranh.append(dv[i])
        for k, (chu, _) in enumerate(ds):
            im = c.anh_trong()
            d = ImageDraw.Draw(im)
            dong = ngat_dong(chu, fsub, 920)
            for j, dg in enumerate(dong):
                c.chu_vien(d, (W / 2, 1480 + (j - (len(dong) - 1) / 2) * 78), dg, fsub, vien=7)
            muc.append((im, v0 + ranh[k], v0 + ranh[k + 1] + (0.25 if k == len(ds) - 1 else 0)))
    sub = c.ghi_noi_tiep(tam, 'sub', muc, tong)

    # tiếng theo bản mẫu 03: nhạc đặt mức cố định (nhac_muc), tự hạ khi có lời, không tiếng hiệu ứng
    wav = os.path.join(tam, 'tieng.wav')
    tron_tieng(giong, nhac, [m + lead for m in moc_canh], tong, ke.get('nhac_muc', 0.22), wav)

    tho = os.path.join(tam, 'ghep_tho.mp4')
    c.ffm('-i', hinh, '-i', sub, '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]', '-map', '[v]',
          '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-r', str(FPS),
          '-frames:v', str(round(tong * FPS)), tho)
    i_, dinh = c.chot_tieng(tho, wav, ra, tam, loc='lowpass=f=15500', bit='256k', tong=tong,
                            g0=0.0, lim0=0.72, nen=(1, 60), khoang=(-14.5, -13.5))
    print(f'XONG {ra} | {c.dai(ra):.3f} giay | {i_} LUFS | dinh {dinh} dBTP')


if __name__ == '__main__':
    main()
