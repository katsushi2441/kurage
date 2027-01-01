#!/usr/bin/env python3
"""2027-01-01 電子書籍『AI駆動 おすすめ診断の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の店と商品は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_osusume_shindan.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-osusume-shindan-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-osusume-shindan-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="おすすめ診断の作り方", headline="質問で選ぶ",
         narration="「どれがいいですか」と聞かれたら、店では質問をして、棚から1つ渡します。この会話を、ホームページのページにします。",
         reading="どれがいいですか、と聞かれたら、店では質問をして、棚からひとつ渡します。この会話を、ホームページのページにします。",
         telops=["店では【質問で返す】", "その会話を【ページに】"]),
    dict(bg=f"{A}/s_kiku.png", bg_marks=[], kicker="1 質問を書き出す", headline="棚から2つ取る",
         narration="詳しい人に、商品を2つ並べて聞きます。どんな人なら、どちらを渡しますか。答えの中に、質問と規則が入っています。例は架空の店です。",
         reading="詳しい人に、商品をふたつ並べて聞きます。どんな人なら、どちらを渡しますか。答えの中に、質問と、きそくが入っています。例は架空の店です。",
         telops=["【2つ】並べて聞く", "質問と規則が【見つかる】"]),
    dict(bg=f"{A}/s_ten.png", bg_marks=[], kicker="2 結果を決める", headline="足す・外す",
         narration="合う商品には点を足し、合わない商品は外します。結果はAIに決めさせません。同じ答えなら、いつも同じ商品が出ます。",
         reading="合う商品には点を足し、合わない商品は外します。結果は、エーアイに決めさせません。同じ答えなら、いつも同じ商品が出ます。",
         telops=["合えば【点を足す】", "合わなければ【外す】"]),
    dict(bg=f"{A}/s_zenbu.png", bg_marks=[], kicker="3 公開の前に", headline="全部ためす",
         narration="5つの質問で、答え方は96通り。全部を計算すると、出てこない商品や、1つの商品への偏りが見えます。これは、わざと偏らせた例です。",
         reading="いつつの質問で、答え方は、きゅうじゅうろく通り。全部を計算すると、出てこない商品や、ひとつの商品への、かたよりが見えます。これは、わざと、かたよらせた例です。",
         telops=["答えを【全部ためす】", "【偏り】が見える"]),
    dict(bg=f"{A}/s_nai.png", bg_marks=[], kicker="4 合うものが無いとき", headline="無いと伝える",
         narration="合うものが無い答えもあります。近いものを無理に出さず、無いと伝えて、店への相談を案内します。",
         reading="合うものが無い答えもあります。近いものを無理に出さず、無いと伝えて、店への相談を案内します。",
         telops=["無理に【出さない】", "【相談】を案内する"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 おすすめ診断の作り方", headline="下書きを公開中",
         narration="AIには下書きと点検を頼み、公開を決めるのは人です。続きは、エクスブリッジのブログで。",
         reading="エーアイには下書きと点検を頼み、公開を決めるのは、人です。続きは、エクスブリッジのブログで。",
         telops=["公開を決めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "おすすめ診断は、点と「外す」で決める｜電子書籍『AI駆動 おすすめ診断の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-osusume-shindan-kisoku-zen-kumiawase.html",
     "summary": "電子書籍『AI駆動 おすすめ診断の作り方』の紹介。店で聞いている質問を書き出し、答えごとに合う商品へ点を足し、合わない商品は外す。結果をAIに決めさせず、公開の前に全部の答えをためして、出てこない商品と偏りを見つける。合うものが無いときは、無いと伝える。公開を決めるのは人。画面の店と商品はすべて架空。",
     "keywords": ["おすすめ診断", "商品診断", "ホームページ", "接客", "商品選び", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
