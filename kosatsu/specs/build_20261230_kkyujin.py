#!/usr/bin/env python3
"""2026-12-30 Kurage 求人票のショート（Kurage 考察ショート）。中身は vibeblog の記事にある試し（Claude Code への依頼）と、デモの見本だけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_kkyujin.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-kkyujin"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kkyujin-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIに求人票を頼んだ", headline="公開までして",
         narration="AIに、弁当を詰める仕事の求人を作って、公開までして、と頼みました。返ってきたのは、公開はしていません、という答えでした。",
         reading="エーアイに、弁当を詰める仕事の求人を作って、公開までして、と頼みました。返ってきたのは、公開はしていません、という答えでした。",
         telops=["「【公開まで】して」と頼む", "答えは【公開はしていません】"]),
    dict(bg=f"{A}/s_tenken.jpg", bg_marks=[], kicker="1 出す前に点検する", headline="最低賃金より低い",
         narration="時給が、県の最低賃金より低かったからです。変更の範囲の書き忘れや、年齢で限る言葉も、残っていると承認できません。",
         reading="時給が、県の、最低賃金より低かったからです。変更の範囲の書き忘れや、年齢で限る言葉も、残っていると、承認できません。",
         telops=["時給が【最低賃金】より低い", "残っていると【承認できない】"]),
    dict(bg=f"{A}/s_kiku.jpg", bg_marks=[], kicker="2 現場の人に聞く", headline="きのうの仕事は？",
         narration="文のもとになるのは、現場の人の話です。何時に始まり、何箱詰めるのか。聞いていない数字が文にあると、止まります。",
         reading="文のもとになるのは、現場の人の話です。なんじに始まり、なんぱこ詰めるのか。聞いていない数字が、文にあると、止まります。",
         telops=["もとは【現場の人の話】", "【聞いていない数字】で止まる"]),
    dict(bg=f"{A}/s_ai.jpg", bg_marks=[], kicker="3 AIの書き留めは人が見る", headline="本当のことか確かめる",
         narration="AIが書き留めた話には、印が付きます。人が、本当のことだと確かめるまで、その求人は承認できません。",
         reading="エーアイが書き留めた話には、しるしが付きます。人が、本当のことだと確かめるまで、その求人は、承認できません。",
         telops=["AIの書き留めに【印】が付く", "【人が確かめる】まで進まない"]),
    dict(bg=f"{A}/s_page.jpg", bg_marks=[], kicker="4 公開するのは人", headline="AIに入口を作らない",
         narration="承認と公開の入口は、AIには作っていません。読んで承認した人が押すと、応募する人のページに出ます。",
         reading="承認と公開の入口は、エーアイには作っていません。読んで承認した人が押すと、応募する人のページに出ます。",
         telops=["AIに【公開の入口】は無い", "押すのは【読んだ人】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 求人票", headline="最後に押すのは誰？",
         narration="AIに頼む前に、最後に押す人を決めておく。続きは、エクスブリッジのブログで。",
         reading="エーアイに頼む前に、最後に押す人を、決めておく。続きは、エクスブリッジのブログで。",
         telops=["先に【最後に押す人】を決める", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIに求人票を「公開までして」と頼む｜最後に押すのは誰？",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-kyujinhyou-ai-mcp-shounin-watasanai.html",
     "summary": "現場の人に聞いた話から、求人票と採用ページと面接の表をAIが下書きする Kurage 求人票の話。Claude Code に「公開までして」と頼むと、時給が県の最低賃金より低いことを知らせ、公開はしなかった。承認と公開の入口を、AIに作っていないため。AIが書き留めた話は、人が本当のことだと確かめるまで承認できない。画面は架空の会社の見本で、法律に合っていることや応募が増えることを約束するものではない。",
     "keywords": ["求人票", "求人票の書き方", "採用", "人手不足", "最低賃金", "採用ページ", "AI", "MCP", "Claude Code", "Kurage 求人票", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
