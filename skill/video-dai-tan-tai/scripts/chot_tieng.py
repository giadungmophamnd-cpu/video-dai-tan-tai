# Chốt tiếng một video đã dựng: -14 LUFS, đỉnh thật không quá -1,5 dBTP. Ra tệp mới, không ghi đè.
# Cách chạy: python chot_tieng.py <video.mp4> [--ra video_chot.mp4] [--tieng tieng.wav]
import argparse, os, tempfile

import chung as c


def main():
    ap = argparse.ArgumentParser(description='Chốt tiếng video')
    ap.add_argument('video')
    ap.add_argument('--ra')
    ap.add_argument('--tieng', help='tệp tiếng thay thế (bỏ trống: dùng tiếng trong video)')
    ts = ap.parse_args()
    video = os.path.abspath(ts.video)
    if not os.path.isfile(video):
        c.dung('không có tệp: ' + video)
    c.nap_cong_cu(os.path.dirname(video))
    ra = os.path.abspath(ts.ra or os.path.splitext(video)[0] + '_chot-tieng.mp4')
    if os.path.exists(ra):
        c.dung('đã có tệp, không ghi đè: ' + ra)
    with tempfile.TemporaryDirectory() as tam:
        wav = os.path.join(tam, 'tieng.wav')
        c.ffm('-i', os.path.abspath(ts.tieng) if ts.tieng else video, '-vn', '-ar', str(c.SR), '-c:a', 'pcm_f32le', wav)
        i, dinh = c.chot_tieng(video, wav, ra, tam)
    print(f'XONG {ra} | {i} LUFS | dinh {dinh} dBTP')


if __name__ == '__main__':
    main()
