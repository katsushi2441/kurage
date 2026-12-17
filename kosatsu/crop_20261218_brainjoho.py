#!/usr/bin/env python3
"""2026-12-18 「Brain 情報商材」の驚きショートの場面の画像。X-Direct ブログの「5つのこと」・Mind の本のページ（目次と改訂の履歴）・
ご利用案内の「AI と一緒に読む（MCP）」の5つの道具・Mind の一覧を撮って、見出しの位置から切る。価格の欄は入れない。UA に bot を入れる。
  /usr/bin/python3 kurage/kosatsu/crop_20261218_brainjoho.py"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-18-brainjoho"); A.mkdir(parents=True, exist_ok=True)
# 名前: (URL, 見出しの文字, 見出しの上の余白, 高さ, 幅（0 は main の幅）)
J = {"s_five": ("https://www.exdirect.net/guide/brain-johoshozai-kau-mae-kakunin-mind", "買う前に確かめる5つのこと", 10, 515, 780),
     "s_ba": ("https://www.exdirect.net/guide/brain-johoshozai-kau-mae-kakunin-mind", "Brain の運営会社は「場」を提供する立場", 10, 420, 780),
     "s_toc": ("https://www.exdirect.net/mind/dify", "目次", 10, 470, 0),
     "s_mcp": ("https://www.exdirect.net/mind/help", "AI と一緒に読む（MCP）", 10, 470, 0)}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 900}, user_agent="Mozilla/5.0 (compatible; KurageCaptureBot/1.0)")
    for name, (u, head, pad, h, w) in J.items():
        pg.goto(u, wait_until="networkidle", timeout=90000)
        pg.add_style_tag(content="#kai-fab,.kai-fab{display:none!important} header{position:static!important}"); pg.wait_for_timeout(800)
        el = pg.locator("h2,h3").filter(has_text=head).first
        bb = el.bounding_box(); y = bb["y"] + pg.evaluate("window.scrollY")
        main = pg.locator("main").first.bounding_box() if pg.locator("main").count() else {"x": 90, "width": 1100}
        x0 = max(0, int(main["x"]) - 10); x1 = min(1280, int(main["x"] + main["width"]) + 10)
        if w: x0 = max(0, int(bb["x"]) - 20); x1 = x0 + w
        pg.screenshot(path=str(A / "full.png"), full_page=True)
        im = Image.open(A / "full.png").convert("RGB").crop((x0, int(y) - pad, x1, int(y) - pad + h)); im.save(A / f"{name}.jpg", quality=92)
        print(name, im.size, round(y))
    b.close()
(A / "full.png").unlink()
