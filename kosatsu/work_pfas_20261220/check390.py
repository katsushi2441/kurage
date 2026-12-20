#!/usr/bin/env python3
"""公開した2本の記事を 390px で開き、横にはみ出していないか見る（読むだけ）。"""
from playwright.sync_api import sync_playwright
U = ["https://exbridge.jp/vibeblog/2026-12-20-pfas-kokkai-kaigiroku-api.html", "https://www.exdirect.net/guide/pfas-kokkai-shitsugi-touben-suii"]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 390, "height": 844})
    for i, u in enumerate(U):
        pg.goto(u, wait_until="networkidle", timeout=90000)
        w = pg.evaluate("document.documentElement.scrollWidth")
        wide = pg.evaluate("""[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>392 && getComputedStyle(e).position!=='fixed' && !e.closest('pre,table,.table-wrap')}).slice(0,5).map(e=>e.tagName+'.'+e.className)""")
        print(u, "scrollWidth", w, wide)
        pg.screenshot(path=f"m390_{i}.png")
    b.close()
