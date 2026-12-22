#!/usr/bin/env python3
"""2026-12-23 電子書籍『産廃処理業者が始めるマニフェスト管理の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」6冊目）の驚きショート
（記事: vibeblog の「産廃処理業者が取引先のマニフェスト管理を支えるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「回収する会社が、取引先のマニフェストの事務を支えるサービスを売れる」。12/21 の台帳の機能紹介のショートとは重ねない（事業の話）。
1・6場面目は H3（処理業者の事務所で、モニターの一覧を見る社長と出ていく収集車）、2・3場面目は 12/21 に公開デモ（架空の「くらげ精密部品工業」）で撮った画面、
4場面目は X-Direct ブログの記事の看板、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・ksanpai の README と NOTICE.md のものだけ。価格は書かない。
画像は kbook-sanpai-manifest-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは ksanpai-sales/kosatsu/h3_sanpaishinjigyou_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_sanpai_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-sanpai-manifest-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sanpaishinjigyou-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-sanpai-manifest-shinjigyou-torihikisaki-goto-daicho.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="事務も支える処理業者",
         narration="産業廃棄物を回収する会社が、取引先のマニフェストと委託契約書の管理を、新しいサービスとして支えられる時代になりました。",
         reading="さんぎょうはいきぶつを回収する会社が、取引先のマニフェストと、いたく契約書の管理を、新しいサービスとして支えられる時代になりました。",
         telops=["産廃処理業者が【マニフェスト管理】を支える", "大手やシステム会社【だけではない】"]),
    dict(bg=f"{A}/s_returns.jpg", bg_marks=[[798, 99, 152, 28], [910, 206, 154, 28], [798, 290, 146, 28]], kicker="1 返送の期限を見守る", headline="届かない票は赤",
         narration="紙マニフェストの票は、交付の日から90日、特別管理産業廃棄物は60日、E票は180日が返送の期限です。過ぎても届かない票は、赤で出ます。",
         reading="紙マニフェストの票は、交付の日から、きゅうじゅうにち、とくべつかんり、さんぎょうはいきぶつは、ろくじゅうにち、イーひょうは、ひゃくはちじゅうにちが、返送の期限です。過ぎても届かない票は、赤で出ます。",
         telops=["返送は【90日】・特管【60日】", "届かない票は【赤】で出る"]),
    dict(bg=f"{A}/s_report.jpg", bg_marks=[[14, 238, 1052, 26]], kicker="2 6月の報告書の前に", headline="材料の集計をそろえる",
         narration="毎年6月30日までの交付等状況報告書。その材料になる集計を、取引先の事業場ごとにそろえます。電子マニフェストの分は数えません。",
         reading="毎年、ろくがつさんじゅうにちまでの、こうふとう状況報告書。その材料になる集計を、取引先の事業場ごとにそろえます。電子マニフェストの分は、数えません。",
         telops=["提出は【6月30日】まで", "サービスは【材料の集計】まで"]),
    dict(bg=f"{A}/s_guide.jpg", bg_marks=[[40, 80, 540, 90]], kicker="3 線を引いて始める", headline="判断は排出事業者",
         narration="マニフェストの交付も、報告書を作って出すのも、排出事業者の仕事です。処理業者は、記録と知らせと材料まで。その線引きも本に書きました。",
         reading="マニフェストの交付も、報告書を作って出すのも、はいしゅつじぎょうしゃの仕事です。処理業者は、記録と、知らせと、材料まで。その線引きも、本に書きました。",
         telops=["交付と提出は【排出事業者】", "記録・知らせ・【材料まで】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の6冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、ろくさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【6冊目】"]),
    dict(bg=H3, bg_start=4, kicker="産廃処理業者の新規事業", headline="顧客はもういる",
         narration="マニフェストの事務に追われる排出事業者は、もう処理業者のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="マニフェストの事務に追われる、はいしゅつじぎょうしゃは、もう処理業者のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["排出事業者は【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】産廃処理業者がマニフェスト管理を支える時代｜処理業者の新規事業",
    "blog_url": BLOG,
    "summary": "産業廃棄物の収集運搬業者・処分業者が、取引先の排出事業者の委託契約書とマニフェストの管理を新しいサービスとして支えられる。紙マニフェストの返送の期限（交付の日から90日・特別管理産業廃棄物は60日・E票は180日）を見守り、届かない票を知らせ、毎年6月30日までの交付等状況報告書の材料の集計をそろえる。マニフェストの交付・報告書の作成と提出は排出事業者が行い、サービスは記録・知らせ・材料まで。土台は Kurage 産廃 委託契約・マニフェスト台帳。電子書籍『産廃処理業者が始めるマニフェスト管理の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」6冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["マニフェスト", "産業廃棄物 委託契約書", "交付等状況報告書", "電子マニフェスト", "産廃処理業者", "新規事業", "Kurage 産廃 委託契約・マニフェスト台帳", "産廃処理業者が始めるマニフェスト管理の支援サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
