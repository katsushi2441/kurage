#!/usr/bin/env python3
"""2026-12-17 「Brain は AI に任せて、経営者は Mind を売る」の記事の驚きショート用に、公開済みの記事と Mind のトップを 1280 幅で丸ごと撮り、見出しの位置を書き出す。
  /usr/bin/python3 kurage/kosatsu/shot_20261217_mindsell.py"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-mindsell")
PAGES = {"post": "https://exbridge.jp/vibeblog/2026-12-17-ai-keiei-brain-ai-mind-uru.html",
         "mind": "https://www.exdirect.net/mind/"}
with sync_playwright() as p:
    b = p.chromium.launch()
    for key, u in PAGES.items():
        pg = b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1).new_page()
        pg.goto(u, wait_until="networkidle", timeout=90000)
        pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}")
        pg.wait_for_timeout(800)
        pg.screenshot(path=str(A / f"full_{key}.png"), full_page=True)
        boxes = pg.evaluate("""[...document.querySelectorAll('h1,h2,h3,ul,p,section,div')].filter(e=>e.innerText&&e.innerText.length<400).map(e=>{const r=e.getBoundingClientRect();
          return [e.tagName, Math.round(r.x), Math.round(r.y+scrollY), Math.round(r.width), Math.round(r.height), e.innerText.slice(0,30)]})""")
        (A / f"boxes_{key}.json").write_text(json.dumps(boxes, ensure_ascii=False, indent=0))
    b.close()
