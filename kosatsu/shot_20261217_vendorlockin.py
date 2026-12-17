#!/usr/bin/env python3
"""2026-12-17 ベンダーロックインの記事の驚きショート用に、公開済みの記事を 1280 幅で丸ごと撮り、見出しの位置を書き出す。
  /usr/bin/python3 kurage/kosatsu/shot_20261217_vendorlockin.py"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-vendorlockin")
U = "https://exbridge.jp/vibeblog/2026-12-17-vendor-lockin-kikan-system-data-seigen.html"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1).new_page()
    pg.goto(U, wait_until="networkidle", timeout=90000)
    pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}")
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(A / "full_post.png"), full_page=True)
    boxes = pg.evaluate("""[...document.querySelectorAll('h1,h2,ul,p')].map(e=>{const r=e.getBoundingClientRect();
      return [e.tagName, Math.round(r.x), Math.round(r.y+scrollY), Math.round(r.width), Math.round(r.height), e.innerText.slice(0,30)]})""")
    (A / "boxes.json").write_text(json.dumps(boxes, ensure_ascii=False, indent=0))
    b.close()
