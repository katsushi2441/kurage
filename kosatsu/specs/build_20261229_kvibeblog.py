#!/usr/bin/env python3
"""2026-12-29 製品 Kurage VibeBlog のショート（Kurage 考察ショート）。中身は記事にあるものだけ。価格は書かない。画面の会社は架空。"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kvibeblog"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kvibeblog-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のブログをAIで", headline="無い実績が混ざる",
         narration="会社のブログをAIに頼んだら、やっていない仕事が、実績として書いてありました。そのまま出せば、会社の言葉になります。",
         reading="会社のブログをエーアイに頼んだら、やっていない仕事が、実績として書いてありました。そのまま出せば、会社の言葉になります。",
         telops=["やっていない仕事が【実績】に", "出せば【会社の言葉】になる"]),
    dict(bg=f"{A}/s_jisseki.png", bg_marks=[], kicker="1 困りごと", headline="頼むと作ってくる",
         narration="実績も入れて、と頼むと、AIは実績を作ります。築30年の家の窓を全部張り替えた。そんな話は、伝えていません。",
         reading="実績も入れて、と頼むと、エーアイは実績を作ります。ちく、さんじゅうねんの家の窓を、全部張り替えた。そんな話は、伝えていません。",
         telops=["AIが【実績】を作る", "そんな話は【伝えていない】"]),
    dict(bg=f"{A}/s_neta.png", bg_marks=[], kicker="2 先に書く", headline="聞かれたことから",
         narration="先に、お客様に聞かれたことと、会社の事実を書きます。AIには、その中身で下書きを頼みます。",
         reading="先に、お客様に聞かれたことと、会社の事実を書きます。エーアイには、その中身で、下書きを頼みます。",
         telops=["【聞かれたこと】を書く", "【会社の事実】を並べる"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="3 止める", headline="無い数字は止まる",
         narration="事実に無い数字が混ざると、赤く出て、承認できません。数字の無い作り話は止められないので、最後は人が読みます。",
         reading="事実に無い数字が混ざると、赤く出て、承認できません。数字の無い作り話は、止められないので、最後は人が読みます。",
         telops=["【事実に無い数字】で止まる", "最後は【人が読む】"]),
    dict(bg=f"{A}/s_mcp.png", bg_marks=[], kicker="4 分ける", headline="公開するのは人",
         narration="AIからつないで、下書きと点検までできます。承認と公開の入口は、AIには作っていません。",
         reading="エーアイからつないで、下書きと点検まで、できます。承認と公開の入口は、エーアイには作っていません。",
         telops=["AIは【下書きと点検】まで", "承認と公開は【人だけ】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage VibeBlog", headline="デモを公開中",
         narration="まず、今日の電話で聞かれたことを、1つメモしてみませんか。続きは、エクスブリッジのブログで。",
         reading="まず、今日の電話で聞かれたことを、ひとつ、メモしてみませんか。続きは、エクスブリッジのブログで。",
         telops=["今日【聞かれたこと】をメモ", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のブログをAIに書かせると、無い実績が混ざる｜事実に無い数字を止める Kurage VibeBlog",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-kaisha-blog-ai-jisseki-suuji-tomeru.html",
     "summary": "会社のブログをAIに頼むと、やっていない仕事が実績として混ざることがある。お客様に聞かれたことと会社の事実を先に書き、AIの下書きにある数字を突き合わせ、事実に無ければ承認を止める。数字の無い作り話は止められないので、最後は人が読む。AIは下書きと点検までで、承認と公開は人だけ。画面の会社はすべて架空。",
     "keywords": ["会社ブログ", "AI", "ブログの書き方", "MCP", "Claude Code", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
