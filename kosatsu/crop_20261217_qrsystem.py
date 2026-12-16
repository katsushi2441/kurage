#!/usr/bin/env python3
"""2026-12-17 『AI駆動 QRコード業務システムの始め方』の驚きショートの場面の画像。
Kurage 点検のデモの通し試験（ktenken/tests/e2e.py）がスマホ幅で撮った画面と、Mind の本のページ（1280幅で撮る）から切り抜く。価格の欄は入れない。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_qrsystem.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-qrsystem"); A.mkdir(parents=True, exist_ok=True)
O = Path("/home/kojima/work/ktenken/outputs")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto("https://www.exdirect.net/mind/qr-system", wait_until="networkidle", timeout=90000)
    pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(A / "full_book.png"), full_page=True); b.close()
J = {"s_home.jpg": (O / "e2e_1_home.png", (0, 600, 780, 1000)),
     "s_scan.jpg": (O / "e2e_2_scan.png", (28, 700, 752, 1200)),
     "s_check.jpg": (O / "e2e_3_check.png", (0, 580, 780, 1060)),
     "s_label.jpg": (O / "e2e_8_labels.png", (0, 980, 780, 1500)),
     "s_book.jpg": (A / "full_book.png", (100, 150, 860, 690))}
for name, (src, box) in J.items():
    im = Image.open(src).convert("RGB").crop(box); im.save(A / name, quality=92); print(name, im.size)
