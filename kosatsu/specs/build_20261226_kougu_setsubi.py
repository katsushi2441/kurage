#!/usr/bin/env python3
"""2026-12-26 電子書籍『機械工具商社が始める町工場の設備点検サービス』（シリーズ「AI時代に挑戦すべき新規事業」41冊目）の驚きショート。
切り口は「フォークリフトの点検は3つあり、間の月1回が抜けやすい」。1・6場面目は H3（止まった機械を点検する工場の人と工具商）、2場面目は3つの点検の表
（安衛則151条の21・22・25）、3・4場面目は手元に置いた Kurage 点検の画面（架空の機械）、5場面目は Mind の本のページ（価格の欄は外した）。
商社が修理や検査をするとは言わない。不安をあおらない。価格は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
H3 のプロンプトは ktenken-sales/kosatsu/h3_kougusetsubi_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-kougu-setsubi-tenken-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kougusetsubi-8s-clean.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-machikouba-forklift-press-nichijou-tenken-qr-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="点検は年1回だけ？",
         narration="工場のフォークリフト。点検は年に1回、業者さんが来るから大丈夫。そう思っていませんか。実は、点検は3つあります。",
         reading="工場のフォークリフト。点検は年にいっかい、業者さんが来るから大丈夫。そう思っていませんか。実は、点検は、みっつあります。",
         telops=["業者さんが来れば【大丈夫】？", "点検は【3つ】ある"]),
    dict(bg=f"{A}/s_card.jpg", bg_marks=[[530, 184, 190, 70]], kicker="1 間にもう1つ", headline="月に1回の自主検査",
         narration="使う前の、毎日の点検。1年ごとの、特定自主検査。その間に、1か月ごとの自主検査があります。記録は、3年間残します。",
         reading="使う前の、毎日の点検。いちねんごとの、特定自主検査。その間に、いっかげつごとの自主検査があります。記録は、さんねんかん残します。",
         telops=["間の【月1回】が抜けやすい", "記録は【3年間】保存"]),
    dict(bg=f"{A}/s_list.jpg", bg_marks=[[14, 206, 1170, 150]], kicker="2 抜けたら分かる", headline="期限切れが一覧に出る",
         narration="毎日の点検表と、月に1回の点検表を、別々に登録しておきます。月の分が抜けると、一覧に赤く、期限切れと出ます。",
         reading="毎日の点検表と、月にいっかいの点検表を、別々に登録しておきます。月の分が抜けると、一覧に赤く、期限切れと出ます。",
         telops=["毎日と月次を【別々】に", "抜けると【赤く】出る"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[[8, 162, 1170, 186]], kicker="3 機械の前で答える", headline="QRを撮って良か不良か",
         narration="機械のQRコードをスマートフォンで撮ると、点検表が開きます。点検するのは、その機械を使う工場の人。良か不良かを答えて、保存します。",
         reading="機械のキューアールコードを、スマートフォンで撮ると、点検表が開きます。点検するのは、その機械を使う、工場の人。りょうか、ふりょうかを答えて、保存します。",
         telops=["撮ると【点検表】が開く", "点検するのは【工場の人】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="工具商社の新しい仕事",
         narration="月に1回、その記録を工場の人と一緒に見る。工具を届けている、機械工具商社の新しい仕事です。AI時代に挑戦すべき新規事業の、41冊目です。",
         reading="月にいっかい、その記録を、工場の人と一緒に見る。工具を届けている、機械工具商社の、新しい仕事です。エーアイ時代に挑戦すべき新規事業の、よんじゅういっさつめです。",
         telops=["記録を【一緒に見る】", "シリーズ【41冊目】"]),
    dict(bg=H3, bg_start=4, kicker="機械工具商社の新規事業", headline="見返す人がいれば続く",
         narration="点検表は、だれかが見返すと続きます。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="点検表は、だれかが見返すと、続きます。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["【見返す人】がいると続く", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】フォークリフトの点検は年1回だけじゃない｜機械工具商社が始める町工場の設備点検サービス",
    "blog_url": BLOG,
    "summary": "フォークリフトには、毎日の作業開始前の点検、1か月ごとの定期自主検査、1年ごとの特定自主検査の3つがある（労働安全衛生規則 第151条の21・22・25）。間の月1回が抜けやすい。機械に貼った QR コードをスマートフォンで撮ると点検表が開き、工場の人が良・不良を答えて記録を残す。機械工具商社は、機械の一覧と点検表を用意し、月に1回、記録を工場の人と一緒に見る。商社が修理や資格の要る検査をする仕事ではない。土台は Kurage 点検。電子書籍『機械工具商社が始める町工場の設備点検サービス』（シリーズ「AI時代に挑戦すべき新規事業」41冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["フォークリフト 日常点検", "設備点検", "点検表", "定期自主検査", "特定自主検査", "QRコード", "町工場", "機械工具商社", "新規事業", "Kurage 点検", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
