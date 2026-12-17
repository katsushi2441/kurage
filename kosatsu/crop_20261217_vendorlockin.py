#!/usr/bin/env python3
"""2026-12-17 ベンダーロックインの驚きショートの場面の画像を、shot_20261217_vendorlockin.py の full_post.png から切り抜く（価格の欄は無い）。"""
from pathlib import Path
from PIL import Image
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-vendorlockin")
J = {"s_limits.jpg": (90, 2030, 1000, 2320),
     "s_tech.jpg": (90, 2390, 1190, 2820),
     "s_loss.jpg": (90, 3118, 840, 3360),
     "s_ours.jpg": (90, 3640, 660, 3820)}
im0 = Image.open(A / "full_post.png").convert("RGB")
for name, box in J.items():
    im = im0.crop(box); im.save(A / name, quality=92); print(name, im.size)
