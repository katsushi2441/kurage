#!/usr/bin/env python3
"""2026-12-31 電子書籍『倒産のすすめ ― 会社を捨てても、人生は捨てるな』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の金額はすべて架空の例。
不安をあおる言い方・断定をしない。法律の答えは言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_tousan_no_susume_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-tousan-no-susume-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tousan-no-susume-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社を続けるか、畳むか", headline="数にして相談へ",
         narration="資金繰りが苦しいとき、続けるか畳むかを、1人で考え続けてしまいます。先に、数を表にします。",
         reading="資金繰りが苦しいとき、続けるか、たたむかを、ひとりで考え続けてしまいます。先に、数を表にします。",
         telops=["【1人で】考え続けない", "先に【数を表に】"]),
    dict(bg=f"{A}/s_motsu.png", bg_marks=[], kicker="1 何か月もつか", headline="残高が尽きる月",
         narration="1つ目は、資金繰りの表です。残高420万円の架空の例では、月末の残高が0を下回るのは、6月でした。",
         reading="ひとつめは、資金繰りの表です。残高、よんひゃくにじゅうまんえんの、架空の例では、月末の残高が、ゼロを下回るのは、ろくがつでした。",
         telops=["残高が【0を下回る月】", "架空の例では【6月】"]),
    dict(bg=f"{A}/s_tatamu.png", bg_marks=[], kicker="2 畳むのに要るお金", headline="もっと手前の月",
         narration="会社を畳むのにも、お金が要ります。社員の最後の給料、店を返す費用。このお金が残っている最後の月は、同じ例で2月でした。",
         reading="会社をたたむのにも、お金が要ります。社員の最後の給料、店を返す費用。このお金が残っている最後の月は、同じ例で、にがつでした。",
         telops=["畳むのにも【お金が要る】", "残る最後の月は【2月】"]),
    dict(bg=f"{A}/s_hoshou.png", bg_marks=[], kicker="3 借入と保証", headline="保証を一覧に",
         narration="3つ目は、借入と保証の一覧です。だれが、いくら保証しているか。保証を整理する道も、公的な資料にあります。",
         reading="みっつめは、借り入れと保証の一覧です。だれが、いくら保証しているか。保証を整理する道も、公的な資料にあります。",
         telops=["だれが【いくら保証】", "【整理する道】もある"]),
    dict(bg=f"{A}/s_an.png", bg_marks=[], kicker="4 表を一緒に見る", headline="決めるのは本人",
         narration="表はシステムに入れて、家族や相談相手と見ます。AIが出すのは、直す案まで。続けるか畳むかを決めるのは、ご本人です。",
         reading="表は、システムに入れて、家族や相談相手と見ます。エーアイが出すのは、直す案まで。続けるか、たたむかを決めるのは、ご本人です。",
         telops=["AIは【直す案】まで", "決めるのは【ご本人】"]),
    dict(bg=H3, bg_start=4, kicker="電子書籍『倒産のすすめ』", headline="早く相談する",
         narration="この数を持って、弁護士や公的な窓口へ。体験談でなく、公的な資料で書いた本です。続きは、エクスブリッジのブログで。",
         reading="この数を持って、弁護士や、公的な窓口へ。体験談でなく、公的な資料で書いた本です。続きは、エクスブリッジのブログで。",
         telops=["数を持って【相談へ】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社を続けるか畳むかは数にして相談へ｜電子書籍『倒産のすすめ ― 会社を捨てても、人生は捨てるな』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-kaisha-tatamu-handan-shikinguri-keisan-ai.html",
     "summary": "電子書籍『倒産のすすめ ― 会社を捨てても、人生は捨てるな』の紹介。資金繰りの表から残高が0を下回る月を、畳むのに要るお金の表からそのお金が残っている最後の月を出し、借入と保証を一覧にして、弁護士や公的な窓口への相談に持っていく。表はシステムに入れて家族や相談相手と見て、AIは直す案まで、決めるのは本人。体験談でなく公的な資料で書いた本。画面の金額はすべて架空の例。",
     "keywords": ["廃業", "倒産", "資金繰り", "経営者保証", "相談先", "中小企業", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
