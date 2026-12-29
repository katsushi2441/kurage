#!/usr/bin/env python3
"""記事の md に、ショート動画のサムネとリンクを1つ入れる（最初の h2 の直前。もう入っていれば何もしない）。
  insert_short.py <spec.json> <ref> <背景の説明> <記事.md>"""
import json, sys, re
from pathlib import Path
j = json.loads(Path(sys.argv[1]).read_text()); i = j["kurage_job_id"]; ref, bg, p = sys.argv[2], sys.argv[3], Path(sys.argv[4])
s = p.read_text()
if f"thumbs/{i}.jpg" in s: sys.exit("もう入っている")
t = j["title"].split("｜")[0]
b = f"[![Kurage のショート動画「{t}」。{bg}を背景に、大きな見出しと、右下に話す Kurage のサムネイル](https://kurage.exbridge.jp/thumbs/{i}.jpg)](https://kurage.exbridge.jp/kuragev.php?id={i}#ref={ref})\n\n1分弱のショート動画でも、要点を紹介しています。\n\n"
h, n = re.subn(r"^## ", lambda m: b + "## ", s, count=1, flags=re.M); assert n == 1
p.write_text(h); print("入れた", p.name, i)
