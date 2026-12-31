#!/usr/bin/env python3
"""2026-12-31 電子書籍『AI駆動 建築確認申請の書類づくりの始め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社・人・数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_kakunin_shinsei_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-kakunin-shinsei-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kakunin-shinsei-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="建築確認申請の書類づくり", headline="AIに測らせない",
         narration="図面をAIに読ませて、建築確認申請の書類を作りたい。その前に、決めておく線があります。",
         reading="図面をエーアイに読ませて、建築確認申請の書類を作りたい。その前に、決めておく線があります。",
         telops=["図面を【AIに読ませる】前に", "決めておく【線】がある"]),
    dict(bg=f"{A}/s_sen.png", bg_marks=[], kicker="1 資格の線", headline="設計は建築士",
         narration="設計と、申請の手続の代理は、建築士の仕事です。資格の無い人ができるのは、建築士の指示のもとでの、作成の補助までです。",
         reading="設計と、申請の手続きの代理は、建築士の仕事です。資格の無い人ができるのは、建築士の指示のもとでの、作成の補助までです。",
         telops=["設計と代理は【建築士】", "できるのは【作成の補助】まで"]),
    dict(bg=f"{A}/s_menseki.png", bg_marks=[], kicker="2 数はCADから", headline="計算は規則で",
         narration="AIは、図面の寸法を読み違えることがあります。面積はCADの値を使い、建ぺい率と容積率は、規則で計算します。数は架空の例です。",
         reading="エーアイは、図面の寸法を読み違えることがあります。面積は、キャドの値を使い、けんぺいりつと、容積率は、規則で計算します。数は架空の例です。",
         telops=["面積は【CADの値】", "計算は【規則】で"]),
    dict(bg=f"{A}/s_kuichigai.png", bg_marks=[], kicker="3 食い違いを探す", headline="同じ数か比べる",
         narration="面積表を直したのに、申請書の数は前のまま。同じはずの数が同じかを比べる仕事は、規則とAIがよく手伝えます。",
         reading="面積表を直したのに、申請書の数は前のまま。同じはずの数が、同じかを比べる仕事は、規則とエーアイが、よく手伝えます。",
         telops=["申請書の数が【前のまま】", "【同じ数か】を比べる"]),
    dict(bg=f"{A}/s_kakunin.png", bg_marks=[], kicker="4 建築士が確かめる", headline="変えると外れる",
         narration="建築士が確認した版だけを、提出用として出します。確認のあとで中身を変えると、確認は外れます。適法かどうかは、AIに言い切らせません。",
         reading="建築士が確認した版だけを、提出用として出します。確認のあとで中身を変えると、確認は外れます。適法かどうかは、エーアイに言い切らせません。",
         telops=["【確認した版】だけ提出用", "中身を変えると【外れる】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 建築確認申請の書類づくりの始め方", headline="下書きを公開中",
         narration="数はCADから、判断は建築士へ。続きは、エクスブリッジのブログで。",
         reading="数はキャドから、判断は建築士へ。続きは、エクスブリッジのブログで。",
         telops=["数は【CAD】、判断は【建築士】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "建築確認申請の書類づくりで、AIに図面を測らせない｜電子書籍『AI駆動 建築確認申請の書類づくりの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-kenchiku-kakunin-shinsei-ai-menseki-tenken.html",
     "summary": "電子書籍『AI駆動 建築確認申請の書類づくりの始め方』の紹介。設計と手続の代理は建築士の仕事で、資格の無い人ができるのは作成の補助まで。面積はCADの値を使い、建ぺい率と容積率は規則で計算し、AIには書類どうしの数の食い違い探しと指摘への回答の下書きを任せる。建築士が確認した版だけを提出用にし、中身を変えると確認が外れる。画面の会社・人・数はすべて架空。",
     "keywords": ["建築確認申請", "確認申請書", "建ぺい率", "容積率", "建築士", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
