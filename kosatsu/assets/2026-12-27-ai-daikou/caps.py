#!/usr/bin/env python3
"""ショート動画（2026-12-27 外注の仕事をAIで引き受ける）の場面の画像。元は exbridge_jp/outputs/kosatsu_ai_daikou の画像。"""
from pathlib import Path
from PIL import Image
O=Path(__file__).resolve().parent; S=Path("/home/kojima/work/exbridge_jp/outputs/kosatsu_ai_daikou")
for n,src,box in (("scan","scan",(40,20,1400,810)),("overlay","overlay",(40,20,1400,810)),("ec","ec",(40,20,2360,710)),("gyoushu","gyoushu",(40,20,2360,960))):
    im=Image.open(S/f"{src}.png").convert("RGB"); print(n,im.size); im.crop(box).save(O/f"s_{n}.jpg",quality=90)
