#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 受託・フリーランスの仕事の進め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。会社と仕事は架空。
仕事や収入が増えると約束しない。契約書の代わりと言わない。法律の判断をしない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_jutaku_shigoto.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-jutaku-shigoto-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jutaku-shigoto-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="受託・フリーランスの仕事", headline="ついでに、これも",
         narration="ついでに、これもお願いできますか。断りにくいのは、約束の中か外かを言える物が無いからです。",
         reading="ついでに、これもお願いできますか。断りにくいのは、約束のなかか、そとかを、言える物が無いからです。",
         telops=["【ついでに】、これも", "約束の【中か外か】"]),
    dict(bg=f"{A}/s_maku.png", bg_marks=[], kicker="1 始める前に", headline="作らない物を書く",
         narration="始める前に、仕事を1枚に書きます。作る物だけでなく、作らない物と、直しの回数まで。相手に確かめてもらいます。",
         reading="始める前に、仕事をいちまいに書きます。作る物だけでなく、作らない物と、直しの回数まで。相手に、確かめてもらいます。",
         telops=["【作らない物】も書く", "相手に【確かめてもらう】"]),
    dict(bg=f"{A}/s_hi.png", bg_marks=[], kicker="2 追加を頼まれたら", headline="渡す日を見せる",
         narration="動画も入れたいと言われたら、受けた場合の渡す日を見せます。1日延びますが、どうしますか。返事をもらってから始めます。",
         reading="動画も入れたいと言われたら、受けた場合の、渡す日を見せます。いちにち延びますが、どうしますか。返事をもらってから、始めます。",
         telops=["受けた場合の【渡す日】", "【返事】をもらってから"]),
    dict(bg=f"{A}/s_matsu.png", bg_marks=[], kicker="3 渡す日が延びた理由", headline="待った日も数える",
         narration="写真や返事を待った日も数えます。この例では、待ったのが6日、追加が2日。延びた理由を、落ち着いて説明できます。",
         reading="写真や返事を、待った日も数えます。この例では、待ったのがむいか、追加がふつか。延びた理由を、落ち着いて説明できます。",
         telops=["待ったのが【6日】", "追加が【2日】"]),
    dict(bg=f"{A}/s_furi.png", bg_marks=[], kicker="4 渡したあとに", headline="時間を比べる",
         narration="渡したら、見積もりと使った時間を比べます。分かったことは、次の仕事の1枚に書き足しておきます。",
         reading="渡したら、見積もりと、使った時間を比べます。分かったことは、次の仕事のいちまいに、書き足しておきます。",
         telops=["【見積もり】と比べる", "【次の1枚】に書き足す"]),
    dict(bg=H3, bg_start=4, kicker="『受託・フリーランスの仕事の進め方』", headline="AIと1枚を作る本",
         narration="AIに読ませて、受けた仕事を1枚にまとめる電子書籍です。続きは、エクスブリッジのブログで。",
         reading="エーアイに読ませて、受けた仕事を、いちまいにまとめる、電子書籍です。続きは、エクスブリッジのブログで。",
         telops=["【AI】と1枚を作る", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "追加の依頼は、渡す日を見せて返事をもらう｜電子書籍『AI駆動 受託・フリーランスの仕事の進め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-jutaku-tsuika-irai-watasu-hi-keisan.html",
     "summary": "電子書籍『AI駆動 受託・フリーランスの仕事の進め方 ― 作らない物まで1枚に書き、追加の依頼は渡す日を見せて返事をもらう』の紹介。作る物、作らない物、直しの回数、渡す物、相手がやることを1枚に書き、始める前に相手に確かめてもらう。途中の頼まれごとは範囲の中と外に分け、受けた場合の渡す日を見せて返事をもらう。相手を待った日も数え、渡したあとに見積もりと使った時間を比べる。会社と仕事は架空。契約書の代わりにはならず、法律の判断もしない。",
     "keywords": ["受託", "フリーランス", "追加の依頼", "仕事の範囲", "納期", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
