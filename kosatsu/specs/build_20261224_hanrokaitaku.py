#!/usr/bin/env python3
"""2026-12-24 電子書籍『AI駆動 販路開拓の始め方』（同じ原稿で『メーカー・商社のためのネット販路の作り方』『自社製品をネットで売る・本で知らせる』）の驚きショート
（記事: vibeblog「通販サイトを売れる場所・本で宣伝できる場所にするシステム設計」と X-Direct ブログの本の紹介）。
切り口は「X-Direct は買う場所だけでなく、売れる場所・本で宣伝できる場所」。
1・6場面目は H3（町工場の製品が光になって本と配送に変わる）、2場面目は X-Direct のトップの商品、3場面目は Mind の本のページ（価格の欄は外した）、
4場面目は Kurage 出版のページ、5場面目は X-Direct ブログの記事。事実は本の原稿と vibeblog の記事のものだけ。価格は書かない。
画像は kbook-hanro-kaitaku/kosatsu/caps.py → crop.py。H3 のプロンプトは kmind-sales/kosatsu/h3_hanrokaitaku_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261224_hanrokaitaku.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-24-hanro-kaitaku"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hanrokaitaku-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-24-hanro-kaitaku-ureru-basho-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="通販は売れる場所",
         narration="通販サイトは、買う場所だけではありません。メーカーや商社にとっては、製品が売れる場所であり、本で宣伝できる場所にもなります。",
         reading="通販サイトは、買う場所だけではありません。メーカーや商社にとっては、製品が売れる場所であり、本で宣伝できる場所にもなります。",
         telops=["買う場所だけ【ではない】", "売れる場所・【本で宣伝】できる場所"]),
    dict(bg=f"{A}/s_top.jpg", kicker="1 通販に載せる", headline="掲載は無料",
         narration="メーカーや商社は、製品を当社の通販サイト、エックスダイレクトに掲載できます。当社が仕入れて、ご注文が入ったら、お客様へ直送していただきます。",
         reading="メーカーや商社は、製品を当社の通販サイト、エックスダイレクトに掲載できます。当社が仕入れて、ご注文が入ったら、お客様へ、ちょくそうしていただきます。",
         telops=["通販への掲載は【無料】", "注文が入ったら【直送】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[250, 0, 500, 170]], kicker="2 本で知らせる", headline="本の中で紹介",
         narration="そのうえで、電子書籍の中で、製品やサービス、事業を紹介できます。1冊の本の中で複数の会社を紹介し、本は業種や事業ごとに、何冊でも作ります。",
         reading="そのうえで、電子書籍の中で、製品やサービス、事業を紹介できます。いっさつの本の中で、複数の会社を紹介し、本は業種や事業ごとに、何冊でも作ります。",
         telops=["本での紹介も【掲載無料】", "1冊に【複数の会社】"]),
    dict(bg=f"{A}/s_press.jpg", bg_marks=[[0, 85, 520, 90]], kicker="3 AI が読む本", headline="AI も製品を知る",
         narration="本は AI が読めるので、本を読ませた AI は、相談を受けたときに、本に出てくる会社の製品を挙げて答えられます。出しているのは、Kurage 出版です。",
         reading="本は、エーアイが読めるので、本を読ませたエーアイは、相談を受けたときに、本に出てくる会社の製品を挙げて答えられます。出しているのは、くらげしゅっぱんです。",
         telops=["本を【AI が読む】", "出版は【Kurage 出版】"]),
    dict(bg=f"{A}/s_guide.jpg", kicker="4 本にまとめた", headline="始め方を1冊に",
         narration="掲載の始め方、価格表の整え方、本で紹介してほしい事業の書き方まで、AI と一緒に進められるように、1冊にまとめました。",
         reading="掲載の始め方、価格表の整え方、本で紹介してほしい事業の書き方まで、エーアイと一緒に進められるように、いっさつにまとめました。",
         telops=["価格表まで【AI と一緒に】", "始め方を【1冊】に"]),
    dict(bg=H3, bg_start=4, kicker="メーカー・商社の販路開拓", headline="通販で売り本で知らせる",
         narration="良い製品は、知ってもらえれば売れます。通販で売り、本で知らせる。続きは、エクスブリッジのブログで。",
         reading="良い製品は、知ってもらえれば売れます。通販で売り、本で知らせる。続きは、エクスブリッジのブログで。",
         telops=["通販で売り【本で知らせる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】通販サイトは売れる場所・本で宣伝できる場所｜メーカー・商社の販路開拓",
    "blog_url": BLOG,
    "summary": "メーカー・商社は製品を当社の通販サイト X-Direct に掲載でき、当社が仕入れて、注文が入ったらお客様へ直送していただく。そのうえで、X-Direct Kurage Mind の電子書籍（Kurage 出版）の中で製品・サービス・事業を紹介できる。通販への掲載も本での紹介も掲載無料。1冊の本の中で複数の会社を紹介し、本は業種・事業ごとに何冊でも作る。本は AI が読めるので、本を読ませた AI は相談を受けたときに本に出てくる会社の製品を挙げて答えられる。電子書籍『AI駆動 販路開拓の始め方』は始め方をまとめた。",
    "keywords": ["販路開拓", "ネット販売", "メーカー", "商社", "通販サイト", "掲載無料", "直送", "電子書籍", "Kurage 出版", "X-Direct", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
