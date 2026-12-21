#!/usr/bin/env python3
"""2026-12-22 情シス向けの本の人気順（SELECTORY・2026年10月17日更新）の驚きショート。
記事: vibeblog「ひとり情シスの本が人気順に並ぶ理由」と X-Direct ブログ「情シス・社内SE向けの本 人気順14冊と読み方」。
誘導先は Mind の本2冊（ai-kiban・mind-vision）。価格は画面にも読み上げにも出さない。他社の本をけなさない。
1・6場面目は H3（明るい事務所で本棚から本を取り、小さなサーバーの横のノートPCに向かう情シスの担当者）、2〜5場面目は記事と Mind の本のページ。
画像は kvcart-sales/guide_jyoshisbook_20261222/kosatsu/caps.py → crop.py。H3 のプロンプトは同じフォルダの h3_jyoshisbook_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_jyoshisbook.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-jyoshisbook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jyoshisbook-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-hitori-jyoshis-hon-ninki-ai-jisha-system.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="9冊は2022年まで",
         narration="情シス向けの本の人気順を、発売の年で並べ直しました。上位10冊のうち9冊は、2017年から2022年の本でした。",
         reading="じょうシス向けの本の人気順を、発売の年で並べ直しました。上位じゅっさつのうち、きゅうさつは、にせんじゅうななねんから、にせんにじゅうにねんの本でした。",
         telops=["上位10冊のうち【9冊】", "【2017〜2022年】の本"]),
    dict(bg=f"{A}/s_ranking.jpg", bg_marks=[[55, 220, 262, 26], [55, 261, 282, 26], [55, 382, 610, 26], [55, 423, 462, 26], [55, 584, 216, 26]],
         kicker="1 いちばん多い悩み", headline="ひとり情シスが5冊",
         narration="14冊のうち5冊の題名に、ひとり情シスが入っています。パソコンの調達から問い合わせまで、1人で受け持つ会社は少なくありません。",
         reading="じゅうよんさつのうち、ごさつの題名に、ひとりじょうシスが入っています。パソコンの調達から問い合わせまで、ひとりで受け持つ会社は、少なくありません。",
         telops=["14冊中【5冊】が", "【ひとり情シス】"]),
    dict(bg=f"{A}/s_40.jpg", bg_marks=[[380, 203, 715, 26]], kicker="2 前提が変わった", headline="120時間で約40",
         narration="発注して守って回す前提が、変わりました。当社は、ある化学分析会社で、4か月、合わせて120時間で、約40の業務システムを作りました。",
         reading="発注して、守って回す前提が、変わりました。当社は、ある化学分析会社で、よんかげつ、合わせて、ひゃくにじゅうじかんで、やくよんじゅうの業務システムを作りました。",
         telops=["合わせて【120時間】", "約【40の業務システム】"]),
    dict(bg=f"{A}/s_kiban_mcp.jpg", bg_marks=[[362, 103, 326, 105]], kicker="3 AIシステム基盤の作り方", headline="AIが読む本",
         narration="電子書籍、AIシステム基盤の作り方は、AIが読める本です。Claude Codeに1行で足すと、AIが本を読んで説明しながら、システムを一緒に入れていきます。",
         reading="電子書籍、エーアイシステム基盤の作り方は、エーアイが読める本です。クロードコードに、いちぎょうで足すと、エーアイが本を読んで説明しながら、システムを一緒に入れていきます。",
         telops=["【AIが読める】電子書籍", "Claude Codeに【1行で足す】"]),
    dict(bg=f"{A}/s_vision.jpg", bg_marks=[[320, 14, 420, 76]], kicker="4 Mindのビジョン", headline="BrainよりMind",
         narration="調べる、まとめるは、AIに任せられます。AIが持てないのは、何を変えたいかという想いです。その考えを、Mindのビジョンという本にしました。",
         reading="調べる、まとめるは、エーアイに任せられます。エーアイが持てないのは、何を変えたいかという想いです。その考えを、マインドのビジョンという本にしました。",
         telops=["Brainは【AIに任せる】", "残るのは【Mind】"]),
    dict(bg=H3, bg_start=4, kicker="情シスの仕事の変わり目", headline="AIを、もう一人の担当に",
         narration="ひとり情シスでも、AIをもう一人の担当にして、社内のシステムを自社で入れて育てられます。続きは、エクスブリッジのブログで。",
         reading="ひとりじょうシスでも、エーアイを、もう一人の担当にして、社内のシステムを、自社で入れて育てられます。続きは、エクスブリッジのブログで。",
         telops=["システムを【自社で入れて育てる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】情シスの人気本、上位10冊中9冊は2022年まで｜ひとり情シスとAI",
    "blog_url": BLOG,
    "summary": "SELECTORY の「情シス・社内SEのおすすめ本」（2026年10月17日更新・口コミや紹介数をもとにしたサイト独自の順位）の14冊を発売の年で並べると、上位10冊のうち9冊は2017〜2022年の本で、14冊のうち5冊の題名に「ひとり情シス」が入る。生成 AI と Claude Code で、社内の業務システムを自社で作って育てられるようになり、当社はある化学分析会社で4か月・合わせて120時間で約40の業務システムを作った。電子書籍『AIシステム基盤の作り方』は AI が読める本で、Claude Code に1行で足すと AI が本を読んで説明しながらシステムを入れていく。『X-Direct Kurage Mindのビジョン』は、Brain は AI に任せ、AI が持てない Mind を本にして届ける考え方の本。",
    "keywords": ["ひとり情シス", "情シス 本", "社内SE 本", "情シス AI", "AIシステム基盤の作り方", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
