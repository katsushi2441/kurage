#!/usr/bin/env python3
"""2026-12-25 電子書籍『空調設備会社が始めるフロン点検の管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」30冊目）の驚きショート。
切り口は「店の業務用エアコンも、3か月に1回の点検がいる。その管理を空調設備会社が引き受けられる」。
1・6場面目は H3（スーパーの屋上で室外機を見る技術者と店長）、2〜4場面目は公開デモ（架空の会社）、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と notes/sources.md のものだけ（判断の基準 第二・第三、FAQ27・58）。価格は書かない。
画像は kbook-kuuchou-furon-tenken-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kfuron-sales/kosatsu/h3_kuuchoufuron_prompt.txt、赤い札を消したのが kosatsu/clean_labels.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_kuuchou_furon_tenken_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-kuuchou-furon-tenken-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kuuchoufuron-clean-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-kuuchou-furon-tenken-shinjigyou-daichou-kigen-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="店の空調にも点検義務",
         narration="フロン類を使う業務用のエアコンや冷凍冷蔵機器は、3か月に1回以上の簡易点検がいります。その管理を、空調設備会社が引き受けられます。",
         reading="フロン類を使う、業務用のエアコンや、冷凍冷蔵機器は、さんかげつに、いっかい以上の、簡易点検がいります。その管理を、空調設備会社が、引き受けられます。",
         telops=["簡易点検は【3か月に1回以上】", "引き受けるのは【空調設備会社】"]),
    dict(bg=f"{A}/s_due.jpg", bg_marks=[[700, 85, 170, 110]], kicker="1 期限をまとめて見る", headline="過ぎた点検が上に並ぶ",
         narration="お客様ごとの機器を台帳に入れると、点検の期限が、過ぎたものから順に並びます。次の期限は、前の点検の翌月1日から数えます。",
         reading="お客様ごとの機器を、台帳に入れると、点検の期限が、過ぎたものから、順に並びます。次の期限は、前の点検の、よくげつ、ついたちから数えます。",
         telops=["【過ぎた順】に並ぶ", "翌月【1日】から数える"]),
    dict(bg=f"{A}/s_unknown.jpg", bg_marks=[[700, 122, 350, 125]], kicker="2 分からないを残す", headline="不明なら「未確認」",
         narration="設置の日や定格出力が分からない機器は、問題なしにせず、未確認と出します。次の訪問で、何を見てくるかが分かります。",
         reading="設置の日や、定格出力が、分からない機器は、問題なしにせず、未確認と出します。次の訪問で、何を見てくるかが、わかります。",
         telops=["問題なしに【しない】", "次に【見てくるもの】が分かる"]),
    dict(bg=f"{A}/s_leak.jpg", bg_marks=[[4, 57, 772, 42]], kicker="3 漏えいを追う", headline="直すまで一覧に残す",
         narration="漏えいを見つけたら、修理の記録が入るまで一覧に残ります。応急で冷媒を足したときは、漏えいを確認した日から60日の期限を出します。",
         reading="ろうえいを見つけたら、修理の記録が入るまで、一覧に残ります。応急で、冷媒を足したときは、ろうえいを確認した日から、ろくじゅうにちの、期限を出します。",
         telops=["【直した記録】まで消えない", "応急の充塡は【60日】の期限"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[310, 5, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="点検の責任は、原則として機器の持ち主に残ります。分担の決め方、商品の分け方、収支の見本、導入の手順まで。シリーズの30冊目です。",
         reading="点検の責任は、原則として、機器の持ち主に残ります。分担の決め方、商品の分け方、収支の見本、導入の手順まで。シリーズの、さんじゅっさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【30冊目】"]),
    dict(bg=H3, bg_start=4, kicker="空調設備会社の新規事業", headline="機器を読める人がいる",
         narration="銘板を読める人は、もう空調設備会社にいます。台帳のカスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="めいばんを読める人は、もう、空調設備会社にいます。台帳の、カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["【銘板】を読める人がいる", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】店のエアコンも3か月に1回点検｜空調設備会社の新規事業",
    "blog_url": BLOG,
    "summary": "フロン類を使う業務用のエアコンと冷凍冷蔵機器は、フロン排出抑制法により3か月に1回以上の簡易点検が要り、圧縮機の定格出力が7.5kW以上の機器には定期点検も加わる。空調設備会社が、お客様の機器の一覧と点検の期限、点検記録簿、漏えいから修理までの記録を預かって管理するサービスを始められる。点検の責任は、委託しても原則として機器の管理者に残る。土台は Kurage フロン点検台帳で、期限の表示は目安。電子書籍『空調設備会社が始めるフロン点検の管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」30冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["フロン点検", "簡易点検", "定期点検", "業務用エアコン 点検", "フロン排出抑制法", "点検記録簿", "空調設備会社", "新規事業", "Kurage フロン点検台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
