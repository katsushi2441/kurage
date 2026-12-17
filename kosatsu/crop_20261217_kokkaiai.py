#!/usr/bin/env python3
"""2026-12-17 『AIで国会を読む』の驚きショートの場面の画像。shot_20261217_kokkaiai.py で撮った全体から切る。
価格の欄（Mind の右の箱）・実在の議員名・顔・党名は入れない。記事の分類規則のコードは要素の位置で撮る。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_kokkaiai.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-kokkaiai")
J = {"s_tracker.jpg": ("full_tracker.png", (20, 180, 920, 650)),
     "s_fact.jpg": ("full_fact.png", (116, 1436, 1164, 1750)),
     "s_book.jpg": ("full_book.png", (100, 150, 860, 560))}
for name, (src, box) in J.items():
    im = Image.open(A / src).convert("RGB").crop(box); im.save(A / name, quality=92); print(name, im.size)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 780, "height": 900})  # 狭い幅で撮ると文字が大きく写る
    pg.goto("https://exbridge.jp/vibeblog/2026-12-17-kokkai-kaigiroku-api-touben-kakunin.html", wait_until="networkidle", timeout=90000)
    h = pg.locator("h2", has_text="質疑と答弁と議事整理を分ける")
    pre = pg.locator("pre", has_text="RULES")
    a, c = h.bounding_box(), pre.bounding_box()
    pg.screenshot(path=str(A / "s_rules.png"), full_page=True,
                  clip={"x": c["x"] - 20, "y": a["y"] - 10, "width": c["width"] + 40, "height": c["y"] + c["height"] - a["y"] + 30})
    # 強調する句の位置（切り抜きの中の座標）を bg_marks 用に出す
    r = pg.evaluate("""(t) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let n; while ((n = w.nextNode())) { const i = n.textContent.indexOf(t); if (i >= 0) {
          const g = document.createRange(); g.setStart(n, i); g.setEnd(n, i + t.length);
          return Array.from(g.getClientRects()).map(x => [x.x + scrollX, x.y + scrollY, x.width, x.height]); } } return null; }""",
        "ある議員の全発言601件のうち、質疑は5件")
    ox, oy = c["x"] - 20, a["y"] - 10
    print("marks", [[round(x - ox - 4), round(y - oy - 3), round(w + 8), round(h + 6)] for x, y, w, h in r])
    b.close()
im = Image.open(A / "s_rules.png").convert("RGB")
# 「分け方は…」の段落を抜いて、見出しの帯と字幕に重ならない高さにする（上の段落とコードをつなぐ）
top, code = im.crop((0, 0, im.size[0], 205)), im.crop((0, 262, im.size[0], im.size[1]))
im = Image.new("RGB", (im.size[0], top.size[1] + code.size[1]), "white"); im.paste(top, (0, 0)); im.paste(code, (0, top.size[1])); im.save(A / "s_rules.jpg", quality=92); print("s_rules.jpg", im.size)
