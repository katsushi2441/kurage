#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 飲食店の数字の見方 ― 席・客単価・食材・人の時間から、止まっている所を1つ見つけて直す』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。店と数は架空。売上が増えると約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_inshokuten_suuji.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-inshokuten-suuji-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-inshokuten-suuji-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="飲食店の数字の見方", headline="満席なのに残らない",
         narration="土曜は満席で、お客様を断っている。なのに、月末に思ったほど残らない。店のどこで止まっているのでしょう。",
         reading="どようは満席で、お客様を断っている。なのに、月末に、思ったほど残らない。店のどこで、止まっているのでしょう。",
         telops=["土曜は【満席】", "なのに【残らない】"]),
    dict(bg=f"{A}/s_itsutsu.png", bg_marks=[], kicker="1 書く数は5つ", headline="断った人数を書く",
         narration="1つの時間帯に書くのは、5つの数だけ。なかでも断った人数は、レジに残りません。紙に線を引いて数えます。",
         reading="ひとつの時間帯に書くのは、いつつの数だけ。なかでも、断った人数は、レジに残りません。紙に線を引いて、数えます。",
         telops=["1日【3分】", "【断った人数】は手で"]),
    dict(bg=f"{A}/s_kotowari.png", bg_marks=[], kicker="2 止まり方を見分ける", headline="席はあるのに断る",
         narration="架空の店の例です。金曜の夜は席が足りません。水曜の昼は、同じ人数を断っているのに、席は空いています。直す所が違います。",
         reading="架空の店の例です。きんようのよるは、席が足りません。すいようのひるは、同じ人数を断っているのに、席は、あいています。直すところが違います。",
         telops=["金曜の夜は【席が足りない】", "水曜の昼は【席はある】"]),
    dict(bg=f"{A}/s_juni.png", bg_marks=[], kicker="3 1つ変えたらいくらか", headline="前提を半分にする",
         narration="直し方ごとに、1か月に残る額を計算します。前提を半分にした額も並べると、1位がどれくらい確かかが見えます。",
         reading="直し方ごとに、いっかげつに残る額を、計算します。前提を半分にした額も並べると、いちいが、どれくらい確かかが見えます。",
         telops=["【式と前提】を全部出す", "【半分】でも1位か"]),
    dict(bg=f"{A}/s_hitotsu.png", bg_marks=[], kicker="4 1つに決めて4週間", headline="ほかともくらべる",
         narration="直すのは1度に1つ。4週間たったら、ほかの曜日ともくらべます。全部が増えていたら、直したおかげとは言えません。",
         reading="直すのは、いちどに、ひとつ。よんしゅうかんたったら、ほかの曜日とも、くらべます。全部が増えていたら、直したおかげとは、言えません。",
         telops=["直すのは【1つ】", "【ほかの曜日】も見る"]),
    dict(bg=H3, bg_start=4, kicker="『AI駆動 飲食店の数字の見方』", headline="紙1枚から始める",
         narration="紙と表計算でも、AIとでも進められる本にしました。続きは、エクスブリッジのブログで。",
         reading="紙と表計算でも、エーアイとでも、進められる本にしました。続きは、エクスブリッジのブログで。",
         telops=["【紙と表計算】でもよい", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "満席なのに、残らない｜飲食店は、どこで止まっているか『AI駆動 飲食店の数字の見方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-inshokuten-suuji-seki-kotowatta-kazu.html",
     "summary": "電子書籍『AI駆動 飲食店の数字の見方 ― 席・客単価・食材・人の時間から、止まっている所を1つ見つけて直す』の紹介。1つの時間帯に5つの数を書き、席が足りずに断っているのか、席はあるのに断っているのか、空いているのかを見分ける。1つ変えたら1か月に残る額がいくら変わるかを、前提を半分にした額と並べて計算し、直す所を1つに決めて4週間くらべる。店と数は架空で、売上が増えるお約束はしていない。",
     "keywords": ["飲食店", "数字の見方", "客単価", "席の回転", "損益分岐点", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
