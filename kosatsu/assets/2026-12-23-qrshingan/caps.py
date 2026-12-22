#!/usr/bin/env python3
"""2026-12-23 QRコードの真贋判定（TOPPAN MaskTone の実証実験）の驚きショートの画面を、記事から撮る（1280 幅）。
表は行の位置で切る（価格の行は入れない）。  /usr/bin/python3 kurage/kosatsu/assets/2026-12-23-qrshingan/caps.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent
U = "https://exbridge.jp/vibeblog/2026-12-23-qr-code-shingan-hantei-toppan-masktone-jisshou.html"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(U, wait_until="networkidle", timeout=90000); pg.wait_for_timeout(800)
    def rows(ti, r0, r1, name, pad=8):
        bx = pg.evaluate("""([ti,r0,r1])=>{const t=document.querySelectorAll('article table, main table, table')[ti];const rs=t.querySelectorAll('tr');
          const a=rs[r0].getBoundingClientRect(),z=rs[r1].getBoundingClientRect(),tb=t.getBoundingClientRect();
          return {x:tb.left+scrollX,y:a.top+scrollY,w:tb.width,h:z.bottom-a.top}}""", [ti, r0, r1])
        pg.screenshot(path=str(A / name), full_page=True, type="jpeg", quality=92,
                      clip={"x": bx["x"] - pad, "y": bx["y"] - pad, "width": bx["w"] + pad * 2, "height": bx["h"] + pad * 2}); print(name, bx)
    rows(0, 0, 6, "s_facts.jpg")      # 見出し〜刷る側に要らないもの
    rows(0, 7, 9, "s_jisshou.jpg")    # 実証実験の期間・対象・提供の予定（価格の行の手前まで）
    rows(1, 0, 5, "s_mihappyou.jpg")
    bx = pg.evaluate("""()=>{const u=[...document.querySelectorAll('ul')].find(u=>u.textContent.includes('登録と照合')).getBoundingClientRect();return {x:u.left+scrollX,y:u.top+scrollY,w:u.width,h:u.height}}""")
    pg.screenshot(path=str(A / "s_houhou.jpg"), full_page=True, type="jpeg", quality=92, clip={"x": bx["x"] - 30, "y": bx["y"] - 8, "width": bx["w"] + 40, "height": bx["h"] + 16}); print("s_houhou", bx)
    bx = pg.evaluate("""()=>{const i=document.querySelector('img[src*="fig_degrade"]').getBoundingClientRect();return {x:i.left+scrollX,y:i.top+scrollY,w:i.width,h:i.height}}""")
    pg.screenshot(path=str(A / "s_degrade.jpg"), full_page=True, type="jpeg", quality=92, clip={"x": bx["x"], "y": bx["y"], "width": bx["w"], "height": bx["h"]}); print("s_degrade", bx)
    b.close()
