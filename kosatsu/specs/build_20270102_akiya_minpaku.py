#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 空き家を民泊にする前の計算と準備』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。家と金額は架空。もうかる・届出が通るとは言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_akiya_minpaku.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-akiya-minpaku-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-akiya-minpaku-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="空き家を民泊に、と考えたら", headline="直す前に計算",
         narration="空き家を民泊に。工事の見積もりを頼む前に、1年に何日泊められるかを、数えましたか。",
         reading="あきやを、みんぱくに。工事の見積もりを頼む前に、いちねんに、なんにち泊められるかを、数えましたか。",
         telops=["見積もりの前に", "【何日泊められる】か"]),
    dict(bg=f"{A}/s_yoru.png", bg_marks=[], kicker="1 条例で夜が減る", headline="夜を数える",
         narration="平日に泊められない町があります。月曜から木曜の夜を引くと157日。お盆と雪の休みも引くと、136日です。",
         reading="平日に泊められない町があります。月曜から木曜の夜を引くと、ひゃくごじゅうななにち。お盆と、雪の休みも引くと、ひゃくさんじゅうろくにちです。",
         telops=["【平日】がだめな町も", "休みも引いて【136日】"]),
    dict(bg=f"{A}/s_180.png", bg_marks=[], kicker="2 180日の数え方", headline="泊めた日を足す",
         narration="届出の民泊は年180日まで。数えるのは、実際に泊めた日です。よく埋まる家は、冬の前に使い切ります。",
         reading="届出の、みんぱくは、ねん、ひゃくはちじゅうにちまで。数えるのは、実際に泊めた日です。よく埋まる家は、冬の前に使い切ります。",
         telops=["【180日】は泊めた日", "【12月】で使い切る家も"]),
    dict(bg=f"{A}/s_kuraberu.png", bg_marks=[], kicker="3 少ない年から見る", headline="2つの道で計算",
         narration="届出と簡易宿所。架空の家で計算すると、届出はふつうの年でも赤字。簡易宿所も、少ない年は赤字でした。",
         reading="届出と、かんいしゅくしょ。架空の家で計算すると、届出は、ふつうの年でも赤字。かんいしゅくしょも、少ない年は、赤字でした。",
         telops=["【少ない年】から見る", "届出は【ふつうでも赤字】"]),
    dict(bg=f"{A}/s_sakaime.png", bg_marks=[], kicker="4 赤字になる境目", headline="あと何日で0円か",
         narration="赤字でなくなる日数は、どちらも約66日。でも届出は、泊められる夜の半分近くを埋めないと届きません。",
         reading="赤字でなくなる日数は、どちらも、やく、ろくじゅうろくにち。でも、届出は、泊められる夜の、半分近くを埋めないと、届きません。",
         telops=["境目は【約66日】", "届出は夜の【49%】"]),
    dict(bg=H3, bg_start=4, kicker="『空き家を民泊にする前の計算と準備』", headline="決めるのは家族",
         narration="役所に聞くことも1枚にして、続けるか、やめるかを決める本です。続きは、エクスブリッジのブログで。",
         reading="役所に聞くことも、いちまいにして、続けるか、やめるかを決める本です。続きは、エクスブリッジのブログで。",
         telops=["【役所に聞くこと】も1枚に", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "空き家の民泊、直す前に計算する｜180日は泊めた日を数える",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-akiya-minpaku-180nichi-keisan.html",
     "summary": "電子書籍『AI駆動 空き家を民泊にする前の計算と準備 ― 泊まれる日数と費用を先に出し、続けるか、やめるかを決める』の紹介。条例で泊められない夜を引き、年180日の上限を泊めた日で数え、届出と簡易宿所の2つの道で、少ない年の残りと赤字になる境目の日数を計算する（家と金額は架空）。届出や許可が通るかは窓口が決める。収益を約束する本ではない。",
     "keywords": ["空き家", "民泊", "住宅宿泊事業", "簡易宿所", "180日", "条例", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
