#!/usr/bin/env python3
"""2026-12-31 電子書籍『AI駆動 商品を伝えるマンガの作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社と数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_shouhin_manga_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-shouhin-manga-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shouhin-manga-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="商品を伝えるマンガ", headline="絵より先に、事実",
         narration="AIに商品の漫画を頼むと、やっていないサービスや、喜ぶお客様が、せりふに出てくることがあります。先に決めるのは、絵ではありません。",
         reading="エーアイに商品の漫画を頼むと、やっていないサービスや、喜ぶお客様が、せりふに出てくることがあります。先に決めるのは、絵ではありません。",
         telops=["やっていない【サービス】", "先に【決めること】がある"]),
    dict(bg=f"{A}/s_jijitsu.png", bg_marks=[], kicker="1 本当のことを書く", headline="1行に、1つ",
         narration="中身、大きさ、日持ち。本当のことを1行ずつ書き、1人の困りごとを1つ選びます。架空の例です。",
         reading="中身、大きさ、日持ち。本当のことを、いちぎょうずつ書き、ひとりの困りごとを、ひとつ選びます。架空の例です。",
         telops=["事実を【1行ずつ】", "困りごとは【1つ】"]),
    dict(bg=f"{A}/s_tomeru.png", bg_marks=[], kicker="2 せりふを見比べる", headline="無い数は、止める",
         narration="事実は30日なのに、せりふは60日。もっともらしいので、読むだけでは気づけません。プログラムで見比べて、止めます。",
         reading="事実は、さんじゅうにちなのに、せりふは、ろくじゅうにち。もっともらしいので、読むだけでは気づけません。プログラムで見比べて、止めます。",
         telops=["事実に【無い数】", "お客様の声に【見える言葉】"]),
    dict(bg=f"{A}/s_moji.png", bg_marks=[], kicker="3 絵に文字を描かせない", headline="1字、違っている",
         narration="試しに、AIに文字まで描かせました。机のはずが、別の字です。直すには、絵ごと作り直しになります。",
         reading="試しに、エーアイに文字まで描かせました。つくえのはずが、別の字です。直すには、絵ごと作り直しになります。",
         telops=["「机」が【別の字】", "直すと【絵ごと】変わる"]),
    dict(bg=f"{A}/s_kumu.png", bg_marks=[], kicker="4 文字は、あとから重ねる", headline="せりふだけ直せる",
         narration="AIには、人と場面だけを頼みます。吹き出しは、絵の上に重ねます。商品は、自社の写真を使います。",
         reading="エーアイには、人と場面だけを頼みます。吹き出しは、絵の上に重ねます。商品は、自社の写真を使います。",
         telops=["AIには【人と場面】", "商品は【自社の写真】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 商品を伝えるマンガの作り方", headline="下書きを公開中",
         narration="最後に声に出して読み、載せると決めるのは人です。続きは、エクスブリッジのブログで。",
         reading="最後に、声に出して読み、載せると決めるのは、人です。続きは、エクスブリッジのブログで。",
         telops=["決めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "商品の漫画は、絵より先に事実を書く｜電子書籍『AI駆動 商品を伝えるマンガの作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-ai-manga-4koma-moji-kasaneru.html",
     "summary": "電子書籍『AI駆動 商品を伝えるマンガの作り方』の紹介。商品の本当のことを1行ずつ書き、1人の困りごとを4コマにする。せりふは事実と見比べ、事実に無い数とお客様の声に見える言葉を止める。AIには人と場面だけを頼み、文字は絵の上に重ねる。商品は自社の写真を使い、載せると決めるのは人。画面の会社と数はすべて架空。",
     "keywords": ["4コマ漫画", "商品紹介", "販促", "生成AI", "画像生成", "台本", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
