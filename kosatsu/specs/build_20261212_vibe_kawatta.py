#!/usr/bin/env python3
"""2026-12-12 電子書籍『AIシステム基盤の作り方』第15章「私のバイブコーディングは、こう変わった」の紹介ショート（驚き系）。
最初の2場面は H3 の実写（ホワイトボードで設計→AIに相談）、あとは製品のデモ画面と表紙。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261212_vibe_kawatta.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-12-vibe-coding-kawatta"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-vibe-coding-kawatta-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="バイブコーディング", headline="3段階で変わった",
         narration="AIにシステムを作らせる、バイブコーディング。私のやり方は、この1年で、3つの段階をたどりました。",
         reading="エーアイに、システムを作らせる、バイブコーディング。私のやり方は、このいちねんで、みっつの段階を、たどりました。",
         telops=["AIに作らせる【バイブコーディング】", "この1年で【3つの段階】"]),
    dict(bg=H3, bg_start=4, kicker="最初は", headline="頭の設計を作らせた",
         narration="最初は、頭で設計したシステムを、AIに作らせていました。速いけれど、設計に抜けがあると、建て増し旅館になります。",
         reading="最初は、頭で設計した、システムを、エーアイに作らせていました。はやいけれど、設計に抜けがあると、たてましりょかんに、なります。",
         telops=["頭の設計を【AIに作らせる】", "抜けがあると【建て増し旅館】"]),
    dict(bg=f"{A}/ask.png", bg_marks=[[292, 1680, 652, 208]], kicker="次は", headline="AIに相談する",
         narration="次に、AIに相談して、提案してもらうようになりました。この間、要件定義書は、1枚も書いていません。",
         reading="次に、エーアイに相談して、提案して、もらうように、なりました。このあいだ、ようけんていぎしょは、いちまいも、書いていません。",
         telops=["AIに【相談して提案してもらう】", "要件定義書は【1枚も書いていない】"]),
    dict(bg=f"{A}/korderdesk.jpg", bg_marks=[[352, 125, 190, 50]], kicker="いまは", headline="業務をAIと回す",
         narration="いまは、毎日の業務をAIと回しています。すると、AIのほうから、この業務はシステムにした方がいいと、提案が来ました。",
         reading="いまは、毎日の業務を、エーアイと、回しています。すると、エーアイのほうから、この業務は、システムにしたほうがいいと、提案が来ました。",
         telops=["毎日の業務を【AIと回す】", "AIが【システム化を提案】"]),
    dict(bg=f"{A}/kpricebook.jpg", bg_marks=[[352, 155, 170, 50]], kicker="その日のうちに", headline="システムが2つ",
         narration="4つの案から2つを選ぶと、その日のうちに、値付けと受発注のシステムができました。順番は、逆でもいいんです。",
         reading="よっつの案から、ふたつを選ぶと、その日のうちに、ねづけと、じゅはっちゅうの、システムが、できました。順番は、逆でもいいんです。",
         telops=["その日のうちに【2つのシステム】", "順番は【逆でもいい】"]),
    dict(bg=f"{A}/cover.jpg", bg_marks=[], kicker="電子書籍 準備中", headline="決めるのは人",
         narration="何を作るかは、業務が教えてくれる。決めるのは人です。この話を、電子書籍、AIシステム基盤の作り方に書きました。",
         reading="何を作るかは、業務が、教えてくれる。決めるのは、人です。この話を、電子書籍、エーアイシステムきばんの作り方に、書きました。",
         telops=["何を作るかは【業務が教える】", "電子書籍【準備中】"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【衝撃】AIが「この業務をシステムに」と提案してきた｜私のバイブコーディングは3段階で変わった",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-11-ai-system-kiban-ebook.html",
    "summary": "頭で設計したシステムをAIに作らせていたころから、AIに相談して提案してもらうようになり、いまは毎日の業務をAIと回す中で、AIが「この業務はシステムにした方がいい」と提案してきます。その日のうちに値付けと受発注のシステムができました。電子書籍『AIシステム基盤の作り方』第15章「私のバイブコーディングは、こう変わった」を1分で紹介するショート。",
    "keywords": ["バイブコーディング", "Claude Code", "AI駆動開発", "業務システム", "AIシステム基盤", "電子書籍", "要件定義"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
