#!/usr/bin/env python3
"""2026-12-30 電子書籍『寒冷地のキッチンカー経営』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。店と金額は架空。気温と雪は気象庁の平年値（1991〜2020年）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_kitchencar_kanreichi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-kitchencar-kanreichi-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kitchencar-kanreichi-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="寒冷地のキッチンカー", headline="冬は出るか休むか",
         narration="雪の降る地域のキッチンカーは、冬に出るか休むかで迷います。月ごとに、数で比べます。",
         reading="雪の降る地域のキッチンカーは、冬に出るか、休むかで迷います。月ごとに、かずで比べます。",
         telops=["冬に【出るか休むか】", "月ごとに【数で比べる】"]),
    dict(bg=f"{A}/s_kion.png", bg_marks=[], kicker="1 自分の地域を見る", headline="寒さと雪は別",
         narration="気象庁の平年値では、帯広は旭川より冷えるのに、雪は半分より少ない。寒い所は水とガス、雪の多い所は道と場所が先に困ります。",
         reading="気象庁の平年値では、おびひろは、あさひかわより冷えるのに、雪は半分より少ない。寒いところは、水とガス。雪の多いところは、道と場所が、先に困ります。",
         telops=["帯広は【冷えるが雪は少ない】", "寒さと雪で【対策が変わる】"]),
    dict(bg=f"{A}/s_ichigatsu.png", bg_marks=[], kicker="2 営業と休業を比べる", headline="残る額を並べる",
         narration="架空の店の1月。6日出て残るのは35,200円。休めば75,000円。休んでも出ていくお金は、比べるときに外します。",
         reading="架空の店の、いちがつ。むいか出て、残るのは、さんまんごせんにひゃくえん。休めば、ななまんごせんえん。休んでも出ていくお金は、比べるときに外します。",
         telops=["営業して残る【35,200円】", "休んで残る【75,000円】"]),
    dict(bg=f"{A}/s_onaji.png", bg_marks=[], kicker="3 同じになる売上", headline="1日いくらで同じ",
         narration="1日いくら売れれば、休むのと同じか。1月は36,061円、2月は31,750円。2月の雪の催しは出て、1月は休む、と決められます。",
         reading="いちにち、いくら売れれば、休むのと同じか。いちがつは、さんまんろくせんろくじゅういちえん。にがつは、さんまんせんななひゃくごじゅうえん。にがつの雪のもよおしは出て、いちがつは休む、と決められます。",
         telops=["1月は【36,061円】で同じ", "【2月は出る】1月は休む"]),
    dict(bg=f"{A}/s_temoto.png", bg_marks=[], kicker="4 夏の稼ぎを冬に回す", headline="冬に要る蓄え",
         narration="営業しても休んでも、冬は手元のお金が減ります。架空の店では、10月から3月までに986,800円。冬に入る前に要る蓄えの目安です。",
         reading="営業しても、休んでも、冬は、手元のお金が減ります。架空の店では、じゅうがつからさんがつまでに、きゅうじゅうはちまんろくせんはっぴゃくえん。冬に入る前にいる、たくわえの目安です。",
         telops=["冬は【どちらでも減る】", "要る蓄えは【986,800円】"]),
    dict(bg=H3, bg_start=4, kicker="寒冷地のキッチンカー経営", headline="下書きを公開中",
         narration="水やガスの冬の備えと、休みの知らせ方も書きました。続きは、エクスブリッジのブログで。",
         reading="水やガスの冬の備えと、休みの知らせかたも書きました。続きは、エクスブリッジのブログで。",
         telops=["【冬じたく】の点検表つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "冬のキッチンカーは1日いくら売れれば休むのと同じか｜電子書籍『寒冷地のキッチンカー経営』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-kitchencar-fuyu-eigyou-kyuugyou-keisan-ai.html",
     "summary": "電子書籍『寒冷地のキッチンカー経営』の紹介。雪の降る地域のキッチンカーの1年を月の表にし、営業して残る額と休んで残る額を月ごとに比べ、休むのと同じになる1日の売上と、冬に入る前に要る蓄えの目安を出す。気温と雪は気象庁の平年値。店と金額はすべて架空。",
     "keywords": ["キッチンカー", "寒冷地", "冬季休業", "閑散期", "資金繰り", "北海道", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
