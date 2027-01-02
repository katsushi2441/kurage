#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 現場の報告をスマホで集める方法 ― 写真と一言を送ってもらい、まだ来ていない報告と、抜けに気づく』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。会社と現場は架空。電波の試しは本物のスマートフォンではないので、確かめたとは言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_genba_houkoku.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-genba-houkoku-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-genba-houkoku-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="現場の報告をスマホで", headline="来ていない1件",
         narration="現場の写真は、きょうも18枚届きました。でも、1つの現場から何も来ていないことに、だれも気づいていません。",
         reading="現場の写真は、きょうも、じゅうはちまい届きました。でも、ひとつの現場から、何も来ていないことに、だれも気づいていません。",
         telops=["写真は【18枚】", "【来ていない】報告は？"]),
    dict(bg=f"{A}/s_kuru.png", bg_marks=[], kicker="1 ほしい報告を決める", headline="まず2つだけ決める",
         narration="先に決めるのは、来るはずの報告です。何時までに、写真は何枚。1つの現場に、2つから始めます。",
         reading="先に決めるのは、来るはずの報告です。なんじまでに、写真は、なんまい。ひとつの現場に、ふたつから始めます。",
         telops=["【何時までに】", "写真は【何枚】"]),
    dict(bg=f"{A}/s_kiteinai.png", bg_marks=[], kicker="2 来ていない分から見る", headline="引き算で見つける",
         narration="届いた分と突き合わせると、来ていない報告が出ます。写真を見る前に、電話をかける先が決まります。",
         reading="届いた分と、つきあわせると、来ていない報告が出ます。写真を見る前に、電話をかける先が決まります。",
         telops=["【来るはず】−【届いた】", "先に【電話】する"]),
    dict(bg=f"{A}/s_nuke.png", bg_marks=[], kicker="3 中身の抜けに気づく", headline="責めずに聞く",
         narration="きのうと同じ写真。遅れそう、とだけの一言。見つけても責めません。人の順位も、早い遅いの表も作りません。",
         reading="きのうと、同じ写真。遅れそう、とだけの、ひとこと。見つけても、責めません。人の順位も、早い遅いの表も、作りません。",
         telops=["【同じ写真】に気づく", "人の【順位は作らない】"]),
    dict(bg=f"{A}/s_denpa.png", bg_marks=[], kicker="4 電波の無い所で送る", headline="ためて、1回だけ送る",
         narration="電波が無ければ、端末にためます。消えることもあるので、0件になるまで写真は残します。使う前に、機内モードで試してください。",
         reading="電波が無ければ、たんまつに、ためます。消えることもあるので、ゼロ件になるまで、写真は残します。使う前に、機内モードで、試してください。",
         telops=["【0件】まで写真を残す", "先に【機内モード】で試す"]),
    dict(bg=H3, bg_start=4, kicker="『現場の報告をスマホで集める方法』の本", headline="現場1つから始める",
         narration="チャットと表計算でも、AIとでも進められる本にしました。続きは、エクスブリッジのブログで。",
         reading="チャットと表計算でも、エーアイとでも、進められる本にしました。続きは、エクスブリッジのブログで。",
         telops=["【チャットと表】でもよい", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "写真は18枚、来ていない報告は1件｜現場の報告をスマホで集める『AI駆動 現場の報告をスマホで集める方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-genba-houkoku-kiteinai-denpa.html",
     "summary": "電子書籍『AI駆動 現場の報告をスマホで集める方法 ― 写真と一言を送ってもらい、まだ来ていない報告と、抜けに気づく』の紹介。来るはずの報告を先に決め、届いた報告と突き合わせて、来ていない分から見る。同じ写真や説明の抜けは、責めずに聞くきっかけにする。電波の無い所では端末にためて送る（ためた報告は消えることがある）。会社と現場は架空で、電波の試しはパソコンの上で行い、本物のスマートフォンではまだ試していない。",
     "keywords": ["現場報告", "スマホ", "日報", "写真", "建設", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
