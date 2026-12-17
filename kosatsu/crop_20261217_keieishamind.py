#!/usr/bin/env python3
"""2026-12-17 「Brain より Mind」経営者向けの驚きショートの場面の画像。Mind の一覧・本のページ（AI で読める帯）・Kurage Mind-Store の商品ページを撮って切る。
アクセス数に入らないよう UA に bot を入れて撮る。価格の欄は切り抜きに入れない。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_keieishamind.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-keieishamind"); A.mkdir(parents=True, exist_ok=True)
P = {"full_list": "https://www.exdirect.net/mind/", "full_book": "https://www.exdirect.net/mind/ai-kiban",
     "full_store": "https://kappstore.exbridge.jp/app.php?id=100bc9bedef07a29"}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 900}, user_agent="Mozilla/5.0 (compatible; KurageCaptureBot/1.0)")
    for k, u in P.items():
        pg.goto(u, wait_until="networkidle", timeout=90000)
        pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}"); pg.wait_for_timeout(800)
        pg.screenshot(path=str(A / f"{k}.png"), full_page=True); print(k, Image.open(A / f"{k}.png").size)
    b.close()
J = {"s_concept.jpg": ("full_list.png", (90, 300, 1190, 820)),
     "s_books.jpg": ("full_list.png", (90, 1305, 1190, 1645)),
     "s_mcp.jpg": ("full_book.png", (90, 1180, 1190, 1610)),
     "s_store.jpg": ("full_store.png", (250, 445, 1030, 890))}
for name, (src, box) in J.items():
    im = Image.open(A / src).convert("RGB").crop(box); im.save(A / name, quality=92); print(name, im.size)
