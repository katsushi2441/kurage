#!/usr/bin/env python3
"""2026-12-23 電子書籍『電気工事会社が始める太陽光・蓄電池の見守りと点検の記録サービス』（シリーズ「AI時代に挑戦すべき新規事業」18冊目）の驚きショート
（記事: vibeblog の「電気工事会社が設置したお客様の太陽光を見守るときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「設置した電気工事会社が、そのあとの見守りと点検の記録を売れる」。
1・6場面目は H3（住宅の屋根のパネルを点検する電気工事士と壁の蓄電池）、2〜4場面目は公開デモ（架空のお客様）の画面、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・ksolar の README と NOTICE.md のものだけ。価格は書かない。
画像は kbook-denki-solar-mimamori-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは ksolar-sales/kosatsu/h3_solarshinjigyou_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_solar_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-denki-solar-mimamori-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-solarshinjigyou-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-denki-solar-mimamori-shinjigyou-daicho-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="付けた会社が見守る",
         narration="太陽光発電と蓄電池を設置してきた電気工事会社が、そのあとの見守りと点検の記録を、新しいサービスとして始められる時代になりました。",
         reading="たいようこうはつでんと、ちくでんちを設置してきた、でんきこうじがいしゃが、そのあとの見守りと、点検の記録を、新しいサービスとして始められる時代になりました。",
         telops=["電気工事会社が【見守り】を売る", "大手やメーカー【だけではない】"]),
    dict(bg=f"{A}/s_drop.jpg", bg_marks=[[1005, 95, 72, 115]], kicker="1 発電の落ち込み", headline="前年同月と比べる",
         narration="お客様ごとの月の発電量を、前年の同じ月と比べます。大きく落ちた設備は一覧に出るので、汚れや影、パワコンの停止を疑って、早めに見に行けます。",
         reading="お客様ごとの、月の発電量を、前年の同じ月と比べます。大きく落ちた設備は、一覧に出るので、汚れや影、パワコンの停止を疑って、早めに見に行けます。",
         telops=["発電量を【前年同月】と比べる", "落ちた設備が【一覧】に出る"]),
    dict(bg=f"{A}/s_report.jpg", bg_marks=[[220, 35, 280, 30]], kicker="2 点検の記録", headline="報告書をお渡し",
         narration="点検の項目、測った値、所見、写真を記録すると、お客様にお渡しする点検報告書になります。次の点検の予定も台帳に残ります。",
         reading="点検の項目、測った値、しょけん、写真を記録すると、お客様にお渡しする、点検報告書になります。次の点検の予定も、台帳に残ります。",
         telops=["記録から【点検報告書】", "次の予定も【台帳】に"]),
    dict(bg=f"{A}/s_todoke.jpg", bg_marks=[[470, 215, 600, 95]], kicker="3 届出の確かめ", headline="10〜50kWの設備",
         narration="2023年3月20日から、10キロワット以上50キロワット未満の太陽光には、基礎情報の届出と使用前自己確認が求められています。まだの設備も、同じ一覧に出ます。",
         reading="にせんにじゅうさんねん、さんがつはつかから、じゅっキロワット以上、ごじゅっキロワット未満の太陽光には、きそじょうほうの届出と、しようまえじこかくにんが求められています。まだの設備も、同じ一覧に出ます。",
         telops=["【2023年3月20日】から", "届出は【設置者】が出す"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[305, 10, 430, 200]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、点検商法と見られない売り方、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の18冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、点検商法と見られない売り方、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、じゅうはっさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【18冊目】"]),
    dict(bg=H3, bg_start=4, kicker="電気工事会社の新規事業", headline="お客様はもういる",
         narration="これまでに設置したお客様は、もう電気工事会社のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="これまでに設置したお客様は、もう、でんきこうじがいしゃのお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["設置したお客様は【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】電気工事会社が太陽光の見守りを売る時代｜電気工事会社の新規事業",
    "blog_url": BLOG,
    "summary": "太陽光発電と蓄電池を設置してきた電気工事会社が、設置したお客様の見守りと点検の記録を新しいサービスとして始められる。月の発電量を前年同月と比べて落ちた設備を一覧に出し、点検の項目・測った値・所見・写真から点検報告書をお渡しし、次の点検の予定を台帳に残す。2023年3月20日から10kW以上50kW未満の太陽光に求められる基礎情報の届出と使用前自己確認がまだの設備も同じ一覧に出る（届出は設置者が出す）。土台は Kurage 太陽光見守り台帳。電子書籍『電気工事会社が始める太陽光・蓄電池の見守りと点検の記録サービス』（シリーズ「AI時代に挑戦すべき新規事業」18冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["太陽光 保守点検", "点検報告書", "発電量 低下", "卒FIT", "蓄電池", "小規模事業用電気工作物", "電気工事会社", "新規事業", "Kurage 太陽光見守り台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
