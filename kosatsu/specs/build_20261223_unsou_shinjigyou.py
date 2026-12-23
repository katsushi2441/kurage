#!/usr/bin/env python3
"""2026-12-23 電子書籍『運送会社が始める荷主向けの輸送CO2・荷待ち時間の報告サービス』（シリーズ「AI時代に挑戦すべき新規事業」16冊目）の驚きショート
（記事: vibeblog の「運送会社が荷主別のCO2を算定するときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「運送会社が、荷主に輸送の CO2 と荷待ち時間を報告するサービスを売れる」（事業の話）。
1・6場面目は H3（運送会社の事務所と出ていくトラック）、2〜4場面目は公開デモ（架空の「くらげ運輸」）の画面、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・kco2report の README と NOTICE.md のものだけ。価格は書かない。
画像は kbook-unsou-co2-report-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kco2report-sales/kosatsu/h3_unsoushinjigyou_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_unsou_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-unsou-co2-report-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-unsoushinjigyou-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-unsou-co2-report-shinjigyou-ninushi-betsu-co2-santei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="CO2を報告する運送会社",
         narration="トラックの運送会社が、荷主の貨物を運んだ記録から、荷主ごとの輸送のCO2と荷待ち時間を報告する、新しいサービスを始められる時代になりました。",
         reading="トラックの運送会社が、にぬしの貨物を運んだ記録から、にぬしごとの、輸送のシーオーツーと、にまち時間を報告する、新しいサービスを始められる時代になりました。",
         telops=["運送会社が【荷主に報告】する", "大手の物流会社【だけではない】"]),
    dict(bg=f"{A}/s_home.jpg", bg_marks=[[17, 400, 1118, 254]], kicker="1 毎日の記録から", headline="荷主ごと・月ごとに",
         narration="運行の走行距離と燃料、積荷の重さと輸送距離、到着と荷役の時刻。毎日つけている記録を入れると、荷主ごと、月ごとのCO2と荷待ち時間がまとまります。",
         reading="運行の、走行距離と燃料、積荷の重さと、輸送距離、到着と、にやくの時刻。毎日つけている記録を入れると、にぬしごと、月ごとの、シーオーツーと、にまち時間がまとまります。",
         telops=["記録は【毎日もうつけている】", "荷主ごと・【月ごと】にまとまる"]),
    dict(bg=f"{A}/s_trip.jpg", bg_marks=[[17, 90, 1118, 116]], kicker="2 国の告示の式で", headline="3つの方法を見比べる",
         narration="算定は、国の告示の燃料法、燃費法、改良トンキロ法の3つ。運行ごとに、3つの方法の値を並べて見比べられます。",
         reading="算定は、国のこくじの、ねんりょうほう、ねんぴほう、かいりょうトンキロほうの、みっつ。運行ごとに、みっつの方法の値を並べて、見比べられます。",
         telops=["燃料法・燃費法・【改良トンキロ法】", "運行ごとに【見比べる】"]),
    dict(bg=f"{A}/s_print.jpg", bg_marks=[[34, 188, 650, 84]], kicker="3 荷主の側でも", headline="荷待ち時間が報告に",
         narration="2026年4月からは、年度の貨物が9万トン以上の荷主が物流効率化法の特定荷主の対象になり、定期報告に荷待ち時間等の状況が入ります。報告書は、印刷とCSVで渡せます。",
         reading="にせんにじゅうろくねん、しがつからは、年度の貨物が、きゅうまんトン以上のにぬしが、物流効率化法の、とくていにぬしの対象になり、定期報告に、にまち時間等の状況が入ります。報告書は、印刷と、シーエスブイで渡せます。",
         telops=["【9万トン】以上の荷主", "定期報告に【荷待ち時間】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[305, 10, 430, 200]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="国への報告の値と方法を決めるのは荷主で、運送会社が渡すのは算定の目安と記録まで。その線引きと、売る相手、収支の見本、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の16冊目です。",
         reading="国への報告の値と方法を決めるのは、にぬしで、運送会社が渡すのは、算定の目安と記録まで。その線引きと、売る相手、収支の見本、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、じゅうろくさつめです。",
         telops=["決めるのは【荷主】・渡すのは【記録まで】", "シリーズ【16冊目】"]),
    dict(bg=H3, bg_start=4, kicker="運送会社の新規事業", headline="顧客はもういる",
         narration="毎日貨物を運んでいる荷主は、もう運送会社のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="毎日貨物を運んでいる、にぬしは、もう運送会社のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["荷主は【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】運送会社が荷主にCO2を報告する時代｜運送会社の新規事業",
    "blog_url": BLOG,
    "summary": "トラックの運送会社が、荷主の貨物を運んだ運行の記録（走行距離・燃料・積荷の重さと輸送距離・到着と荷役の時刻）から、荷主ごと・月ごとの輸送の CO2 排出量と荷待ち時間・荷役等時間を報告する新しいサービスを始められる。算定は告示第66号の燃料法・燃費法・改良トンキロ法。2026年4月1日からは年度の貨物の重量が9万トン以上の荷主が物流効率化法の特定荷主の対象になり、定期報告に荷待ち時間等の状況が入る。国への報告の値と方法を決めるのは荷主で、サービスは算定の目安と記録と材料まで。土台は Kurage 輸送CO2レポート。電子書籍『運送会社が始める荷主向けの輸送CO2・荷待ち時間の報告サービス』（シリーズ「AI時代に挑戦すべき新規事業」16冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["輸送CO2", "荷主別 CO2 排出量", "荷待ち時間", "改良トンキロ法", "物流効率化法 特定荷主", "運送会社", "新規事業", "Kurage 輸送CO2レポート", "運送会社が始める荷主向けの輸送CO2・荷待ち時間の報告サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
