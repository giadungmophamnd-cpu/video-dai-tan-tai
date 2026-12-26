# Tự kiểm thành phẩm: độ dài, khổ, số khung mỗi giây, độ lớn tiếng, đỉnh. Chỉ đọc.
# Cách chạy: python kiem_tra.py <video.mp4> [--dai 77.8] [--nghe]
import argparse, json, os, sys, tempfile

import chung as c


def main():
    ap = argparse.ArgumentParser(description='Tự kiểm video thành phẩm')
    ap.add_argument('video')
    ap.add_argument('--dai', type=float, help='độ dài mong đợi (giây)')
    ap.add_argument('--nghe', action='store_true', help='cho máy nghe lại và in lời')
    ts = ap.parse_args()
    video = os.path.abspath(ts.video)
    if not os.path.isfile(video):
        c.dung('không có tệp: ' + video)
    c.nap_cong_cu(os.path.dirname(video))
    r = c.chay([c.FP, '-v', 'error', '-show_entries', 'stream=codec_name,codec_type,width,height,r_frame_rate:format=duration',
                '-of', 'json', video], text=True, encoding='utf-8')
    tt = json.loads(r.stdout)
    v = next(s for s in tt['streams'] if s['codec_type'] == 'video')
    dai = float(tt['format']['duration'])
    lufs, dinh = c.do_tieng(video)
    muc = [('khổ 1080x1920', (v['width'], v['height']) == (1080, 1920), f"{v['width']}x{v['height']}"),
           ('30 khung/giây', v['r_frame_rate'] == '30/1', v['r_frame_rate']),
           ('độ lớn -14 ±0,5 LUFS', -14.5 <= lufs <= -13.5, f'{lufs}'),
           ('đỉnh thật không quá -1,5 dBTP', dinh <= -1.5, f'{dinh}'),
           ('dung lượng', True, f'{os.path.getsize(video) / 1e6:.1f} MB')]
    if ts.dai:
        muc.append((f'độ dài {ts.dai} ±0,1 giây', abs(dai - ts.dai) <= 0.1, f'{dai:.3f}'))
    else:
        muc.append(('độ dài', True, f'{dai:.3f} giây'))
    for ten, dat, gt in muc:
        print(('ĐẠT   ' if dat else 'CHƯA  ') + f'{ten}: {gt}')
    if ts.nghe:
        with tempfile.TemporaryDirectory() as tam:
            c.nghe_cac_clip({'video': video}, tam)
    sys.exit(0 if all(d for _, d, _ in muc) else 1)


if __name__ == '__main__':
    main()
