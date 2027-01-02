#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 仕事の詰まりの見つけ方 ― 来た・手を付けた・終わったの3つの時刻から、止まっている工程を見つけて1つだけ直す』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。会社と数は架空。早くなると約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_shigoto_no_tsumari.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-shigoto-no-tsumari-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shigoto-no-tsumari-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="仕事の詰まりの見つけ方", headline="忙しいのに進まない",
         narration="みんな手は動いているのに、お客様からは「まだですか」と聞かれる。仕事は、どこで止まっているのでしょう。",
         reading="みんな手は動いているのに、お客様からは、まだですか、と聞かれる。仕事は、どこで、止まっているのでしょう。",
         telops=["手は【動いている】", "なのに【進まない】"]),
    dict(bg=f"{A}/s_jikoku.png", bg_marks=[], kicker="1 付けるのは時刻3つ", headline="1週間だけ付ける",
         narration="来た、手を付けた、終わった。1件が工程を通るごとに、時刻を3つ付けます。1週間だけ。人の名前は書きません。",
         reading="来た、手をつけた、終わった。いっけんが、こうていを通るごとに、時刻をみっつ、つけます。いっしゅうかんだけ。人の名前は、書きません。",
         telops=["時刻は【3つ】", "人ではなく【工程】を見る"]),
    dict(bg=f"{A}/s_machi.png", bg_marks=[], kicker="2 待ちと手を分ける", headline="4分のために9時間",
         narration="架空の会社の例です。見積の承認は、1件4分。見てもらうまでの待ちは、9時間を超えていました。",
         reading="架空の会社の例です。みつもりの承認は、いっけん、よんぷん。見てもらうまでの待ちは、くじかんを、超えていました。",
         telops=["手は【4分】", "待ちは【9.3時間】"]),
    dict(bg=f"{A}/s_juni.png", bg_marks=[], kicker="3 止まっている所の順位", headline="平均で何件が待つか",
         narration="止まっていた時間を足して、営業時間で割る。すると、平均で何件が待っているかが出て、工程どうしをくらべられます。",
         reading="止まっていた時間をたして、営業時間で割る。すると、平均でなんけんが待っているかが出て、こうていどうしを、くらべられます。",
         telops=["1位は【社内の承認】", "【わけ】も一緒に出す"]),
    dict(bg=f"{A}/s_tsugi.png", bg_marks=[], kicker="4 1つ直したら次はどこか", headline="次の詰まりも計算する",
         narration="承認を直すと、次は手配で詰まる計算になりました。先に分かれば、備えてから始められます。直すのは1度に1つです。",
         reading="承認を直すと、次は、手配で詰まる計算になりました。先にわかれば、備えてから始められます。直すのは、いちどに、ひとつです。",
         telops=["次は【手配】", "直すのは【1つ】"]),
    dict(bg=H3, bg_start=4, kicker="『AI駆動 仕事の詰まりの見つけ方』", headline="箱の中を数える",
         narration="紙と表計算でも、AIとでも進められる本にしました。続きは、エクスブリッジのブログで。",
         reading="紙と表計算でも、エーアイとでも、進められる本にしました。続きは、エクスブリッジのブログで。",
         telops=["【紙と表計算】でもよい", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "みんな忙しいのに、仕事が進まない｜どこで止まっているかを、時刻3つで見つける『AI駆動 仕事の詰まりの見つけ方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-gyoumu-bottleneck-jikoku-juni-shisan.html",
     "summary": "電子書籍『AI駆動 仕事の詰まりの見つけ方 ― 来た・手を付けた・終わったの3つの時刻から、止まっている工程を見つけて1つだけ直す』の紹介。1件が工程を通るごとに時刻を3つ、1週間だけ付け、待っていた時間と手を動かした時間を分ける。平均で何件が待っているかで工程に順位を付け、わけを見分け、1つ直したら次にどこが詰まるかまで計算する。会社と数は架空で、早くなるお約束はしていない。人の順位は出さない。",
     "keywords": ["業務のボトルネック", "業務の見える化", "承認待ち", "業務改善", "リードタイム", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
