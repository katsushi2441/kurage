#!/usr/bin/env python3
"""2027-01-02 GSC で表示のある AI の語の解説5本（Qwen4・GPT-Ada・AirLLM・Muse AI・claude-ads）のショートの場面の画像を撮る。
vibeblog の記事をスマホ幅540・2倍で開き、見出し（h2）から高さ460を切る → 1080×920（字が大きく読める）。途中の宣伝の枠は隠す。出力: kurage/kosatsu/assets/2027-01-02-<tag>/s<n>.jpg"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT = Path("/home/kojima/work/kurage/kosatsu/assets")
B = "https://exbridge.jp/vibeblog/"
JOBS = {
    "qwen4": ("2027-01-02-qwen4-35b-a3b-toha-moe-gguf", ["は何の数字か", "中の作り", "性能は公式の数字", "動かし方"]),
    "gptada": ("2027-01-02-gpt-ada-toha-openai-voyager", ["GPT-Ada とは", "どこから使えるのか", "安全性はどう", "昔の「ada」"]),
    "airllm": ("2027-01-02-airllm-toha-4gb-gpu-layer-load", ["なぜ小さな GPU", "引き換えにするもの", "圧縮", "入れ方と最小のコード"]),
    "museai": ("2027-01-02-muse-ai-toha-meta-muse-network", ["Muse とは", "Muse Network", "送る前に確かめる", "同じ「Muse」"]),
    "claudeads": ("2027-01-02-claude-ads-toha-paid-ads-skill", ["12の広告の場", "主なコマンド", "既定は読むだけ", "同じ名前の別のもの"]),
}
only = set(sys.argv[1:])
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 540, "height": 900}, device_scale_factor=2)
    for tag, (slug, heads) in JOBS.items():
        if only and tag not in only: continue
        out = OUT / f"2027-01-02-{tag}"; out.mkdir(parents=True, exist_ok=True)
        pg.goto(B + slug + ".html", wait_until="networkidle")
        pg.add_style_tag(content="#kai-fab,.kai-fab,.crumb,header.site-header,.vb-promo{display:none!important}")
        for i, h in enumerate(heads, 1):
            el = pg.locator("h2", has_text=h).first
            el.scroll_into_view_if_needed(); bb = el.bounding_box()
            y = pg.evaluate("window.scrollY") + bb["y"] - 16
            pg.screenshot(path=str(out / f"s{i}.jpg"), type="jpeg", quality=88, full_page=True,
                          clip={"x": 0, "y": y, "width": 540, "height": 460})
        print(tag, "ok")
    b.close()
