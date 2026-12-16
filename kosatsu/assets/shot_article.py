#!/usr/bin/env python3
"""vibeblog の記事を幅1280で撮り、見出し(h2)・表・図ごとの位置を出す（驚きショートの場面の素材）。
  /usr/bin/python3 kurage/kosatsu/assets/shot_article.py <URL> <出力png>"""
import json, sys
from playwright.sync_api import sync_playwright
url, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(url, wait_until="networkidle")
    boxes = pg.evaluate("""() => [...document.querySelectorAll('article h2, article table, article img, main h2, main table, main img')].map(e => {const r=e.getBoundingClientRect(); return [e.tagName, (e.innerText||e.alt||'').slice(0,30), Math.round(r.x), Math.round(r.y+scrollY), Math.round(r.width), Math.round(r.height)]})""")
    pg.screenshot(path=out, full_page=True)
    b.close()
for x in boxes: print(json.dumps(x, ensure_ascii=False))
