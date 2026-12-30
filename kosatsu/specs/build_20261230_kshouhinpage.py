#!/usr/bin/env python3
"""2026-12-30 Kurage 商品紹介ページのショート（Kurage 考察ショート）。中身は vibeblog の記事の計算と、デモの見本だけ。製品の価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_kshouhinpage.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-kshouhinpage"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kshouhinpage-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="商品紹介ページの一言を直した", headline="1.8倍。でも？",
         narration="一言を直したら、ボタンを押す人が1.8倍。喜ぶのは、少し待ってください。たまたまかもしれません。",
         reading="ひとことを直したら、ボタンを押す人が、いってんはちばい。喜ぶのは、少し待ってください。たまたまかもしれません。",
         telops=["押された割合【1.8倍】", "でも【たまたま】かも"]),
    dict(bg=f"{A}/s_onaji.jpg", bg_marks=[], kicker="1 計算してみる", headline="同じページでも差が出る",
         narration="まったく同じページを、100回ずつ2回見せる計算をしました。およそ3回に1回は、片方が1.5倍以上に見えます。",
         reading="まったく同じページを、ひゃっかいずつ、にかい見せる計算をしました。およそ、さんかいにいっかいは、片方が、いってんごばい以上に見えます。",
         telops=["【同じページ】を2回見せる", "3回に1回は【1.5倍以上】"]),
    dict(bg=f"{A}/s_nozoku.jpg", bg_marks=[], kicker="2 毎日のぞくと", headline="まちがいは3倍",
         narration="毎日数を見て、差が出た日に決めると、まちがいは5パーセントから、およそ16パーセントに増えました。",
         reading="毎日、数を見て、差が出た日に決めると、まちがいは、ごパーセントから、およそ、じゅうろくパーセントに増えました。",
         telops=["【差が出た日】に決めない", "見る日を【先に】決める"]),
    dict(bg=f"{A}/s_tama.jpg", bg_marks=[], kicker="3 言い切らない", headline="システムが止める",
         narration="このシステムは、2週間待ち、100回に届くまで比べません。差が小さければ、言い切れませんと出します。",
         reading="このシステムは、にしゅうかん待ち、ひゃっかいに届くまで比べません。差が小さければ、言い切れません、と出します。",
         telops=["【2週間】と【100回】を待つ", "「言い切れません」と出す"]),
    dict(bg=f"{A}/s_stop.jpg", bg_marks=[], kicker="4 公開の前に", headline="根拠の無い数も止める",
         narration="根拠の無い数、返品の書き忘れ、過ぎた締め切りは、公開の前に止まります。公開するのは、人です。",
         reading="根拠の無い数。返品の書き忘れ。過ぎた締め切りは、公開の前に止まります。公開するのは、ひとです。",
         telops=["【根拠の無い数】は止まる", "公開するのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 商品紹介ページ", headline="迷ったことを聞く",
         narration="数が少ないうちは、買った人に、何を迷いましたか、と聞くほうが早道です。続きは、エクスブリッジのブログで。",
         reading="数が少ないうちは、買ったひとに、何を迷いましたか、と聞くほうが早道です。続きは、エクスブリッジのブログで。",
         telops=["【何を迷いましたか】と聞く", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "LPを直して1.8倍、でも「たまたま」かも｜同じページを2回見せる計算",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-lp-ab-test-tamatama-kensuu.html",
     "summary": "商品紹介ページ（LP）の一言を直したら、押された割合が4.2%から7.7%になった、という見本の数。まったく同じページを100回ずつ2回見せる計算をすると、31.7%で片方が1.5倍以上に見える。5日目から毎日見て差が出た日に止めると、まちがいは4.9%から15.6%に増えた。Kurage 商品紹介ページは、2週間と100回を待ってから比べ、差が小さければ「たまたまかもしれません」と出す。画面は架空の焼き菓子店の見本で、実際の会社では、まだ試していない。",
     "keywords": ["ABテスト", "LP", "ランディングページ", "コンバージョン率", "商品紹介ページ", "ネットショップ", "返品", "MCP", "Claude Code", "Kurage 商品紹介ページ", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
