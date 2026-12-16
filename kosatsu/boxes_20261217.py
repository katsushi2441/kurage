#!/usr/bin/env python3
"""shot_full_20261217.py と同じ条件で記事を開き、見出し・コード・表・画像の位置（切り抜きの座標）を出す。"""
import sys
from playwright.sync_api import sync_playwright
u = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(u, wait_until="networkidle", timeout=90000)
    pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}")
    pg.wait_for_timeout(800)
    for e in pg.query_selector_all("article h2, article pre, article table, article img, article p"):
        bb = e.bounding_box()
        if not bb: continue
        y = bb["y"] + pg.evaluate("window.scrollY")
        t = e.evaluate("e=>e.tagName"); txt = (e.inner_text() if t != "IMG" else e.get_attribute("alt") or "")[:40].replace("\n", " ")
        print(f"{t:5} x={bb['x']:.0f} y={y:.0f} w={bb['width']:.0f} h={bb['height']:.0f} {txt}")
    b.close()
