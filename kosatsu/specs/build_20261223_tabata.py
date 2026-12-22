#!/usr/bin/env python3
"""2026-12-23 電子書籍『田端信太郎のメディア20年』の驚きショート（記事: vibeblog の tabata-shintaro-media-20nen-dedokoro）。
1・6場面目は H3（紙の雑誌からマイクとスマホへ移る机。人・顔・文字・ロゴは写さない）、2場面目は仕事の場の年表、
3場面目は媒体ごとの食い違い（原文どおり）、4場面目は書き方、5場面目は Mind の本のページ（価格の欄は外す）。
本人の写真・会社のロゴは使わない。批判を集めた投稿・裁判・株は動画に入れない。評価しない。公認と読める言い方をしない。価格は書かない。
画像は kbook-tabata-shintaro/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_tabata.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-tabata"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tabata-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-tabata-shintaro-media-20nen-dedokoro.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="紙から動画まで",
         narration="田端信太郎さんの仕事の場は、紙のフリーマガジンから、ニュースサイト、アプリ、動画へと移ってきました。",
         reading="たばたしんたろうさんの仕事の場は、紙のフリーマガジンから、ニュースサイト、アプリ、動画へと移ってきました。",
         telops=["【紙】のフリーマガジンから", "【個人の動画】まで"]),
    dict(bg=f"{A}/s_ba.jpg", bg_marks=[], kicker="1 仕事の場", headline="20年の移り変わり",
         narration="2004年にR25が創刊。翌年ライブドアのニュースへ。そのあとLINEの広告事業、ZOZO、そしてYouTubeです。",
         reading="にせんよねんに、アールにじゅうごが創刊。翌年、ライブドアのニュースへ。そのあと、ラインの広告事業、ゾゾ、そしてユーチューブです。",
         telops=["2004年【R25】が創刊", "LINE・ZOZO・【YouTube】へ"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="2 調べて分かった", headline="年が媒体で違う",
         narration="ところが、経歴の年は媒体によって違います。ライブドアの執行役員になった時期は、2005年と書く媒体と、2008年4月からと書く媒体があります。",
         reading="ところが、経歴の年は、媒体によって違います。ライブドアの執行役員になった時期は、にせんごねんと書く媒体と、にせんはちねんしがつからと書く媒体があります。",
         telops=["【2005年】と書く媒体", "【08年4月から】と書く媒体"]),
    dict(bg=f"{A}/s_naraberu.jpg", bg_marks=[], kicker="3 書き方", headline="1つに決めない",
         narration="そこで、どれか1つに決めず、どの媒体がいつどう書いたかを、出どころを付けて並べました。",
         reading="そこで、どれかひとつに決めず、どの媒体が、いつ、どう書いたかを、出どころを付けて並べました。",
         telops=["【出どころ】を付けて並べる", "正しいかは【判定しない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめた", headline="AIが読める本",
         narration="本人の発信と、会社の発表、報道だけを材料に、AIが読める電子書籍にまとめました。",
         reading="本人の発信と、会社の発表、報道だけを材料に、エーアイが読める電子書籍にまとめました。",
         telops=["引用は原文と【一字一句】照らす", "年表と【食い違いの一覧】つき"]),
    dict(bg=H3, bg_start=4, kicker="田端信太郎のメディア20年", headline="出どころで確かめる",
         narration="うわさではなく、出どころのある事実で確かめる。作り方は、エクスブリッジのブログで。",
         reading="うわさではなく、出どころのある事実で確かめる。作り方は、エクスブリッジのブログで。",
         telops=["うわさでなく【出どころ】で", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】田端信太郎さんの経歴、年が媒体で違う｜R25・ライブドア・LINE・ZOZO から YouTube まで",
    "blog_url": BLOG,
    "summary": "田端信太郎氏の仕事の場は、2004年7月創刊のフリーマガジン『R25』、ライブドアのニュース、LINE の広告事業、ZOZO、YouTube の配信へと移ってきた。経歴の年は媒体によって書き方が分かれ、ライブドアの執行役員になった時期は「2005年」と書く媒体と「08年4月から」と書く媒体がある。どれか1つに決めず、どの媒体がいつどう書いたかを出どころ付きで並べた電子書籍『田端信太郎のメディア20年』を1分で紹介するショート。本人や関係する会社が作ったもの・認めたものではない。",
    "keywords": ["田端信太郎", "R25", "ライブドア", "LINE", "ZOZO", "メディア", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
