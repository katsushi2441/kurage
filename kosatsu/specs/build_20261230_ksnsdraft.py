#!/usr/bin/env python3
"""2026-12-30 Kurage SNS下書きのショート（Kurage 考察ショート）。中身は vibeblog の記事と、デモの見本だけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_ksnsdraft.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-ksnsdraft"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ksnsdraft-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIにSNSの投稿を頼む", headline="全部、同じ終わり方",
         narration="AIに会社のSNSの投稿を頼んだら、どれも電話番号で終わりました。10件書かせて、10件ともです。",
         reading="エーアイに、会社のエスエヌエスの投稿を頼んだら、どれも、電話番号で終わりました。じゅっけん書かせて、じゅっけんともです。",
         telops=["10件中【10件】に電話番号", "どれも【同じ終わり方】"]),
    dict(bg=f"{A}/s_hikaku.jpg", bg_marks=[], kicker="1 禁じてみる", headline="決まりは効かない",
         narration="誘いで終わらない、と決まりに書いても、番号は残りました。渡す材料から番号を外すと、0件になりました。",
         reading="誘いで終わらない、と決まりに書いても、番号は残りました。渡す材料から、番号を外すと、ゼロ件になりました。",
         telops=["禁じても【10件に残る】", "渡さなければ【0件】"]),
    dict(bg=f"{A}/s_neta.jpg", bg_marks=[], kicker="2 渡すもの", headline="本当にあったこと",
         narration="AIに渡すのは、仕事の中で本当にあったことです。聞かれたこと、断ったこと。1つの投稿に、1つだけ。",
         reading="エーアイに渡すのは、仕事の中で、本当にあったことです。聞かれたこと、断ったこと。ひとつの投稿に、ひとつだけ。",
         telops=["【聞かれたこと】【断ったこと】", "1つの投稿に【話は1つ】"]),
    dict(bg=f"{A}/s_list.jpg", bg_marks=[], kicker="3 出す前に", headline="機械が止める",
         narration="元の話に無い数字、違う曜日、お客様の名前。見つかったら、直すまで先へ進めません。",
         reading="元の話に無い数字。違う曜日。お客様の名前。見つかったら、直すまで、先へ進めません。",
         telops=["【元の話に無い数字】を止める", "【直すまで】進めない"]),
    dict(bg=f"{A}/s_ok.jpg", bg_marks=[], kicker="4 最後は", headline="人が読んで、出す",
         narration="人が全文を読むと、文を写すボタンが出ます。投稿するのも、人です。AIには、投稿する入口がありません。",
         reading="ひとが全文を読むと、文を写すボタンが出ます。投稿するのも、ひとです。エーアイには、投稿する入口が、ありません。",
         telops=["読んだ文だけ【写せる】", "投稿するのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage SNS下書き", headline="渡したものを見直す",
         narration="AIの文が気に入らないときは、渡したものを読み返してみてください。続きは、エクスブリッジのブログで。",
         reading="エーアイの文が、気に入らないときは、渡したものを、読み返してみてください。続きは、エクスブリッジのブログで。",
         telops=["【渡したもの】を読み返す", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIのSNS投稿が全部電話番号で終わった｜禁じるより渡さない",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-ai-sns-toukou-denwa-bangou-watasanai.html",
     "summary": "会社のSNSの投稿をAIに下書きさせたら、10件とも電話番号で終わった話。決まりで禁じても残り、渡す材料から外すと0件になった。Kurage SNS下書きは、本当にあったことから下書きし、元の話に無い数字やお客様の名前を出す前に止め、人が読んだ文だけを写せる。投稿は人が行う。画面は架空の会社の見本で、実際の会社の投稿では、まだ試していない。",
     "keywords": ["SNS", "SNS投稿", "AI", "プロンプト", "Instagram", "企業アカウント", "業務効率化", "MCP", "Claude Code", "Kurage SNS下書き", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
