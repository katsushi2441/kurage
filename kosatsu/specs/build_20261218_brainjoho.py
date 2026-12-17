#!/usr/bin/env python3
"""2026-12-18 「Brain 情報商材」の驚きショート（記事: vibeblog 2026-12-18-brain-johoshozai-mind-ai-de-tashikameru と
X-Direct ブログ guide/brain-johoshozai-kau-mae-kakunin-mind）。Brain を悪く言わない。事実は Brain の特商法の表記・国民生活センターの資料・Mind の公開ページだけ。
1・6場面目は H3（中身の見えない箱が光で透ける）、2〜5場面目は記事と Mind の画面。画像は kurage/kosatsu/crop_20261218_brainjoho.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261218_brainjoho.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-18-brainjoho"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-brainjoho-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-18-brain-johoshozai-mind-ai-de-tashikameru.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="中身が見えない",
         narration="ブレインの情報商材で困るのは、買う前に中身を確かめにくく、買ったあとも本当か確かめる手段が無いことです。",
         reading="ブレインの情報商材で困るのは、買う前に中身を確かめにくく、買ったあとも本当か確かめる手段が無いことです。",
         telops=["買う前に【中身が見えない】", "買ったあとも【確かめにくい】"]),
    dict(bg=f"{A}/s_ba.jpg", bg_marks=[], kicker="1 運営は「場」", headline="相手は販売者",
         narration="ブレインの特定商取引法の表記では、運営会社は取引の場を提供する立場。返品や中身への苦情は、販売者と話します。",
         reading="ブレインの特定商取引法の表記では、運営会社は取引の場を提供する立場。返品や中身への苦情は、販売者と話します。",
         telops=["運営会社は【取引の場】", "返品は【販売者ごと】"]),
    dict(bg=f"{A}/s_five.jpg", bg_marks=[], kicker="2 買う前に", headline="5つを確かめる",
         narration="特商法の表示、目次と無料の部分、数字の出どころ、買ったあとの誘い、書いた人。この5つを買う前に見ます。",
         reading="特商法の表示、目次と無料の部分、数字の出どころ、買ったあとの誘い、書いた人。この五つを買う前に見ます。",
         telops=["【特商法の表示】を読む", "【数字の出どころ】を見る"]),
    dict(bg=f"{A}/s_toc.jpg", bg_marks=[], kicker="3 Mindの本", headline="目次を先に見せる",
         narration="エクスブリッジのマインドでは、買う前に目次と改訂の履歴を見せ、測った数字だけを書いています。",
         reading="エクスブリッジのマインドでは、買う前に目次と改訂の履歴を見せ、測った数字だけを書いています。",
         telops=["買う前に【目次と履歴】", "書くのは【測った数字】"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="4 買ったあと", headline="AIで確かめる",
         narration="買った人は、自分のAIに本をつなげます。AIが本文を探して読み、書いてあることにもとづいて答えます。",
         reading="買った人は、自分のエーアイに本をつなげます。エーアイが本文を探して読み、書いてあることにもとづいて答えます。",
         telops=["本を【自分のAIにつなぐ】", "【本文にもとづいて】答える"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct Kurage Mind", headline="中身が見える本",
         narration="会社が書いて、AIで中身を確かめられる本。続きは、エクスブリッジのブログで。",
         reading="会社が書いて、エーアイで中身を確かめられる本。続きは、エクスブリッジのブログで。",
         telops=["【会社が書いた】本", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】Brainの情報商材｜買う前に確かめる5つのことと、AIで中身を確かめられる本",
    "blog_url": BLOG,
    "summary": "Brain の運営会社は、特定商取引法に基づく表記で、取引の「場」を提供する立場だと書いています。返品や中身への問い合わせは販売者ごと。買う前に確かめたい5つのことと、目次と改訂の履歴を先に見せ、買ったあとは AI（MCP）に本文を読ませて確かめられる電子書籍 X-Direct Kurage Mind を1分で紹介するショート。",
    "keywords": ["Brain 情報商材", "Brain ブレイン", "情報商材 見分け方", "電子書籍", "MCP", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
