#!/usr/bin/env python3
"""2026-12-17 「Brain は AI に任せて、経営者は Mind を売る」の驚きショートの場面の画像を、shot_20261217_mindsell.py の full_post.png / full_mind.png から切り抜く（価格の欄は入れない）。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_mindsell.py"""
from pathlib import Path
from PIL import Image
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-mindsell")
J = {"s_brain.jpg": ("full_post.png", (90, 1196, 1190, 1460)),
     "s_mind.jpg": ("full_post.png", (90, 1468, 1190, 1815)),
     "s_kurage.jpg": ("full_post.png", (90, 2471, 1190, 2780)),
     "s_store.jpg": ("full_post.png", (90, 3058, 1190, 3250))}
for name, (src, box) in J.items():
    im = Image.open(A / src).convert("RGB").crop(box); im.save(A / name, quality=92); print(name, im.size)
