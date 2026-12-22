#!/usr/bin/env python3
"""2026-12-22 電子書籍『三崎優太と青汁王子』の驚きショート。
推測しない・判定しない・脱税事件は判決の報道の言葉どおり・家族/結婚/住まい/健康を言わない・人物の写真やロゴを使わない（kbook-misaki-yuta/STYLE.md）。
1・6場面目は H3（朝の机と青汁、窓の外の電動バイク。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_misaki.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-misaki"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-misaki-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="本人の言葉と報道で", headline="青汁王子とは",
         narration="青汁王子、三崎優太氏に何があったのか。本人の発信と報道だけで、確かめ直しました。",
         reading="あおじるおうじ、みさきゆうたしに、何があったのか。本人の発信と報道だけで、確かめ直しました。",
         telops=["【青汁王子】とは", "【本人の発信と報道】だけで"]),
    dict(bg=f"{A}/s_ayumi.jpg", bg_marks=[], kicker="2014年〜2019年", headline="通販から逮捕まで",
         narration="青汁の通販で年商130億円と報じられ、2018年に査察、2019年に逮捕。9月に懲役2年、執行猶予4年の判決を受けました。",
         reading="青汁の通販で、年商ひゃくさんじゅうおくえんと報じられ、にせんじゅうはちねんに査察、にせんじゅうきゅうねんに逮捕。くがつに、懲役にねん、執行猶予よねんの判決を受けました。",
         telops=["2018年に【査察】", "2019年に【判決】"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="出どころで違う", headline="数字が食い違う",
         narration="青汁の本数は、1億300万本と、1億3000万個。記事によって桁が違います。本では違ったまま並べました。",
         reading="青汁の本数は、いちおくさんびゃくまんぼんと、いちおくさんぜんまんこ。記事によって、けたが違います。本では、違ったまま並べました。",
         telops=["本数の【桁が違う】", "【違ったまま】並べる"]),
    dict(bg=f"{A}/s_jiken.jpg", bg_marks=[], kicker="脱税事件の書き方", headline="報道の言葉どおり",
         narration="判決書は読めていません。だから判決は報道の言葉のとおりに書き、確かめられないことは書いていません。",
         reading="判決書は、読めていません。だから判決は、報道の言葉のとおりに書き、確かめられないことは、書いていません。",
         telops=["判決は【報道の言葉】で", "【確かめられないこと】は書かない"]),
    dict(bg=f"{A}/s_iibun.jpg", bg_marks=[], kicker="REAL VALUE", headline="三人の言い分",
         narration="2026年、三崎氏はリアルバリューを離れると表明。三崎氏、溝口氏、堀江氏の言い分を、判定せずに並べました。",
         reading="にせんにじゅうろくねん、みさき氏は、リアルバリューを離れると表明。みさき氏、みぞぐち氏、ほりえ氏の言い分を、判定せずに並べました。",
         telops=["【リアルバリュー】を離れる", "言い分を【並べるだけ】"]),
    dict(bg=H3, bg_start=4, kicker="三崎優太と青汁王子", headline="歩みを1冊に",
         narration="青汁の通販から逮捕、YouTube、リアルバリューまで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="青汁の通販から逮捕、ユーチューブ、リアルバリューまで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【三崎優太と青汁王子】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】青汁王子の本数は記事で桁が違う｜三崎優太と青汁王子",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-aojiru-ouji-misaki-yuta-nani-ga-atta.html",
    "summary": "「青汁王子」こと三崎優太氏は、すっきりフルーツ青汁で年商130億円と報じられたあと、2018年に査察、2019年に逮捕され、懲役2年・執行猶予4年の判決を受けた。青汁の本数は記事によって「1億300万本」と「1億3000万個」で桁が違う。脱税事件は報道の言葉どおりに書き、REAL VALUE をめぐる3人の言い分は判定せずに並べた電子書籍『三崎優太と青汁王子』を1分で紹介するショート。",
    "keywords": ["青汁王子", "三崎優太", "脱税事件", "REAL VALUE", "リアルバリュー", "すっきりフルーツ青汁", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
