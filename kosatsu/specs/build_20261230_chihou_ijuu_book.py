#!/usr/bin/env python3
"""2026-12-30 電子書籍『地方移住と小さな事業の始め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の町・品・数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_chihou_ijuu_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-chihou-ijuu-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-chihou-ijuu-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="地方移住と小さな事業", headline="決める前に表を",
         narration="地方へ移って、自分の事業を始めたい。町を決める前に、表を1枚作ります。",
         reading="地方へ移って、自分の事業を始めたい。町を決める前に、表を、いちまい作ります。",
         telops=["町を【決める前】に", "表を【1枚】作る"]),
    dict(bg=f"{A}/s_hikaku.png", bg_marks=[], kicker="1 移住先を比べる", headline="点数は付けない",
         narration="候補の町を、同じ10の行で比べます。点数は付けません。まだ確かめていない行を数えます。町の名前は架空です。",
         reading="候補の町を、同じ、とおの行で比べます。点数は付けません。まだ確かめていない行を数えます。町の名前は架空です。",
         telops=["同じ【10の行】で比べる", "【まだの行】を数える"]),
    dict(bg=f"{A}/s_nokori.png", bg_marks=[], kicker="2 売り先ごとの残り", headline="同じ瓶でも違う",
         narration="750円の瓶でも、直売所では345円、卸では185円。通販で1個だけ送ると、200円足りなくなります。架空の例です。",
         reading="ななひゃくごじゅうえんの瓶でも、直売所では、さんびゃくよんじゅうごえん。卸では、ひゃくはちじゅうごえん。通販で、いっこだけ送ると、にひゃくえん足りなくなります。架空の例です。",
         telops=["売り先で【残る額が違う】", "1個で送ると【200円足りない】"]),
    dict(bg=f"{A}/s_setai.png", bg_marks=[], kicker="3 町の世帯で割る", headline="世帯の数が天井",
         narration="町の中で月に120個。1,900世帯の町なら、100世帯のうち6.3世帯が毎月買う数です。多すぎないか、自分で確かめられます。",
         reading="町の中で、月に、ひゃくにじっこ。せんきゅうひゃく世帯の町なら、ひゃく世帯のうち、ろくてんさん世帯が、毎月買う数です。多すぎないか、自分で確かめられます。",
         telops=["月120個を【世帯で割る】", "100世帯に【6.3世帯】"]),
    dict(bg=f"{A}/s_motsu.png", bg_marks=[], kicker="4 貯えのもつ月", headline="何か月もつか",
         narration="暮らしに足りない額と、貯えが何か月もつかを先に出します。分からない欄は埋めずに、確認と残します。",
         reading="暮らしに足りない額と、貯えが、なんかげつもつかを、先に出します。分からない欄は埋めずに、確認、と残します。",
         telops=["【もつ月】を先に出す", "空の欄は【確認】と残す"]),
    dict(bg=H3, bg_start=4, kicker="地方移住と小さな事業の始め方", headline="下書きを公開中",
         narration="支援制度は、申し込む順に並べます。続きは、エクスブリッジのブログで。",
         reading="支援制度は、申し込む順に並べます。続きは、エクスブリッジのブログで。",
         telops=["制度は【申し込む順】に", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "地方移住で起業する前に、町の世帯の数で割る｜電子書籍『地方移住と小さな事業の始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-chihou-ijuu-kigyou-setai-keisan-ai.html",
     "summary": "電子書籍『地方移住と小さな事業の始め方』の紹介。移住先を同じ10の行で比べて、まだ確かめていない行を数える。売り先ごとに1個の残りを出し、町の中で売る見込みを世帯の数で割る。暮らしに足りない額と貯えのもつ月を先に出し、支援制度は申し込む順に並べる。画面の町・品・数はすべて架空。",
     "keywords": ["地方移住", "起業", "特産品", "販路", "支援制度", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
