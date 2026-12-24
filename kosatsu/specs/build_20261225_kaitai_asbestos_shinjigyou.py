#!/usr/bin/env python3
"""2026-12-25 電子書籍『解体会社が始めるアスベスト事前調査の記録代行』（シリーズ「AI時代に挑戦すべき新規事業」22冊目）の驚きショート。
切り口は「小さなリフォームでも石綿の調査・記録・掲示が要る。その仕事を解体会社が引き受けられる」（12/21 の石綿ショートは「改修は100万円から報告」だったので重ねない）。
1・6場面目は H3（工事前の台所で床を調べる解体会社の調査者とリフォーム店の人）、2〜4場面目は公開デモ（架空の会社）、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と notes/sources.md のものだけ（石綿則第3条・大防法第18条の15・報告システムのよくある質問）。価格は書かない。
画像は kbook-kaitai-asbestos-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは ksekimen-sales/kosatsu/h3_kaitaikiroku_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_kaitai_asbestos_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-kaitai-asbestos-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kaitaikiroku-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-kaitai-asbestos-shinjigyou-jizen-chousa-kiroku-daicho-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="台所の改修にも石綿調査",
         narration="台所を入れ替えるだけの小さなリフォームでも、壊す部分のアスベストの事前調査と記録、現場の掲示が要ります。その仕事を、解体会社が引き受けられます。",
         reading="台所を入れ替えるだけの、小さなリフォームでも、壊す部分の、アスベストの事前調査と、記録、現場の掲示が、いります。その仕事を、解体会社が、引き受けられます。",
         telops=["小さなリフォームでも【調査がいる】", "引き受けるのは【解体会社】"]),
    dict(bg=f"{A}/s_home.jpg", bg_marks=[[760, 56, 270, 340]], kicker="1 工事をまとめて見る", headline="未定の材料を先に消す",
         narration="預かった工事を、着工の近い順に並べます。石綿がある、あるとみなす、ない、まだ決まっていない。材料の数が、工事ごとに見えます。",
         reading="預かった工事を、着工の近い順に並べます。いしわたがある、あるとみなす、ない、まだ決まっていない。材料の数が、工事ごとに見えます。",
         telops=["着工の【近い順】に並べる", "【未定】の数が見える"]),
    dict(bg=f"{A}/s_mat.jpg", bg_marks=[[525, 100, 345, 115]], kicker="2 根拠を残す", headline="「なし」には根拠がいる",
         narration="石綿なしと判断した材料には、設計図書や製造年月日など、根拠を残します。判断するのは資格のある調査者で、システムや AI は判定しません。",
         reading="いしわたなしと、判断した材料には、設計図書や、製造年月日など、根拠を残します。判断するのは、資格のある調査者で、システムや、エーアイは、判定しません。",
         telops=["なしと言える【根拠】を残す", "判断するのは【調査者】"]),
    dict(bg=f"{A}/s_sign.jpg", bg_marks=[[30, 280, 1100, 40]], kicker="3 元請に渡す", headline="報告を送るのは元請",
         narration="現場の掲示は、台帳から印刷して元請に渡します。国の報告システムでの報告は、代行できません。値をそろえて渡し、送るのは元請です。",
         reading="現場の掲示は、台帳から印刷して、元請けに渡します。国の報告システムでの報告は、代行できません。値をそろえて渡し、送るのは、元請けです。",
         telops=["現場の【掲示】を印刷する", "国への報告は【元請】が行う"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[310, 5, 430, 165]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="だれの義務か、商品の分け方、引き受けてよい範囲の確かめ方、収支の見本、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、22冊目です。",
         reading="だれの義務か、商品の分け方、引き受けてよい範囲の確かめ方、収支の見本、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうにさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【22冊目】"]),
    dict(bg=H3, bg_start=4, kicker="解体会社の新規事業", headline="見る目はもうある",
         narration="天井裏や床下に、何が残りやすいか。それを知っている人は、もう解体会社にいます。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="天井裏や、床下に、何が残りやすいか。それを知っている人は、もう、解体会社にいます。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["古い建物を【知っている】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】台所の改修にもアスベスト調査｜解体会社の新規事業",
    "blog_url": BLOG,
    "summary": "小さなリフォームでも、壊したり外したりする部分の石綿（アスベスト）の事前調査と記録、現場の掲示が要る（石綿則第3条、大防法第18条の15）。解体会社が、リフォーム店や改修工事の元請からこの調査と記録の管理を引き受けるサービスを始められる。国の石綿事前調査結果報告システムでの報告は元請が行い、代行はできない。石綿の有無は資格のある調査者が判断し、システムは判定しない。土台は Kurage 石綿事前調査台帳。電子書籍『解体会社が始めるアスベスト事前調査の記録代行』（シリーズ「AI時代に挑戦すべき新規事業」22冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["アスベスト 事前調査", "石綿 事前調査", "リフォーム アスベスト", "事前調査 記録", "建築物石綿含有建材調査者", "解体会社", "元請", "新規事業", "Kurage 石綿事前調査台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
