#!/usr/bin/env python3
"""2026-12-30 電子書籍『ハンドメイド作家の収益を安定させる方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の作家・品・数は架空（kbook-handmade-shuueki/scripts/blog_figs.py が作る）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_handmade_shuueki_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-handmade-shuueki-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-handmade-shuueki-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="ハンドメイド作家の収益", headline="イベントの無い月",
         narration="イベントの月はよく売れるのに、ほかの月はお金が入らない。まず、去年の1年を、月と売り場に分けます。",
         reading="イベントの月は、よく売れるのに、ほかの月は、お金が入らない。まず、去年の一年を、月と、売り場に分けます。",
         telops=["イベントの月だけ【売れる】", "【月と売り場】に分ける"]),
    dict(bg=f"{A}/s_tsuki.png", bg_marks=[], kicker="1 月ごとに並べる", headline="8か月が足りない",
         narration="架空の陶芸の作家の例です。残った額の7割がイベントの4か月に集まり、8か月は、毎月かかるお金に届いていませんでした。",
         reading="架空の、陶芸の作家の例です。残った額の、ななわりが、イベントの、よんかげつに集まり、はちかげつは、毎月かかるお金に、届いていませんでした。",
         telops=["イベントに【7割】", "【8か月】は届かない"]),
    dict(bg=f"{A}/s_uriba.png", bg_marks=[], kicker="2 売り場で比べる", headline="残る額が倍ちがう",
         narration="同じマグでも、イベントと卸では、残る額が倍ちがいます。その代わり、卸は売り場に立つ時間が要りません。架空の数です。",
         reading="同じマグでも、イベントと、おろしでは、残る額が、ばい、ちがいます。その代わり、おろしは、売り場に立つ時間が、要りません。架空の数です。",
         telops=["イベントと卸で【倍ちがう】", "卸は【立つ時間が要らない】"]),
    dict(bg=f"{A}/s_kagen.png", bg_marks=[], kicker="3 卸値を決める", headline="掛け率の前に下限",
         narration="卸値は、掛け率から決めません。材料と、作る時間から、これより下では渡さない額を先に出します。卸せる品と、卸せない品に分かれます。",
         reading="おろしねは、かけりつから決めません。材料と、作る時間から、これより下では渡さない額を、先に出します。おろせる品と、おろせない品に、分かれます。",
         telops=["先に【下限】を出す", "【卸せる品】と卸せない品"]),
    dict(bg=f"{A}/s_keikaku.png", bg_marks=[], kicker="4 1年の表に置く", headline="足りない月を埋める",
         narration="足りない月を、卸とネットで何個ずつ埋めるかを置きます。作れる時間に収まるかも、表で見ます。これは計画で、約束ではありません。",
         reading="足りない月を、おろしと、ネットで、なんこずつ埋めるかを、置きます。作れる時間に、収まるかも、表で見ます。これは計画で、約束ではありません。",
         telops=["【何個で埋めるか】を置く", "【作れる時間】に収まるか"]),
    dict(bg=H3, bg_start=4, kicker="ハンドメイド作家の収益を安定させる方法", headline="下書きを公開中",
         narration="読者の方からの依頼で作った本です。続きは、エクスブリッジのブログで。",
         reading="読者の方からの、依頼で作った本です。続きは、エクスブリッジのブログで。",
         telops=["【依頼】から作った本", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "ハンドメイドの卸値は掛け率の前に下限を出す｜電子書籍『ハンドメイド作家の収益を安定させる方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-handmade-uriage-tsuki-uriba-oroshine-kagen.html",
     "summary": "電子書籍『ハンドメイド作家の収益を安定させる方法』の紹介。去年の売上を月と売り場に分け、イベント・ネット・委託・卸で1つ売れて残る額を比べる。卸値は掛け率の前に、材料と作る時間から下限を出す。足りない月を卸とネットで何個ずつ埋めるかを1年の表に置き、作れる時間に収まるかを見る。画面の作家・品・数はすべて架空。",
     "keywords": ["ハンドメイド", "卸", "委託販売", "ネット販売", "イベント出店", "掛け率", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
