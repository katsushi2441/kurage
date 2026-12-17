#!/usr/bin/env python3
"""2026-12-17 「Brain は AI に任せて、経営者は Mind を売る」の記事（AI経営・クラゲに脳はない・Kurage Mind）の驚きショート。
1・6場面目は H3（夕暮れの窓辺で白い表紙の本を胸に抱く経営者と、そばを漂う光るクラゲ）、2〜5場面目は記事の切り抜き。
数字・事実は vwork/blog/2026-12-17-ai-keiei-brain-ai-mind-uru.md のものだけ。価格は書かない。
画像は kurage/kosatsu/shot_20261217_mindsell.py → crop_20261217_mindsell.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_mindsell.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-mindsell"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mindsell-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-ai-keiei-brain-ai-mind-uru.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのAI経営", headline="経営者が売るのはMind",
         narration="Brain は AI に任せて、経営者は Mind を売る。AI の時代に経営者が何をすればよいのか、という問いへの答えです。",
         reading="ブレインは、エーアイに任せて、経営者は、マインドを売る。エーアイの時代に、経営者が何をすればよいのか、という問いへの、答えです。",
         telops=["【Brain】はAIに任せる", "経営者は【Mind】を売る"]),
    dict(bg=f"{A}/s_brain.jpg", bg_marks=[], kicker="1 Brainの仕事", headline="AIでどんどん安くなる",
         narration="調べる、まとめる、プログラムを書く。知識と処理の Brain の仕事は、これからもっと安く、もっと速くなっていきます。",
         reading="調べる、まとめる、プログラムを書く。知識と処理の、ブレインの仕事は、これからもっと安く、もっと速くなっていきます。",
         telops=["【知識と処理】の仕事", "もっと【安く速く】なる"]),
    dict(bg=f"{A}/s_mind.jpg", bg_marks=[], kicker="2 AIが持てないもの", headline="目的はAIが決めない",
         narration="AI が持てないのは Mind です。何のためにこの会社をやるのか。何をおかしいと思い、何を変えたいのか。誰のためにやるのか。",
         reading="エーアイが持てないのは、マインドです。何のために、この会社をやるのか。何をおかしいと思い、何を変えたいのか。誰のために、やるのか。",
         telops=["【何のために】やるのか", "何を【変えたい】のか"]),
    dict(bg=f"{A}/s_kurage.jpg", bg_marks=[], kicker="3 クラゲには脳がない", headline="だからKurage Mind",
         narration="クラゲには、実は脳がありません。体じゅうに広がった神経の網で動いています。クラゲに Brain はない。だから Kurage Mind です。",
         reading="クラゲには、実は、脳がありません。体じゅうに広がった、神経の網で、動いています。クラゲに、ブレインはない。だから、クラゲマインドです。",
         telops=["クラゲには【脳がない】", "だから【Kurage Mind】"]),
    dict(bg=f"{A}/s_store.jpg", bg_marks=[], kicker="4 Mindを本にする", headline="共感した人が応援する",
         narration="経営者の Mind を本にして、書いている途中の版から公開し、共感した人に応援してもらう。それが X-Direct Kurage Mind です。",
         reading="経営者のマインドを、本にして、書いている途中の版から公開し、共感した人に、応援してもらう。それが、エックスダイレクト、クラゲマインドです。",
         telops=["Mindを【本にする】", "共感した人が【応援】"]),
    dict(bg=H3, bg_start=4, kicker="AI経営", headline="経営者はMindを売る",
         narration="お客様が最後にその会社を選ぶ理由は、その会社の Mind にあります。続きは、エクスブリッジのブログで。",
         reading="お客様が最後に、その会社を選ぶ理由は、その会社の、マインドにあります。続きは、エクスブリッジのブログで。",
         telops=["選ばれる理由は【Mind】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】経営者が売るのは Mind｜AI経営",
    "blog_url": BLOG,
    "summary": "Brain は AI に任せて、経営者は Mind を売る。調べる・まとめる・作るといった Brain の仕事は AI でどんどん安く速くなる。AI が持てないのは、何のためにこの会社をやるのか、何をおかしいと思い何を変えたいのか、誰のためにやるのかという経営者の Mind。脳のないクラゲの名前を付けた X-Direct Kurage Mind は、経営者の Mind を本にして、共感した人に応援してもらう場所。AI 時代の経営を1分で話すショート。",
    "keywords": ["AI 経営", "経営者", "Mind", "Brain", "AI時代", "経営理念", "電子書籍", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
