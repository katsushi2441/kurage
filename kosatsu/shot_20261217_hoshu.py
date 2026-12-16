#!/usr/bin/env python3
"""2026-12-17 保守の本2冊（『AI駆動 保守チケットの始め方』『高いシステム保守料金を下げる方法』）の驚きショート用に、
Kurage Help のデモ（お客様のページ・管理画面）と本のページ・保守サービスのページを 1280 幅で丸ごと撮る。
デモはお客様ごとの見本のデータ（data/demo/<セッション>）なので、撮っても本物のデータには触らない。
  /usr/bin/python3 kurage/kosatsu/shot_20261217_hoshu.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets")
T, C = A / "2026-12-17-hoshuticket", A / "2026-12-17-hoshucostdown"
T.mkdir(parents=True, exist_ok=True); C.mkdir(parents=True, exist_ok=True)
D = "https://proto.exbridge.jp/khelp/"
HIDE = "#kai-fab,.kai-fab{display:none!important} header{position:static!important}"
def shot(pg, path):
    pg.add_style_tag(content=HIDE); pg.wait_for_timeout(800)
    pg.screenshot(path=str(path), full_page=True)
    print(path.name, pg.evaluate("document.documentElement.scrollHeight"))
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
    pg = ctx.new_page()
    pg.goto(D, wait_until="networkidle", timeout=90000); shot(pg, T / "full_lp.png")
    pg.goto(D + "my.php?k=" + "a1" * 20, wait_until="networkidle"); shot(pg, T / "full_my.png")
    pg.goto(D + "admin.php", wait_until="networkidle")
    pg.fill("input[type=password]", "demo"); pg.keyboard.press("Enter"); pg.wait_for_load_state("networkidle")
    shot(pg, T / "full_admin.png")
    for u, path in [("https://www.exdirect.net/mind/hoshu-ticket", T / "full_book.png"),
                    ("https://www.exdirect.net/mind/hoshu-cost-down", C / "full_book.png"),
                    ("https://kappstore.exbridge.jp/helpdesk/", C / "full_service.png")]:
        pg.goto(u, wait_until="networkidle", timeout=90000); shot(pg, path)
    b.close()
