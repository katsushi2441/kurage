#!/usr/bin/env python3
"""2026-12-30 電子書籍『AI駆動 値上げと値付けの始め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の商品と数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_neage_nezuke_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-neage-nezuke-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-neage-nezuke-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="値上げと値付け", headline="いくら残るか",
         narration="仕入も送料も上がったのに、売る値段は昔のまま。まず、1つ売れていくら残るかを出します。",
         reading="仕入れも送料も上がったのに、売る値段は昔のまま。まず、ひとつ売れて、いくら残るかを出します。",
         telops=["売る値段は【昔のまま】", "1つ売れて【いくら残る】"]),
    dict(bg=f"{A}/s_tawashi.png", bg_marks=[], kicker="1 1品だけ調べる", headline="売れるほど減る",
         narration="たとえば880円のたわし。仕入は460円でも、送料と箱代と手数料を足すと、1つ売れるたびに25円減っていました。架空の例です。",
         reading="たとえば、はっぴゃくはちじゅうえんのたわし。仕入れは、よんひゃくろくじゅうえんでも、送料と、箱代と、手数料を足すと、ひとつ売れるたびに、にじゅうごえん、減っていました。架空の例です。",
         telops=["仕入だけ見ると【残りそう】", "送料を足すと【25円減る】"]),
    dict(bg=f"{A}/s_kagen.png", bg_marks=[], kicker="2 下限を出す", headline="掛けずに割る",
         narration="20%残したいからと1.2を掛けると、残りは12.7%。手数料と残したい分で割ると、下限の値段が出ます。",
         reading="にじゅっパーセント残したいからと、いってんにを掛けると、残りは、じゅうにてんななパーセント。手数料と、残したい分で割ると、下限の値段が出ます。",
         telops=["1.2を掛けると【12.7%】", "割ると【下限の値段】"]),
    dict(bg=f"{A}/s_nanko.png", bg_marks=[], kicker="3 減ってよい数", headline="何個で同じか",
         narration="値上げで買う人が減ることもあります。何個売れれば今と同じ額が残るか、先に出しておきます。下回ったら、考え直します。",
         reading="値上げで、買う人が減ることもあります。なんこ売れれば、今と同じ額が残るか、先に出しておきます。したまわったら、考え直します。",
         telops=["【何個で今と同じか】を先に", "下回ったら【考え直す】"]),
    dict(bg=f"{A}/s_an.png", bg_marks=[], kicker="4 価格表が多いとき", headline="AIは案まで",
         narration="品が何百もあるときは、価格表といまの売価を突き合わせます。AIが出すのは案まで。値段を決めるのは、人です。",
         reading="品が何百もあるときは、価格表と、いまの売価を突き合わせます。エーアイが出すのは、案まで。値段を決めるのは、人です。",
         telops=["価格表と【いまの売価】を比べる", "決めるのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 値上げと値付けの始め方", headline="下書きを公開中",
         narration="決めたら、お客様に伝えてから変えます。続きは、エクスブリッジのブログで。",
         reading="決めたら、お客様に伝えてから、変えます。続きは、エクスブリッジのブログで。",
         telops=["【伝えてから】変える", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "値上げの計算は1.2を掛けても20%残らない｜電子書籍『AI駆動 値上げと値付けの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-neage-nezuke-kagen-keisan-ai.html",
     "summary": "電子書籍『AI駆動 値上げと値付けの始め方』の紹介。仕入・送料・箱と手間・手数料を入れて1つ売れて残る額を出し、下限の値段を割り算で決める。何個売れれば今と同じ額が残るかを先に出し、お客様に伝えてから変える。価格表が多い会社では、AIは値付けの案まで、決めるのは人。画面の商品と数はすべて架空。",
     "keywords": ["値上げ", "値付け", "利益率", "原価計算", "価格表", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
