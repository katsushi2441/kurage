#!/usr/bin/env python3
"""2026-12-17 保守の本2冊の驚きショートの場面の画像を、shot_20261217_hoshu.py の full_*.png から切り抜く。
価格の欄（本のページの右の箱・保守サービスの金額・入金待ちの金額）は入れない。"""
from pathlib import Path
from PIL import Image
A = Path("/home/kojima/work/kurage/kosatsu/assets")
T, C = "2026-12-17-hoshuticket", "2026-12-17-hoshucostdown"
BOOK = (100, 150, 860, 690)
J = {
    T: {"s_remain.jpg": (T, "full_my.png", (170, 240, 1110, 680)),
        "s_work.jpg": (T, "full_admin.png", (190, 345, 1090, 860)),
        "s_book.jpg": (T, "full_book.png", BOOK)},
    C: {"s_accept.jpg": (C, "full_service.png", (166, 530, 1114, 900)),
        "s_howto.jpg": (C, "full_service.png", (166, 920, 1114, 1210)),
        "s_remain.jpg": (T, "full_my.png", (170, 240, 1110, 680)),
        "s_book.jpg": (C, "full_book.png", BOOK)},
}
for slug, m in J.items():
    for name, (src_slug, src, box) in m.items():
        im = Image.open(A / src_slug / src).convert("RGB").crop(box)
        im.save(A / slug / name, quality=92)
        print(slug, name, im.size)
