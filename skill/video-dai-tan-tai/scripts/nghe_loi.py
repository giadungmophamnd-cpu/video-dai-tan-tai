# Nghe từng clip người mẫu nói, ghi mốc từng chữ ra moc_clip.json (dùng khi điền phụ đề trong ke-hoach.json).
# Cách chạy: python nghe_loi.py <thư mục dự án> [--ke-hoach ke-hoach.json] [--ra moc_clip.json]
import argparse, json, os, tempfile

import chung as c


def main():
    ap = argparse.ArgumentParser(description='Nghe lời các clip, ghi mốc từng chữ')
    ap.add_argument('du_an')
    ap.add_argument('--ke-hoach')
    ap.add_argument('--ra')
    ts = ap.parse_args()
    du_an, ke = c.doc_ke_hoach(ts.du_an, ts.ke_hoach)
    c.nap_cong_cu(du_an)
    ra = os.path.abspath(ts.ra or c.duong(du_an, ke.get('moc_chu', 'moc_clip.json'), phai_co=False))
    if os.path.exists(ra):
        c.dung('đã có tệp, không ghi đè: ' + ra)
    clip = {str(x['id']): c.duong(du_an, x['clip']) for x in ke['canh'] if x.get('loai', 'noi') == 'noi'}
    with tempfile.TemporaryDirectory() as tam:
        moc = c.nghe_cac_clip(clip, tam)
    with open(ra, 'w', encoding='utf-8') as f:
        json.dump(moc, f, ensure_ascii=False, indent=1)
    print('XONG', ra)


if __name__ == '__main__':
    main()
