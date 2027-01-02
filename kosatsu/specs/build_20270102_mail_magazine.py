#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 会社のメールマガジンの書き方と続け方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。店と号は架空。売上が増えると約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_mail_magazine.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-mail-magazine-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mail-magazine-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のメールマガジン", headline="3号で止まる",
         narration="会社のメールマガジンが、3号で止まる。書くことが無くなるからです。でも、お客様は毎日、同じことを聞いています。",
         reading="会社のメールマガジンが、さんごうで止まる。書くことが、無くなるからです。でも、お客様は毎日、同じことを聞いています。",
         telops=["【3号】で止まる", "【聞かれたこと】は毎日ある"]),
    dict(bg=f"{A}/s_yakusoku.png", bg_marks=[], kicker="1 書く前に", headline="約束を決める",
         narration="先に約束を決めます。何を、月に何回まで、だれから送るか。登録した人に見せた文を、1人ずつ残します。",
         reading="先に、約束を決めます。何を、つきに何回まで、だれから送るか。登録した人に見せた文を、ひとりずつ残します。",
         telops=["【月に何回まで】と約束", "見せた文を【1人ずつ】残す"]),
    dict(bg=f"{A}/s_neta.png", bg_marks=[], kicker="2 何を書くか", headline="多い順に選ぶ",
         narration="聞かれたことは、ネタ帳に1行。いちばん多いものを1つ選び、答えを1つ、600字までで書きます。",
         reading="聞かれたことは、ネタちょうに、いちぎょう。いちばん多いものを、ひとつ選び、答えをひとつ、ろっぴゃくじまでで書きます。",
         telops=["【ネタ帳】に1行", "1号に【答えは1つ】"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="3 送ったら戻せない", headline="先に点検する",
         narration="曜日が違う。締切が過ぎている。リンクが欠けている。計算で分かる間違いは、送る前にプログラムが知らせます。",
         reading="曜日が違う。しめきりが過ぎている。リンクが欠けている。計算で分かる間違いは、送る前に、プログラムが知らせます。",
         telops=["【曜日】と【締切】", "【送る前】に知らせる"]),
    dict(bg=f"{A}/s_dare.png", bg_marks=[], kicker="4 だれに送るか", headline="約束した人だけ",
         narration="約束に無い号は、その人には送りません。AIは下書きまで。承認して、送るボタンを押すのは人です。",
         reading="約束に無いごうは、その人には送りません。エーアイは、下書きまで。承認して、送るボタンを押すのは、人です。",
         telops=["【約束に無い号】は送らない", "送るのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="『会社のメールマガジンの書き方と続け方』", headline="AIと進める本",
         narration="約束の文から、第1号の下書きまで。AIが質問しながら、一緒に進める本です。続きは、エクスブリッジのブログで。",
         reading="約束の文から、第いちごうの下書きまで。エーアイが質問しながら、一緒に進める本です。続きは、エクスブリッジのブログで。",
         telops=["【第1号】の下書きまで", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のメールマガジンは、登録のときの約束から決める｜電子書籍『AI駆動 会社のメールマガジンの書き方と続け方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-mail-magazine-touroku-yakusoku-tenken.html",
     "summary": "電子書籍『AI駆動 会社のメールマガジンの書き方と続け方 ― 登録のときの約束を決め、聞かれたことに1つ答え、人が確かめて送る』の紹介。何を、月に何回まで、だれから送るかを先に約束し、見せた文を1人ずつ残す。お客様に聞かれたことをネタ帳に集め、多い順に1つ選んで600字までで答える。曜日、締切、リンク、件名との食い違いを送る前に点検し、約束に無い号はその人に送らない。AIは下書きまでで、承認と送信は人がする。店と号はすべて架空の例。",
     "keywords": ["メールマガジン", "メルマガ", "お知らせメール", "ネタ帳", "中小企業", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
