#!/usr/bin/env python3
"""驚きショート（2026-12-25 Sveltia CMS）の場面の画像。管理画面の実写（sveltia-kit/verify/shots）と公開済みの記事から作る。  /usr/bin/python3 caps.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
O = Path(__file__).resolve().parent; S = Path("/home/kojima/work/sveltia-kit/verify/shots")
Image.open(S/"edit.png").convert("RGB").crop((0, 0, 1240, 540)).save(O/"s_edit.jpg", quality=90)
c = Image.new("RGB", (1240, 620), "#dfeaf2")
for x, f in ((190, "works_phone_list.png"), (660, "tpl_phone_new.png")):
    c.paste(Image.open(S/f).convert("RGB").crop((0, 0, 390, 580)), (x, 40))
c.save(O/"s_phone.jpg", quality=90)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 760, "height": 1400}, locale="ja-JP", device_scale_factor=1.6)
    g.goto("https://exbridge.jp/vibeblog/2026-12-25-sveltia-cms-nihongo-dounyu-kit.html"); g.wait_for_timeout(1500)
    for n, sel, t in (("table", "table", "ファイル名が前の日になる"), ("code", "pre", "timezone: local")):
        e = g.locator(sel, has_text=t).first; e.scroll_into_view_if_needed(); g.wait_for_timeout(300); e.screenshot(path=str(O/f"s_{n}.jpg"), type="jpeg", quality=90)
        print(n, Image.open(O/f"s_{n}.jpg").size)
        if n == "table": print([(r.inner_text()[:16], r.bounding_box()) for r in e.locator("tr").all()], e.bounding_box())
    b.close()
