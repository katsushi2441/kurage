#!/usr/bin/env python3
"""2026-12-23 電子書籍『食品製造会社が始める取引先の食品表示と衛生管理の記録の作成代行』（シリーズ「AI時代に挑戦すべき新規事業」20冊目）の驚きショート
（記事: vibeblog の「食品製造会社が取引先の食品表示と衛生管理の記録を預かるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「受託製造や原材料の取引がある食品製造会社が、取引先の食品表示の案と衛生管理の記録づくりをサービスとして売れる」。
1・6場面目は H3（小さな食品工場で、焼き菓子とジャムの横でタブレットを見る担当者と、窓の向こうのパン店）、2〜4場面目は公開デモ（架空の「くらげ食品」と取引先3件・見本の値）の画面、
5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・khyouji の README と NOTICE.md・notes/sources.md のものだけ。価格は書かない。
画像は kbook-shokuhin-hyouji-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは khyouji-sales/kosatsu/h3_shokuhinhyouji_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_shokuhin_hyouji_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-shokuhin-hyouji-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shokuhinhyouji-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-shokuhin-hyouji-shinjigyou-hyouji-daicho-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="表示を預かる食品工場",
         narration="小さなパン店や菓子店の商品を作ってきた食品製造会社が、取引先の食品表示と衛生管理の記録づくりを、新しいサービスとして手伝える時代になりました。",
         reading="小さなパン店や、菓子店の商品を作ってきた、食品製造会社が、取引先の、食品表示と、衛生管理の記録づくりを、新しいサービスとして手伝える時代になりました。",
         telops=["【食品表示と衛生管理の記録】を手伝う", "取引先は【もういる】"]),
    dict(bg=f"{A}/s_label.jpg", bg_marks=[[15, 90, 520, 105]], kicker="1 配合から表示の案", headline="重量の順に並べる",
         narration="原材料と配合を入れると、重い順の原材料名と、アレルゲンの、含む、の書き方、栄養成分表示の計算まで、表示の案と計算の根拠を組み立てます。",
         reading="原材料と配合を入れると、重い順の原材料名と、アレルゲンの、ふくむ、の書き方、栄養成分表示の計算まで、表示の案と、計算の根拠を組み立てます。",
         telops=["配合から【表示の案】", "栄養成分は【推定値】"]),
    dict(bg=f"{A}/s_cashew.jpg", bg_marks=[[10, 140, 1090, 50]], kicker="2 決まりが変わる", headline="カシューナッツが義務に",
         narration="2026年4月から、カシューナッツは表示の義務がある特定原材料になりました。前の表示でよいのは、2028年3月31日までに製造したものです。切り替えの漏れを一覧にします。",
         reading="にせんにじゅうろくねん、しがつから、カシューナッツは、表示の義務がある特定原材料になりました。前の表示でよいのは、にせんにじゅうはちねん、さんがつ、さんじゅういちにちまでに製造したものです。切り替えの漏れを、一覧にします。",
         telops=["カシューナッツが【特定原材料】に", "経過措置は【2028年3月31日】まで"]),
    dict(bg=f"{A}/s_haccp.jpg", bg_marks=[[15, 185, 1080, 50]], kicker="3 記録も預かる", headline="衛生管理の毎日の記録",
         narration="HACCPの考え方を取り入れた衛生管理の、計画の項目と、毎日の記録を、取引先ごとに付けられます。問題があった日は、措置と確認した人まで残します。",
         reading="ハサップの考え方を取り入れた衛生管理の、計画の項目と、毎日の記録を、取引先ごとに付けられます。問題があった日は、措置と、確認した人まで残します。",
         telops=["衛生管理の【計画と記録】", "問題の日は【措置まで】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 190]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の20冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅっさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【20冊目】"]),
    dict(bg=H3, bg_start=4, kicker="食品製造会社の新規事業", headline="顧客はもういる",
         narration="表示の作り方に迷う小さな店は、もう食品製造会社のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="表示の作り方に迷う小さな店は、もう食品製造会社のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["取引先は【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】食品工場が取引先の表示を預かる時代｜食品製造会社の新規事業",
    "blog_url": BLOG,
    "summary": "受託製造や原材料の取引がある食品製造会社が、パン店・菓子店・喫茶店・農園などの取引先の商品について、原材料と配合から食品表示の案（重量の順の原材料名・アレルゲン・栄養成分表示）と計算の根拠を作り、取引先の確認を版で残し、HACCP の考え方を取り入れた衛生管理の計画と記録づくりを手伝うサービスを始められる。2026年4月からカシューナッツは表示の義務がある特定原材料になり、前の表示でよいのは2028年3月31日までに製造したもの。土台は Kurage 食品表示台帳。電子書籍『食品製造会社が始める取引先の食品表示と衛生管理の記録の作成代行』（シリーズ「AI時代に挑戦すべき新規事業」20冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["食品表示 作成", "アレルゲン表示", "栄養成分表示 計算", "食品表示 代行", "HACCP 記録", "カシューナッツ 特定原材料", "食品製造会社", "新規事業", "Kurage 食品表示台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
