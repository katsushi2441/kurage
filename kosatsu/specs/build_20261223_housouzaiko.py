#!/usr/bin/env python3
"""2026-12-23 電子書籍『包装・段ボール会社が始める在庫・ロケーション管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」3冊目）の驚きショート
（記事: vibeblog の「包装・段ボール会社が取引先の在庫・ロケーション管理を受けるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「箱を作る会社が、取引先の在庫と置き場所の管理を売れる」。12/21 の地図のショートとは重ねない（地図の機能紹介ではなく事業の話）。
1・6場面目は H3（段ボール工場で箱に縞を刷り、取引先の倉庫の棚とモニターの地図へ）、2・3場面目は手元のデモ（架空の「くらげ製作所」の見本・12/21 に撮った画面）、
4場面目は X-Direct ブログの記事の看板、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と notes/sources.md（経済構造実態調査の事業所数）・kbarcode のコードのものだけ。価格は書かない。
画像は kbook-housou-zaiko-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-housou-zaiko-shinjigyou/kosatsu/h3_housouzaiko_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_housouzaiko.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-housou-zaiko-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-housouzaiko-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-housou-zaiko-shinjigyou-hako-bangou-tana-chizu.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="箱屋が在庫管理を売る",
         narration="段ボール箱を作る会社が、取引先の在庫と置き場所の管理を、新しいサービスとして売れる時代になりました。これまでは大手や物流会社の仕事でした。",
         reading="段ボール箱を作る会社が、取引先の在庫と置き場所の管理を、新しいサービスとして売れる時代になりました。これまでは、大手や物流会社の仕事でした。",
         telops=["箱を作る会社が【在庫管理】を売る", "大手や物流会社だけ【ではない】"]),
    dict(bg=f"{A}/s_phone.jpg", bg_marks=[[34, 467, 656, 212]], kicker="1 スマホで撮るだけ", headline="棚を撮って箱を撮る",
         narration="棚のバーコードを撮ってから、箱のバーコードを撮る。アプリは入れません。注残のある品なら、出荷場へ優先して移すと、その場で出ます。",
         reading="棚のバーコードを撮ってから、箱のバーコードを撮る。アプリは入れません。ちゅうざんのある品なら、出荷場へ優先して移すと、その場で出ます。",
         telops=["棚 → 箱の【順に撮るだけ】", "注残は【優先して移す】と出る"]),
    dict(bg=f"{A}/s_tv.jpg", bg_marks=[[1577, 140, 328, 690]], kicker="2 事務所のモニターに", headline="棚ごとの品名と数",
         narration="事務所のモニターには、倉庫の並びのとおりに棚の地図。棚ごとの品名と数が、5秒ごとに新しくなります。在庫の数の正は、取引先の基幹システムのままです。",
         reading="事務所のモニターには、倉庫の並びのとおりに、棚の地図。棚ごとの品名と数が、ごびょうごとに新しくなります。在庫の数の正は、取引先の基幹システムのままです。",
         telops=["倉庫の【棚の地図】を映す", "【5秒ごと】に新しくなる"]),
    dict(bg=f"{A}/s_guide.jpg", bg_marks=[[40, 80, 540, 90]], kicker="3 中小にも手が届く", headline="7割が29人以下",
         narration="段ボール箱を作る事業所は1786。そのうち1273が、従業者29人以下です。エンジニアのいない会社でも、土台のシステムとエクスブリッジで始められます。",
         reading="段ボール箱を作る事業所は、せんななひゃくはちじゅうろく。そのうち、せんにひゃくななじゅうさんが、従業者にじゅうきゅうにん以下です。エンジニアのいない会社でも、土台のシステムとエクスブリッジで始められます。",
         telops=["1786事業所のうち【1273が29人以下】", "土台のシステムは【もうある】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の3冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、さんさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【3冊目】"]),
    dict(bg=H3, bg_start=4, kicker="包装・段ボール会社の新規事業", headline="顧客はもういる",
         narration="在庫と置き場所に悩むメーカーは、もう包装会社のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="在庫と置き場所に悩むメーカーは、もう包装会社のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["メーカーは【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】段ボール会社が在庫管理を売る時代｜包装会社の新規事業",
    "blog_url": BLOG,
    "summary": "段ボール箱や紙器を作る包装会社が、取引先のメーカーの在庫と置き場所（ロケーション）の管理を新しいサービスとして始められる。スマホのブラウザで棚 → 箱の順にバーコードを撮るだけで移動が残り、事務所のモニターに棚ごとの品名と数の地図、注残のある品は出荷場へ優先して移すと出る。段ボール箱製造業は1,786事業所のうち1,273が従業者29人以下（2025年経済構造実態調査）。土台は Kurage バーコード照合。電子書籍『包装・段ボール会社が始める在庫・ロケーション管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」3冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["在庫管理", "ロケーション管理", "段ボール", "包装会社", "新規事業", "バーコード", "Kurage バーコード照合", "包装・段ボール会社が始める在庫・ロケーション管理サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
