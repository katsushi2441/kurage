#!/usr/bin/env python3
"""2026-12-21 X-Direct の品名ページ（/hinmei/・品名から探す）の驚きショート（記事: vibeblog の ECサイトの品名ページを Search Console の検索語から作る記事と、
X-Direct ブログのダイヤフラムポンプ・油圧シリンダー・エアードライヤーを品名から探す記事）。
1・6場面目は H3（明るい倉庫の棚に機械が並び、買う人が2社のポンプを見比べる）、2〜5場面目は公開ページ（exdirect.net/hinmei/）の画面。
事実は kvcart の scripts/hinmei/terms.txt・kv_hinmei_page.php・公開ページのものだけ。価格は書かない（画面も価格の欄を外して切った）。
「バイス」62点のうち8点がバンドソーは 12/15 の商品データの写しで数えた数。
画像は kvcart-sales/kosatsu/caps_hinmei.py → crop_hinmei.py。H3 のプロンプトは kvcart-sales/kosatsu/h3_hinmei_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_hinmei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-hinmei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hinmei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-ec-site-hinmei-page-search-console-kensakugo-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="バイスにバンドソー",
         narration="商品名に「バイス」と入っている商品を集めると、平バイス付きのバンドソーまで混ざってきます。X-Directの商品データでは、62点のうち8点がバンドソーでした。",
         reading="商品名に、バイスと入っている商品を集めると、ひらバイスつきの、バンドソーまで混ざってきます。エックスダイレクトの商品データでは、ろくじゅうにてんのうち、はってんが、バンドソーでした。",
         telops=["「バイス」で集めると【バンドソー】も", "62点のうち【8点】"]),
    dict(bg=f"{A}/s_list.jpg", bg_marks=[[12, 85, 1000, 60]], kicker="1 品名から探す", headline="187の品名",
         narration="X-Directに、品名を選ぶとメーカーをまたいで商品が並ぶページを作りました。品名は、検索で実際に探されている語から選んでいます。",
         reading="エックスダイレクトに、品名を選ぶと、メーカーをまたいで商品が並ぶページを作りました。品名は、検索で実際に探されている語から選んでいます。",
         telops=["品名は【187】", "検索で【探されている語】から"]),
    dict(bg=f"{A}/s_diaphragm.jpg", bg_marks=[[12, 227, 566, 44]], kicker="2 メーカーをまたぐ", headline="4社を1ページで",
         narration="ダイヤフラムポンプなら、ヤマダコーポレーションやアネスト岩田など、4社の商品が1ページに並びます。メーカーのページを1社ずつ開かなくて済みます。",
         reading="ダイヤフラムポンプなら、ヤマダコーポレーションや、アネストいわたなど、よんしゃの商品が、いちページに並びます。メーカーのページを、いっしゃずつ開かなくて済みます。",
         telops=["ダイヤフラムポンプは【4社】", "【1ページ】で見比べる"]),
    dict(bg=f"{A}/s_vise.jpg", bg_marks=[[12, 227, 956, 90]], kicker="3 誤一致を除く", headline="外す語で除く",
         narration="バイスのページは、バンドソーとデバイスを外す語に決めて、バイスの商品だけを並べています。綴りの違うダイアフラムも、同じページに入れます。",
         reading="バイスのページは、バンドソーとデバイスを、外す語に決めて、バイスの商品だけを並べています。つづりの違う、ダイアフラムも、同じページに入れます。",
         telops=["バンドソーは【外す】", "綴りの違いは【まとめる】"]),
    dict(bg=f"{A}/s_airdryer.jpg", bg_marks=[[12, 227, 586, 44]], kicker="4 少ない品名は隠す", headline="3点未満は出さない",
         narration="商品が3点に満たない品名は、自動で404にして、サイトマップからも外します。数え直すのは1日1回です。",
         reading="商品が、さんてんに満たない品名は、自動で、よんまるよんにして、サイトマップからも外します。数え直すのは、いちにちいっかいです。",
         telops=["【3点未満】は自動で隠す", "数え直しは【1日1回】"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct 品名から探す", headline="品名で選ぶ入口",
         narration="型番が決まる前の、品名で探す段階の入口です。掲載していない型番も、お見積もりします。続きは、エクスブリッジのブログで。",
         reading="かたばんが決まる前の、品名で探す段階の入口です。掲載していない型番も、お見積もりします。続きは、エクスブリッジのブログで。",
         telops=["型番の前に【品名】で探す", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「バイス」で集めるとバンドソーが混ざる｜品名ページの作り方",
    "blog_url": BLOG,
    "summary": "工具と機械のネット通販 X-Direct に、品名を選ぶとメーカーをまたいで商品が並ぶ品名ページ（/hinmei/）を187品名ぶん作った。品名は Search Console の検索語と Keyword Planner の検索数から選んだ。商品名に「バイス」と入る商品を集めると平バイス付きのバンドソーが混ざる（12/15 の商品データの写しで62点のうち8点）ので、バンドソーとデバイスを外す語にした。ダイヤフラムとダイアフラムのような綴りの違いは同じページにまとめる。ダイヤフラムポンプは4社の商品が1ページに並ぶ。商品が3点に満たない品名は自動で404にしてサイトマップから外し、数え直しは1日1回。",
    "keywords": ["ECサイト SEO", "品名ページ", "ダイヤフラムポンプ", "油圧シリンダー", "エアードライヤー", "バイス", "X-Direct"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
