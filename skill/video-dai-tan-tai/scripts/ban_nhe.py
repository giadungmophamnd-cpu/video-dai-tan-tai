# Làm bản nhẹ để gửi Zalo (dưới 30 MB), tiếng giữ nguyên. Ra tệp mới, không ghi đè.
# Cách chạy: python ban_nhe.py <video.mp4> [--ra ten.mp4] [--mb 29]
import argparse, os, tempfile

import chung as c


def main():
    ap = argparse.ArgumentParser(description='Làm bản nhẹ gửi Zalo')
    ap.add_argument('video')
    ap.add_argument('--ra')
    ap.add_argument('--mb', type=float, default=29)
    ts = ap.parse_args()
    video = os.path.abspath(ts.video)
    if not os.path.isfile(video):
        c.dung('không có tệp: ' + video)
    c.nap_cong_cu(os.path.dirname(video))
    ra = os.path.abspath(ts.ra or os.path.splitext(video)[0] + '_ban-nhe-gui-zalo.mp4')
    if os.path.exists(ra):
        c.dung('đã có tệp, không ghi đè: ' + ra)
    kb = int(min(2600, ts.mb * 1000 * 1000 * 8 / c.dai(video) / 1000 - 270))
    with tempfile.TemporaryDirectory() as tam:
        log = os.path.join(tam, 'hai_luot')
        chung_ = ['-i', video, '-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kb}k', '-passlogfile', log]
        c.ffm(*chung_, '-pass', '1', '-an', '-f', 'null', os.devnull)
        c.ffm(*chung_, '-pass', '2', '-maxrate', f'{kb * 2}k', '-bufsize', f'{kb * 4}k', '-profile:v', 'high',
              '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', ra)
    print(f'XONG {ra} | {os.path.getsize(ra) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
