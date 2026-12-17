#!/usr/bin/env python3
"""2026-12-17 『AIで国会を読む』の驚きショートの場面の画像の元。Mind の本のページ・国会トラッカー・国会ファクトを 1280 幅で全体を撮る。
切り抜きは crop_20261217_kokkaiai.py（価格の欄・実在の議員名・顔・党名は入れない）。
  /usr/bin/python3 kurage/kosatsu/shot_20261217_kokkaiai.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-kokkaiai"); A.mkdir(parents=True, exist_ok=True)
PAGES = {"full_book.png": "https://www.exdirect.net/mind/kokkai-ai",
         "full_tracker.png": "https://xb4g.com/giin/tracker/",
         "full_fact.png": "https://xb4g.com/fact/",
         "full_blog.png": "https://exbridge.jp/vibeblog/2026-12-17-kokkai-kaigiroku-api-touben-kakunin.html"}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    for name, url in PAGES.items():
        pg.goto(url, wait_until="networkidle", timeout=90000)
        pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}"); pg.wait_for_timeout(800)
        pg.screenshot(path=str(A / name), full_page=True); print(name)
    b.close()
