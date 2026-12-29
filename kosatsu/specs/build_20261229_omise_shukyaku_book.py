#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 お店の集客と常連づくりの始め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の「見本美容室」は架空の店。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_omise_shukyaku_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-omise-shukyaku-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-omise-shukyaku-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="お店の集客と常連づくり", headline="2回目に来た人は何人",
         narration="初めて来たお客様のうち、何人が2回目に来ましたか。それを数えることから始める、お店の集客の本を書きました。",
         reading="初めて来たお客様のうち、何人が、にかいめに来ましたか。それを数えることから始める、お店の集客の本を書きました。",
         telops=["【2回目に来た人】は何人？", "【数える】ことから始める集客"]),
    dict(bg=f"{A}/s_anketo.png", bg_marks=[], kicker="1 聞く", headline="アンケートは4問まで",
         narration="来た人に聞くのは4つまで。初めてか、3回目か。来た回数も聞くと、初めての人の声を、分けて読めます。",
         reading="来た人に聞くのは、よっつまで。初めてか、さんかいめか。来た回数も聞くと、初めての人の声を、分けて読めます。",
         telops=["質問は【4つまで】", "【初めての人の声】を分けて読む"]),
    dict(bg=f"{A}/s_kotoba.png", bg_marks=[], kicker="2 渡す", headline="次に来る理由を渡す",
         narration="またお越しください、では何も決まりません。次がいつごろで、それはなぜか。帰る前に、断れる聞き方で伝えます。",
         reading="またお越しください、では、何も決まりません。次がいつごろで、それはなぜか。帰る前に、断れる聞き方で伝えます。",
         telops=["次は【いつごろ】で【なぜ】か", "【断れる聞き方】で伝える"]),
    dict(bg=f"{A}/s_kazoeru.png", bg_marks=[], kicker="3 数える", headline="まだ分からない人を分ける",
         narration="予約の記録から、2回目に来た人を数えます。先週初めて来た人は、まだ分からない人。戻らなかった人には入れません。",
         reading="予約の記録から、にかいめに来た人を数えます。先週初めて来た人は、まだ分からない人。戻らなかった人には、入れません。",
         telops=["予約の記録から【数える】", "先週の人は【まだ分からない】"]),
    dict(bg=f"{A}/s_nebiki.png", bg_marks=[], kicker="4 計算する", headline="値引きの前に計算する",
         narration="この例で2割引くと、同じだけ残すには、10人の日に14人のお客様が要ります。値引きを決める前に、自分の店の数字で計算します。",
         reading="この例で、にわり引くと、同じだけ残すには、じゅうにんの日に、じゅうよにんのお客様が要ります。値引きを決める前に、自分の店の数字で計算します。",
         telops=["2割引くと【10人→14人】", "【自分の店の数字】で計算"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 お店の集客と常連づくりの始め方", headline="下書きを公開中",
         narration="食堂や美容室など、5つの業種のひな形も付けました。続きは、エクスブリッジのブログで。",
         reading="食堂や美容室など、いつつの業種の、ひながたも付けました。続きは、エクスブリッジのブログで。",
         telops=["【5業種】のひな形つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "2回目に来た人を数えることから始めるお店の集客｜電子書籍『AI駆動 お店の集客と常連づくりの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-repeat-ritsu-yoyaku-csv-2kaime-kazoeru.html",
     "summary": "電子書籍『AI駆動 お店の集客と常連づくりの始め方』の紹介。来てほしい人を決め、4問のアンケートで聞き、帰る前に次に来る理由を渡し、予約の記録から2回目に来た人を数えて、月に1つずつ直すまでを書いた本。値引きの前にする計算、食堂・美容室など5業種のひな形も付けた。画面の店はすべて架空。",
     "keywords": ["お店の集客", "リピート率", "常連づくり", "来店アンケート", "予約システム", "電子書籍", "オープンソース", "Kurage 予約", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
