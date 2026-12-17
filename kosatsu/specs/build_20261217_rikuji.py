#!/usr/bin/env python3
"""2026-12-17 電子書籍『陸自「私的訓練」死亡事件と特別防衛監察』の驚きショート（記事: vibeblog の rikuji の記事）。
1・6場面目は H3（夜の役所の机に報告の書類が積まれた光景。人・制服・訓練は写さない）、2〜4場面目は
Kurage 国会トラッカーの新しいテーマ「自衛隊のハラスメントと特別防衛監察」のページ（件数のカード・論点の欄・年ごとの件数の表）、
5場面目は Mind の本のページ（価格の欄は外す）。亡くなった方・逮捕された人の名前は出さない。判定の言葉を使わない。
事実は kbook-rikuji-kunren/materials（会議録 API の件数・news.md の記事の文）で確かめたものだけ。本の価格は書かない。
画像は kbook-rikuji-kunren/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_rikuji.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-rikuji"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-rikuji-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-rikuji-shiteki-kunren-tokubetsu-boei-kansatsu.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="会議録にまだ0件",
         narration="陸自の「私的訓練」をめぐる事件。国会の会議録で「私的訓練」を引くと、12月17日の時点でまだ0件。12月の委員会の記録は、まだ公開されていないんです。",
         reading="りくじの、私的訓練をめぐる事件。国会の会議録で、私的訓練を引くと、じゅうにがつじゅうななにちの時点で、まだゼロけん。じゅうにがつの委員会の記録は、まだ公開されていないんです。",
         telops=["「私的訓練」は【まだ0件】", "12月の会議録は【未公開】"]),
    dict(bg=f"{A}/s_counts.jpg", bg_marks=[], kicker="1 国会の記録", headline="質疑は363件",
         narration="一方、特別防衛監察や自衛隊のハラスメントは、2010年から質疑が363件、答弁が343件あります。",
         reading="一方、特別防衛監察や、自衛隊のハラスメントは、にせんじゅうねんから、質疑が、さんびゃくろくじゅうさんけん、答弁が、さんびゃくよんじゅうさんけんあります。",
         telops=["質疑【363件】", "答弁【343件】"]),
    dict(bg=f"{A}/s_years.jpg", bg_marks=[], kicker="2 年ごとの山", headline="山は2017年",
         narration="山は2017年。南スーダンの日報で、特別防衛監察が行われた年です。2022年からはハラスメントの質疑が続きます。",
         reading="山は、にせんじゅうななねん。南スーダンの日報で、特別防衛監察が行われた年です。にせんにじゅうにねんからは、ハラスメントの質疑が続きます。",
         telops=["山は【2017年】", "2022年から【ハラスメント】"]),
    dict(bg=f"{A}/s_ronten.jpg", bg_marks=[], kicker="3 報告の上げ方", headline="報告はどう上がる",
         narration="最初の報告は「格闘技イベントに参加した後に死亡」だったと、大臣が会見で明かしました。報告がどう大臣に上がるのかは、国会で繰り返し問われてきた論点です。",
         reading="最初の報告は、格闘技イベントに参加した後に死亡、だったと、大臣が会見で明かしました。報告がどう大臣に上がるのかは、国会で繰り返し問われてきた論点です。",
         telops=["最初の報告は【格闘技イベント】", "【報告の経路】が論点"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 原文で確かめる", headline="判定しない本",
         narration="報道と会見、国会の会議録を、原文で並べた本にしました。名前は書かず、判定もしません。",
         reading="報道と会見、国会の会議録を、原文で並べた本にしました。名前は書かず、判定もしません。",
         telops=["報道と会議録を【原文で】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="陸自「私的訓練」と特別防衛監察", headline="記録で確かめる",
         narration="会議録が公開されたら、原文で書き足していきます。続きは、エクスブリッジのブログで。",
         reading="会議録が公開されたら、原文で書き足していきます。続きは、エクスブリッジのブログで。",
         telops=["会議録が出たら【書き足す】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「私的訓練」は国会の会議録にまだ0件｜特別防衛監察を会議録で読む",
    "blog_url": BLOG,
    "summary": "陸上自衛隊の隊員が「私的訓練」と報じられた集まりの後に亡くなった事件。2026年12月17日時点で、国会の会議録に「私的訓練」は0件で、12月の委員会の記録はまだ公開されていない。一方で特別防衛監察や自衛隊のハラスメントは2010年から質疑363件・答弁343件。山は南スーダンの日報の2017年。最初の報告が「格闘技イベント」だったと大臣が明かした報告の上げ方も、国会で繰り返し問われてきた論点。報道と会議録を原文で並べた電子書籍を1分で紹介するショート。",
    "keywords": ["特別防衛監察", "陸自 私的訓練", "小泉防衛大臣", "文民統制", "自衛隊 ハラスメント", "国会 会議録", "Kurage 国会トラッカー", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
