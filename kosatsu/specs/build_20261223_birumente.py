#!/usr/bin/env python3
"""2026-12-23 電子書籍『ビルメンテナンス会社が始める法定点検の管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」4冊目）の驚きショート
（記事: vibeblog の「ビルメンテナンス会社が法定点検の管理を受けるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「点検の作業から、期限・記録・報告の管理へ広げる」。
1・6場面目は H3（機械室で設備の QR を撮ると点検の予定が光る）、2・3場面目は Kurage 法定点検台帳の公開デモ（架空のビルと工場の見本）、
4場面目は Kurage 点検の公開デモ（架空の見本）、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と kbook-birumente-houtei-tenken/notes/sources.md（衛生行政報告例）のものだけ。価格は書かない。
画像は kbook-birumente-houtei-tenken/kosatsu/caps.py → crop.py。H3 のプロンプトは khoutei-sales/kosatsu/h3_birumente_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_birumente.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-birumente-houtei-tenken"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-birumente-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-birumente-houtei-tenken-kokyaku-goto-daicho.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="点検の次は管理の仕事",
         narration="建物の法定点検は、周期も業者も報告先もばらばらです。点検を請け負うビルメンテナンス会社が、期限と記録と報告の管理まで引き受ける。そんな新しい事業があります。",
         reading="建物の法定点検は、周期も業者も、報告先もばらばらです。点検を請け負うビルメンテナンス会社が、期限と記録と報告の管理まで引き受ける。そんな新しい事業があります。",
         telops=["周期も報告先も【ばらばら】", "点検から【管理の仕事】へ"]),
    dict(bg=f"{A}/s_kh_home.jpg", bg_marks=[[0, 50, 1160, 300]], kicker="1 オーナーの悩み", headline="出したかすぐ分からない",
         narration="報告の義務はオーナーにあります。でも次の予定はエクセルや手帳。期限が過ぎた点検、報告がまだのもの、指摘の処置がまだのものを、1つの台帳で一覧にします。",
         reading="報告の義務はオーナーにあります。でも次の予定はエクセルや手帳。期限が過ぎた点検、報告がまだのもの、指摘の処置がまだのものを、ひとつの台帳で一覧にします。",
         telops=["報告の義務は【オーナー】に", "期限切れを【一覧】に"]),
    dict(bg=f"{A}/s_kh_schedule.jpg", bg_marks=[[0, 60, 1146, 60]], kicker="2 市場がある", headline="特定建築物は4万8千超",
         narration="建築物衛生法の特定建築物だけでも、2025年度末で4万8977か所。消防設備、受水槽、電気、昇降機と、年間の予定はこれだけ重なります。",
         reading="建築物衛生法の特定建築物だけでも、にせんにじゅうごねんど末で、よんまんはっせんきゅうひゃくななじゅうななかしょ。消防設備、受水槽、電気、昇降機と、年間の予定は、これだけ重なります。",
         telops=["特定建築物【4万8977】か所", "年間の予定が【重なる】"]),
    dict(bg=f"{A}/s_kt_home.jpg", bg_marks=[[0, 30, 840, 110]], kicker="3 現場に入っている", headline="QRを撮って点検表",
         narration="毎月現場に入るのは、ビルメンテナンス会社です。設備に貼ったQRをスマホで撮れば点検表が開き、日々の見回りもそのまま記録になります。",
         reading="毎月現場に入るのは、ビルメンテナンス会社です。設備に貼ったキューアールをスマホで撮れば、点検表が開き、日々の見回りも、そのまま記録になります。",
         telops=["毎月【現場に入っている】", "QRを撮って【点検表】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の4冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、よんさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【4冊目】"]),
    dict(bg=H3, bg_start=4, kicker="ビルメンテナンス会社が始める法定点検の管理サービス", headline="顧客はもういる",
         narration="法定点検に悩むオーナーは、もうビルメンテナンス会社のお客様です。システムの土台はもうあり、カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="法定点検に悩むオーナーは、もうビルメンテナンス会社のお客様です。システムの土台はもうあり、カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["オーナーは【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】点検の次は管理の仕事｜ビルメンテナンス会社の新規事業",
    "blog_url": BLOG,
    "summary": "建物の法定点検（12条点検・消防用設備等・受水槽・電気・昇降機など）は周期も業者も報告先もばらばらで、報告の義務はオーナーにある。点検を請け負うビルメンテナンス会社が、期限・記録・報告の管理まで月額で引き受ける新しい事業を、エクスブリッジの Kurage 法定点検台帳と Kurage 点検を土台に始められる。建築物衛生法の特定建築物は2025年度末で48,977か所（衛生行政報告例）。電子書籍『ビルメンテナンス会社が始める法定点検の管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」4冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["法定点検", "ビルメンテナンス", "新規事業", "12条点検", "消防設備点検", "Kurage 法定点検台帳", "Kurage 点検", "ビルメンテナンス会社が始める法定点検の管理サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
