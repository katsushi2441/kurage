#!/usr/bin/env python3
"""2026-12-25 電子書籍『事務機販売会社が始めるホームページの見張りサービス』（シリーズ「AI時代に挑戦すべき新規事業」23冊目）の驚きショート。
切り口は「複合機の会社が、納入先のホームページの変化に気づく役目を引き受けられる」。1・6場面目は H3（複合機の点検）、
2〜4場面目は公開デモ（診断の入口・架空の会社の見張りの記録）、5場面目は Mind の本のページ（価格の欄は外した）。
「安全を保証」「攻撃を防ぐ」と言わない。価格と実在の社名は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
H3 の画のノートパソコンの印は kbook-…/kosatsu/unlogo.py で消した（-nologo）。プロンプトは ksecwatch-sales/kosatsu/h3_jimukimimamori_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-jimuki-homepage-mimamori-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jimukimimamori-8s-nologo.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-jimuki-homepage-mimamori-shinjigyou-kaizan-kenchi-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="複合機の会社が見張る",
         narration="複合機が止まれば、すぐに電話が鳴ります。でも、ホームページが書き換えられても、だれも気づかないかもしれません。その見張りを、複合機の会社が始められます。",
         reading="ふくごうきが止まれば、すぐに電話が鳴ります。でも、ホームページが書き換えられても、だれも気づかないかもしれません。その見張りを、ふくごうきの会社が、始められます。",
         telops=["ホームページは【だれが見る？】", "【複合機の会社】が見張る"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[[10, 395, 1005, 125]], kicker="1 外から診断する", headline="URLで守りを調べる",
         narration="まず、持ち主に書面で了承をもらいます。そのうえで、外から見える守りを診断し、直すことを重い順に並べた診断書を渡します。",
         reading="まず、持ち主に、書面で了承をもらいます。そのうえで、外から見える守りを診断し、直すことを、重い順に並べた、診断書を渡します。",
         telops=["先に【書面の了承】", "重い順の【診断書】"]),
    dict(bg=f"{A}/s_watch.jpg", bg_marks=[[515, 85, 508, 100]], kicker="2 中を毎時見張る", headline="見慣れない変化を通知",
         narration="サーバーの中のファイルが、増えた、変わった。1時間ごとに比べて、見慣れない変化だけをメールで知らせます。画面は、架空の会社の見本です。",
         reading="サーバーの中のファイルが、増えた、変わった。いちじかんごとに比べて、見慣れない変化だけを、メールで知らせます。画面は、架空の会社の見本です。",
         telops=["【1時間ごと】に比べる", "【見慣れない変化】を知らせる"]),
    dict(bg=f"{A}/s_runs.jpg", bg_marks=[[15, 95, 995, 42]], kicker="3 人が毎朝見る", headline="気づく仕組みと人の目",
         narration="攻撃を止めるものでも、安全の保証でもありません。変化に気づく仕組みです。だから、見張りが動いているかを、毎朝、人が確かめます。",
         reading="攻撃を止めるものでも、安全の保証でもありません。変化に気づく仕組みです。だから、見張りが動いているかを、毎朝、人が確かめます。",
         telops=["安全の【保証ではない】", "毎朝【人が確かめる】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[310, 10, 430, 170]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="商品の作り方、収支の見本、了承書の見本、知らせが来たときの動き方、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、23冊目です。",
         reading="商品の作り方、収支の見本、了承書の見本、知らせが来たときの動き方、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうさんさつめです。",
         telops=["【了承書の見本】つき", "シリーズ【23冊目】"]),
    dict(bg=H3, bg_start=4, kicker="事務機販売会社の新規事業", headline="納入先はもうある",
         narration="納入先も、通う習慣も、もう事務機の会社にあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="納入先も、かよう習慣も、もう、事務機の会社にあります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["通う習慣が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】複合機の会社がホームページを見張る時代｜事務機販売会社の新規事業",
    "blog_url": BLOG,
    "summary": "複合機や電話機を納めている事務機販売会社が、納入先の中小企業のホームページを、持ち主の書面の了承を得たうえで、外から診断し、サーバーの中のファイルの変化を1時間ごとに見張るサービスを始められる。診断で分かるのは外から見える範囲だけで安全の保証ではなく、見張りは変化に気づいて知らせる仕組みで攻撃を止めるものではない。土台は Kurage Security Check と Kurage Security Watch。電子書籍『事務機販売会社が始めるホームページの見張りサービス』（シリーズ「AI時代に挑戦すべき新規事業」23冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["Web改ざん検知", "ホームページ 改ざん", "ホームページ セキュリティ診断", "複合機 販売店", "OA機器 販売", "事務機販売会社", "新規事業", "中小企業 セキュリティ", "Kurage Security Watch", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
