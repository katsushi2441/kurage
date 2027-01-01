#!/usr/bin/env python3
"""2027-01-01 電子書籍『浜田聡と公金の行き先 ― 補助金・視察・事業評価を公開資料で追う』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本の価格は書かない。評価の言葉を使わない。民間の名前を出さない。
紹介記事の話を浜田氏の主張として書かない。トラッカーの事業ページの文言は引かない（表示を直す予定があるため）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_hamada_koukin.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-hamada-koukin-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hamada-koukin-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="補助金・視察・事業評価", headline="その数字の出どころ",
         narration="補助金や、議会の視察の話に出てくる数字は、どの資料の、どの年度の数字でしょうか。",
         reading="補助金や、議会の視察の話に出てくる数字は、どの資料の、どの年度の数字でしょうか。",
         telops=["公金の数字は【どの資料】？", "【年度】と【区分】を確かめる"]),
    dict(bg=f"{A}/s_csv.png", bg_marks=[], kicker="1 行政事業レビュー", headline="予算事業IDで引く",
         narration="国の事業は、行政事業レビューのCSVを、予算事業IDで引きます。予算、目標、支出先が、同じIDでつながります。",
         reading="国の事業は、行政事業レビューの、シーエスブイを、予算事業アイディーで引きます。予算、目標、支出先が、同じアイディーでつながります。",
         telops=["行政事業レビューの【CSV】", "【予算事業ID】でつなぐ"]),
    dict(bg=f"{A}/s_bunrui.png", bg_marks=[], kicker="2 ブログの数字と並べる", headline="3つに分ける",
         narration="ブログの数字は資料と並べ、合う、違う、確かめられない、に分けました。確かめられないは、誤りという意味ではありません。",
         reading="ブログの数字は、資料と並べ、合う、違う、確かめられない、に分けました。確かめられないは、誤りという意味ではありません。",
         telops=["【合う】【違う】【確かめられない】", "確かめられない＝【誤りではない】"]),
    dict(bg=f"{A}/s_mind.png", bg_marks=[], kicker="3 国と地方の事例", headline="当初と補正を分ける",
         narration="補助金、官民ファンドの決算、議会の海外視察、事務事業評価。金額には、年度と、当初予算か補正予算か決算かを必ず付けました。",
         reading="補助金、官民ファンドの決算、議会の海外視察、事務事業評価。金額には、年度と、当初予算か、補正予算か、決算かを、必ず付けました。",
         telops=["国と地方の【事例】", "【当初・補正・決算】を分ける"]),
    dict(bg=f"{A}/s_flow.png", bg_marks=[], kicker="4 政策の流れトラッカー", headline="計画から国会まで",
         narration="当社の政策の流れトラッカーに、コンテンツ産業とクールジャパンの分野を足しました。評価はせず、資料と出典だけを並べます。",
         reading="当社の、政策の流れトラッカーに、コンテンツ産業と、クールジャパンの分野を足しました。評価はせず、資料と出典だけを並べます。",
         telops=["【計画】→【予算】→【点検】→【国会】", "評価はせず【出典】を並べる"]),
    dict(bg=H3, bg_start=4, kicker="『浜田聡と公金の行き先』", headline="判断は読む人に",
         narration="公金の使い道を責める本でも、弁護する本でもありません。資料でどこまで確かめられるかを並べる本です。続きは、エクスブリッジのブログで。",
         reading="公金の使い道を責める本でも、弁護する本でもありません。資料で、どこまで確かめられるかを並べる本です。続きは、エクスブリッジのブログで。",
         telops=["資料で【どこまで確かめられるか】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "補助金や議会の視察の数字を、公開資料で確かめる｜電子書籍『浜田聡と公金の行き先 ― 補助金・視察・事業評価を公開資料で追う』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-hamada-koukin-gyosei-jigyo-review-csv.html",
     "summary": "電子書籍『浜田聡と公金の行き先 ― 補助金・視察・事業評価を公開資料で追う』の紹介。補助金、官民ファンドの決算、議会の海外視察、事務事業評価の話に出てくる数字を、行政事業レビューの CSV と省庁・自治体の公表資料で確かめた。国の事業は予算事業ID で CSV の行をつなぐ。ブログの数字は資料と並べ、合う・違う・確かめられないに分けた。金額には年度と当初予算・補正予算・決算の区別を付けた。政策の流れトラッカーに分野「コンテンツ産業・クールジャパン」を足した。公金の使い道を責める本でも弁護する本でもない。",
     "keywords": ["行政事業レビュー", "補助金", "事務事業評価", "議会 海外視察", "公金", "浜田聡", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
