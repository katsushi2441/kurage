#!/usr/bin/env python3
"""2027-01-01 電子書籍『スピリチュアルとお金の法則 ― 心を大切にする人の、お金との付き合い方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の金額はすべて架空の例。
お金が増える・運が開けると読める言い方をしない。信仰や習慣の良し悪しを言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_spiritual_okane.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-spiritual-okane-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-spiritual-okane-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="感謝やご縁を大切にする人へ", headline="お金の話が苦手",
         narration="感謝やご縁を大切にしているのに、お金の話になると苦手になる。そんな方のための本です。",
         reading="感謝や、ごえんを大切にしているのに、お金の話になると、苦手になる。そんなかたのための本です。",
         telops=["【お金の話】が苦手", "そんな方のための【本】"]),
    dict(bg=f"{A}/s_taisetsu.png", bg_marks=[], kicker="1 大切にしたいこと", headline="場面で書く",
         narration="はじめに、大切にしたいことを、3つから5つ書きます。大きな言葉は、場面に直します。",
         reading="はじめに、大切にしたいことを、みっつから、いつつ書きます。大きな言葉は、場面に直します。",
         telops=["【3つから5つ】書く", "大きな言葉は【場面】に"]),
    dict(bg=f"{A}/s_naraberu.png", bg_marks=[], kicker="2 使ったお金と並べる", headline="ずれが見える",
         narration="次に、1か月に使ったお金と並べます。架空の例では、学びが上限を超え、体を休めるは0円でした。",
         reading="次に、いっかげつに使ったお金と並べます。架空の例では、まなびが上限を超え、体を休めるは、ゼロえんでした。",
         telops=["上限を【超えたもの】", "【0円】だったもの"]),
    dict(bg=f"{A}/s_moya.png", bg_marks=[], kicker="3 もやもやを見る", headline="直すのは1つだけ",
         narration="もやもやしたものも並べます。直すのは、1か月に1つだけ。直さない月があっても、かまいません。",
         reading="もやもやしたものも並べます。直すのは、いっかげつに、ひとつだけ。直さない月があっても、かまいません。",
         telops=["直すのは【1つだけ】", "【直さない月】もある"]),
    dict(bg=f"{A}/s_nedan.png", bg_marks=[], kicker="4 自分の仕事の値段", headline="下限を出す",
         narration="自分の仕事の値段は、準備と片付けの時間も入れて、下限を出します。いくらにするかを決めるのは、ご本人です。",
         reading="自分の仕事の値段は、準備と片付けの時間も入れて、かげんを出します。いくらにするかを決めるのは、ご本人です。",
         telops=["【準備と片付け】も入れる", "決めるのは【ご本人】"]),
    dict(bg=H3, bg_start=4, kicker="『スピリチュアルとお金の法則』", headline="並べて見る",
         narration="お金が増えると約束する本ではありません。自分の使い方を、自分で見る本です。続きは、エクスブリッジのブログで。",
         reading="お金が増えると、約束する本ではありません。自分の使い方を、自分で見る本です。続きは、エクスブリッジのブログで。",
         telops=["自分の使い方を【自分で見る】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "大切にしたいことと、使ったお金を並べて見る｜電子書籍『スピリチュアルとお金の法則 ― 心を大切にする人の、お金との付き合い方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-okane-tsukaikata-taisetsu-naraberu-ai.html",
     "summary": "電子書籍『スピリチュアルとお金の法則 ― 心を大切にする人の、お金との付き合い方』の紹介。大切にしたいことを3つから5つ書き、1か月に使ったお金と並べて、自分で決めた上限を超えたもの、0円だったもの、もやもやしたものを見て、直すものを1つだけ選ぶ。自分の仕事の値段は、準備と片付けの時間も入れて下限を出す。お金が増えると約束する本ではない。画面の金額はすべて架空の例。",
     "keywords": ["お金の使い方", "家計", "スピリチュアル", "値段の付け方", "価値観", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
