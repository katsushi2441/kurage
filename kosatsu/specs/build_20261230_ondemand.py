#!/usr/bin/env python3
"""2026-12-30 Kurage Mind On Demand のショート（Kurage 考察ショート）。中身は vibeblog の記事と、本番の応募のページだけ。金額は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_ondemand.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-ondemand"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ondemand-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="読みたい本が見つからない", headline="なら、頼んでみる",
         narration="調べたいことがあるのに、ちょうどよい本が無い。それなら、読みたい本を、先に伝えてみませんか。",
         reading="調べたいことがあるのに、ちょうどよい本が無い。それなら、読みたい本を、先に伝えてみませんか。",
         telops=["ちょうどよい本が【無い】", "読みたい本を【先に伝える】"]),
    dict(bg=f"{A}/s_hero.jpg", bg_marks=[], kicker="Kurage Mind On Demand", headline="応募すると本になる",
         narration="こんな本がほしい、と応募すると、Kurage出版が、実際に動かして確かめたうえで、電子書籍にします。応募に費用はかかりません。",
         reading="こんな本がほしい、と応募すると、クラゲ出版が、実際に動かして確かめたうえで、電子書籍にします。応募に、費用はかかりません。",
         telops=["【読みたい本】を応募する", "【確かめて】から本にする"]),
    dict(bg=f"{A}/s_steps.jpg", bg_marks=[], kicker="売れたら", headline="半分が応募した人へ",
         narration="その本が売れると、税別価格の半分を、応募した方にお礼としてお渡しします。ご自身で買った分も、数えます。",
         reading="その本が売れると、税別価格の半分を、応募した方に、お礼としてお渡しします。ご自身で買った分も、数えます。",
         telops=["売れたら【半分】をお礼に", "【自分で買った分】も数える"]),
    dict(bg=f"{A}/s_books.jpg", bg_marks=[], kicker="これまでの例", headline="声から生まれた本",
         narration="Claude Codeの仕事術や、QRコードの業務システムの本も、こういう本がほしい、という声から生まれました。",
         reading="クロードコードの仕事術や、キューアールコードの業務システムの本も、こういう本がほしい、という声から生まれました。",
         telops=["【Claude Code】の仕事術", "【声にこたえて】作った本"]),
    dict(bg=f"{A}/s_share.jpg", bg_marks=[], kicker="考え方", headline="AIの力を分かち合う",
         narration="読みたい人が題を出し、当社が書き、読んだ人が広める。電子書籍を通じて、AIの力の恩恵を、みんなで分かち合います。",
         reading="読みたい人が題を出し、当社が書き、読んだ人が広める。電子書籍を通じて、エーアイの力の恩恵を、みんなで分かち合います。",
         telops=["題を出す人と【分け合う】", "AIの力を【みんなで】"]),
    dict(bg=H3, bg_start=4, kicker="みんなで作る電子書籍", headline="読みたい本は？",
         narration="あなたが読みたい本は、何ですか。続きは、エクスブリッジのブログで。",
         reading="あなたが読みたい本は、何ですか。続きは、エクスブリッジのブログで。",
         telops=["あなたの【読みたい本】は？", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "読みたい本を応募すると本になる｜売れたら半分が応募した人へ",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-yomitai-hon-oubo-ureta-hanbun-daichou.html",
     "summary": "読みたい電子書籍を応募すると、Kurage 出版が実際に動かして確かめたうえで本にする Kurage Mind On Demand の話。応募に費用はかからず、その本が売れると税別価格の50%を応募した方にお礼として渡す。応募した本人が買った分も数える。作るかどうかは当社が決める。本番での応募は、まだ1件も起きていない。",
     "keywords": ["電子書籍", "読みたい本", "応募", "オンデマンド出版", "Claude Code", "AI", "Kurage Mind", "Kurage 出版", "Kurage Mind On Demand", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
