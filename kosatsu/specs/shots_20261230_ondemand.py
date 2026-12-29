#!/usr/bin/python3
"""On Demand のショート2本（2026-12-30-ondemand・2026-12-30-mind-on-demand-book）の画面カードのうち、
ページの言葉が写るものを本番から撮り直す（2026-12-30「作って欲しい本を依頼する」への言い換え）。
  /usr/bin/python3 specs/shots_20261230_ondemand.py
"""
import io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

A = pathlib.Path(__file__).resolve().parent.parent / "assets"
OD, BK = A / "2026-12-30-ondemand", A / "2026-12-30-mind-on-demand-book"


def save(png: bytes, path, box=None):
    im = Image.open(io.BytesIO(png)).convert("RGB")
    if box:
        im = im.crop(box)
    im = im.resize((780, round(im.height * 780 / im.width)), Image.LANCZOS)
    im.save(path, quality=90)
    print(path.name, im.size)



def webfont(pg):
    """撮る機械に Noto Sans JP が入っていないので、Web フォントで読ませる（ページの指定は "Noto Sans JP"）。"""
    pg.add_style_tag(url="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;800;900&display=block")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(2500)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1100, "height": 1400})
    pg.goto("https://www.exdirect.net/mind/ondemand", wait_until="networkidle")
    webfont(pg)
    save(pg.locator("header.od-hero").screenshot(), OD / "s_hero.jpg")
    save(pg.locator("div.od-flow").locator("xpath=..").screenshot(), OD / "s_steps.jpg")
    save(pg.locator("div.od-share").screenshot(), OD / "s_share.jpg")
    pg.goto("https://www.exdirect.net/mind/mind-on-demand", wait_until="networkidle")
    webfont(pg)
    save(pg.locator("div.bk").screenshot(), BK / "s_book.jpg", (0, 0, 1080, 700))
    save(pg.locator("section.mfeat").screenshot(), BK / "s_mcp.jpg")
    b.close()
c = Image.open("/home/kojima/work/kbook-mind-on-demand/cover/cover.png").convert("RGB")
print(c.size)
c = c.crop((60, 1150, 1540, 1717))   # 表紙の4つの流れ
c.resize((780, round(c.height * 780 / c.width)), Image.LANCZOS).save(BK / "s_pillars.jpg", quality=90)
m = Image.open(BK / "s_mcp.jpg")
m.crop((0, 0, 780, 222)).save(BK / "s_mcp.jpg", quality=90)   # 見出しと要点だけ
