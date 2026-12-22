#!/usr/bin/env python3
"""2026-12-22 電子書籍『ひろゆきと2ちゃんねる』の驚きショート。
推測しない・判定しない・判決は判決文の言葉どおり・賠償金の総額を言わない（確かめられない）・家族/住まい/健康を言わない・人物の写真やロゴを使わない（kbook-hiroyuki-2ch/STYLE.md）。
1・6場面目は H3（夜の机と古いモニター、サーバー、判決文の束。人は出さない）、2〜5場面目は vibeblog の記事の画面。価格は言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_hiroyuki.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-hiroyuki"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hiroyuki-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="判決文と報道で", headline="ひろゆき氏と2ちゃんねる",
         narration="2ちゃんねるを作った、ひろゆき氏。書き込みをめぐる裁判と賠償金を、判決文と報道だけで確かめ直しました。",
         reading="にちゃんねるを作った、ひろゆき氏。書き込みをめぐる裁判と賠償金を、判決文と報道だけで、確かめ直しました。",
         telops=["【2ちゃんねる】の裁判", "【判決文と報道】だけで"]),
    dict(bg=f"{A}/s_hanketsu.jpg", bg_marks=[], kicker="2002年の判決", headline="知ったら消す義務",
         narration="2002年の東京地裁の判決。書き込みは1日約80万件。すべてを見張るのは無理でも、知ったら直ちに削除する義務がある、と示しました。",
         reading="にせんにねんの、東京地裁の判決。書き込みは、いちにち、やく、はちじゅうまんけん。すべてを見張るのは無理でも、知ったら直ちに削除する義務がある、と示しました。",
         telops=["1日【約80万件】", "知ったら【直ちに削除】"]),
    dict(bg=f"{A}/s_jikou.jpg", bg_marks=[], kicker="本人の説明", headline="時効と番組の発言",
         narration="2017年、本人は番組で、10年たつと時効だからと語りました。のちのネット番組では、判決で払えと言われたものは払う、と述べています。",
         reading="にせんじゅうななねん、本人は番組で、じゅうねんたつと時効だから、と語りました。のちのネット番組では、判決で払えと言われたものは払う、と述べています。",
         telops=["【10年たつと時効】", "のちに【払う】と述べる"]),
    dict(bg=f"{A}/s_30oku.jpg", bg_marks=[], kicker="金額の書き方", headline="30億円とは書かない",
         narration="賠償金の件数と総額は、確かめられませんでした。30億という数字は、本人が、と思うんですけど、と添えた言葉です。本には金額として書いていません。",
         reading="賠償金の件数と総額は、確かめられませんでした。さんじゅうおく、という数字は、本人が、と思うんですけど、と添えた言葉です。本には、金額として書いていません。",
         telops=["総額は【確かめられない】", "本人の【言葉として】だけ"]),
    dict(bg=f"{A}/s_arasoi.jpg", bg_marks=[], kicker="2ちゃんねるはだれのものか", headline="判決が分かれた",
         narration="運営をめぐる争いでは、東京地裁と知財高裁で、だれが運営していたかの判断が分かれました。本では双方の言い分を、判定せずに並べています。",
         reading="運営をめぐる争いでは、東京地裁と、ちざいこうさいで、だれが運営していたかの判断が分かれました。本では、双方の言い分を、判定せずに並べています。",
         telops=["地裁と高裁で【分かれた】", "言い分を【並べるだけ】"]),
    dict(bg=H3, bg_start=4, kicker="ひろゆきと2ちゃんねる", headline="裁判の記録を1冊に",
         narration="開設から、5ちゃんねる、2023年の判決まで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="開設から、ごちゃんねる、にせんにじゅうさんねんの判決まで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【ひろゆきと2ちゃんねる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】掲示板の書き込みは1日80万件｜ひろゆきと2ちゃんねる",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-hiroyuki-baishoukin-jikou-2ch-saiban.html",
    "summary": "2ちゃんねるを開設した西村博之氏（ひろゆき氏）は、2002年の東京地裁の判決で、1日約80万件の書き込みがある掲示板の管理人に、名誉を毀損する発言を知ったら直ちに削除する義務があると言い渡された。本人は2017年に番組で「10年たつと時効だから」と語り、のちに払うと述べた。賠償金の総額は確かめられず、運営をめぐる争いは地裁と知財高裁で判断が分かれた。判決文と報道だけでたどった電子書籍『ひろゆきと2ちゃんねる』を1分で紹介するショート。",
    "keywords": ["ひろゆき", "西村博之", "2ちゃんねる", "賠償金", "時効", "判決", "5ちゃんねる", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
