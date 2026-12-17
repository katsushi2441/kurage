#!/usr/bin/env python3
"""2026-12-17 『AI駆動経営の始め方』の驚きショートの場面の画像。
Mind の本のページ（shot_20261217_aikeiei.py の full_book.png・価格の欄は入れない）と、
Kurage AI Mail の公開デモ（架空の会社・宛先や社名の行は入れない）から切る。
  /usr/bin/python3 kurage/kosatsu/crop_20261217_aikeiei.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-17-aikeiei")
book = Image.open(A / "full_book.png").convert("RGB")
# 縦に長いと見出しに重なるので、表紙と題名の部分（760×470）の左右に白を足して横長に（価格の欄は x>860 なので入れない）
bk = book.crop((100, 150, 860, 620)); cv = Image.new("RGB", (1000, 470), "white"); cv.paste(bk, (120, 0)); cv.save(A / "s_book.jpg", quality=92)
book.crop((115, 1900, 1165, 2370)).save(A / "s_bookai.jpg", quality=92)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 530, "height": 900}, device_scale_factor=2)
    pg.goto("https://proto.exbridge.jp/kaimail/", wait_until="networkidle"); pg.evaluate("localStorage.clear()"); pg.reload(wait_until="networkidle")
    pg.locator(".ask", has_text="出荷連絡して").click(); pg.wait_for_timeout(800)
    pg.screenshot(path=str(A / "log_full.png"), full_page=True)
    log = pg.locator("#log"); log.scroll_into_view_if_needed(); bb = log.bounding_box(); sy = pg.evaluate("window.scrollY")
    # 「下書き（まだ送っていない）」と「合言葉」の行の位置
    def ypos(text):
        return pg.evaluate("""(t)=>{const w=document.createTreeWalker(document.querySelector('#log'),NodeFilter.SHOW_TEXT);let n;
          while(n=w.nextNode()){const i=n.textContent.indexOf(t); if(i>=0){const r=document.createRange(); r.setStart(n,i); r.setEnd(n,i+t.length);
          const q=r.getBoundingClientRect(); return [q.top+window.scrollY,q.bottom+window.scrollY];}} return null;}""", text)
    print("log", bb, sy, ypos("手順書で進めます"), ypos("下書き（まだ送っていない）"), ypos("合言葉"), ypos("MCP"))
    b.close()

# 場面3: AI の返事の先頭（手順書で進めます・止まるところ）と、手順書の「止まる」の行（宛先や社名の行は入れない）
lg = Image.open(A / "log_el.png").convert("RGB"); st = Image.open(A / "stop_li.png").convert("RGB")
c = Image.new("RGB", (1000, 125 + 30 + st.height + 20), "white")
c.paste(lg.crop((0, 0, 928, 125)), (36, 10)); c.paste(st, (4, 125 + 30)); c.save(A / "s_stop.jpg", quality=92)
# 場面4: MCP の記録（手順書・1行ずつの記録）と「下書きと合言葉（まだ送っていない）」の行。宛先の行は入れない
mc = lg.crop((0, 665, 928, 1030)); last = lg.crop((0, 1098, 928, 1150))
c = Image.new("RGB", (928, mc.height + last.height), (17, 24, 39)); c.paste(mc, (0, 0)); c.paste(last, (0, mc.height)); c.save(A / "s_aikotoba.jpg", quality=92)
for f in ["s_book.jpg", "s_stop.jpg", "s_aikotoba.jpg", "s_bookai.jpg"]: print(f, Image.open(A / f).size)
