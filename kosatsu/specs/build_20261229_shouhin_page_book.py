#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 商品紹介ページの作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・商品は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_shouhin_page_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-shouhin-page-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shouhin-page-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="商品紹介ページを自社で", headline="会えない人に伝える",
         narration="会って話せば、買ってもらえる。でもホームページでは伝わらない。そんな商品のための、1枚のページを作ります。",
         reading="会って話せば、買ってもらえる。でも、ホームページでは伝わらない。そんな商品のための、いちまいのページを作ります。",
         telops=["会って話せば【買ってもらえる】", "商品1つに【1枚のページ】"]),
    dict(bg=f"{A}/s_uso.png", bg_marks=[], kicker="1 困りごと", headline="AIが実績を足す",
         narration="AIに丸ごと頼むと、言った覚えのない実績や、いない人のお客様の声が、入ることがあります。きれいでも、これは出せません。",
         reading="エーアイに丸ごと頼むと、言った覚えのない実績や、いない人の、お客様の声が、入ることがあります。きれいでも、これは出せません。",
         telops=["【言っていない実績】が入る", "きれいでも【出せない】"]),
    dict(bg=f"{A}/s_hitori.png", bg_marks=[], kicker="2 決める", headline="買った1人に聞く",
         narration="最近買ってくれた1人に、決めた理由を聞きます。返ってきた言葉が、ページの一番上の一言になります。",
         reading="最近買ってくれたひとりに、決めた理由を聞きます。返ってきた言葉が、ページの一番上の、ひとことになります。",
         telops=["【決めた理由】を聞く", "答えが【一番上の一言】に"]),
    dict(bg=f"{A}/s_san.png", bg_marks=[], kicker="3 組む", headline="ボタンは1つだけ",
         narration="商品は1つ、してほしいことも1つ。通販、見積、電話など、5つのひな形から選んで、スマホで読めるページに組みます。",
         reading="商品はひとつ、してほしいこともひとつ。通販、見積もり、電話など、いつつのひながたから選んで、スマホで読めるページに組みます。",
         telops=["商品も【ボタンも1つ】", "【5つのひな形】から選ぶ"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="4 点検する", headline="出す前に見つける",
         narration="返品の書き忘れ、過ぎた締め切り、許しをもらっていないお客様の声。公開の前に知らせます。最後に決めるのは、人です。",
         reading="返品の書き忘れ、過ぎた締め切り、許しをもらっていない、お客様の声。公開の前に知らせます。最後に決めるのは、人です。",
         telops=["【返品の書き忘れ】を知らせる", "最後に決めるのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 商品紹介ページの作り方", headline="下書きを公開中",
         narration="公開したあとは、2週間に1つだけ直します。続きは、エクスブリッジのブログで。",
         reading="公開したあとは、にしゅうかんに、ひとつだけ直します。続きは、エクスブリッジのブログで。",
         telops=["直すのは【2週間に1つ】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIで作るLPに言っていない実績を入れない｜電子書籍『AI駆動 商品紹介ページの作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-ai-lp-tsukurikata-uso-tenken.html",
     "summary": "電子書籍『AI駆動 商品紹介ページの作り方』の紹介。AIにLPを丸ごと頼むと、言っていない実績やお客様の声が入ることがある。最近買った1人に決めた理由を聞き、1つの商品を1枚のページに組み、返品の書き忘れや過ぎた締め切りを公開の前に点検する。通販・見積・予約・電話などのひな形付き。画面の会社と商品はすべて架空。",
     "keywords": ["LP", "商品紹介ページ", "ランディングページ", "AI", "ホームページ", "通販", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
