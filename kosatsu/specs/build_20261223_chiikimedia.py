#!/usr/bin/env python3
"""2026-12-23 電子書籍『地域メディアが始める地域ナビのサイト事業』（シリーズ「AI時代に挑戦すべき新規事業」12冊目）の驚きショート
（記事: vibeblog の「地域メディアが公開データで地域情報サイトを作るときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「地域メディアが、公開データから地域情報サイトを作って事業にできる」。
1・6場面目は H3（新聞社の窓から地図のピンが町に広がる）、2場面目は歯科医院ナビの公開デモ（検索欄と件数の行だけ・医院名は外した）、
3場面目は介護事業所ナビ、4場面目は放課後等デイサービスナビの公開デモ、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・notes/products・sources.md のものだけ。価格は書かない。
画像は kbook-chiiki-media-navi-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-chiiki-media-navi-shinjigyou/kosatsu/h3_chiikimedia_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_chiikimedia.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-chiiki-media-navi-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-chiikimedia-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-chiiki-media-navi-shinjigyou-chiiki-jouhou-site-tsukurikata.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="新聞社がナビを作る",
         narration="地方紙やタウン誌、地域のケーブルテレビが、国の公開データから、地域の人が住所で探せる地域情報サイトを作れる時代になりました。",
         reading="ちほうしや、タウンし、地域のケーブルテレビが、国の公開データから、地域の人が住所で探せる、地域情報サイトを作れる時代になりました。",
         telops=["地域メディアが【地域情報サイト】を作る", "大きなポータル【だけではない】"]),
    dict(bg=f"{A}/s_shika.jpg", bg_marks=[[8, 268, 420, 30]], kicker="1 歯科医院ナビ", headline="日曜に診る歯医者",
         narration="厚生労働省の公開データには、全国5万4,637の歯科医院が載っています。日曜に診療している医院だけを、家から近い順に探せます。",
         reading="こうせいろうどうしょうの公開データには、全国、ごまんよんせんろっぴゃくさんじゅうななの歯科医院が載っています。日曜に診療している医院だけを、家から近い順に探せます。",
         telops=["全国【5万4,637】の歯科医院", "2026年6月1日時点の【公開データ】"]),
    dict(bg=f"{A}/s_kaigo.jpg", bg_marks=[[8, 188, 900, 26]], kicker="2 介護事業所ナビ", headline="17万か所を1件1ページ",
         narration="介護事業所は全国で17万6千か所あまり。1件ごとのページと市区町村ごとのページが、地域名で検索される受け皿になります。",
         reading="介護事業所は、全国で、じゅうななまんろくせんかしょあまり。一件ごとのページと、市区町村ごとのページが、地域名で検索される受け皿になります。",
         telops=["全国【17万6千か所】あまり", "【1件1ページ】と市区町村ページ"]),
    dict(bg=f"{A}/s_houdei.jpg", bg_marks=[[370, 190, 330, 30]], kicker="3 広告を混ぜない", headline="並び順は距離だけ",
         narration="空き状況や評価は、公開データに無いので出しません。お金を払った事業者を上に出さず、広告は広告と分かる形で分けて出します。",
         reading="空き状況や評価は、公開データに無いので出しません。お金を払った事業者を上に出さず、広告は、広告と分かる形で分けて出します。",
         telops=["並び順は【距離だけ】", "広告は【分けて】出す"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 0, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、公開データの利用規約と広告の決まり、そして9つのナビの導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の12冊目です。",
         reading="売る相手、商品の作り方、収支の見本、公開データの利用規約と広告の決まり、そして、ここのつのナビの導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、じゅうにさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【12冊目】"]),
    dict(bg=H3, bg_start=4, kicker="地域メディアの新規事業", headline="広告主はもういる",
         narration="地域の事業者という広告主と、探す家族という読者は、もう地域メディアの手元にいます。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="地域の事業者という広告主と、探す家族という読者は、もう地域メディアの手元にいます。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["広告主は【もういる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】新聞社が地域情報サイトを作る時代｜地域メディアの新規事業",
    "blog_url": BLOG,
    "summary": "地方紙・タウン誌・地域のケーブルテレビなどの地域メディアが、国の公開データから、地域の人が住所で探せる地域情報サイト（地域のナビのサイト）を作り、新しい事業にできる。厚生労働省の公開データには全国54,637の歯科医院（2026年6月1日時点）、介護事業所は全国17万6千か所あまり（2026年6月末時点）。1件1ページと市区町村ページが検索の受け皿になる。空き・料金・評価は出さず、並び順は距離だけ、広告は分けて出す。土台は Kurage の9つのナビ。電子書籍『地域メディアが始める地域ナビのサイト事業』（シリーズ「AI時代に挑戦すべき新規事業」12冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["地域情報サイト", "ポータルサイト 作り方", "ローカルメディア", "地域メディア", "地域ポータルサイト", "公開データ", "新規事業", "地域メディアが始める地域ナビのサイト事業", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
