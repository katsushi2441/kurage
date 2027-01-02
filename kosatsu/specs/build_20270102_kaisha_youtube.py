#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 会社のYouTubeの始め方と台本の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の店と台本は架空。再生や問い合わせが増えるとは言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_kaisha_youtube.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-kaisha-youtube-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kaisha-youtube-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のYouTubeの始め方", headline="質問から撮る",
         narration="カメラの前では言葉が出ないのに、お客様に聞かれたら説明できる。だから動画は、聞かれたことから始めます。",
         reading="カメラの前では言葉が出ないのに、お客様に聞かれたら説明できる。だから動画は、聞かれたことから始めます。",
         telops=["【聞かれたこと】なら話せる", "そこから【動画】にする"]),
    dict(bg=f"{A}/s_kiku.png", bg_marks=[], kicker="1 何を撮るか", headline="言葉のまま残す",
         narration="電話の横に紙を置き、聞かれた言葉をそのまま書きます。手の動きで見せたい質問を、1つ選びます。例は架空の店です。",
         reading="電話の横に紙を置き、聞かれた言葉を、そのまま書きます。手の動きで見せたい質問を、ひとつ選びます。例は架空の店です。",
         telops=["【聞かれた言葉】のまま", "質問を【1つ】選ぶ"]),
    dict(bg=f"{A}/s_nagasa.png", bg_marks=[], kicker="2 長さを計算する", headline="前置きが31秒",
         narration="台本の字数と、自分の話す速さから、秒数が出ます。この例は、あいさつと店の話で31秒。撮る前なら、消すだけで済みます。",
         reading="台本の字数と、自分の話す速さから、秒数が出ます。この例は、あいさつと店の話で、さんじゅういちびょう。撮る前なら、消すだけで済みます。",
         telops=["字数から【秒数】が出る", "撮る前なら【消すだけ】"]),
    dict(bg=f"{A}/s_yakusoku.png", bg_marks=[], kicker="3 題は約束", headline="3つと言ったら3つ",
         narration="題に3つの準備と書いたら、3つとも答える場面が要ります。足りなければ、場面を足すか、題を直します。",
         reading="題に、みっつの準備と書いたら、みっつとも、答える場面が要ります。足りなければ、場面を足すか、題を直します。",
         telops=["題は【約束】", "答える【場面】があるか"]),
    dict(bg=f"{A}/s_dedokoro.png", bg_marks=[], kicker="4 言い切りを見る", headline="出どころを書く",
         narration="数や、必ず、という言葉には、あとで見に行ける出どころを付けます。書けない文は、言い方を直します。",
         reading="すうじや、必ず、という言葉には、あとで見に行ける、でどころを付けます。書けない文は、言い方を直します。",
         telops=["【数】と【必ず】に注意", "書けなければ【直す】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 会社のYouTubeの始め方と台本の作り方", headline="下書きを公開中",
         narration="AIには台本の下書きを頼み、承認と投稿は人がします。続きは、エクスブリッジのブログで。",
         reading="エーアイには台本の下書きを頼み、承認と投稿は、人がします。続きは、エクスブリッジのブログで。",
         telops=["承認と投稿は【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のYouTubeは、撮る前に台本を点検する｜電子書籍『AI駆動 会社のYouTubeの始め方と台本の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-youtube-daihon-nagasa-yakusoku-tenken.html",
     "summary": "電子書籍『AI駆動 会社のYouTubeの始め方と台本の作り方』の紹介。お客様に聞かれたことを、聞かれた言葉のまま残し、1つ選んで動画にする。台本の字数と話す速さから長さを計算し、題で約束したことに答える場面があるか、言い切った文に出どころがあるかを、撮る前に点検する。承認と投稿は人がする。画面の店と台本はすべて架空。",
     "keywords": ["YouTube", "会社の動画", "台本", "動画の企画", "プロンプター", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
