#!/usr/bin/env python3
"""2026-12-25 電子書籍『広告代理店が始めるAI検索対策と広告表現の点検』（シリーズ「AI時代に挑戦すべき新規事業」24冊目）の驚きショート
（記事: vibeblog の「広告代理店が使うAI検索対策と広告表現の点検のシステム設計」と X-Direct ブログの本の紹介）。
1・6場面目は H3（広告代理店の打ち合わせ）、2〜4場面目は架空の会社「クラゲ水道サービス」の見本のページと、それを診断した画面、5場面目は Mind の本のページ（価格の欄は外した）。
順位や AI に勧められることは約束しない。実在の会社の結果は出さない。価格は書かない。
画像は kbook-koukoku-ai-kensaku-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは khyogen-sales/kosatsu/h3_koukokudairiten_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-koukoku-ai-kensaku-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-koukokudairiten-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-koukoku-dairiten-ai-kensaku-taisaku-keihyoho-tenken-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="広告主の新しい悩み", headline="AIにうちが出てこない",
         narration="ChatGPTに聞いても、うちの会社が出てこない。広告代理店に、こんな相談が届く時代です。AI検索対策は、代理店の新しい仕事になります。",
         reading="チャットジーピーティーに聞いても、うちの会社が出てこない。広告代理店に、こんな相談が届く時代です。エーアイ検索対策は、代理店の新しい仕事になります。",
         telops=["「うちの会社が【出てこない】」", "代理店の【新しい仕事】"]),
    dict(bg=f"{A}/s_geo.jpg", bg_marks=[[10, 310, 1000, 130]], kicker="1 同じ物差しで診断", headline="何度測っても同じ点",
         narration="まず、ホームページの状態を、検索とAIの両方から診断します。判定に生成AIは使わないので、同じページなら同じ点。先月と比べられます。",
         reading="まず、ホームページの状態を、検索と、エーアイの両方から診断します。判定に、生成エーアイは使わないので、同じページなら同じ点。先月と、比べられます。",
         telops=["検索と【AIの両方】から", "判定に【生成AIを使わない】"]),
    dict(bg=f"{A}/s_sample.jpg", bg_marks=[[228, 250, 495, 40]], kicker="2 広告の言葉", headline="その「No.1」根拠は？",
         narration="これは架空の会社の見本です。地域ナンバーワン、業界最安値。昔からの言い方に、根拠の説明がないまま残っていることがあります。",
         reading="これは、架空の会社の見本です。地域ナンバーワン、業界さいやすね。昔からの言い方に、根拠の説明がないまま、残っていることがあります。",
         telops=["見本は【架空の会社】", "根拠の説明は【ありますか】"]),
    dict(bg=f"{A}/s_hyogen.jpg", bg_marks=[[20, 385, 815, 90]], kicker="3 言い切らない点検", headline="違反とは言わない",
         narration="点検で出すのは、確かめたほうがよい言葉と、その理由、直し方の案まで。違反かどうかは、弁護士や行政の窓口に確かめます。",
         reading="点検で出すのは、確かめたほうがよい言葉と、その理由、直し方の案まで。違反かどうかは、弁護士や、行政の窓口に確かめます。",
         telops=["理由と【直し方の案】まで", "判断は【専門家と窓口】へ"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[305, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="広告主の選び方、商品の作り方、収支の見本、約束の線引き、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、24冊目です。",
         reading="広告主の選び方、商品の作り方、収支の見本、約束の線引き、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうよんさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【24冊目】"]),
    dict(bg=H3, bg_start=4, kicker="広告代理店の新規事業", headline="順位は約束しない",
         narration="検索の順位も、AIに勧められることも、だれにも約束できません。約束するのは、見て、直して、記録すること。続きは、エクスブリッジのブログで。",
         reading="検索の順位も、エーアイに勧められることも、だれにも約束できません。約束するのは、見て、直して、記録すること。続きは、エクスブリッジのブログで。",
         telops=["約束は【見て・直して・記録】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「AIにうちが出てこない」が広告代理店の仕事になる｜AI検索対策と広告チェック",
    "blog_url": BLOG,
    "summary": "広告代理店が、いまの広告主に向けて、ホームページの SEO・AEO・GEO の診断、AI の答えに名前が挙がるかの記録、広告表現の点検、直し、月次の報告を1つのサービスとして始められる。判定に生成AI を使わないので、同じページなら同じ結果になり先月と比べられる。広告表現の点検は「確かめたほうがよい言葉」と理由・直し方の案までで、違反かどうかは弁護士や行政の窓口に確かめる。検索の順位や AI に勧められることは約束しない。画面の会社は架空の見本。電子書籍『広告代理店が始めるAI検索対策と広告表現の点検』（シリーズ「AI時代に挑戦すべき新規事業」24冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["広告代理店", "AI検索対策", "LLMO", "AEO", "GEO", "SEO診断", "景品表示法", "広告チェック", "No.1表示", "新規事業", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
