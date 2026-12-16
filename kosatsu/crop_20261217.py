#!/usr/bin/env python3
"""2026-12-17 本3冊の驚きショートの場面の画像を、shot_full_20261217.py の full_*.png と本の図から切り抜く。
座標は boxes_20261217.py で測った記事の位置。本のページは価格の欄（右の列）を入れない。"""
from pathlib import Path
from PIL import Image
A = Path("/home/kojima/work/kurage/kosatsu/assets")
F = Path("/home/kojima/work/kbook-kits/books")
BOOK = (100, 150, 860, 690)   # 表紙・書名・副題・説明の頭（右の価格の箱は x>860）
J = {
    "2026-12-17-difybook": {
        "s_prompt.jpg": ("full_blog.png", (90, 2875, 1190, 3195)),
        "s_answers.jpg": ("full_blog.png", (90, 3207, 1190, 3510)),
        "s_chat.jpg": (F / "dify/figs/chat.png", None),
        "s_book.jpg": ("full_book.png", BOOK),
    },
    "2026-12-17-n8nbook": {
        "s_table.jpg": ("full_blog.png", (90, 2835, 1190, 3335)),
        "s_code.jpg": ("full_blog.png", (90, 3620, 1190, 3968)),
        "s_write.jpg": ("full_blog.png", (90, 4742, 1190, 5232)),
        "s_book.jpg": ("full_book.png", BOOK),
    },
    "2026-12-17-onlyofficebook": {
        "s_status.jpg": ("full_blog.png", (90, 3965, 1190, 4370)),
        "s_samekey.jpg": (F / "onlyoffice/figs/same_key_old_version.png", None),
        "s_nginx.jpg": ("full_blog.png", (90, 6467, 1190, 6652)),
        "s_saved.jpg": (F / "onlyoffice/figs/editor_saved.png", None),
        "s_book.jpg": ("full_book.png", BOOK),
    },
}
for slug, m in J.items():
    for name, (src, box) in m.items():
        im = Image.open(src if isinstance(src, Path) else A / slug / src).convert("RGB")
        if box: im = im.crop(box)
        im.save(A / slug / name, quality=92)
        print(slug, name, im.size)
