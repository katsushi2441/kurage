#!/usr/bin/env python3
"""2026-12-25 驚きショート（AIだけが働く会社になるまでの半年）の場面の画像。中身は記事に書いたことだけ。"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent
CSS = """*{box-sizing:border-box;margin:0}body{width:900px;height:400px;font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;background:#eef5fb;color:#10263d;padding:26px 40px}
h2{font-size:31px;color:#0b5cad;margin-bottom:14px}
.r{display:flex;align-items:center;gap:20px;background:#fff;border-left:8px solid #0b6bcb;border-radius:10px;padding:11px 18px;margin:9px 0;font-size:25px;font-weight:700}
.r b{color:#0b5cad;width:190px;flex:none}
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px}.g div{background:#fff;border-radius:12px;padding:14px 22px;font-size:22px;font-weight:700}.g b{display:block;font-size:50px;line-height:1.25;color:#0b5cad}"""
page = lambda t, i: f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><h2>{t}</h2>{i}</body></html>"
rows = lambda x: "".join(f"<div class=r><b>{a}</b>{c}</div>" for a, c in x)
cards = {
 "s_keika": page("2025年から2026年5月まで", rows([("2025年初め", "ChatGPTの答えに驚く"), ("2025年", "バイブコーディングに挑戦、満足できず"), ("2026年5月", "連休に、思ったとおりのものができた"), ("2026年6月", "業務システムも全部AIで作れると確認")])),
 "s_gyoumu": page("7月から、自社の業務をAIで作り替えた", rows([("基幹業務", "財務会計・販売管理・勤怠管理"), ("ネット通販", "11月に作り直して切り替え"), ("つなぎ方", "MCP（AIが直接読んで操作する）"), ("人の役目", "決める・確かめる・「送って」")])),
 "s_kazu": page("半年でできたもの（2026年12月の時点）", "<div class=g><div><b>200以上</b>開発した業務システム</div><div><b>150以上</b>販売しているソフトウェア製品</div><div><b>120冊以上</b>電子書籍</div><div><b>5社</b>AI-IT顧問契約</div></div>"),
 "s_fax": page("最後に残ったのは、FAXだった", rows([("届くFAX", "メールになり、AIが読む"), ("送るFAX", "メールから出せる"), ("取引先", "今までのやり方のまま"), ("働く場所", "スマホがあれば、どこでも")])),
}
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 900, "height": 400})
    for n, h in cards.items():
        pg.set_content(h); pg.wait_for_timeout(200)
        assert pg.evaluate("document.body.scrollHeight<=400"), n
        pg.screenshot(path=str(A / f"{n}.png")); Image.open(A / f"{n}.png").convert("RGB").save(A / f"{n}.jpg", quality=92)
    b.close()
