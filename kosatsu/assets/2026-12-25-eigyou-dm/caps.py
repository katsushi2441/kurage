#!/usr/bin/env python3
"""驚きショート（営業DMに売り込みで返す・2026-12-25）の画面。公開中の vibeblog 記事を 1280 幅で撮り、
見出し(h2)から、次の見出しの手前までの本文（p・ol・ul だけ。間に入る別の段の箱は含めない）を切る。
  /usr/bin/python3 kurage/kosatsu/assets/2026-12-25-eigyou-dm/caps.py"""
import os
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
URL = "https://exbridge.jp/vibeblog/2026-12-25-eigyou-dm-henshin-ai-jidou-urikomi.html"
SECTIONS = {
    "s_okyaku": "売り込んできた相手も",
    "s_shikumi": "当社でいま動いている仕組み",
    "s_kaesanai": "返さない相手を",
    "s_suuji": "9日間の数字",
    "s_yoyuu": "心に余裕ができる",
}
JS = """(t) => {
  const h = [...document.querySelectorAll('h2')].find(e => e.innerText.includes(t));
  const top = h.getBoundingClientRect().top + scrollY;
  let bottom = h.getBoundingClientRect().bottom + scrollY;
  for (let e = h.nextElementSibling; e && e.tagName !== 'H2'; e = e.nextElementSibling) {
    if (!['P','OL','UL'].includes(e.tagName)) break;   // 別の段の箱が来たらそこで止める
    bottom = e.getBoundingClientRect().bottom + scrollY;
  }
  return [top, bottom];
}"""
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(URL, wait_until="networkidle")
    for name, t in SECTIONS.items():
        top, bottom = pg.evaluate(JS, t)
        clip = {"x": 88, "y": top - 14, "width": 1104, "height": bottom - top + 30}
        pg.screenshot(path=f"{H}/{name}.jpg", quality=92, type="jpeg", full_page=True, clip=clip)
        print(name, round(top), round(bottom - top))
    br.close()
