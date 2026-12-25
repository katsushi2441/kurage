#!/usr/bin/env python3
"""2026-12-25 電子書籍『浜田聡と質問主意書475本』の驚きショート（記事: vibeblog の hamada-satoshi-shitsumon-shuisho-475）。
1・6場面目は H3（窓辺の机で封筒と書類の束が積み上がる。人・文字は写さない）、2場面目は年ごとの本数、3場面目は公用車のカーナビの質問と答弁（原文どおり）、
4場面目は答弁書の言い方の本数、5場面目は Mind の本のページ（価格の欄は外す）。
応援・批判・評価の言葉を入れない。本人の写真・党のロゴは使わない。価格は書かない。画像は kbook-hamada-satoshi/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_hamada.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-hamada"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hamada-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-hamada-satoshi-shitsumon-shuisho-475.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="国会の質問が475本",
         narration="前参議院議員の浜田聡さんが、政府に文書で出した質問は、475本ありました。",
         reading="ぜん参議院議員の、はまださとしさんが、政府に文書で出した質問は、よんひゃくななじゅうごほん、ありました。",
         telops=["文書の質問【質問主意書】", "6年足らずで【475本】"]),
    dict(bg=f"{A}/s_kazu.jpg", bg_marks=[], kicker="1 数えてみた", headline="参議院の27%",
         narration="同じ時期に参議院で出た質問主意書は1740本。その27パーセントにあたります。2025年は半年で140本でした。",
         reading="同じ時期に、参議院で出た質問しゅいしょは、せんななひゃくよんじゅっぽん。その、にじゅうななパーセントにあたります。にせんにじゅうごねんは、半年で、ひゃくよんじゅっぽんでした。",
         telops=["全体は【1,740本】", "2025年は半年で【140本】"]),
    dict(bg=f"{A}/s_navi.jpg", bg_marks=[], kicker="2 どんな質問か", headline="公用車のカーナビは",
         narration="公用車のカーナビに受信契約は必要か。答弁書は、例外にあたるのは電器店の展示品などで、公用車は入らないとしました。",
         reading="公用車のカーナビに、受信契約は必要か。答弁書は、例外にあたるのは、電器店の展示品などで、公用車は、はいらないとしました。",
         telops=["受信料・レジ袋・【社会保険料】", "質問と【答弁】を並べて読む"]),
    dict(bg=f"{A}/s_kotoba.jpg", bg_marks=[], kicker="3 答弁を数えた", headline="「困難」は216本",
         narration="「お答えすることは困難」が出てくる答弁書は216本。「御指摘のとおり」は5本でした。答弁の良し悪しを表す数ではありません。",
         reading="お答えすることは困難、が出てくる答弁書は、にひゃくじゅうろっぽん。ごしてきのとおり、は、ごほんでした。答弁の、よしあしを表す数ではありません。",
         telops=["お答えすることは【困難】216本", "御指摘のとおり【5本】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめた", headline="AIが読める本",
         narration="475本の一覧と、参議院の原文の引用で、AIが読める電子書籍にしました。応援の本でも、批判の本でもありません。",
         reading="よんひゃくななじゅうごほんの一覧と、参議院の原文の引用で、エーアイが読める電子書籍にしました。応援の本でも、批判の本でもありません。",
         telops=["引用は原文と【一字一句】照らす", "評価は【読む人】に任せる"]),
    dict(bg=H3, bg_start=4, kicker="浜田聡と質問主意書475本", headline="質問と答弁を読む",
         narration="何を聞き、政府は何と答えたのか。続きは、エクスブリッジのブログで。",
         reading="何を聞き、政府は、なんと答えたのか。続きは、エクスブリッジのブログで。",
         telops=["国会の【質問と答弁】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】国会への文書の質問475本｜浜田聡氏の質問主意書と、政府の答弁を並べて数えた",
    "blog_url": BLOG,
    "summary": "前参議院議員で放射線科の医師の浜田聡氏が2019年から2025年に提出した質問主意書は475本。政府の答弁書と並べて数えると、「お答えすることは困難」が出てくる答弁書は216本、「御指摘のとおり」は5本だった。受信料、レジ袋、社会保険料などの質問と答弁を原文の引用つきで読む電子書籍『浜田聡と質問主意書475本』を1分で紹介するショート。応援でも批判でもなく、浜田氏や関係する団体が作ったもの・認めたものではない。",
    "keywords": ["浜田聡", "質問主意書", "答弁書", "参議院", "国会", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
