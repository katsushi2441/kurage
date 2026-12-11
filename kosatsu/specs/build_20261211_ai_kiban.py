#!/usr/bin/env python3
"""2026-12-11 の「電子書籍『AIシステム基盤の作り方』を準備しています」の紹介ショート（驚き系・11/23 PHORLIX と同じ型）。
場面の画像は本の表紙・挿絵（kbook-ai-kiban/outputs/images・cover）をそのまま使う。最初の場面だけ H3 の実写。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261211_ai_kiban.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-11-ai-system-kiban-ebook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ai-system-kiban-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="AIを入れたのに", headline="業務が変わらない",
         narration="Copilot や Claude Code を入れたのに、会社の業務はほとんど変わらない。その理由は、AIの側にはありません。",
         reading="コパイロットや、クロードコードを、入れたのに、会社の業務は、ほとんど、変わらない。その理由は、エーアイの側には、ありません。",
         telops=["AIを入れても【業務は変わらない】", "理由は【AIの側にない】"]),
    dict(bg=f"{A}/layers.png", bg_marks=[[30, 40, 760, 555]], kicker="足りないのは", headline="AIシステム基盤",
         narration="足りないのは、AIが直接扱える業務システムと、その入口。そして会社の決まりを書いた手順書です。",
         reading="足りないのは、エーアイが、直接扱える、業務システムと、その入口。そして、会社の決まりを書いた、手順書です。",
         telops=["AIが届く【業務システム】", "会社の決まりを【手順書】に"]),
    dict(bg=f"{A}/kaimail.jpg", bg_marks=[[942, 100, 300, 422]], kicker="たとえばメール", headline="AIが列を動かす",
         narration="メールは、要対応、相手待ち、完了のカードに。AIが読んで下書きを作り、送るのは、人が送ってと言ったときだけです。",
         reading="メールは、ようたいおう、あいてまち、かんりょうの、カードに。エーアイが、読んで、下書きを作り、送るのは、人が、送ってと言ったときだけです。",
         telops=["AIが【下書き】まで", "送るのは【人が決める】"]),
    dict(bg=f"{A}/kbibase_ads.jpg", bg_marks=[[370, 568, 575, 165]], kicker="広告の分析も", headline="AIに日本語で聞く",
         narration="広告費と売上を、税込にそろえて比べる。数え方の決まりを書いておけば、AIは毎回それを守って集計します。",
         reading="広告費と、売上を、ぜいこみに、そろえて、比べる。数え方の決まりを、書いておけば、エーアイは、毎回それを守って、集計します。",
         telops=["広告費と売上を【税込でそろえる】", "数え方は【定義集】に"]),
    dict(bg=f"{A}/kplaybook.jpg", bg_marks=[[352, 337, 896, 125]], kicker="いちばん大事", headline="AI手順書",
         narration="いちばん大事なのが、AI手順書。AIは作業の前にそれを読み、1行ずつ記録しながら進めます。",
         reading="いちばん大事なのが、エーアイ手順書。エーアイは、作業の前に、それを読み、いちぎょうずつ、記録しながら、進めます。",
         telops=["芯は【AI手順書】", "【1行ずつ】記録が残る"]),
    dict(bg=f"{A}/cover.jpg", bg_marks=[], kicker="電子書籍 準備中", headline="4か月で約40",
         narration="4か月、120時間で、約40の業務システムを作った実例をまとめた電子書籍を準備中。続きはエクスブリッジのブログで。",
         reading="よんかげつ、ひゃくにじゅうじかんで、やく、よんじゅうの、業務システムを、作った実例を、まとめた、電子書籍を、準備中。続きは、エクスブリッジの、ブログで。",
         telops=["【120時間】で【約40】のシステム", "電子書籍【準備中】"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【衝撃】AIを入れても業務が変わらない理由｜電子書籍『AIシステム基盤の作り方』準備中",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-11-ai-system-kiban-ebook.html",
    "summary": "Copilot や Claude Code を入れても、会社の業務はなかなか変わりません。足りないのは、AIが直接扱える業務システムと、会社の決まりを書いたAI手順書です。4か月・120時間で約40の業務システムを作った実例をまとめた電子書籍『AIシステム基盤の作り方』を準備しています。1分で紹介するショート。",
    "keywords": ["AIシステム基盤", "AI 業務自動化", "電子書籍", "MCP", "AI手順書", "業務システム", "Claude Code"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
