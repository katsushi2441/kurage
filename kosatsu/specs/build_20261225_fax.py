#!/usr/bin/env python3
"""2026-12-25 電子書籍『AI時代に、なぜFAXで注文を受けているのか』の驚きショート（記事: vibeblog の fax-chumon-web-juchu-jinkenhi）。
決まりは kbook-fax-juchu/STYLE.md。120万円は「仮に置くと」を必ず添える。システムの価格は言わない。FAXを使う人を悪く言わない。
1・6場面目は H3（夕方の事務所で、白い紙がたまっていく FAX）、間は本の中身（kbook-fax-juchu/kosatsu/caps.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_fax.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-fax"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-fax-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="AI時代に、なぜ", headline="まだFAXで注文",
         narration="FAXで届いた注文を、人が読んで、会社のシステムに打ち直す。取引先が一度書いたものを、もう一度打っています。",
         reading="ファックスで届いた注文を、人が読んで、会社のシステムに、うちなおす。取引先が、いちど書いたものを、もういちど、打っています。",
         telops=["届いた注文を【打ち直す】", "同じことを【2回】書いている"]),
    dict(bg=f"{A}/s_keisan.jpg", bg_marks=[], kicker="1 計算してみると", headline="年120万円",
         narration="1枚10分、1時間3,000円と仮に置くと、1日10枚で、1年に400時間、120万円分の仕事になります。",
         reading="いちまい、じゅっぷん。いちじかん、さんぜんえんと、仮に置くと、いちにち、じゅうまいで、いちねんに、よんひゃくじかん、ひゃくにじゅうまんえん分の、仕事になります。",
         telops=["【1日10枚】の場合", "【仮の数字】・自社で測って計算"]),
    dict(bg=f"{A}/s_chousa.jpg", bg_marks=[], kicker="2 やめられない理由", headline="取引先がFAXだから",
         narration="製造業の調査では、やめられない理由の1位は、取引先がFAXを使っているから。でも、取引先に聞いたことはありますか。",
         reading="製造業の調査では、やめられない理由の、いちいは、取引先が、ファックスを使っているから。でも、取引先に、聞いたことは、ありますか。",
         telops=["2024年・製造業【329人】の調査", "取引先に【聞いた】ことは？"]),
    dict(bg=f"{A}/s_wakeru.jpg", bg_marks=[], kicker="3 変え方", headline="注文を3つに分ける",
         narration="決まった品番の注文は、Web受注へ。相談のある注文は、メールへ。残るFAXは、会社が代わりに入力します。",
         reading="決まった品番の注文は、ウェブ受注へ。相談のある注文は、メールへ。残るファックスは、会社が、代わりに入力します。",
         telops=["【Web受注】と【メール】", "FAXは【ゼロにしなくて】よい"]),
    dict(bg=f"{A}/s_mind.jpg", bg_marks=[], kicker="4 経営者の仕事", headline="決めるのは人",
         narration="覚える、探す、打ち直すのは、AIに任せる。何を大事にするかは、経営者が決める。脳のない、くらげのような経営です。",
         reading="覚える、探す、うちなおすのは、エーアイに任せる。何を大事にするかは、経営者が決める。のうの無い、くらげのような経営です。",
         telops=["【Brain】はAIに", "経営は【Mind】で"]),
    dict(bg=H3, bg_start=4, kicker="AI時代に、なぜFAXで", headline="まず3日だけ測る",
         narration="測り方と計算の式、取引先への頼み方まで、1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="はかりかたと、計算の式、取引先への頼みかたまで、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["計算の用紙と【案内の文例】つき", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】FAXの注文を打ち直すと年120万円？｜AI時代に、なぜFAXで注文を受けているのか",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-25-fax-chumon-web-juchu-jinkenhi.html",
    "summary": "FAXで届いた注文を人が打ち直す仕事に、会社は1年でいくら使っているのか。1枚10分・年240日・1時間3,000円と仮に置くと、1日10枚で年400時間・120万円分になる（仮の数字。自社で3日測って入れ替える）。毎回決まった品番の注文はWeb受注へ、相談のある注文はメールへ、残るFAXは会社が代わりに入力する。覚える・探す・打ち直すはAIに任せ、何を大事にするかは経営者が決める。電子書籍『AI時代に、なぜFAXで注文を受けているのか』を1分ほどで紹介するショート。",
    "keywords": ["FAX注文", "Web受注", "受発注", "人件費", "業務改善", "AI経営", "電子書籍", "MCP"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
