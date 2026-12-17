#!/usr/bin/env python3
"""2026-12-17 電子書籍『AIと知る内密出産 ― 伊藤たかえ議員の国会質疑と法案を、会議録から読む』の驚きショート
（記事: vibeblog 2026-12-17-naimitsu-shussan-kokkai-kaigiroku-api）。
1・6場面目は H3（夜の病院の相談室の机で、会議録の束の頁が光になってノートパソコンへ流れ込む）、2〜5場面目は国会トラッカーの内密出産のページ・法案のページ・会議録の API の同じ読みの話者・Mind の本のページ。
中立（賛否を言わない・代弁しない）。事実は本の STYLE.md の確かめ済みの事実と、2026-12-17 に API で取った数だけ。価格の欄・顔は映さない。
画像は kbook-naimitsu-shussan/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_naimitsu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-naimitsu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-naimitsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-naimitsu-shussan-kokkai-kaigiroku-api.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの国会記録", headline="内密出産と国会",
         narration="病院の限られた職員にだけ身元を明かして産む、内密出産。国会では、いつから、だれが問い、政府は何と答えてきたのか。会議録で確かめられます。",
         reading="病院の限られた職員にだけ身元を明かして産む、ないみつしゅっさん。国会では、いつから、だれが問い、政府は何と答えてきたのか。会議録で確かめられます。",
         telops=["内密出産、【国会では？】", "会議録の【原文】で確かめる"]),
    dict(bg=f"{A}/s_tracker.jpg", bg_marks=[], kicker="1 2017年から", headline="221件の発言",
         narration="当社の国会トラッカーの数え方で、2017年から2026年11月までに、内密出産にふれた発言は221件。議員の質疑が122件、政府の答弁が93件です。もっとも多くの日に取り上げたのは、伊藤孝恵議員でした。",
         reading="当社の国会トラッカーの数え方で、にせんじゅうななねんから、にせんにじゅうろくねんじゅういちがつまでに、ないみつしゅっさんにふれた発言は、にひゃくにじゅういっけん。議員の質疑がひゃくにじゅうにけん、政府の答弁がきゅうじゅうさんけんです。もっとも多くの日に取り上げたのは、いとうたかえ議員でした。",
         telops=["発言【221件】", "質疑122・答弁93"]),
    dict(bg=f"{A}/s_bill.jpg", bg_marks=[], kicker="2 法律案", headline="5月19日に提出",
         narration="2026年5月19日、伊藤議員が発議者となり、内密出産の体制を整える法律案が参議院に出されました。参議院の議案情報には、委員会への付託や議決の記録はありません。",
         reading="にせんにじゅうろくねん、ごがつじゅうくにち、いとう議員が発議者となり、ないみつしゅっさんの体制を整える法律案が参議院に出されました。参議院の議案情報には、委員会への付託や議決の記録はありません。",
         telops=["法律案は【参議院に提出】", "付託・議決の【記録なし】"]),
    dict(bg=f"{A}/s_api.jpg", bg_marks=[[48, 330, 330, 70]], kicker="3 同じ読みに注意", headline="いとうたかえは2人",
         narration="会議録のAPIで、いとうたかえと読みで引くと、漢字の違う伊藤孝江議員の発言も返ります。最初の100件のうち、93件は別の議員でした。",
         reading="会議録のエーピーアイで、いとうたかえと読みで引くと、漢字の違う、いとうたかえ議員の発言も返ります。最初のひゃっけんのうち、きゅうじゅうさんけんは別の議員でした。",
         telops=["読みで引くと【2人】", "100件中【93件】は別の議員"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 AIが読める本", headline="AIと知る内密出産",
         narration="質疑と答弁、法律案の条文、取り違えない確かめ方を、1冊の本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
         reading="質疑と答弁、法律案の条文、取り違えない確かめ方を、いっさつの本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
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
    "title": "【驚き】内密出産は国会で221件の発言｜AIと知る内密出産",
    "blog_url": BLOG,
    "summary": "内密出産は国会で2017年から2026年11月までに221件の発言があり、議員の質疑が122件、政府の答弁が93件（Kurage 国会トラッカーの数え方）。2026年5月19日に伊藤孝恵議員が発議者となって法律案が参議院に出された。会議録の API で「いとうたかえ」と読みで引くと、漢字の違う伊藤孝江議員の発言も返る。賛否を言わずに会議録から読む電子書籍『AIと知る内密出産』と Kurage 国会トラッカーを1分で紹介するショート。",
    "keywords": ["内密出産", "内密出産 国会", "内密出産 法案", "伊藤たかえ", "国会会議録 検索", "Kurage 国会トラッカー", "AIと知る内密出産", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
