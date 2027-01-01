#!/usr/bin/env python3
"""2027-01-01 電子書籍『浜田聡と減税の数字 ― 消費税・食料品減税・財源を表で確かめる』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。減税に賛成・反対と読める言い方をしない。評価の言葉を使わない。
紹介記事の話を浜田氏の主張として書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_hamada_genzei.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-hamada-genzei-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hamada-genzei-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="食料品の消費税が1%に", headline="その数字の出どころ",
         narration="2027年4月から2年間、食料品の消費税が1%になります。議論に出てくる数字は、どの資料の数字でしょうか。",
         reading="にせんにじゅうななねん、しがつから、にねんかん、食料品の消費税が、いちパーセントになります。議論に出てくる数字は、どの資料の数字でしょうか。",
         telops=["食料品の消費税が【1%】に", "その数字は【どの資料】？"]),
    dict(bg=f"{A}/s_bunrui.png", bg_marks=[], kicker="1 一次資料と並べる", headline="4つに分ける",
         narration="番組や記事の数字を、財務省の資料や法律と1つずつ並べ、確かめた、一部、確かめられない、確かめていない、に分けました。",
         reading="番組や記事の数字を、財務省の資料や法律と、ひとつずつ並べ、確かめた、いちぶ、確かめられない、確かめていない、に分けました。",
         telops=["財務省の資料・法律と【並べる】", "【確かめられない】も書く"]),
    dict(bg=f"{A}/s_mind.png", bg_marks=[], kicker="2 国民負担率48%", headline="2つの数字に分かれる",
         narration="たとえば国民負担率48%は、政府の資料では、国民負担率45.7%と、潜在的国民負担率48.4%に分かれます。",
         reading="たとえば、国民負担率よんじゅうはちパーセントは、政府の資料では、国民負担率よんじゅうごてんななパーセントと、潜在的国民負担率よんじゅうはってんよんパーセントに、分かれます。",
         telops=["国民負担率【45.7%】", "潜在的国民負担率【48.4%】"]),
    dict(bg=f"{A}/s_fix.png", bg_marks=[], kicker="3 表を点検に通す", headline="直すところ0",
         narration="確かめた数字は12本の表にし、Kurage 表アプリの点検に通しました。12本とも、直すところは0です。",
         reading="確かめた数字は、じゅうにほんの表にし、クラゲ表アプリの点検に通しました。じゅうにほんとも、直すところは、ゼロです。",
         telops=["【12本】の表", "直すところ【0】"]),
    dict(bg=f"{A}/s_sheet.png", bg_marks=[], kicker="4 合計の行を分ける", headline="二重に数えない",
         narration="合計の行と明細の行は、行の種類の列で分けました。AIに数えてもらうときも、明細の行だけ、と頼めます。",
         reading="合計の行と、明細の行は、行の種類の列で分けました。エーアイに数えてもらうときも、明細の行だけ、と頼めます。",
         telops=["【行の種類】で分ける", "AIには【明細の行だけ】"]),
    dict(bg=H3, bg_start=4, kicker="『浜田聡と減税の数字』", headline="判断は読む人に",
         narration="減税に賛成の本でも、反対の本でもありません。数字を一次資料で確かめて並べる本です。続きは、エクスブリッジのブログで。",
         reading="減税に賛成の本でも、反対の本でもありません。数字を一次資料で確かめて並べる本です。続きは、エクスブリッジのブログで。",
         telops=["数字を【一次資料】で確かめる", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "減税の議論の数字を、一次資料と並べて確かめる｜電子書籍『浜田聡と減税の数字 ― 消費税・食料品減税・財源を表で確かめる』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-hamada-genzei-suuji-ichiji-shiryou.html",
     "summary": "電子書籍『浜田聡と減税の数字 ― 消費税・食料品減税・財源を表で確かめる』の紹介。2027年4月から2年間、飲食料品の消費税率が1%になる。減税の議論に出てくる数字を、財務省の資料・法律・首相会見・答弁書と並べ、確かめた・一部・確かめられない・確かめていないに分けた。国民負担率48%は、国民負担率45.7%と潜在的国民負担率48.4%に分かれる。表12本は Kurage 表アプリの点検で直すところ0。合計の行と明細の行は行の種類で分けた。減税に賛成の本でも反対の本でもない。",
     "keywords": ["食料品減税", "消費税", "財源", "国民負担率", "一次資料", "浜田聡", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
