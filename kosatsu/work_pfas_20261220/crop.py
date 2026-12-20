#!/usr/bin/env python3
"""2026-12-20 caps.py で撮った国会トラッカーの PFAS のページから、驚きショートの場面の画像を切る（座標は撮った画面を見て決めた）。
  /usr/bin/python3 crop.py"""
from pathlib import Path
from PIL import Image
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-20-pfas")
J = {"s_stats.jpg": (16, 170, 916, 700), "s_years.jpg": (16, 4410, 916, 5000),
     "s_questions.jpg": (16, 4100, 916, 4360), "s_gov.jpg": (16, 2410, 916, 2780)}
im = Image.open(A / "full.png").convert("RGB")
for name, box in J.items():
    c = im.crop(box); c.save(A / name, quality=92); print(name, c.size)
