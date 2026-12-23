#!/usr/bin/env python3
"""2026-12-23 電子書籍『工務店が始める家のカルテと定期点検のサービス』（シリーズ「AI時代に挑戦すべき新規事業」21冊目・最終巻）の驚きショート
（記事: vibeblog の「工務店が引き渡した家の住宅履歴を持つときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「工務店が、引き渡した家ごとの家のカルテと定期点検を、お施主様と共有するサービスとして売れる」。
1・6場面目は H3（新築の木造2階建ての前で基礎を確かめる大工と現場監督、見守るお施主様の家族）、2〜4場面目は公開デモ（架空の「くらげ工務店」とお施主様の見本）の画面、
5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・kiekarte の README と NOTICE.md・notes/sources.md のものだけ。価格は書かない。
画像は kbook-koumuten-karte-tenken-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kiekarte-sales/kosatsu/h3_iekarte_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_koumuten_karte_tenken_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-koumuten-karte-tenken-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-iekarte-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-koumuten-karte-tenken-shinjigyou-ie-karte-daicho-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="建てた家を見守る工務店",
         narration="引き渡した家ごとに、図面と点検の記録をまとめた家のカルテを持ち、お施主様と共有する。工務店が、そんなサービスを始められる時代になりました。",
         reading="引き渡した家ごとに、図面と、点検の記録をまとめた、家のカルテを持ち、お施主様と共有する。工務店が、そんなサービスを、始められる時代になりました。",
         telops=["引き渡した家ごとの【家のカルテ】", "お施主様と【共有する】"]),
    dict(bg=f"{A}/s_home.jpg", bg_marks=[[16, 227, 535, 110]], kicker="1 期限を見落とさない", headline="家ごとの期限を一覧に",
         narration="点検の予定、瑕疵担保の期間の終わり、長期優良住宅の点検の時期、設備の保証の終わり。引き渡した家の期限を、ホームにまとめて出します。",
         reading="点検の予定、かし担保の期間の終わり、長期優良住宅の点検の時期、設備の保証の終わり。引き渡した家の期限を、ホームにまとめて出します。",
         telops=["点検の予定と【保証の終わり】", "期限は【目安】として出す"]),
    dict(bg=f"{A}/s_house.jpg", bg_marks=[[555, 135, 530, 170]], kicker="2 10年の決まり", headline="瑕疵担保は10年",
         narration="新築の請負は、引渡しから10年の瑕疵担保。長期優良住宅は、完了や直近の点検、修繕から10年を超えない時期の点検です。どこから数えたかも添えます。",
         reading="新築の請負は、引き渡しから、じゅうねんの、かし担保。長期優良住宅は、完了や、直近の点検、修繕から、じゅうねんを超えない時期の点検です。どこから数えたかも、添えます。",
         telops=["瑕疵担保は【引渡しから10年】", "長期優良は【10年を超えない】"]),
    dict(bg=f"{A}/s_owner.jpg", bg_marks=[[16, 190, 900, 100]], kicker="3 お施主様の画面", headline="自分の家だけが開く",
         narration="お施主様は、お施主様番号と合言葉で入ると、自分の家のカルテと点検の記録だけを、スマホで見られます。ほかの家や社内のメモは出ません。",
         reading="お施主様は、お施主様番号と、合言葉で入ると、自分の家のカルテと、点検の記録だけを、スマホで見られます。ほかの家や、社内のメモは、出ません。",
         telops=["お施主様は【自分の家だけ】", "社内のメモは【出さない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[310, 10, 430, 170]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、21冊目、最終巻です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅういっさつめ、最終巻です。",
         telops=["事業計画と【導入手順書】", "シリーズ【21冊目・最終巻】"]),
    dict(bg=H3, bg_start=4, kicker="工務店の新規事業", headline="お施主様はもういる",
         narration="建てた家とお施主様、大工と現場監督の腕は、もう工務店にあります。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="建てた家とお施主様、大工と、現場監督の腕は、もう工務店にあります。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["建てた家が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】工務店が建てた家を見守り続ける時代｜工務店の新規事業",
    "blog_url": BLOG,
    "summary": "注文住宅・リフォームの工務店が、引き渡した家ごとに住宅履歴（家のカルテ：図面と書類・設備の型番と保証・定期点検と修繕の記録と写真）を持ち、定期点検の予定を案内し、記録をお施主様と共有するサービスを始められる。新築住宅の請負は引渡しから10年の瑕疵担保（品確法 第94条）、長期優良住宅は完了または直近の点検・修繕・改良から10年を超えない時期の点検（告示第209号 第4）。台帳の期限の表示は目安で、最終判断は工務店と保険法人・所管の行政庁への確認で行う。土台は Kurage 家のカルテ。電子書籍『工務店が始める家のカルテと定期点検のサービス』（シリーズ「AI時代に挑戦すべき新規事業」21冊目・最終巻）は、事業計画と導入手順をまとめた。",
    "keywords": ["住宅履歴", "家のカルテ", "工務店 定期点検", "アフターメンテナンス", "瑕疵担保 10年", "長期優良住宅 点検", "工務店", "新規事業", "Kurage 家のカルテ", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
