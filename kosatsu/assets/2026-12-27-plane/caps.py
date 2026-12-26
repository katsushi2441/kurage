#!/usr/bin/env python3
"""ショート動画（2026-12-27 Plane）の場面の画像。検証で撮った画面（plane-jp/outputs/shots）から切る。  /usr/bin/python3 caps.py"""
from pathlib import Path
from PIL import Image
O = Path(__file__).resolve().parent; S = Path("/home/kojima/work/plane-jp/outputs/shots")
for n, src, box in (("kanban", "c_kanban", (258, 40, 1280, 560)), ("auth", "d2_auth", (300, 70, 1260, 262)),
                    ("cycle", "c_cycle", (922, 96, 1272, 266)), ("item", "c_item", (258, 90, 860, 440)), ("pdf", "uipdf-1", (60, 40, 900, 560))):
    im = Image.open(S/f"{src}.png").convert("RGB").crop(box); im = im.resize((im.width*2, im.height*2), Image.LANCZOS); im.save(O/f"s_{n}.jpg", quality=90); print(n, im.size)
