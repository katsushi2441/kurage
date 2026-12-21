#!/usr/bin/env python3
"""2026-12-21 ゼロクリック対策（AIO 対策・LLMO）の驚きショート
（記事: vibeblog の「AIO 対策・LLMO を自社6サイトでやってみた｜ゼロクリック検索を Search Console で測り…」）。
1・6場面目は H3（明るい事務所で、スマホの要約を読んでからノートPCの右肩上がりのグラフを見る人）、2〜5場面目は公開した記事と /vuln/ の画面。
数字はすべて日付の付いた過去の実測（Search Console 12/14 の週・Bing Webmaster 10/8〜12/20）。今の件数は書かない。価格は書かない。他社をけなさない。
画像は kvcart-sales/kosatsu/caps_zeroclick.py。H3 のプロンプトは kvcart-sales/kosatsu/h3_zeroclick_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_zeroclick.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-zeroclick"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-zeroclick-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-aio-taisaku-llmo-zero-click-search-console.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="AIに出ると開かれた",
         narration="AIによる概要に出ると、サイトはクリックされない、とよく言われます。ところが当社のサイトで12月14日の週を測ると、AIの機能に出たときのクリック率は4.8%。検索全体の1.76%より高かったのです。",
         reading="エーアイによる概要に出ると、サイトはクリックされない、とよく言われます。ところが当社のサイトで、じゅうにがつじゅうよっかの週を測ると、エーアイの機能に出たときのクリック率は、よんてんはちパーセント。検索全体の、いってんななろくパーセントより高かったのです。",
         telops=["AIに出ると【クリックされない】？", "AIの機能は【4.8%】 全体は1.76%"]),
    dict(bg=f"{A}/s_measure.jpg", kicker="1 まず測る", headline="AIの機能だけを取る",
         narration="Search ConsoleのAPIに、GENERATIVE_AIという条件を付けると、AIによる概要やAIモードでの表示とクリックだけが取れます。自社の6サイトを毎日取り込み、週ごとに見張ることにしました。",
         reading="サーチコンソールのエーピーアイに、ジェネレーティブエーアイという条件を付けると、エーアイによる概要や、エーアイモードでの表示とクリックだけが取れます。自社の、ろくサイトを毎日取り込み、週ごとに見張ることにしました。",
         telops=["条件は【GENERATIVE_AI】", "AIの機能だけの【表示とクリック】"]),
    dict(bg=f"{A}/s_weekly.jpg", kicker="2 出る回数が増えた", headline="10月から約8倍",
         narration="kurageのサイトでは、AIの機能に出た回数が、10月初めの週の約1,100回から、12月14日の週は9,299回に増えていました。",
         reading="クラゲのサイトでは、エーアイの機能に出た回数が、じゅうがつはじめの週の、やくせんひゃっかいから、じゅうにがつじゅうよっかの週は、きゅうせんにひゃくきゅうじゅうきゅうかいに増えていました。",
         telops=["10月初め 約【1,100回】", "12月14日の週 【9,299回】"]),
    dict(bg=f"{A}/s_summary.jpg", kicker="3 引用されるページに", headline="冒頭に要約と出典",
         narration="1件1ページのページの冒頭に、データから組み立てる要約と、出典・更新日を入れました。1件ずつ手で書くのでなく、テンプレートを直して全部そろえました。",
         reading="いっけんいちページのページの冒頭に、データから組み立てる要約と、出典と更新日を入れました。いっけんずつ手で書くのでなく、テンプレートを直して全部そろえました。",
         telops=["冒頭に【要約・出典・更新日】", "直すのは【テンプレート】"]),
    dict(bg=f"{A}/s_bing.jpg", kicker="4 Bingにも出す", headline="BingはGoogleの約4倍",
         narration="exbridge.jpでは、10月8日から12月20日のクリックが、Bingから16,771回、Googleの検索から4,109回でした。ChatGPTの検索も、Bingの索引を使います。",
         reading="エクスブリッジ・ジェーピーでは、じゅうがつようかから、じゅうにがつはつかのクリックが、ビングから、いちまんろくせんななひゃくななじゅういっかい、グーグルの検索から、よんせんひゃくきゅうかいでした。チャットジーピーティーの検索も、ビングの索引を使います。",
         telops=["Bing【16,771回】 Google 4,109回", "ChatGPTの検索は【Bingの索引】"]),
    dict(bg=H3, bg_start=4, kicker="ゼロクリックの見張り", headline="測って、作りを直す",
         narration="検索全体のクリック率が下がった週もあり、原因はまだ分かりません。だから毎週測って、ページの作りを直していきます。続きは、エクスブリッジのブログで。",
         reading="検索全体のクリック率が下がった週もあり、原因はまだ分かりません。だから毎週測って、ページの作りを直していきます。続きは、エクスブリッジのブログで。",
         telops=["原因は【まだ分からない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIに出たページは、むしろ開かれていた｜ゼロクリック対策を自社6サイトで",
    "blog_url": BLOG,
    "summary": "Google のゼロクリック検索（AI による概要・AI モードで検索が終わる）への備えを、株式会社エクスブリッジが自社6サイトで試した記録。Search Console の API に scope=GENERATIVE_AI を付けて AI の機能だけの表示・クリックを毎日取ると、12月14日の週の kurage.exbridge.jp は、AI の機能に出たときのクリック率が 4.8% で、検索全体の 1.76% より高かった。AI の機能に出た回数は10月初めの週の約1,100回から12月14日の週は9,299回。1件1ページのテンプレートに要約・出典・更新日・構造化データを入れて全件そろえ、Bing にもサイトマップを出し直した。exbridge.jp の10月8日〜12月20日のクリックは Bing 16,771回・Google の検索 4,109回。検索全体のクリック率が下がった週もあり、原因はまだ分からないので毎週測っていく。",
    "keywords": ["AIO 対策", "LLMO", "ゼロクリック", "AI による概要", "AI モード", "Search Console", "Bing"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
