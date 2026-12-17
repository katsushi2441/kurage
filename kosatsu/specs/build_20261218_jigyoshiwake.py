#!/usr/bin/env python3
"""2026-12-18 電子書籍『AIと知る「事業仕分け」 ― 蓮舫議員の国会質疑と、行政事業レビューの議論を会議録から読む』の驚きショート
（記事: vibeblog 2026-12-18-jigyo-shiwake-kokkai-kaigiroku-api）。
1・6場面目は H3（夕方の会議室で予算の資料の束が二つに分かれ、頁が光になってノートパソコンへ流れ込む）、2〜5場面目は
国会トラッカーの行政事業レビュー・日本版DOGE のページ・会議録の API の表記の違い（事業仕分／事業仕分け、二位じゃ／2位じゃ）・Mind の本のページ。
中立（賛否・評価を言わない）。数字は 2026-12-18 に API とトラッカーで取ったものだけ。
画像は kbook-jigyo-shiwake/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261218_jigyoshiwake.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-18-jigyoshiwake"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jigyo-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-18-jigyo-shiwake-kokkai-kaigiroku-api.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの国会記録", headline="事業仕分けと国会",
         narration="事業仕分けは、国会でだれが問い、政府は何と答えてきたのか。国会の会議録なら、原文で確かめられます。",
         reading="じぎょうしわけは、国会でだれが問い、政府は何と答えてきたのか。国会の会議録なら、原文で確かめられます。",
         telops=["事業仕分け、【国会では？】", "会議録の【原文】で確かめる"]),
    dict(bg=f"{A}/s_tracker.jpg", bg_marks=[], kicker="1 2010年から", headline="1,221件の発言",
         narration="当社の国会トラッカーの数え方で、行政事業レビューや日本版DOGEにふれた発言は、2010年から2026年11月までに1221件。政府の答弁が716件、議員の質疑が487件です。",
         reading="当社の国会トラッカーの数え方で、ぎょうせいじぎょうレビューや、にほんばんドージにふれた発言は、にせんじゅうねんから、にせんにじゅうろくねんじゅういちがつまでに、せんにひゃくにじゅういっけん。政府の答弁がななひゃくじゅうろっけん、議員の質疑がよんひゃくはちじゅうななけんです。",
         telops=["発言【1,221件】", "答弁716・質疑487"]),
    dict(bg=f"{A}/s_api.jpg", bg_marks=[[38, 305, 550, 78]], kicker="2 送り仮名に注意", headline="けを取ると倍近く",
         narration="会議録のAPIで、事業仕分けと引くと1707件。会議録は送り仮名が揺れるので、けを取って事業仕分で引くと、3111件が見つかります。",
         reading="会議録のエーピーアイで、じぎょうしわけ、と引くと、せんななひゃくななけん。会議録は送り仮名が揺れるので、最後の、け、を取って引くと、さんぜんひゃくじゅういっけんが見つかります。",
         telops=["事業仕分け【1,707件】", "事業仕分なら【3,111件】"]),
    dict(bg=f"{A}/s_nii.jpg", bg_marks=[[38, 305, 550, 78]], kicker="3 あの言葉は", headline="2位じゃは0件",
         narration="広く知られた、にいじゃ駄目なんでしょうか。算用数字の2で引くと0件、漢数字の二で引くと17件。うち11件が、事業仕分けの会場での言葉として国会で引かれたものでした。",
         reading="広く知られた、にいじゃだめなんでしょうか。算用数字の、に、で引くと、ゼロけん。漢数字の、に、で引くと、じゅうななけん。うち、じゅういっけんが、じぎょうしわけの会場での言葉として、国会で引かれたものでした。",
         telops=["算用数字だと【0件】", "漢数字なら【17件】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 AIが読める本", headline="AIと知る事業仕分け",
         narration="蓮舫議員の答弁と質疑、行政事業レビューの議論、取り違えない引き方を、1冊の本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
         reading="れんほう議員の答弁と質疑、ぎょうせいじぎょうレビューの議論、取り違えない引き方を、いっさつの本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
         telops=["【Claude Code】が読める本", "賛否は【言わない】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 国会トラッカー", headline="記録で確かめる",
         narration="うわさではなく、国会の記録で。AIと一緒に、原文までたどれます。続きは、エクスブリッジのブログで。",
         reading="うわさではなく、国会の記録で。エーアイと一緒に、原文までたどれます。続きは、エクスブリッジのブログで。",
         telops=["国会の【記録】で確かめる", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「2位じゃ」で会議録を引くと0件｜AIと知る「事業仕分け」",
    "blog_url": BLOG,
    "summary": "行政事業レビューや日本版DOGE にふれた国会の発言は、2010年から2026年11月までに1,221件（Kurage 国会トラッカーの数え方）。会議録は送り仮名が揺れるので、API で「事業仕分け」と引くと1,707件、「事業仕分」なら3,111件。「2位じゃ」は0件、漢数字の「二位じゃ」は17件で、うち11件は事業仕分けの会場での言葉として国会で引かれたもの。賛否を言わずに会議録から読む電子書籍『AIと知る「事業仕分け」』と Kurage 国会トラッカーを1分で紹介するショート。",
    "keywords": ["事業仕分け", "二位じゃ駄目なんでしょうか", "蓮舫", "行政事業レビュー", "日本版DOGE", "国会会議録 検索", "Kurage 国会トラッカー", "AIと知る「事業仕分け」", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
