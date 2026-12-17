#!/usr/bin/env python3
"""2026-12-17 電子書籍『カブアンドの株は、いくらになるのか』の驚きショート（記事: vibeblog の kabuand-kabunushi-hangen の記事）。
1・6場面目は H3（夜の台所の机に、付箋の付いた書類と電卓。人・手・画面の文字は写さない）、2〜4場面目は
目論見書（12月16日訂正反映・公式 PDF）の沿革・自己株式の取得の表・自己株式等の表、5場面目は Mind の本のページ（価格の欄は外す）。
数字は kbook-kabuand/materials/prospectus5_20261216.txt で確かめたものだけ。株価を予想しない。人や会社を貶める言葉を使わない。本の価格は書かない。
画像は kbook-kabuand/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_kabuand.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-kabuand"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kabuand-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-kabuand-kabunushi-hangen-506019.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="株主が約半分に",
         narration="カブアンドの株主が、12月16日に約半分に。103万人から50万6千人へ。この数字は、会社の目論見書に書いてあります。",
         reading="カブアンドの株主が、じゅうにがつじゅうろくにちに、約半分に。ひゃくさんまんにんから、ごじゅうまんろくせんにんへ。この数字は、会社の目論見書に書いてあります。",
         telops=["103万人 → 【50万6千人】", "出どころは【目論見書】"]),
    dict(bg=f"{A}/s_engaku.jpg", bg_marks=[[228, 208, 390, 28]], kicker="1 目論見書の沿革", headline="529,886名減少",
         narration="口座とIDを連携しなかった株主から株を取得し、52万9,886名減った、と沿革にあります。",
         reading="口座とアイディーを連携しなかった株主から株を取得し、ごじゅうにまんきゅうせんはっぴゃくはちじゅうろくめい減った、と沿革にあります。",
         telops=["【529,886名】減少", "残りは【506,019名】"]),
    dict(bg=f"{A}/s_shutoku.jpg", bg_marks=[[455, 225, 370, 32]], kicker="2 取得した株", headline="1人平均574円",
         narration="取得の総額は約3億400万円。1人あたり平均で約574円です。",
         reading="取得の総額は、約さんおくよんひゃくまんえん。ひとりあたり平均で、約ごひゃくななじゅうよえんです。",
         telops=["総額【304,069,884円】", "1人平均【約574円】"]),
    dict(bg=f"{A}/s_jiko.jpg", bg_marks=[[810, 180, 75, 45]], kicker="3 株の数で見ると", headline="株では1.69%",
         narration="でも株の数では、全体の1.69%。人数は半分でも、手放された株はわずかでした。",
         reading="でも、株の数では、全体の、いってんろくきゅうパーセント。人数は半分でも、手放された株は、わずかでした。",
         telops=["人数は【約半分】", "株の数では【1.69%】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 自分の株数で", headline="計算の式を見せる",
         narration="ブログ12本を最新の目論見書で確かめ直し、本にしました。株価は予想せず、計算の式を見せます。",
         reading="ブログじゅうにほんを、最新の目論見書で確かめ直し、本にしました。株価は予想せず、計算の式を見せます。",
         telops=["ブログ12本を【1冊に】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="カブアンドの株は、いくらになるのか", headline="原文で確かめる",
         narration="12月22日には株式併合があります。続きは、エクスブリッジのブログで。",
         reading="じゅうにがつにじゅうににちには、株式併合があります。続きは、エクスブリッジのブログで。",
         telops=["12月22日は【株式併合】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】カブアンドの株主が約半分に｜目論見書に「529,886名減少」",
    "blog_url": BLOG,
    "summary": "カブアンドの株主数は2026年12月16日に1,035,905名から529,886名減って506,019名になった。12月16日の訂正を反映した目論見書の沿革に書いてある数字。取得した株は70,150,669株・総額304,069,884円で、1株約4.33円、1人平均約574円。株の数で見ると会社が持つ自己株式は発行済の1.69%。ブログ12本を最新の目論見書で確かめ直した電子書籍『カブアンドの株は、いくらになるのか』を1分で紹介するショート。",
    "keywords": ["カブアンド", "カブアンド 株主数", "カブアンド 一斉買取", "目論見書", "大和コネクト証券", "株式併合", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
