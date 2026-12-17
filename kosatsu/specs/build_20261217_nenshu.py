#!/usr/bin/env python3
"""2026-12-17 電子書籍『AIと知る「年収の壁」 ― 玉木雄一郎議員の国会質疑と基礎控除の議論を、会議録から読む』の驚きショート
（記事: vibeblog 2026-12-17-nenshu-no-kabe-kokkai-kaigiroku-api）。
1・6場面目は H3（夜の食卓で会議録の束の頁が光になってノートパソコンへ流れ込む）、2〜5場面目は国会トラッカーの年収の壁のページ・
会議録の API の表記の違い・2025年の所得税法等の一部を改正する法律案のページ（題名と日付だけ）・Mind の本のページ。
中立（賛否・手柄の因果・施策の効果を言わない）。事実は本の STYLE.md の確かめ済みの事実と、2026-12-17 に API で取った数と議案情報の日付だけ。
画像は kbook-nenshu-no-kabe/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_nenshu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-nenshu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-nenshu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-nenshu-no-kabe-kokkai-kaigiroku-api.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの国会記録", headline="年収の壁と国会",
         narration="年収の壁は、国会でいつから、だれが問い、政府は何と答えてきたのか。国会の会議録なら、原文で確かめられます。",
         reading="ねんしゅうのかべは、国会でいつから、だれが問い、政府は何と答えてきたのか。国会の会議録なら、原文で確かめられます。",
         telops=["年収の壁、【国会では？】", "会議録の【原文】で確かめる"]),
    dict(bg=f"{A}/s_tracker.jpg", bg_marks=[], kicker="1 2016年から", headline="1,465件の発言",
         narration="当社の国会トラッカーの数え方で、2016年から2026年11月までに、年収の壁や基礎控除の引き上げにふれた発言は1465件。議員の質疑が821件、政府の答弁が613件です。",
         reading="当社の国会トラッカーの数え方で、にせんじゅうろくねんから、にせんにじゅうろくねんじゅういちがつまでに、ねんしゅうのかべや、きそこうじょの引き上げにふれた発言は、せんよんひゃくろくじゅうごけん。議員の質疑がはっぴゃくにじゅういっけん、政府の答弁がろっぴゃくじゅうさんけんです。",
         telops=["発言【1,465件】", "質疑821・答弁613"]),
    dict(bg=f"{A}/s_api.jpg", bg_marks=[[38, 305, 550, 78]], kicker="2 引き方に注意", headline="103万円では0件",
         narration="会議録のAPIで、103万円の壁と算用数字で引くと0件。会議録は数字を漢数字で書くので、百三万円の壁と引くと510件が見つかります。",
         reading="会議録のエーピーアイで、ひゃくさんまんえんのかべと、算用数字で引くと、ゼロけん。会議録は数字を漢数字で書くので、漢数字の、ひゃくさんまんえんのかべで引くと、ごひゃくじゅっけんが見つかります。",
         telops=["算用数字だと【0件】", "漢数字なら【510件】"]),
    dict(bg=f"{A}/s_bill.jpg", bg_marks=[], kicker="3 所得税法の改正", headline="3月31日に可決",
         narration="2025年2月に政府が出した所得税法の改正案は、衆議院で修正され、3月31日に参議院で可決されました。中身は、会議録の答弁の言い方で確かめます。",
         reading="にせんにじゅうごねん、にがつに政府が出した所得税法の改正案は、衆議院で修正され、さんがつさんじゅういちにちに参議院で可決されました。中身は、会議録の答弁の言い方で確かめます。",
         telops=["衆議院で【修正】", "参議院で【可決】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 AIが読める本", headline="AIと知る年収の壁",
         narration="玉木雄一郎議員の質疑と政府の答弁、法律案、取り違えない引き方を、1冊の本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
         reading="たまきゆういちろう議員の質疑と政府の答弁、法律案、取り違えない引き方を、いっさつの本にまとめました。賛否は言わず、どの会派の発言も同じ決まりで並べています。",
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
    "title": "【驚き】「103万円の壁」で会議録を引くと0件｜AIと知る「年収の壁」",
    "blog_url": BLOG,
    "summary": "年収の壁と基礎控除の引き上げにふれた国会の発言は、2016年から2026年11月までに1,465件（Kurage 国会トラッカーの数え方）。会議録は数字を漢数字で書くので、API で「103万円の壁」と引くと0件、「百三万円の壁」なら510件。2025年2月に政府が出した所得税法の改正案は衆議院で修正され、3月31日に参議院で可決された。賛否を言わずに会議録から読む電子書籍『AIと知る「年収の壁」』と Kurage 国会トラッカーを1分で紹介するショート。",
    "keywords": ["年収の壁", "103万円の壁", "百三万円の壁", "基礎控除", "玉木雄一郎", "国会会議録 検索", "Kurage 国会トラッカー", "AIと知る「年収の壁」", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
