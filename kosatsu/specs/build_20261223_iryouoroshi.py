#!/usr/bin/env python3
"""2026-12-23 電子書籍『医療機器ディーラーが始めるクリニックのAI問診導入サービス』（シリーズ「AI時代に挑戦すべき新規事業」13冊目）の驚きショート
（記事: vibeblog の「医療機器ディーラーが取引先の医院に AI 問診を入れるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「機器を納めてきた卸が、取引先の医院の問診の面倒を見る役になる」。
1・6場面目は H3（診療所の待合でスマホに答える患者さんと、受付の奥で PC を据え付ける卸の担当者）、2〜4場面目は AI 問診カルテの公開デモ
（架空の「くらげ診療所」の問診票・見本の問診のカルテの下書き・できることの欄）、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・kbook-iryou-oroshi-monshin-shinjigyou/notes/products.md・kappstore の出品文のものだけ。価格は書かない。
画像は kbook-iryou-oroshi-monshin-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-iryou-oroshi-monshin-shinjigyou/kosatsu/h3_iryouoroshi_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_iryouoroshi.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-iryou-oroshi-monshin-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-iryouoroshi-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-iryou-oroshi-monshin-shinjigyou-ai-monshin-web-monshin-system.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="機器の次は問診",
         narration="診療所に機器を納めてきた医療機器の卸が、取引先の医院に、AI 問診を入れて面倒を見る。そんな新しい事業ができる時代になりました。",
         reading="診療所に機器を納めてきた医療機器の卸が、取引先の医院に、エーアイ問診を入れて面倒を見る。そんな新しい事業ができる時代になりました。",
         telops=["機器を納めてきた【医療機器の卸】が", "取引先の医院に【AI問診】を"]),
    dict(bg=f"{A}/s_form.jpg", bg_marks=[[0, 440, 840, 135]], kicker="1 Web問診", headline="スマホで答える",
         narration="患者さんは、受付の QR コードをスマホで読んで、問診に答えます。アプリは入れません。答えは院内の画面に届きます。",
         reading="患者さんは、受付のキューアールコードをスマホで読んで、問診に答えます。アプリは入れません。答えは院内の画面に届きます。",
         telops=["受付の【QRコード】から", "アプリは【いらない】"]),
    dict(bg=f"{A}/s_draft.jpg", bg_marks=[[0, 135, 320, 50]], kicker="2 カルテの下書き", headline="AとPは人が書く",
         narration="院内の AI が、答えを S の文にまとめ、確認したい点を質問にします。A と P は空けたまま。医師や施術者が書きます。",
         reading="院内のエーアイが、答えをエスの文にまとめ、確認したい点を質問にします。エーとピーは空けたまま。医師や施術者が書きます。",
         telops=["AIが書くのは【Sと確認の質問】だけ", "AとPは【医師が書く】"]),
    dict(bg=f"{A}/s_features.jpg", bg_marks=[[735, 0, 360, 480]], kicker="3 病名を書かせない", headline="院内でAIを動かす",
         narration="AI には病名や推測、治療の提案を書かせません。お名前は AI に送らず、院内の PC で AI を動かせば、問診は外に出ません。",
         reading="エーアイには、病名や推測、治療の提案を書かせません。お名前はエーアイに送らず、院内のピーシーでエーアイを動かせば、問診は外に出ません。",
         telops=["病名や推測を【書かせない】", "院内のPCで【外に出さない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 440, 170]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、確かめる法律と規約、導入の手順まで。機器の取引と切り離して売る形も書きました。シリーズ、AI時代に挑戦すべき新規事業の13冊目です。",
         reading="売る相手、商品の作り方、収支の見本、確かめる法律と規約、導入の手順まで。機器の取引と切り離して売る形も書きました。シリーズ、エーアイ時代に挑戦すべき新規事業の、じゅうさんさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【13冊目】"]),
    dict(bg=H3, bg_start=4, kicker="医療機器ディーラーの新規事業", headline="取引先はもういる",
         narration="取引先の医院も、院内に据え付けてきた経験も、もう卸の手の中にあります。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="取引先の医院も、院内に据え付けてきた経験も、もう卸の手の中にあります。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["取引先も経験も【もう手の中に】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】機器の卸が医院のAI問診を担う｜医療機器ディーラーの新規事業",
    "blog_url": BLOG,
    "summary": "医療機器・医薬品の卸（ディーラー）が、取引先の診療所・歯科・整体院や鍼灸院に、AI 問診の導入と毎月の運用支援を、機器の取引と切り離した有料のサービスとして出せる。Kurage AI 問診カルテでは、患者さんが受付の QR コードをスマホで読んで問診に答え、院内の AI が答えを S（患者さんの訴え）にまとめて確認したい点を質問にする。A と P は医師・施術者が書き、AI には病名・推測・治療の提案を書かせず、お名前は AI に送らない。院内の PC で AI を動かせば問診は外に出ない。電子書籍『医療機器ディーラーが始めるクリニックのAI問診導入サービス』（シリーズ「AI時代に挑戦すべき新規事業」13冊目）は事業計画と導入手順をまとめた。",
    "keywords": ["AI問診", "Web問診", "Web問診票", "電子カルテ 連携", "医療機器ディーラー", "新規事業", "Kurage AI 問診カルテ", "医療機器ディーラーが始めるクリニックのAI問診導入サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
