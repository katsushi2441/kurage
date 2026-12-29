#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 ホームページのAIチャットボットの始め方』のショート（Kurage 考察ショート）。
中身は本と記事2本にあるものだけ。価格は書かない。画面の「見本工務店」は架空の会社。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_ai_chatbot_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-ai-chatbot-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ai-chatbot-book-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のホームページ", headline="同じ電話に答える窓",
         narration="営業時間、対応している地域、料金の目安。ホームページに書いてあるのに、電話で聞かれる。その質問に答える窓の付け方を、1冊の本にしました。",
         reading="営業時間、対応している地域、料金の目安。ホームページに書いてあるのに、電話で聞かれる。その質問に答えるまどの付け方を、いっさつの本にしました。",
         telops=["書いてあるのに【電話で聞かれる】", "答える【窓】を自分で付ける"]),
    dict(bg=f"{A}/s_button.jpg", bg_marks=[], kicker="1 付ける", headline="ホームページに1行",
         narration="ホームページに1行を貼ると、右下にボタンが付きます。システムは、GitHubで公開しているものを、自社のサーバーに置きます。",
         reading="ホームページに、いちぎょうを貼ると、右下にボタンが付きます。システムは、ギットハブで公開しているものを、自社のサーバーに置きます。",
         telops=["【1行】を貼るだけ", "システムは【GitHub】から"]),
    dict(bg=f"{A}/s_window.jpg", bg_marks=[], kicker="2 答える", headline="自社の資料から答える",
         narration="AIは、会社が用意した資料をもとに答えます。だから、本でいちばん丁寧に書いたのは資料の作り方です。5つの業種のひな形を付けました。",
         reading="エーアイは、会社が用意した資料をもとに答えます。だから、本でいちばん丁寧に書いたのは、資料の作りかたです。いつつの業種の、ひながたを付けました。",
         telops=["【自社の資料】をもとに答える", "【5業種】のひな形つき"]),
    dict(bg=f"{A}/s_tameshi.jpg", bg_marks=[], kicker="3 公開の前に", headline="間違いを先に見つける",
         narration="AIは、間違えることがあります。公開の前に、答えてほしくない質問も混ぜて試します。言葉の有無はシステムが、文の正しさは人が見ます。",
         reading="エーアイは、間違えることがあります。公開の前に、答えてほしくない質問も混ぜて試します。言葉のうむはシステムが、文の正しさは、人が見ます。",
         telops=["【答えてほしくない質問】も試す", "最後は【人が読む】"]),
    dict(bg=f"{A}/s_wp.jpg", bg_marks=[], kicker="4 進め方", headline="AIが質問しながら作る",
         narration="WordPressなら、プラグインでも付けられます。この本をClaude Codeに読ませると、AIが会社のことを質問しながら、一緒に作っていきます。",
         reading="ワードプレスなら、プラグインでも付けられます。この本を、クロードコードに読ませると、エーアイが会社のことを質問しながら、一緒に作っていきます。",
         telops=["【WordPress】にも付く", "本を【AIに読ませて】進める"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 ホームページのAIチャットボットの始め方", headline="下書きを公開中",
         narration="費用の上限の決め方と、このシステムに無いものも、本に書きました。続きは、エクスブリッジのブログで。",
         reading="費用の上限の決めかたと、このシステムに無いものも、本に書きました。続きは、エクスブリッジのブログで。",
         telops=["【無いもの】も書いた", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "ホームページにAIチャットボットを付けるまでを1冊に｜電子書籍『AI駆動 ホームページのAIチャットボットの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-homepage-ai-chat-widget-iframe-cookie.html",
     "summary": "電子書籍『AI駆動 ホームページのAIチャットボットの始め方』の紹介。会社のホームページの右下に、自社の資料をもとに答えるAIの窓を付けるまでを書いた本。資料の作り方と5業種のひな形、サーバーへの置き方、公開前に間違った答えを見つける方法、費用の上限の決め方。Claude Code に読ませると、AI が質問しながら一緒に進める。画面の見本工務店は架空の会社。",
     "keywords": ["AIチャットボット", "ホームページ", "問い合わせ対応", "よくある質問", "WordPress", "電子書籍", "オープンソース", "Kurage Light ChatBot", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
