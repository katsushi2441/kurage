#!/usr/bin/env python3
"""2026-12-24 電子書籍『国境の島に、人が住み続けるために』の驚きショート（記事: vibeblog の yujin-kokkyo-ritou-hou-kaisei-kaigiroku-ai）。
1・6場面目は H3（島の港へ向かうフェリーの空撮。人・旗・軍艦・文字は写さない）、2〜4場面目は数字のカード（原稿の第3・10・12章のとおり）、
5場面目は Mind の本のページ（価格の欄は外す）。議員・政党の名前は出さない。評価の言葉を使わない。価格は書かない。
画像は kbook-kokkyo-ritou/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261224_kokkyoritou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-24-kokkyoritou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kokkyoritou-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-24-yujin-kokkyo-ritou-hou-kaisei-kaigiroku-ai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="43件のうち6件",
         narration="離島で行われた、ドローンや自動運転などの実証は43件。そのうち、いま日常的に使われているのは、6件だけなんです。",
         reading="離島で行われた、ドローンや自動運転などの実証は、よんじゅうさんけん。そのうち、いま日常的に使われているのは、ろっけんだけなんです。",
         telops=["離島の実証は【43件】", "日常で使うのは【6件】"]),
    dict(bg=f"{A}/s_kaisei.jpg", bg_marks=[], kicker="1 法律の改正", headline="期限が10年延びた",
         narration="国境に近い島の船賃や仕事を支えるのが、有人国境離島法です。2026年7月に改正され、期限は2037年まで延びました。来年4月からは、6つの島が加わります。",
         reading="国境に近い島の、ふなちんや仕事を支えるのが、ゆうじんこっきょうりとうほうです。にせんにじゅうろくねんしちがつに改正され、期限は、にせんさんじゅうななねんまで延びました。来年しがつからは、むっつの島が加わります。",
         telops=["期限は【2037年】まで", "対象は【77島】に"]),
    dict(bg=f"{A}/s_shakai.jpg", bg_marks=[], kicker="2 国の目標", headline="転入はまだ下回る",
         narration="国の目標は、引っ越してくる人が、出ていく人を上回ること。でも2025年度は、マイナス1,580人。まだ届いていません。",
         reading="国の目標は、引っ越してくる人が、出ていく人を上回ること。でも、にせんにじゅうごねんどは、マイナス、せんごひゃくはちじゅうにん。まだ届いていません。",
         telops=["目標は【プラス】", "2025年度【−1,580人】"]),
    dict(bg=f"{A}/s_jissho.jpg", bg_marks=[], kicker="3 技術と島", headline="試したあとが難しい",
         narration="試すお金はあっても、続けるお金と人が要ります。1つの診療所、1つの航路から、小さく始めることが大切です。",
         reading="試すお金はあっても、続けるお金と人が、いります。ひとつの診療所、ひとつの航路から、小さく始めることが大切です。",
         telops=["続ける【お金と人】", "【小さく】始める"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 電子書籍に", headline="会議録の原文で読む",
         narration="運賃、船、物価、医療、仕事。国会の質問と答弁を原文で確かめて、AIが読める電子書籍にまとめました。",
         reading="運賃、船、物価、医療、仕事。国会の質問と答弁を、原文で確かめて、エーアイが読める電子書籍にまとめました。",
         telops=["国会の答弁を【原文で】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="有人国境離島法", headline="島に住み続けるため",
         narration="国境の島に、人が住み続けるために。続きは、エクスブリッジのブログで。",
         reading="国境の島に、人が住み続けるために。続きは、エクスブリッジのブログで。",
         telops=["国境の島に【人が住み続ける】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】離島の実証43件、日常で使われているのは6件｜有人国境離島法の改正を原文で読む",
    "blog_url": BLOG,
    "summary": "離島でドローンや自動運転などを試した国の実証は2020〜2024年度に43件。財務省の令和7年度予算執行調査では、日常的に使われているのは6件だった。国境に近い島の運賃や仕事を支える有人国境離島法は2026年7月に改正され、期限が2037年3月まで延び、2027年4月から4地域6島が加わって77島になる。国の目標は転入が転出を上回ることだが、2025年度は1,580人の転出超過。運賃・船・物価・医療・仕事を、国会の会議録と政府の資料の原文で確かめた電子書籍『国境の島に、人が住み続けるために』を1分で紹介するショート。",
    "keywords": ["有人国境離島法", "国境離島", "離島 移住", "離島割引", "スマートアイランド", "離島 医療", "国会 会議録", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
