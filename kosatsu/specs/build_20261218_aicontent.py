#!/usr/bin/env python3
"""2026-12-18 電子書籍『AIに聞けば済む時代に、売れる電子書籍の条件 ― 国会の会議録・自社のデータ・MCPで示す、残るコンテンツの作り方』の驚きショート
（記事: vibeblog 2026-12-18-ai-jidai-content-api-data-mcp）。
1・6場面目は H3（夜の机で、ノートパソコンと紙の束から光の粒が立ちのぼり、開いた本に戻っていく）、2〜5場面目は会議録の API の件数の画面
（年収の壁・事業仕分けの回の画面）・Mind の本のページ（MCP の手順と上の部分）。数字は本の STYLE.md の確かめ済みの事実だけ。
画像は kbook-ai-jidai-content/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261218_aicontent.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-18-aicontent"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aicontent-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-18-ai-jidai-content-api-data-mcp.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのAI時代", headline="AI時代に売れる本",
         narration="AIに聞けば何でも答えてくれる時代に、電子書籍はもう売れないのでしょうか。値打ちが残る本には、条件があります。",
         reading="エーアイに聞けば何でも答えてくれる時代に、電子書籍はもう売れないのでしょうか。値打ちが残る本には、条件があります。",
         telops=["AIに聞けば【済む】時代", "残る本には【条件】がある"]),
    dict(bg=f"{A}/s_api.jpg", bg_marks=[[38, 305, 550, 78]], kicker="1 AIがまだ見られない", headline="103万円の壁は0件",
         narration="国会の会議録のAPIで、103万円の壁と引くと0件。漢数字で百三万円の壁と引くと510件。こうしたデータは、AIに聞くだけでは手に入りません。",
         reading="国会の会議録のエーピーアイで、ひゃくさんまんえんのかべと、算用数字で引くと、ゼロけん。漢数字で引くと、ごひゃくじゅっけん。こうしたデータは、エーアイに聞くだけでは手に入りません。",
         telops=["算用数字だと【0件】", "漢数字なら【510件】"]),
    dict(bg=f"{A}/s_nii.jpg", bg_marks=[[38, 305, 550, 78]], kicker="2 確かめる手間", headline="二位じゃは17件",
         narration="二位じゃ、で引くと17件。1件ずつ読むと、事業仕分けの会場の言葉として引かれたのは11件でした。取れるだけでなく、確かめて読み分ける手間が中身になります。",
         reading="漢数字の、にいじゃ、で引くと、じゅうななけん。いっけんずつ読むと、じぎょうしわけの会場の言葉として引かれたのは、じゅういっけんでした。取れるだけでなく、確かめて読み分ける手間が中身になります。",
         telops=["1件ずつ【読み分ける】", "手間が【中身】になる"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="3 AIが読める本", headline="AIの材料になる",
         narration="この本はMCPに対応しています。専用のURLをClaude Codeに足すと、AIがこの本を読んで、あなたのテーマで一緒に考えます。",
         reading="この本は、エムシーピーに対応しています。専用のユーアールエルを、クロードコードに足すと、エーアイがこの本を読んで、あなたのテーマで一緒に考えます。",
         telops=["【Claude Code】が読める本", "AIの【材料】になる"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめました", headline="売れる電子書籍の条件",
         narration="AIがまだ見られないデータ、確かめる手間と判断、自分だけのデータ、AIが読める形。4つの条件を、当社の実例で1冊にまとめました。",
         reading="エーアイがまだ見られないデータ、確かめる手間と判断、自分だけのデータ、エーアイが読める形。よっつの条件を、当社の実例で、いっさつにまとめました。",
         telops=["残るコンテンツの【4つの条件】", "当社の【実例】で書いた"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct Kurage Mind", headline="AIの材料になる本",
         narration="AIの代わりではなく、AIの材料になる本を。続きは、エクスブリッジのブログで。",
         reading="エーアイの代わりではなく、エーアイの材料になる本を。続きは、エクスブリッジのブログで。",
         telops=["AIの【代わり】ではなく", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「103万円の壁」はAIに聞いても出ない｜AIに聞けば済む時代に、売れる電子書籍の条件",
    "blog_url": BLOG,
    "summary": "AI に聞けば済む時代にも値打ちが残る電子書籍の条件を、1分で。国会の会議録の API で「103万円の壁」は0件、漢数字の「百三万円の壁」は510件。「二位じゃ」の17件を1件ずつ読むと、事業仕分けの会場の言葉として引かれたのは11件。AI がまだ見られないデータ、確かめる手間と判断、自分だけのデータ、AI が読める形（MCP）の4つを、株式会社エクスブリッジの実例で書いた電子書籍の紹介です。",
    "keywords": ["AI時代 電子書籍", "デジタルコンテンツ AI時代", "電子書籍 売れる", "国会会議録 API", "MCP", "Claude Code", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
