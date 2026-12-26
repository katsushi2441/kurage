#!/usr/bin/env python3
"""ショート動画（2026-12-27 GitHub Pages とメール）の場面の画像。公開済みの記事から切る。  /usr/bin/python3 caps.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
O = Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 760, "height": 1400}, locale="ja-JP", device_scale_factor=1.6)
    g.goto("https://exbridge.jp/vibeblog/2026-12-27-homepage-github-pages-dokuji-domain-mail.html"); g.wait_for_timeout(1500)
    g.add_style_tag(content="header,[class*=float],[class*=chat]{position:static!important}")
    for n, sel, t in (("table", "article table, main table", "MX・SPF・DKIM"), ("dns", "ol", "Custom domain"), ("move", "ol", "社員全員のアドレス")):
        e = g.locator(sel, has_text=t).first; e.scroll_into_view_if_needed(); g.wait_for_timeout(300)
        e.screenshot(path=str(O/f"s_{n}.jpg"), type="jpeg", quality=90); print(n, Image.open(O/f"s_{n}.jpg").size)
    a = g.locator("pre", has_text="nslookup").first; a.scroll_into_view_if_needed(); g.wait_for_timeout(300)
    q = a.evaluate("e=>{let t=e;while(t&&!(t.nextElementSibling&&t.nextElementSibling.tagName=='P'))t=t.parentElement;const r=e.getBoundingClientRect(),n=t.nextElementSibling.getBoundingClientRect();return [r.x,r.y+scrollY,r.width,n.bottom-r.y]}")
    g.screenshot(path=str(O/"s_mx.jpg"), type="jpeg", quality=90, full_page=True, clip={"x": q[0]-10, "y": q[1]-12, "width": q[2]+20, "height": q[3]+20})
    b.close()
