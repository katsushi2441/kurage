#!/usr/bin/env python3
"""2027-01-02 電子書籍『お金で買えない社会の設計図 ― 生きる土台・信用・お金を分ける』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。計算は架空の10人の例。
個人や政党を責めない。株・投資をすすめない。お金が増えると約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_okane_to_shinyou.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-okane-to-shinyou-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-okane-to-shinyou-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="資本主義の次を考える", headline="同じ1万円",
         narration="人をだまして稼いだ1万円も、まじめに働いた1万円も、お店では同じ1万円です。",
         reading="人をだまして稼いだいちまんえんも、まじめに働いたいちまんえんも、お店では、同じいちまんえんです。",
         telops=["だました【1万円】も", "働いた【1万円】も同じ"]),
    dict(bg=f"{A}/s_sou.png", bg_marks=[], kicker="1 3つに分ける", headline="壁を作る",
         narration="この本の案は、3つに分けること。生きる土台は無条件に。信用は売り買いできない形に。お金は、その上の楽しみに。",
         reading="この本の案は、みっつに分けること。生きる土台は、無条件に。信用は、売り買いできない形に。お金は、その上の楽しみに。",
         telops=["【生きる土台】は無条件", "【信用】は売り買いできない"]),
    dict(bg=f"{A}/s_shinyou.png", bg_marks=[], kicker="2 信用の残し方", headline="点数にしない",
         narration="信用は点数にしません。した事だけを、分野ごとに残します。失敗した人が戻る道も、先に書いておきます。",
         reading="信用は、点数にしません。した事だけを、分野ごとに残します。失敗した人が戻る道も、先に書いておきます。",
         telops=["【点数】にしない", "【戻る道】を先に書く"]),
    dict(bg=f"{A}/s_sandan.png", bg_marks=[], kicker="3 AIに裁かせてよいか", headline="最後は人が見る",
         narration="複数のAIが全件を見て、意見が割れたら人へ。免許のように何かを奪うときは、本人が求めれば必ず人が見ます。",
         reading="複数のエーアイが、全件を見て、意見が割れたら、人へ。免許のように、何かを奪うときは、本人が求めれば、必ず人が見ます。",
         telops=["【複数のAI】が見る", "奪うときは【必ず人】"]),
    dict(bg=f"{A}/s_juunin.png", bg_marks=[], kicker="4 お金は足りるのか", headline="10人で計算",
         narration="全員に月7万円を配ると、だれが受け取り、だれが出すのか。架空の10人で計算し、反論も並べました。",
         reading="全員に、つき、ななまんえんを配ると、だれが受け取り、だれが出すのか。架空の、じゅうにんで計算し、反論も並べました。",
         telops=["【月7万円】を配ると", "【反論】も並べた"]),
    dict(bg=H3, bg_start=4, kicker="『お金で買えない社会の設計図』", headline="AIと議論した本",
         narration="1人の経営者の提案に、AIの反論をそのまま載せた本です。続きは、エクスブリッジのブログで。",
         reading="ひとりの経営者の提案に、エーアイの反論を、そのまま載せた本です。続きは、エクスブリッジのブログで。",
         telops=["【AIの反論】つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "資本主義の次を、AIの反論つきで考える｜電子書籍『お金で買えない社会の設計図 ― 生きる土台・信用・お金を分ける』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-koukai-rule-saiyou-nakusu-nuke-tenken.html",
     "summary": "電子書籍『お金で買えない社会の設計図 ― 生きる土台・信用・お金を分ける。AIとブロックチェーンで考える、資本主義の次』の紹介。生きる土台は無条件に、信用は分野ごとの事実の記録にして売り買いできない形に、お金はその上の楽しみと大変な仕事へのお礼に。複数のAIが全件を見て、割れたら人が見る段取り、全員に月7万円を配った場合の差し引き（架空の10人の計算）、AIの反論まで。1人の経営者の提案で、投資をすすめる本ではない。",
     "keywords": ["資本主義", "ベーシックインカム", "信用", "格差", "AI", "ブロックチェーン", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
