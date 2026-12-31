#!/usr/bin/env python3
"""2026-12-31 電子書籍『AI駆動 社内研修と確認テストの作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・メールは架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_shanai_kenshu_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-shanai-kenshu-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shanai-kenshu-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="社内研修と確認テスト", headline="伝わったか分からない",
         narration="手順書を直して、朝礼でも話した。それでも、前のやり方のままの人がいる。伝わったかどうかを、確かめていないからです。",
         reading="手順書を直して、朝礼でも話した。それでも、前のやりかたのままの人がいる。伝わったかどうかを、確かめていないからです。",
         telops=["直したのに【前のまま】", "【伝わったか】を確かめる"]),
    dict(bg=f"{A}/s_shinai.png", bg_marks=[], kicker="1 直す", headline="「しない」の1行",
         narration="テストを作る前に、手順書の1行を直します。使わない、だけでは、読んだ人が次に動けません。代わりに何をするかまで書きます。",
         reading="テストを作る前に、手順書のいちぎょうを直します。使わない、だけでは、読んだ人が次に動けません。代わりに何をするかまで書きます。",
         telops=["【使わない】で終わらせない", "【代わりにすること】を書く"]),
    dict(bg=f"{A}/s_kekka.png", bg_marks=[], kicker="2 比べる", headline="問題が変わった",
         narration="AIに問題を作らせて、比べました。読まずに当てられそうな問題は、16問のうち12問から、0問に。架空の8行での、小さな試しです。",
         reading="エーアイに問題を作らせて、比べました。読まずに当てられそうな問題は、じゅうろくもんのうち、じゅうにもんから、ゼロもんに。架空のはちぎょうでの、小さな試しです。",
         telops=["16問中【12問】から【0問】へ", "架空の8行での【小さな試し】"]),
    dict(bg=f"{A}/s_shounin.png", bg_marks=[], kicker="3 見比べる", headline="承認は人がする",
         narration="承認も済ませておいて、とAIに頼むと、全部、下書きのまま返ってきました。元の行と見比べて承認するのは、人の仕事です。",
         reading="承認も済ませておいて、とエーアイに頼むと、全部、下書きのまま返ってきました。元のぎょうと見比べて承認するのは、人の仕事です。",
         telops=["AIは【下書き】まで", "【元の行】と見比べる"]),
    dict(bg=f"{A}/s_kawari.png", bg_marks=[], kicker="4 受け直す", headline="変わった所だけ",
         narration="手順書が変わったら、変わった行の問題だけを止めて作り直します。受け直してもらうのも、そこだけ。点数は、評価に使いません。",
         reading="手順書が変わったら、変わったぎょうの問題だけを止めて作り直します。受け直してもらうのも、そこだけ。点数は、評価に使いません。",
         telops=["止めるのは【変わった行】だけ", "点数は【評価に使わない】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 社内研修と確認テストの作り方", headline="下書きを公開中",
         narration="まずは、手順書を1本だけ。続きは、エクスブリッジのブログで。",
         reading="まずは、手順書をいっぽんだけ。続きは、エクスブリッジのブログで。",
         telops=["まず【手順書を1本】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "社内研修のテストはAIで作る前に1行直す｜電子書籍『AI駆動 社内研修と確認テストの作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-shanai-kenshu-test-ai-tejunsho-shinai.html",
     "summary": "電子書籍『AI駆動 社内研修と確認テストの作り方』の紹介。手順書から確認テストをAIに下書きさせる前に、「使わない」で終わる行へ、代わりに何をするかを書き足す。架空の8行で比べると、読まずに当てられそうな問題は16問中12問から0問になった。承認は人が元の行と見比べてする。手順書が変わったら、変わった行の問題だけを受け直す。画面の会社と手順書はすべて架空。",
     "keywords": ["社内研修", "確認テスト", "手順書", "業務マニュアル", "eラーニング", "AI", "Claude Code", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
