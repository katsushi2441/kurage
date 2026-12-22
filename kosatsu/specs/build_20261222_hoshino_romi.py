#!/usr/bin/env python3
"""2026-12-22 電子書籍『星野ロミと漫画村』の驚きショート。
本人の「合法だ」という考えと裁判所の判断を同じ重さで並べ、判定しない。見出しに 逮捕・懲役・金額・犯罪者 などの言葉を使わない（利用者の要望）。
推測しない・家族/住まい/健康を言わない・人物の写真やロゴ、漫画の画像を使わない（kbook-hoshino-romi/STYLE.md）。価格は言わない。
1・6場面目は H3（サーバーと光の中継、判決文の束。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_hoshino_romi.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-hoshino-romi"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hoshino-romi-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="本人の言葉と判決文で", headline="星野ロミと漫画村",
         narration="漫画村を作った星野ロミ氏は、法律に反していない、と考えてきました。その考えと裁判所の判断を、同じ重さで並べました。",
         reading="漫画村を作った、ほしのロミ氏は、法律に反していない、と考えてきました。その考えと、裁判所の判断を、同じ重さで並べました。",
         telops=["【「合法だ」】という考え", "【判決文】と並べて"]),
    dict(bg=f"{A}/s_shikumi.jpg", bg_marks=[], kicker="漫画村の仕組み", headline="ごく普通の技術",
         narration="判決文によれば、漫画村は、よそのサーバーの画像をリバースプロキシで見せていました。リバースプロキシもCDNも、ふだんのサイトで使う普通の技術です。",
         reading="判決文によれば、漫画村は、よそのサーバーの画像を、リバースプロキシで見せていました。リバースプロキシも、シーディーエヌも、ふだんのサイトで使う、普通の技術です。",
         telops=["【リバースプロキシ】と【CDN】", "ふだん使う【普通の技術】"]),
    dict(bg=f"{A}/s_gouhou.jpg", bg_marks=[], kicker="星野氏の考え", headline="「リンクと同じ」",
         narration="星野氏は、画像を置いておらず、表示させているだけだと主張しました。中継はリンクを貼るのと同じで、送信には当たらない、という考えです。",
         reading="ほしの氏は、画像を置いておらず、表示させているだけだ、と主張しました。中継は、リンクを貼るのと同じで、送信には当たらない、という考えです。",
         telops=["【表示させているだけ】", "【リンクと同じ】という考え"]),
    dict(bg=f"{A}/s_saibansho.jpg", bg_marks=[], kicker="2024年の判決文", headline="間に立って届ける",
         narration="裁判所は、漫画村のサーバーが間に立って、自分のものとして届けている、と見ました。分かれ目は、データの置き場所か、届けているのはだれか、でした。",
         reading="裁判所は、漫画村のサーバーが間に立って、自分のものとして届けている、と見ました。分かれ目は、データの置き場所か、届けているのはだれか、でした。",
         telops=["サーバーが【間に立つ】", "【置き場所】か【届け手】か"]),
    dict(bg=f"{A}/s_wordpress.jpg", bg_marks=[], kicker="2025年の決定文", headline="WordPressの検索",
         narration="2025年の再審請求の決定文には、ワードプレスの検索の処理や、一時保存の間隔まで出てきます。ふだん作るシステムの細かな動きが、裁判で一つずつ取り上げられていました。",
         reading="にせんにじゅうごねんの、再審請求の決定文には、ワードプレスの検索の処理や、一時保存の間隔まで出てきます。ふだん作るシステムの細かな動きが、裁判で、一つずつ取り上げられていました。",
         telops=["【WordPress】の検索の処理", "細かな動きが【一つずつ】"]),
    dict(bg=H3, bg_start=4, kicker="星野ロミと漫画村", headline="法律が変わるまで",
         narration="2018年の議論から、リーチサイトを規制した2020年の改正まで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="にせんじゅうはちねんの議論から、リーチサイトを規制した、にせんにじゅうねんの改正まで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【2020年】の改正まで", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】決定文にWordPressの検索｜星野ロミと漫画村",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-hoshino-romi-mangamura-gouhou-reverse-proxy.html",
    "summary": "漫画村を作った星野ロミ氏は、画像を自分のサーバーに置かず、よそにある画像をリバースプロキシで中継して見せているだけで、リンクを貼るのと同じだから法律に反していない、と考えてきた。2024年の東京地裁の判決文は、漫画村のサーバーが間に立って届けているとして送信可能化に当たると判断した。2025年の再審請求の決定文には WordPress の検索の処理まで出てくる。本人の考えと裁判所の判断を同じ重さで並べた電子書籍『星野ロミと漫画村』を1分で紹介するショート。",
    "keywords": ["星野ロミ", "漫画村", "リバースプロキシ", "CDN", "著作権法", "判決", "リーチサイト", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
