#!/usr/bin/env python3
"""ショート動画（2026-12-27 Plane 導入キット）の場面の画像。元は plane-kit/outputs/article の画像。  /usr/bin/python3 caps.py"""
from pathlib import Path
from PIL import Image
O=Path(__file__).resolve().parent; S=Path("/home/kojima/work/plane-kit/outputs/article")
for n,src,box in (("sheet","sheet",(0,0,2078,530)),("check","term",(0,0,1200,300)),("list","list",(0,0,1178,491)),("timeline","timeline",(0,40,1174,300))):
    im=Image.open(S/f"{src}.png").convert("RGB").crop(box); im=im if n=="sheet" else im.resize((im.width*2,im.height*2),Image.LANCZOS); im.save(O/f"s_{n}.jpg",quality=90); print(n,im.size)
