#!/usr/bin/env python3
"""2026-12-20 電子書籍『AI駆動 化学物質管理の始め方』の驚きショート（記事: vibeblog の「化学物質管理をシステムにする設計」と X-Direct ブログの本の紹介）。
1・6場面目は H3（明るい事務所で4冊のバインダーを片づけてノートPCの表を見る人）、2〜4場面目は公開デモ（架空の会社の見本）の画面、5場面目は Mind の本のページ（価格の欄は外した）。
事実は4製品の README・docs・デモと本の原稿のものだけ。価格は書かない。物質の有害性・分類・リスクの数値は書かない。
画像は kbook-kagaku-kanri/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-kagaku-kanri/kosatsu/h3_kagakukanri_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_kagakukanri.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-kagaku-kanri"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kagakukanri-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-kagaku-kanri-yottsu-no-daicho-jisha-server.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="1枚のSDSに3つの法令",
         narration="同じ塗料の1枚のSDSを、安衛法、化管法、消防法が、それぞれ別の問いで読みます。だから台帳も、法令ごとに分けました。",
         reading="同じ塗料の、いちまいのエスディーエスを、あんえいほう、かかんほう、しょうぼうほうが、それぞれ別の問いで読みます。だから台帳も、法令ごとに分けました。",
         telops=["1枚のSDSを【3つの法令】が読む", "台帳は【法令ごとに】"]),
    dict(bg=f"{A}/s_kagaku.jpg", bg_marks=[[5, 405, 1042, 72]], kicker="1 安衛法の問い", headline="一覧に載っているか",
         narration="安衛法の問いは、成分が法令の一覧に載っているか。見本の可塑剤は、令和9年4月1日から一覧に入る、と出ます。",
         reading="あんえいほうの問いは、成分が、法令の一覧に載っているか。見本の、かそざいは、れいわきゅうねん、しがつついたちから一覧に入る、と出ます。",
         telops=["一覧に【載っているか】", "【令和9年4月1日から】入る"]),
    dict(bg=f"{A}/s_prtr.jpg", bg_marks=[[5, 75, 1040, 82]], kicker="2 化管法の問い", headline="年に何キロ扱ったか",
         narration="化管法の問いは、年度と事業所で何キロ扱ったか。使用量に含有率を掛けて足し、届出の要件の目安を出します。",
         reading="かかんほうの問いは、年度と事業所で、なんキロ扱ったか。使用量に、がんゆうりつを掛けて足し、届出の要件の目安を出します。",
         telops=["使用量×【含有率】", "届出の【目安】を出す"]),
    dict(bg=f"{A}/s_kiken.jpg", bg_marks=[[14, 210, 1024, 94]], kicker="3 消防法の問い", headline="保管場所ごとに何倍",
         narration="消防法の問いは、保管場所ごとに指定数量の何倍あるか。記録した区分を超えそうな場所が、一覧の上に出ます。",
         reading="しょうぼうほうの問いは、保管場所ごとに、していすうりょうの、なんばいあるか。記録した区分を超えそうな場所が、一覧の上に出ます。",
         telops=["指定数量の【何倍】か", "【超えそう】が上に"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[320, 184, 360, 36]], kicker="4 AIと一緒に", headline="4つの台帳を本に",
         narration="分析データも含めた4つの台帳を自社サーバーに置く方法を、電子書籍にまとめました。AIが本を読んで、導入を手伝います。",
         reading="分析データも含めた、よっつの台帳を、自社サーバーに置く方法を、電子書籍にまとめました。エーアイが本を読んで、導入を手伝います。",
         telops=["【4つの台帳】を自社サーバーに", "AIが【本を読んで】手伝う"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 化学物質管理の始め方", headline="判断は人",
         narration="照合や区分は目安で、最終判断は化学物質管理者と、届出先、所轄の消防です。続きは、エクスブリッジのブログで。",
         reading="照合や区分は目安で、最終判断は、かがくぶっしつかんりしゃと、とどけでさき、しょかつの消防です。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【人】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】1枚のSDSを3つの法令が別々に読む｜化学物質管理の4つの台帳",
    "blog_url": BLOG,
    "summary": "同じ塗料の1枚の SDS を、安衛法は「成分が法令の一覧に載っているか」、化管法は「年度・事業所で何 kg 扱ったか」、消防法は「保管場所ごとに指定数量の何倍か」と、別々の問いで読む。Kurage の4つのシステム（化学物質管理台帳・PRTR・WDS 台帳・危険物 指定数量台帳・分析データ台帳）は法令と仕事ごとに台帳を分け、PHP と SQLite で自社サーバーに置く。電子書籍『AI駆動 化学物質管理の始め方』は、その置き方と使い方を AI が読める形でまとめた。照合や区分は目安で、最終判断は化学物質管理者・届出先・所轄の消防。",
    "keywords": ["化学物質管理", "化学物質管理者", "PRTR 届出", "指定数量", "SDS 管理", "AI駆動 化学物質管理の始め方", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
