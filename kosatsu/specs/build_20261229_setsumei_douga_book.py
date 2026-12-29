#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 社内の説明動画の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の「見本食堂」は架空のお店。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_setsumei_douga_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-setsumei-douga-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-setsumei-douga-book-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="新しい人が入るたびに", headline="同じ説明をくり返す",
         narration="新しい人が入るたびに、同じ説明をくり返す。その説明を、会社の手順書から短い動画にする方法を、1冊の本にしました。",
         reading="新しい人が入るたびに、同じ説明をくり返す。その説明を、会社の手順書から、短い動画にする方法を、いっさつの本にしました。",
         telops=["入るたびに【同じ説明】", "【手順書】から動画にする"]),
    dict(bg=f"{A}/s_bamen.png", bg_marks=[], kicker="1 台本", headline="台本は文字だけ",
         narration="台本は、文字だけのファイルです。見出しと要点と、読む文を書くと、字幕の付いた画面ができます。編集のソフトは使いません。",
         reading="台本は、文字だけのファイルです。見出しと要点と、読む文を書くと、字幕の付いた画面ができます。編集のソフトは使いません。",
         telops=["台本は【文字だけ】", "【編集ソフト】は使わない"]),
    dict(bg=f"{A}/s_rokuon.png", bg_marks=[], kicker="2 声", headline="自分の声で録る",
         narration="声は、自分で録ります。画面に文が1つずつ出るので、読んで、聞き直して、気になれば録り直します。",
         reading="声は、自分でとります。画面に文がひとつずつ出るので、読んで、聞き直して、気になれば、とり直します。",
         telops=["文が【1つずつ】出る", "聞き直して【録り直す】"]),
    dict(bg=f"{A}/s_kurabe.png", bg_marks=[], kicker="3 確かめる", headline="手順書と数字を比べる",
         narration="手順書は10分なのに、台本は15分。そんな数字の食い違いは、システムが知らせます。言葉や順番の間違いは、人が見ます。",
         reading="手順書は、じゅっぷんなのに、台本は、じゅうごふん。そんな数字の食い違いは、システムが知らせます。言葉や順番の間違いは、人が見ます。",
         telops=["数字の【食い違い】を知らせる", "言葉と順番は【人が見る】"]),
    dict(bg=f"{A}/s_narabi.png", bg_marks=[], kicker="4 直す", headline="直した場面だけ作り直す",
         narration="手順が変わったら、台本の1文を直します。録り直すのは、その場面だけ。ほかの場面は、そのまま使えます。",
         reading="手順が変わったら、台本のいちぶんを直します。とり直すのは、その場面だけ。ほかの場面は、そのまま使えます。",
         telops=["録り直しは【その場面だけ】", "ほかは【そのまま使う】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 社内の説明動画の作り方", headline="下書きを公開中",
         narration="飲食店や工場など、5つの職場のひな形を付けました。システムはGitHubで公開しています。続きは、エクスブリッジのブログで。",
         reading="飲食店や工場など、いつつの職場の、ひながたを付けました。システムは、ギットハブで公開しています。続きは、エクスブリッジのブログで。",
         telops=["【5つの職場】のひな形つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "社内の同じ説明を、手順書から短い動画にする｜電子書籍『AI駆動 社内の説明動画の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-tejunsho-setsumei-douga-bamen-dake-naosu.html",
     "summary": "電子書籍『AI駆動 社内の説明動画の作り方』の紹介。会社の手順書から台本を作り、自分の声を録り、字幕の付いた説明動画にするまでを書いた本。手順書と台本の数字の食い違いを知らせ、手順が変わったら直した場面だけ作り直せる。5つの職場のひな形を付けた。Claude Code に読ませると、AI が質問しながら一緒に進める。画面の見本食堂は架空のお店。",
     "keywords": ["説明動画", "マニュアル", "手順書", "社内研修", "新人教育", "電子書籍", "オープンソース", "Kurage 説明動画", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
