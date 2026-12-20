#!/usr/bin/env python3
"""2026-12-20 PFAS の驚きショートの画面を、国会トラッカーの PFAS のページから撮る（1280 幅・読むだけ）。
  /usr/bin/python3 caps.py → kurage/kosatsu/assets/2026-12-20-pfas/full.png と boxes.json"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/kojima/work/kurage/kosatsu/assets/2026-12-20-pfas"); A.mkdir(parents=True, exist_ok=True)
BOX = """(t) => { const els=[...document.querySelectorAll('section,.card,div,table,ul,ol')];
  let best=null; for (const e of els){ if(!e.innerText||!e.innerText.includes(t)) continue;
    const r=e.getBoundingClientRect(); if(r.width<300) continue; if(!best||r.height<best.h) best={x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height}; }
  return best; }"""
boxes = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto("https://xb4g.com/giin/tracker/pfas", wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(A / "full.png"), full_page=True)
    for k, t in (("stats", "取り上げた"), ("lead", "PFAS（ピーファス）は有機フッ素化合物の総称"), ("years", "2025年"),
                 ("party", "党（会派）ごとの"), ("questions", "浄水や汚染水の処理の技術"), ("giin", "赤嶺政賢"),
                 ("gov", "水道水におけるＰＦＯＳ"), ("points", "数字で見る要点")):
        boxes[k] = pg.evaluate(BOX, t)
    b.close()
(A / "boxes.json").write_text(json.dumps(boxes, ensure_ascii=False, indent=1)); print(json.dumps(boxes, ensure_ascii=False))
