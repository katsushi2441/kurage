#!/usr/bin/env python3
"""2026-12-29 困りごとのページ20本のショートの場面の画像を撮る（スマホ幅 530px・2倍・1060×858）。
  答え（h1 から）→ a.png、やり方は◯通り → b.png、始める前に確かめること → c.png、当社でできること → d.png
  出力: kurage/kosatsu/assets/2026-12-29-q-<slug>/
原稿は kpayload/data/komarigoto/<slug>.json（site が agent なら /agent/q/、solution なら /solution/q/）。"""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
SRC = Path("/home/kojima/work/kpayload/data/komarigoto"); OUT = Path("/home/kojima/work/kurage/kosatsu/assets")
only = set(sys.argv[1:])
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 530, "height": 900}, device_scale_factor=2)
    for f in sorted(SRC.glob("*.json")):
        k = json.loads(f.read_text()); s = f.stem
        if only and s not in only: continue
        url = f"https://exbridge.jp/{k['site']}/q/{s}.html"
        out = OUT / f"2026-12-29-q-{s}"; out.mkdir(parents=True, exist_ok=True)
        pg.goto(url, wait_until="networkidle")
        pg.add_style_tag(content="#kai-fab,.kai-fab,.crumb{display:none!important}")
        def clip(el, name):
            el.scroll_into_view_if_needed(); y = pg.evaluate("window.scrollY") + el.bounding_box()["y"] - 6
            pg.screenshot(path=str(out / name), full_page=True, clip={"x": 0, "y": y, "width": 530, "height": 429})
        clip(pg.locator("h1").first, "a.png")
        for name, key in (("b.png", "やり方は"), ("c.png", "始める前に確かめること"), ("d.png", "当社でできること")):
            clip(pg.locator("section.km-sec h2", has_text=key).first, name)
        print(s, "ok")
    b.close()
