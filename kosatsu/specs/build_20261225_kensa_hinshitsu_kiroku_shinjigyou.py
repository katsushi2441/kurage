#!/usr/bin/env python3
"""2026-12-25 電子書籍『検査会社が始める町工場の品質記録の支援』（シリーズ「AI時代に挑戦すべき新規事業」29冊目）の驚きショート。
切り口は「検査会社の仕事は、測った後にもある」。1・6場面目は H3（町工場で軸を測る検査の人と社長）、
2〜4場面目は公開デモ（架空の会社の記録）、5場面目は Mind の本のページ（価格の欄は外した）。
原因を決めるのは町工場の人。認証・審査の合格を約束しない。価格と実在の社名は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
胸の刺しゅうは kbook-…/kosatsu/unname.py で消した（-noname）。H3 のプロンプトは kzesei-sales/kosatsu/h3_kensahinshitsu_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-kensa-hinshitsu-kiroku-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kensahinshitsu-8s-noname.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-kensa-hinshitsu-kiroku-shinjigyou-zesei-daichou-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="検査の後が大変だった",
         narration="検査会社の仕事は、測って終わり。でも町工場は、不合格が出たあとが大変です。原因を調べ、報告書を書く。その記録の手伝いが、新しい仕事になります。",
         reading="検査会社の仕事は、はかって終わり。でも、まちこうばは、不合格が出たあとが大変です。原因を調べ、報告書を書く。その、記録の手伝いが、新しい仕事になります。",
         telops=["不合格の【そのあと】", "【記録の手伝い】が仕事に"]),
    dict(bg=f"{A}/s_uke.jpg", bg_marks=[[14, 318, 845, 58]], kicker="1 事実だけを受け付ける", headline="見たことだけを書く",
         narration="まず、いつ、どこで、何が、いくつ。見たことと測ったことだけを、1件の記録にします。原因の見当は、まだ書きません。画面は、架空の会社の見本です。",
         reading="まず、いつ、どこで、何が、いくつ。見たことと、はかったことだけを、いっけんの記録にします。原因の見当は、まだ書きません。画面は、架空の会社の見本です。",
         telops=["【見たこと】だけを書く", "1件に【1つの番号】"]),
    dict(bg=f"{A}/s_naze.jpg", bg_marks=[[152, 240, 604, 44]], kicker="2 なぜを重ねる", headline="決めるのは町工場の人",
         narration="なぜを重ねて、手を打てる原因まで掘ります。AIが出すのは候補だけ。現場で確かめて、原因を決めるのは、町工場の人です。",
         reading="なぜを重ねて、手を打てる原因まで掘ります。エーアイが出すのは、候補だけ。現場で確かめて、原因を決めるのは、まちこうばの人です。",
         telops=["AIは【候補だけ】", "決めるのは【町工場の人】"]),
    dict(bg=f"{A}/s_due.jpg", bg_marks=[[14, 82, 1120, 40]], kicker="3 期限の前に声をかける", headline="対策が効いたか確かめる",
         narration="対策は、効いたかを確かめて終わりです。期限を1枚に並べて、過ぎる前に声をかけます。報告書は、8Dの形でも印刷できます。",
         reading="対策は、効いたかを確かめて、終わりです。期限を、いちまいに並べて、過ぎる前に声をかけます。報告書は、エイトディーの形でも、印刷できます。",
         telops=["効いたかを【確かめる】", "報告書は【8Dの形】でも"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、収支の見本、検査の公平さの守り方、導入の手順まで。認証の合格を約束する本ではありません。シリーズ、AI時代に挑戦すべき新規事業の、29冊目です。",
         reading="売る相手、収支の見本、検査の公平さの守り方、導入の手順まで。認証の合格を約束する本ではありません。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうきゅうさつめです。",
         telops=["【検査の公平さ】に1章", "シリーズ【29冊目】"]),
    dict(bg=H3, bg_start=4, kicker="検査会社の新規事業", headline="測る目はもうある",
         narration="測る目も、記録を残す習慣も、もう検査会社にあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="はかる目も、記録を残す習慣も、もう、検査会社にあります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["測る目が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】検査会社の仕事は測った後にもあった｜町工場の是正処置を支える新規事業",
    "blog_url": BLOG,
    "summary": "寸法測定や外観検査などをしている検査会社が、町工場の不適合・なぜなぜ分析・是正処置・効果の確認の記録をそろえ、是正処置報告書や 8D レポートに仕上げる手伝いを新しい事業として始められる。原因を決め、処置を選ぶのは町工場の人で、AI は候補の下書きまで。ISO 9001 の認証や審査の合格を約束するものではない。土台は Kurage 是正処置・なぜなぜ分析台帳。電子書籍『検査会社が始める町工場の品質記録の支援』（シリーズ「AI時代に挑戦すべき新規事業」29冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["検査会社", "是正処置報告書", "なぜなぜ分析", "8Dレポート", "不適合管理", "町工場 品質管理", "品質管理システム", "新規事業", "Kurage 是正処置・なぜなぜ分析台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
