#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 仕入れ販売の利益計算と在庫の決め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。数は架空のマグの例。本と製品の価格は書かない。利益が出ると約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_shiire_hanbai.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-shiire-hanbai-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shiire-hanbai-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="仕入れて売る前に", headline="何個まで買う？",
         narration="海外の工場の見積もりが、1個638円。2,480円で売れば、もうかりそうに見えます。",
         reading="海外の工場の見積もりが、いっこ、ろっぴゃくさんじゅうはちえん。にせんよんひゃくはちじゅうえんで売れば、もうかりそうに見えます。",
         telops=["見積もりは【638円】", "売る値段は【2,480円】"]),
    dict(bg=f"{A}/s_genka.png", bg_marks=[], kicker="1 着いたときの原価", headline="638円が1,004円に",
         narration="送料、関税、消費税、通関の費用を足すと、店に着いたときの原価は1,004円になりました。",
         reading="送料、関税、消費税、通関の費用を足すと、店に着いたときの原価は、せんよえんになりました。",
         telops=["【送料と税】を足す", "原価は【1,004円】"]),
    dict(bg=f"{A}/s_nokoru.png", bg_marks=[], kicker="2 1個の残り", headline="残るのは395円",
         narration="そこから手数料、お客様への送料、広告、返品を引くと、1個売って残るのは395円です。",
         reading="そこから、手数料、お客様への送料、広告、返品を引くと、いっこ売って残るのは、さんびゃくきゅうじゅうごえんです。",
         telops=["【手数料と返品】も引く", "残りは【395円】"]),
    dict(bg=f"{A}/s_warui.png", bg_marks=[], kicker="3 外れたとき", headline="赤字の額も見る",
         narration="300個買って、売れ行きが半分だったら赤字です。円安も重なると、4万8千円ほど減ります。",
         reading="さんびゃっこ買って、売れ行きが半分だったら、赤字です。円安も重なると、よんまんはっせんえんほど減ります。",
         telops=["【売れ行き半分】で赤字", "両方なら【−48,542円】"]),
    dict(bg=f"{A}/s_haba.png", bg_marks=[], kicker="4 買ってよい個数", headline="下と上がある",
         narration="計算すると、買ってよいのは183個から343個。少なすぎても赤字、多すぎると売り切れません。",
         reading="計算すると、買ってよいのは、ひゃくはちじゅうさんこから、さんびゃくよんじゅうさんこ。少なすぎても赤字、多すぎると、売り切れません。",
         telops=["【183〜343個】が合う", "【少なすぎ】ても赤字"]),
    dict(bg=H3, bg_start=4, kicker="『仕入れ販売の利益計算と在庫の決め方』", headline="注文の前に計算",
         narration="AIが質問し、計算はプログラム、決めるのは人。続きは、エクスブリッジのブログで。",
         reading="エーアイが質問し、計算はプログラム、決めるのは人。続きは、エクスブリッジのブログで。",
         telops=["決めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "仕入れは、何個まで買うかを先に決める｜電子書籍『AI駆動 仕入れ販売の利益計算と在庫の決め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-shiire-rieki-nanko-made-keisan.html",
     "summary": "電子書籍『AI駆動 仕入れ販売の利益計算と在庫の決め方 ― 着いたときの原価を出し、何個まで買うかを決めてから注文する』の紹介。1個638円の見積もりが、送料と税と通関の費用を足すと、着いたときに1,004円になる。手数料、送料、広告、返品を引いて1個の残りを出し、円安と売れ行きの落ち込みが起きたときの赤字を見て、買ってよい個数を下と上の両方で決める。数はすべて架空のマグの例で、利益を約束する本ではない。",
     "keywords": ["仕入れ", "輸入", "利益計算", "着荷原価", "在庫", "ネットショップ", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
