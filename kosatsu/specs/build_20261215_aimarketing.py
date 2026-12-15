#!/usr/bin/env python3
"""2026-12-15 電子書籍『AI駆動マーケティングの始め方』の驚きショート。
1・6場面目は H3（海辺の小さな店の上に、灯台のように浮かぶクラゲ。水面に光の棒グラフ）、
2〜5場面目は公開デモ（proto.exbridge.jp の kbibase・ktrackgeoseo・kseccheck・ksecwatch）の画面。
中身は記事と本で確かめたこと（価格は入れない）。画面の撮り方は kbook-aimarketing/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261215_aimarketing.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-15-aimarketing"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aimarketing-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのアクセス解析", headline="訪問の8割近くが巡回",
         narration="アクセス解析の訪問数が、増えていました。中身を調べると、8割近くは、人ではなく、巡回のロボット。数字は、数え方を決めてから見ないと、読み違えます。",
         reading="アクセス解析の、訪問数が、増えていました。中身を調べると、はちわり近くは、人ではなく、巡回のロボット。数字は、数え方を決めてから見ないと、読み違えます。",
         telops=["訪問の【8割近く】がロボット", "先に【数え方】を決める"]),
    dict(bg=f"{A}/s_bi.jpg", bg_marks=[], kicker="1 数字を並べて測る", headline="集計はAIに任せる",
         narration="広告費、検索の言葉、来た人、受注。別々の場所にある数字を、同じ場所に並べます。集計はAIが作り、人が確かめたものだけが、ダッシュボードに出ます。",
         reading="広告費、検索の言葉、来た人、受注。別々の場所にある数字を、同じ場所に並べます。集計は、エーアイが作り、人が確かめたものだけが、ダッシュボードに出ます。",
         telops=["【広告・検索・受注】を同じ場所に", "【人が確かめた数字】だけ共有"]),
    dict(bg=f"{A}/s_geo.jpg", bg_marks=[], kicker="2 見つけてもらう", headline="AI検索まで診断",
         narration="いまは、ChatGPTなどのAIに聞いて、会社を探す人が増えました。検索と、AI検索での見つかりやすさを、URLひとつで診断します。何度測っても、同じ結果です。",
         reading="いまは、チャットジーピーティーなどの、エーアイに聞いて、会社を探す人が増えました。検索と、エーアイ検索での、見つかりやすさを、ユーアールエルひとつで、診断します。何度測っても、同じ結果です。",
         telops=["【SEO・AEO・GEO】をまとめて", "何度測っても【同じ結果】"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[], kicker="3 外から守りを診断", headline="URLだけで守りを見る",
         narration="集客しても、サイトが危ないままでは、お客様を呼べません。通信の暗号化、古い部品、入力欄の送り先。外から見える守りを、URLを入れるだけで診断します。",
         reading="集客しても、サイトが危ないままでは、お客様を呼べません。通信の暗号化、古い部品、入力欄の送り先。外から見える守りを、ユーアールエルを入れるだけで、診断します。",
         telops=["【URLを入れるだけ】で診断", "【古い部品・入力欄】まで見る"]),
    dict(bg=f"{A}/s_watch.jpg", bg_marks=[], kicker="4 書き換えを見張る", headline="毎時見張って知らせる",
         narration="サイトのファイルが、書き換えられていないか。覚えのないファイルが、置かれていないか。毎時見張って、見つけたら、メールで知らせます。",
         reading="サイトのファイルが、書き換えられていないか。覚えのないファイルが、置かれていないか。まいじ見張って、見つけたら、メールで知らせます。",
         telops=["【毎時】ファイルを見張る", "見つけたら【メールで知らせる】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動マーケティング", headline="4つを1冊の本に",
         narration="測る、見つけてもらう、診断する、見張る。この4つをAIと毎日回す進め方を、1冊の本にしました。AI駆動マーケティングの始め方。続きは、エクスブリッジのブログで。",
         reading="測る、見つけてもらう、診断する、見張る。このよっつを、エーアイと毎日回す進め方を、いっさつの本にしました。エーアイくどうマーケティングの、はじめかた。続きは、エクスブリッジのブログで。",
         telops=["【AI駆動マーケティングの始め方】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】アクセス解析の訪問の8割近くが巡回ロボット｜AI駆動マーケティングの始め方",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-15-access-kaiseki-bot-ai-kudo-marketing.html",
    "summary": "アクセス解析の訪問数が増えていたので調べたら、8割近くは巡回のロボットだった。広告・検索・受注の数字を同じ場所に並べて AI に集計させ、検索と AI 検索での見つかりやすさを診断し、サイトの守りと書き換えまで毎日見る「AI駆動マーケティング」。その進め方をまとめた電子書籍『AI駆動マーケティングの始め方』を1分で紹介するショート。",
    "keywords": ["AI駆動マーケティング", "アクセス解析", "ボット", "AI検索対策", "GEO", "SEO", "BI", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
