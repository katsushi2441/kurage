#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 チラシ・メニュー・POPの作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の店は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_chirashi_pop_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-chirashi-pop-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-chirashi-pop-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="お店のチラシをAIと作る", headline="絵はAI、文字はあとから",
         narration="AIにチラシを頼んだら、住所の字が読めない。そんなときは、絵と文字を分けて作ります。",
         reading="エーアイにチラシを頼んだら、住所の字が読めない。そんなときは、絵と文字を、分けて作ります。",
         telops=["AIのチラシ、【字が読めない】", "【絵と文字を分けて】作る"]),
    dict(bg=f"{A}/s_aimoji.png", bg_marks=[], kicker="1 試す", headline="細かい字が崩れた",
         narration="画像のAIに頼んだ例です。大きな字は正しく出ましたが、下の細かい字は読めません。値段を1つ直すにも、絵ごと作り直しです。",
         reading="画像のエーアイに頼んだ例です。大きな字は正しく出ましたが、下の細かい字は、読めません。値段をひとつ直すにも、絵ごと作り直しです。",
         telops=["大きな字は正しい。【細かい字】は？", "値段を直すと【絵ごと作り直し】"]),
    dict(bg=f"{A}/s_onaji.png", bg_marks=[], kicker="2 組む", headline="値段は1か所だけに書く",
         narration="お店のことは、1つのファイルに書きます。そこからチラシもメニューもPOPも作るので、直すのは1か所で済みます。",
         reading="お店のことは、ひとつのファイルに書きます。そこから、チラシも、メニューも、ポップも作るので、直すのは、いっかしょで済みます。",
         telops=["事実は【1つのファイル】に", "チラシもPOPも【同じ値段】"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="3 点検する", headline="配る前に間違いを探す",
         narration="曜日の間違い、電話番号の桁、文字のはみ出し。紙にする前に、プログラムが知らせます。最後に声に出して読むのは、人です。",
         reading="曜日の間違い、電話番号のけた、文字のはみ出し。紙にする前に、プログラムが知らせます。最後に声に出して読むのは、人です。",
         telops=["【曜日・電話・はみ出し】を点検", "最後に読むのは【人】"]),
    dict(bg=f"{A}/s_zei.png", bg_marks=[], kicker="4 刷る", headline="4月をまたいで刷らない",
         narration="2027年4月から、持ち帰りの食べ物の消費税が、8パーセントから1パーセントに下がります。値段を書いた紙は、刷る枚数に気をつけます。",
         reading="にせんにじゅうななねん、しがつから、持ち帰りの食べ物の消費税が、はちパーセントから、いちパーセントに下がります。値段を書いた紙は、刷る枚数に気をつけます。",
         telops=["持ち帰りは【8%→1%】", "値段の紙は【刷りすぎない】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 チラシ・メニュー・POPの作り方", headline="下書きを公開中",
         narration="食堂やパン店など、5つの業種のひな形も付けました。続きは、エクスブリッジのブログで。",
         reading="食堂やパン店など、いつつの業種の、ひながたも付けました。続きは、エクスブリッジのブログで。",
         telops=["【5業種】のひな形つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIのチラシは絵と文字を分けて作る｜電子書籍『AI駆動 チラシ・メニュー・POPの作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-ai-chirashi-mojibake-json-html-pdf.html",
     "summary": "電子書籍『AI駆動 チラシ・メニュー・POPの作り方』の紹介。飾りの絵はAIに頼み、文字と値段は1つのファイルから正しい文字で載せ、チラシ・メニュー・POPを同じ値段で組む。曜日や電話番号の間違いを配る前に点検し、2027年4月の飲食料品の消費税の変更をまたいで刷りすぎない。食堂・美容室など5業種のひな形付き。画面の店はすべて架空。",
     "keywords": ["お店のチラシ", "AIチラシ", "POP", "メニュー作成", "消費税1%", "総額表示", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
