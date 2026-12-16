#!/usr/bin/env python3
"""2026-12-17 本3冊（Dify・n8n・ONLYOFFICE 入門）の驚きショート用に、記事と本のページを 1280 幅で丸ごと撮る。
場面のカードは、この full_*.png から PIL で切り抜く（価格の欄は切り抜きに入れない）。
  /usr/bin/python3 kurage/kosatsu/shot_full_20261217.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets")
J = {
    "2026-12-17-difybook": ["https://exbridge.jp/vibeblog/2026-12-17-dify-chatbot-shanai-kitei-api.html", "https://www.exdirect.net/mind/dify"],
    "2026-12-17-n8nbook": ["https://exbridge.jp/vibeblog/2026-12-17-n8n-csv-mojibake-shift-jis.html", "https://www.exdirect.net/mind/n8n"],
    "2026-12-17-onlyofficebook": ["https://exbridge.jp/vibeblog/2026-12-17-onlyoffice-kumikomi-jwt-callback-key.html", "https://www.exdirect.net/mind/onlyoffice"],
}
with sync_playwright() as p:
    b = p.chromium.launch()
    for slug, urls in J.items():
        for name, u in zip(("full_blog.png", "full_book.png"), urls):
            pg = b.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
            pg.goto(u, wait_until="networkidle", timeout=90000)
            pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}")
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(A / slug / name), full_page=True)
            print(slug, name, pg.evaluate("document.documentElement.scrollHeight"))
            pg.close()
    b.close()
