#!/usr/bin/env python3
"""2026-12-17 L・防炎くん（X-Direct ブログ guide/lithium-ion-denchi-hakka-taisaku-l-bouenkun）の驚きショートの場面の画像。
記事と商品ページ /product/314977 を 1280 幅で撮って切り抜く。商品ページは「商品の情報」の表だけ（価格の欄は入れない）。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_lbouen.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-lbouen"); A.mkdir(parents=True, exist_ok=True)
U = {"article": "https://www.exdirect.net/guide/lithium-ion-denchi-hakka-taisaku-l-bouenkun",
     "product": "https://www.exdirect.net/product/314977"}
with sync_playwright() as p:
    b = p.chromium.launch()
    for k, u in U.items():
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(u, wait_until="networkidle", timeout=90000)
        pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}"); pg.wait_for_timeout(800)
        pg.screenshot(path=str(A / f"full_{k}.png"), full_page=True); pg.close()
    b.close()
J = {"s_runaway.jpg": ("article", (100, 3180, 860, 3570)),
     "s_spec.jpg": ("product", (125, 3185, 830, 3565)),
     "s_agent.jpg": ("article", (100, 4660, 860, 5030)),
     "s_place.jpg": ("article", (100, 7155, 860, 7670))}
for name, (k, box) in J.items():
    im = Image.open(A / f"full_{k}.png").convert("RGB").crop(box); im.save(A / name, quality=92); print(name, im.size)
