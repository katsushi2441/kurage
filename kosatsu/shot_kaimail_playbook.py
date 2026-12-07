#!/usr/bin/env python3
"""Kurage AI Mail の手順書の紹介ショート（2026-12-07）の場面を、公開デモ proto.exbridge.jp/kaimail/ からスマホ幅で撮る（1060×858）。
  /usr/bin/python3 kurage/kosatsu/shot_kaimail_playbook.py → kurage/kosatsu/assets/2026-12-07-kaimail-playbook/
  p1（手順書の1の欄）p2（やること・確かめること）p3（止まるの行）p4（AI が手順書を引いて止まる）p5（カードの記録）p6（進行中の記録）
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
out = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-07-kaimail-playbook")
def clip(pg, loc, name, dy=-10):
    loc.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
    bb = loc.bounding_box(); y = pg.evaluate("window.scrollY") + bb["y"] + dy
    pg.screenshot(path=str(out / name), clip={"x": 0, "y": y, "width": 530, "height": 429}, full_page=True)
    print(name, round(bb["y"]), round(bb["height"]))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 530, "height": 900}, device_scale_factor=2)
    pg.goto("https://proto.exbridge.jp/kaimail/", wait_until="networkidle"); pg.evaluate("localStorage.clear()"); pg.reload(wait_until="networkidle")
    clip(pg, pg.locator("#kp-doc .kp-doc-head"), "p1.png")
    clip(pg, pg.locator("#kp-doc h4").nth(1), "p2.png")
    clip(pg, pg.locator("#kp-doc .kp-steps li").nth(2), "p3.png")
    pg.locator(".ask", has_text="出荷連絡して").click(); pg.wait_for_timeout(600)
    clip(pg, pg.locator("#log .q").first, "p4.png")
    clip(pg, pg.locator(".kb-card[data-uid='1044']"), "p5.png")
    pg.locator(".ask", has_text="送って").click(); pg.wait_for_timeout(600)
    clip(pg, pg.locator("#kp-open"), "p6.png", dy=-6)
    b.close()
