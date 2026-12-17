#!/usr/bin/env python3
"""2026-12-17 電子書籍『AI検索に載るサイトの作り方』の驚きショート（記事: vibeblog 2026-12-17-llmo-taisaku-llms-txt-robots-txt-kouzouka-data）。
1・6場面目は H3（夕方の事務所でノートパソコンに質問すると、机の書類から光の糸が集まる）、2〜5場面目は Mind の本のページ・X-Direct の robots.txt・/mind/llms.txt・
Kurage Track & GEO & SEO のデモで www.exdirect.net を診断した結果（価格の欄は外す）。
事実は kbook-ai-search/manuscript と kmind/mind/inc/lib.php・kvcart/public/index.php・ktrackgeoseo の README のものだけ。
画像は kbook-ai-search/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_aisearch.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-aisearch"
A = f"kurage/kosatsu/assets/{SLUG}"
# H3 の5秒目からノートパソコンの上に読めない偽の文字のカードが出るので、0〜4.8秒を行って戻る形にした（同じ H3 から作る・2本目は作っていない）
#   ffmpeg -i h3-kosatsu-aisearch-8s.mp4 -filter_complex "[0:v]trim=0:4.8,setpts=PTS-STARTPTS,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[v]" -map "[v]" h3-kosatsu-aisearch-nocard.mp4
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aisearch-nocard.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-llmo-taisaku-llms-txt-robots-txt-kouzouka-data.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="AI検索に裏技なし",
         narration="ChatGPTの答えに自社が出るかどうか。特別な裏技はありません。土台は、検索エンジンに正しく載っていることです。",
         reading="チャットジーピーティーの答えに自社が出るかどうか。特別な裏技はありません。土台は、検索エンジンに正しく載っていることです。",
         telops=["特別な【裏技はない】", "土台は【検索に載ること】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="1 順番が決まっている", headline="SEO→AEO→GEO",
         narration="順番は、SEO、AEO、GEO。検索に載ってから、答えとして引用されやすい書き方、AIへの案内を足していきます。",
         reading="順番は、エスイーオー、エーイーオー、ジーイーオー。検索に載ってから、答えとして引用されやすい書き方、エーアイへの案内を足していきます。",
         telops=["土台は【SEO】", "その上に【AEO・GEO】"]),
    dict(bg=f"{A}/s_robots.jpg", bg_marks=[], kicker="2 robots.txt", headline="AIを止めていないか",
         narration="まず、AIのクローラーを止めていないか。名前を挙げた節には、管理画面を止める行も書き写します。そうしないと、何も止めていないことになります。",
         reading="まず、エーアイのクローラーを止めていないか。名前を挙げた節には、管理画面を止める行も書き写します。そうしないと、何も止めていないことになります。",
         telops=["AIのクローラーを【許可】", "止める行も【書き写す】"]),
    dict(bg=f"{A}/s_llms.jpg", bg_marks=[], kicker="3 llms.txt", headline="AI向けの要約",
         narration="llms.txtは、サイトの要点をAI向けにまとめたファイルです。当社は手で書かず、本の一覧から毎回作っています。",
         reading="エルエルエムエス・テキストは、サイトの要点をエーアイ向けにまとめたファイルです。当社は手で書かず、本の一覧から毎回作っています。",
         telops=["AI向けの【要約ファイル】", "一覧から【毎回つくる】"]),
    dict(bg=f"{A}/s_demo.jpg", bg_marks=[], kicker="4 診断で確かめる", headline="URLひとつで診断",
         narration="直したかどうかは、診断で確かめます。Kurage Track & GEO & SEOは、判定に生成AIを使わないので、同じページなら何度測っても同じ点です。",
         reading="直したかどうかは、診断で確かめます。クラゲ・トラック・アンド・ジオ・アンド・エスイーオーは、判定に生成エーアイを使わないので、同じページなら何度測っても同じ点です。",
         telops=["判定に【生成AIなし】", "直す前と後を【比べる】"]),
    dict(bg=H3, bg_start=4, kicker="AI検索に載るサイトの作り方", headline="AIの答えに出る",
         narration="検索に載り、AIに読まれ、答えに引用される。その順番を、AIが読める本にまとめました。続きは、エクスブリッジのブログで。",
         reading="検索に載り、エーアイに読まれ、答えに引用される。その順番を、エーアイが読める本にまとめました。続きは、エクスブリッジのブログで。",
         telops=["【AI検索に載るサイト】の作り方", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AI検索に裏技はない｜LLMO対策・AI検索に載るサイトの作り方",
    "blog_url": BLOG,
    "summary": "ChatGPT や Perplexity の答えに自社が出るための特別な裏技はなく、検索エンジンに正しく載ることが土台。SEO・AEO・GEO（LLMO）の順で、AI のクローラーを止めていない robots.txt、AI 向けの要約 llms.txt、判定に生成 AI を使わない診断で確かめる。電子書籍『AI検索に載るサイトの作り方』と Kurage Track & GEO & SEO を1分で紹介するショート。",
    "keywords": ["LLMO 対策", "AI検索 対策", "llms.txt", "robots.txt", "GEO", "AEO", "Kurage Track & GEO & SEO", "AI検索に載るサイトの作り方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
