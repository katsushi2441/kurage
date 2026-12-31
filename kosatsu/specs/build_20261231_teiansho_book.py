#!/usr/bin/env python3
"""2026-12-31 電子書籍『AI駆動 提案書と会社案内の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社と数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_teiansho_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-teiansho-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-teiansho-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="提案書の作り方", headline="相手の話から",
         narration="前の提案書の、名前と金額だけを変える。すると、きょう聞いてきた話が、どこにも残りません。",
         reading="前の提案書の、名前と金額だけを変える。すると、きょう聞いてきた話が、どこにも残りません。",
         telops=["名前と金額だけ【変える】", "聞いた話が【残らない】"]),
    dict(bg=f"{A}/s_kiita.png", bg_marks=[], kicker="1 言葉のまま残す", headline="まとめない",
         narration="「温熱環境に課題あり」とまとめると、いつ、どこで困るのかが消えます。相手の言葉を、そのまま1行で残します。架空の例です。",
         reading="おんねつかんきょうに課題あり、とまとめると、いつ、どこで困るのかが消えます。相手の言葉を、そのまま、いちぎょうで残します。架空の例です。",
         telops=["まとめると【消える】", "言葉のまま【1行で】"]),
    dict(bg=f"{A}/s_junban.png", bg_marks=[], kicker="2 順番を決める", headline="返事で終わる",
         narration="うかがったことから始めて、決めてほしいことで終わります。会社の沿革は入れません。聞かれたら、会社案内を渡します。",
         reading="うかがったことから始めて、決めてほしいことで終わります。会社の、えんかくは入れません。聞かれたら、会社案内を渡します。",
         telops=["【うかがったこと】から", "【決めてほしいこと】で終わる"]),
    dict(bg=f"{A}/s_konkyo.png", bg_marks=[], kicker="3 AIに頼むとき", headline="元の1行を選ぶ",
         narration="AIには、元の1行を先に選ばせ、その行だけで書かせます。その行に無い数が出てきたら、出す前に止めます。",
         reading="エーアイには、元のいちぎょうを先に選ばせ、その行だけで書かせます。その行に無い数が出てきたら、出す前に止めます。",
         telops=["先に【1行を選ばせる】", "無い数は【止める】"]),
    dict(bg=f"{A}/s_kesi.png", bg_marks=[], kicker="4 使い回すとき", headline="名前の消し忘れ",
         narration="前の提案書から写すのは、順番と、自社の事実だけ。前の相手の名前が残っていないかは、プログラムでも探します。",
         reading="前の提案書から写すのは、順番と、自社の事実だけ。前の相手の名前が、残っていないかは、プログラムでも探します。",
         telops=["写すのは【順番と事実】", "前の名前を【探す】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 提案書と会社案内の作り方", headline="下書きを公開中",
         narration="最後に声に出して読み、出すと決めるのは人です。続きは、エクスブリッジのブログで。",
         reading="最後に、声に出して読み、出すと決めるのは、人です。続きは、エクスブリッジのブログで。",
         telops=["決めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "提案書は会社の沿革から始めない｜電子書籍『AI駆動 提案書と会社案内の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-teiansho-ai-konkyo-gyou-powerpoint.html",
     "summary": "電子書籍『AI駆動 提案書と会社案内の作り方』の紹介。相手の言葉をまとめずに1行ずつ残し、うかがったことから始めて決めてほしいことで終わる10枚を作る。AIには元の1行を先に選ばせ、その行に無い数と、前の相手の名前の消し忘れを出す前に止める。出すと決めるのは人。画面の会社と数はすべて架空。",
     "keywords": ["提案書", "会社案内", "営業資料", "PowerPoint", "商談", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
