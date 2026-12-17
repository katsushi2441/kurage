#!/usr/bin/env python3
"""2026-12-18 本『Brain でコンテンツ販売を始める前に読む本』の驚きショート（記事: vibeblog 2026-12-18-brain-hanbai-book-mind-de-han-wo-kasaneru と
X-Direct ブログ guide_brainhanbai_20261218）。Brain を悪く言わない。売上の額・件数は言わない。事実は本の原稿（第2章・第15章）と Mind の公開ページだけ。
1・6場面目は H3（夜の机で原稿に赤ペン）、2〜5場面目は Mind の本のページ。画像は kurage/kosatsu/crop_20261218_brainhanbai.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261218_brainhanbai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-18-brainhanbai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-brainhanbai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-18-brain-hanbai-book-mind-de-han-wo-kasaneru.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="最初の1本は否認",
         narration="当社がブレインに出した最初の記事は、審査で否認されました。八百字ほどの、製品の紹介だけの記事だったからです。",
         reading="当社がブレインに出した最初の記事は、審査で否認されました。八百字ほどの、製品の紹介だけの記事だったからです。",
         telops=["最初の記事は【審査で否認】", "800字の【製品紹介】だった"]),
    dict(bg=f"{A}/s_faq.jpg", bg_marks=[], kicker="1 書き直す", headline="宣伝は脇役",
         narration="二千字を超えるノウハウの記事に書き直し、自社の紹介は七つのうち一つにとどめて、審査を通りました。",
         reading="二千字を超えるノウハウの記事に書き直し、自社の紹介は七つのうち一つにとどめて、審査を通りました。",
         telops=["【2,000字超】に書き直す", "宣伝は【7つのうち1つ】"]),
    dict(bg=f"{A}/s_fee.jpg", bg_marks=[], kicker="2 お金の流れ", headline="手数料12%",
         narration="販売者用利用規約では、利用料金は売買代金の十二パーセント。紹介で売れれば、紹介報酬も引かれます。",
         reading="販売者用利用規約では、利用料金は売買代金の十二パーセント。紹介で売れれば、紹介報酬も引かれます。",
         telops=["利用料金は【売買代金の12%】", "紹介なら【紹介報酬も】引かれる"]),
    dict(bg=f"{A}/s_toc.jpg", bg_marks=[], kicker="3 情報商材と見られない", headline="5つをそろえる",
         narration="返品の条件、目次、数字の出どころ、買ったあとの誘い、書いた人。買う人が確かめることを、先にそろえます。",
         reading="返品の条件、目次、数字の出どころ、買ったあとの誘い、書いた人。買う人が確かめることを、先にそろえます。",
         telops=["買う人が確かめる【5つ】", "【先にそろえて】から出す"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="4 AIで点検", headline="AIと点検",
         narration="この本は、自分のエーアイにつなげます。エーアイが本を読み、出す前の記事を、本の点検の項目で確かめます。",
         reading="この本は、自分のエーアイにつなげます。エーアイが本を読み、出す前の記事を、本の点検の項目で確かめます。",
         telops=["本を【自分のAIにつなぐ】", "出す前に【AIと点検】"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct Kurage Mind", headline="売る前に読む",
         narration="ブレインでコンテンツ販売を始める前に読む本。続きは、エクスブリッジのブログで。",
         reading="ブレインでコンテンツ販売を始める前に読む本。続きは、エクスブリッジのブログで。",
         telops=["【Brain】で売る前に", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】Brainのコンテンツ販売｜最初の記事は審査で否認。手数料12%と、情報商材と見られない書き方",
    "blog_url": BLOG,
    "summary": "当社が Brain に出した最初の記事は、800字ほどの製品紹介で審査に否認されました。2,000字を超えるノウハウに書き直して通ったこと、販売者用利用規約の利用料金12%、買う人が確かめる5つを先にそろえること、本を AI（MCP）に読ませて出す前の記事を点検できることを1分で紹介するショート。",
    "keywords": ["Brain コンテンツ販売", "Brain 始め方", "Brain 手数料", "情報商材", "電子書籍", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
