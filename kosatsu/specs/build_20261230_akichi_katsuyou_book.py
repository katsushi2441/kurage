#!/usr/bin/env python3
"""2026-12-30 電子書籍『地方の空き地を低予算で活かす小さな事業の事例集』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の金額はすべて架空の例。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_akichi_katsuyou_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-akichi-katsuyou-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-akichi-katsuyou-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="地方の空き地の活用", headline="同じ式で比べる",
         narration="引き継いだ土地が、空いたまま。無人販売所、コンテナの店、キャンプ。型の違う使い方を、同じ式で比べます。",
         reading="引き継いだ土地が、あいたまま。無人販売所、コンテナの店、キャンプ。型の違う使い方を、同じ式で比べます。",
         telops=["土地が【空いたまま】", "使い方を【同じ式で比べる】"]),
    dict(bg=f"{A}/s_nanimo.png", bg_marks=[], kicker="1 何もしない場合", headline="毎年出ていく額",
         narration="空き地は、何もしなくてもお金が出ていきます。税が3万8千円、草刈りが3万円なら、1年で6万8千円。架空の例です。これを基準にします。",
         reading="あきちは、何もしなくても、お金が出ていきます。税が、さんまんはっせんえん、草刈りが、さんまんえんなら、いちねんで、ろくまんはっせんえん。架空の例です。これを基準にします。",
         telops=["何もしなくても【出ていく】", "これが【基準】"]),
    dict(bg=f"{A}/s_mise.png", bg_marks=[], kicker="2 時間で割る", headline="1時間243円",
         narration="コンテナで自分の店を開くと、年に35万円残る例。でも月に120時間立つので、1時間あたり243円。貸す案は月3時間でした。架空の例です。",
         reading="コンテナで自分の店を開くと、年に、さんじゅうごまんえん残る例。でも、月に、ひゃくにじゅう時間立つので、いちじかんあたり、にひゃくよんじゅうさんえん。貸す案は、月さんじかんでした。架空の例です。",
         telops=["年に【35万円】残っても", "1時間【243円】"]),
    dict(bg=f"{A}/s_camp.png", bg_marks=[], kicker="3 数を1つ変える", headline="1組で変わる",
         narration="土日だけのキャンプの区画。1日2組なら年に4万4千円の赤字、3組なら12万8千円の黒字。1組の差で、答えが変わります。架空の例です。",
         reading="土日だけの、キャンプの区画。いちにち、ふたくみなら、年に、よんまんよんせんえんの赤字。さんくみなら、じゅうにまんはっせんえんの黒字。ひとくみの差で、答えが変わります。架空の例です。",
         telops=["2組なら【赤字】", "3組なら【黒字】"]),
    dict(bg=f"{A}/s_an.png", bg_marks=[], kicker="4 表を家族と見る", headline="AIは案まで",
         narration="表はシステムに入れて、家族とスマホで見ます。AIが出すのは、直す案まで。表を変えるのも、決めるのも、持ち主です。",
         reading="表は、システムに入れて、家族とスマホで見ます。エーアイが出すのは、直す案まで。表を変えるのも、決めるのも、持ち主です。",
         telops=["AIは【直す案】まで", "決めるのは【持ち主】"]),
    dict(bg=H3, bg_start=4, kicker="空き地を活かす小さな事業の事例集", headline="下書きを公開中",
         narration="案を考える前に、役所で聞くことも並べました。続きは、エクスブリッジのブログで。",
         reading="案を考える前に、役所で聞くことも、並べました。続きは、エクスブリッジのブログで。",
         telops=["先に【役所で聞く】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "空き地の活用は同じ式で比べる｜電子書籍『地方の空き地を低予算で活かす小さな事業の事例集』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-akichi-katsuyou-hikaku-keisan-ai.html",
     "summary": "電子書籍『地方の空き地を低予算で活かす小さな事業の事例集』の紹介。無人販売所、コンテナ店舗、キャンプ、貸し農園などの使い方を同じ欄に入れ、年の差し引き、回収の年数、1時間あたり、何もしないときとの差を同じ式で出す。表はシステムに入れて家族と見て、AIは直す案まで、決めるのは持ち主。画面の金額はすべて架空の例。",
     "keywords": ["空き地活用", "無人販売所", "コンテナ店舗", "キャンプ", "貸し農園", "収支", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
