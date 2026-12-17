#!/usr/bin/env python3
"""2026-12-17 『AI駆動経営の始め方』の驚きショートの元の画面を撮る（全体を撮って crop_20261217_aikeiei.py で切る）。
Mind の本のページ（1280幅）、Kurage AI Mail のデモ（530幅・手順書と AI に頼む）、Kurage AI 手順書のデモ（1280幅）。
  /usr/bin/python3 kurage/kosatsu/shot_20261217_aikeiei.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-aikeiei"); A.mkdir(parents=True, exist_ok=True)
HIDE = "#kai-fab,.kai-fab{display:none!important} header{position:static!important}"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto("https://www.exdirect.net/mind/ai-keiei", wait_until="networkidle", timeout=90000)
    pg.add_style_tag(content=HIDE); pg.wait_for_timeout(800)
    pg.screenshot(path=str(A / "full_book.png"), full_page=True)
    pg.goto("https://proto.exbridge.jp/kplaybook/", wait_until="networkidle", timeout=90000)
    pg.add_style_tag(content=HIDE); pg.wait_for_timeout(800)
    pg.screenshot(path=str(A / "full_kplaybook.png"), full_page=True)
    pg.close()
    pg = b.new_page(viewport={"width": 530, "height": 900}, device_scale_factor=2)
    pg.goto("https://proto.exbridge.jp/kaimail/", wait_until="networkidle"); pg.evaluate("localStorage.clear()"); pg.reload(wait_until="networkidle")
    pg.screenshot(path=str(A / "full_kaimail.png"), full_page=True)
    pg.locator(".ask", has_text="出荷連絡して").click(); pg.wait_for_timeout(600)
    pg.screenshot(path=str(A / "full_kaimail_ask.png"), full_page=True)
    pg.locator(".ask", has_text="送って").click(); pg.wait_for_timeout(600)
    pg.screenshot(path=str(A / "full_kaimail_sent.png"), full_page=True)
    b.close()
for f in sorted(A.glob("full_*.png")):
    from PIL import Image; print(f.name, Image.open(f).size)
