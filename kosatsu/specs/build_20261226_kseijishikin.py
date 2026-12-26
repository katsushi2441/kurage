#!/usr/bin/env python3
"""2026-12-26 Kurage 政治資金台帳（vibeblog と X-Direct ブログの2本）の驚きショート。
切り口は「AI に不備なしと言わせない」。特定の政治家・政党の名前・価格は書かない。画面は架空の後援会の見本。
1・5場面目は H3（夜の事務所の帳簿と領収書）、2〜4場面目は公開デモの画面（kurage/kosatsu/assets/2026-12-26-kseijishikin/crop.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261226_kseijishikin.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-kseijishikin"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kseijishikin-8s-blur.mp4"   # H3 が帳簿と通帳に意味のない文字を出したので、全体をぼかした版（ffmpeg gblur=sigma=16）
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-seiji-shikin-shuushi-houkokusho-tenken-system.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの設計", headline="AIに判定させない",
         narration="政治団体の収支報告書を、出す前に点検するシステムを作りました。でも、AIに不備がないとは言わせません。点検は、条文の決まりを計算します。",
         reading="政治団体の収支報告書を、出す前に点検するシステムを作りました。でも、エーアイに不備がないとは言わせません。点検は、条文の決まりを計算します。",
         telops=["出す前に【帳簿を点検】", "AIに【判定させない】"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[[16, 118, 1078, 108]], kicker="1 点検", headline="直すと確かめる",
         narration="帳簿を入れると、直すものと、確かめるものに分かれて出ます。前の年の繰越額と合わない、といった食い違いに、政治資金規正法の条を添えます。",
         reading="帳簿を入れると、直すものと、確かめるものに分かれて出ます。前の年の繰越額と合わない、といった食い違いに、政治資金規正法の条を添えます。",
         telops=["【直す】と【確かめる】に分ける", "1件ずつ【条文つき】"]),
    dict(bg=f"{A}/s_ryoshu.jpg", bg_marks=[[16, 53, 1078, 85]], kicker="2 領収書", headline="AIは読むだけ",
         narration="領収書の写真は、AIが日付と金額を読んで帳簿と比べます。数字の入れ替わりも見つけます。ただしAIは帳簿を書き換えません。人が画像と見比べて確かめます。",
         reading="領収書の写真は、エーアイが日付と金額を読んで帳簿と比べます。数字の入れ替わりも見つけます。ただしエーアイは帳簿を書き換えません。人が画像と見比べて確かめます。",
         telops=["領収書は【AIが読む】", "帳簿は【書き換えない】"]),
    dict(bg=f"{A}/s_koza.jpg", bg_marks=[[16, 87, 1078, 113]], kicker="3 口座の明細", headline="入れ忘れを見つける",
         narration="銀行の明細を入れると、口座から出ているのに帳簿に無い支出が並びます。振込手数料のような入れ忘れです。画面は架空の団体の見本です。",
         reading="銀行の明細を入れると、口座から出ているのに帳簿に無い支出が並びます。振込手数料のような入れ忘れです。画面は架空の団体の見本です。",
         telops=["銀行の明細と【突き合わせ】", "帳簿の【入れ忘れ】が並ぶ"]),
    dict(bg=H3, bg_start=4, kicker="政治資金収支報告書", headline="決めるのは人",
         narration="法令違反かどうかは判定しません。帳簿に無い現金のやりとりも見つけられません。できないことは画面に書きました。続きは、エクスブリッジのブログで。",
         reading="法令違反かどうかは判定しません。帳簿に無い現金のやりとりも見つけられません。できないことは画面に書きました。続きは、エクスブリッジのブログで。",
         telops=["できないことは【画面に書く】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIに「不備なし」と言わせない｜政治資金収支報告書の点検システム Kurage 政治資金台帳",
    "blog_url": BLOG,
    "summary": "政治団体の収支報告書を出す前に帳簿を点検するシステム Kurage 政治資金台帳を作った。点検は条文の決まりを計算し、結果を「直す」と「確かめる」に分けて条を添える。領収書の写真は AI が読んで帳簿と比べるが、帳簿は書き換えず、人が画像と見比べて確かめる。銀行の明細と突き合わせて帳簿の入れ忘れを見つける。法令違反かどうかの判定はせず、帳簿に無い現金のやりとりは見つけられない。",
    "keywords": ["政治資金収支報告書", "政治資金規正法", "収支報告書の点検", "領収書", "口座明細", "会計責任者", "Kurage 政治資金台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
