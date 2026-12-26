#!/usr/bin/env python3
"""2026-12-26 電子書籍『健診機関が始める特殊健康診断の期限管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」34冊目）の驚きショート。
切り口は「健診の対象者は、名簿の外にいることがある」。1・6場面目は H3（塗装の工場で暦を見る健診機関の人と工場の担当）、
2〜4場面目は公開デモ（架空の工場の記録）、5場面目は Mind の本のページ（価格の欄は外した）。
対象者と手当てを決めるのは工場、所見と意見は医師。病気や法令違反の不安をあおらない。価格と実在の社名は出さない。
画像は kbook-…/kosatsu/caps.py → crop.py。H3 のプロンプトは ktokken-sales/kosatsu/h3_kenshintokushu_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-kenshin-tokushu-kigen-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kenshintokushu-8s-noname.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-kenshin-tokushu-kigen-shinjigyou-kigen-daichou-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="名簿にいない人がいる",
         narration="有機溶剤などを扱う人の健診は、多くが6か月以内ごと。でも、先月その仕事に移った人が、名簿に載っていないことがあります。",
         reading="有機溶剤などを扱う人の健診は、多くが、ろっかげつ以内ごと。でも、先月その仕事に移った人が、名簿に載っていないことがあります。",
         telops=["多くは【6か月以内ごと】", "移った人が【名簿にいない】"]),
    dict(bg=f"{A}/s_meibo.jpg", bg_marks=[[37, 150, 1078, 84]], kicker="1 名簿をそろえる", headline="抜けた人に気づく",
         narration="だれが、いつから、どの仕事に就いたか。台帳に入れると、健診の記録が無い人も、近い人も、1枚に並びます。画面は、架空の工場の見本です。",
         reading="だれが、いつから、どの仕事に就いたか。台帳に入れると、健診の記録が無い人も、近い人も、いちまいに並びます。画面は、架空の工場の見本です。",
         telops=["【記録が無い人】も並ぶ", "時期を【1枚】で見る"]),
    dict(bg=f"{A}/s_iken.jpg", bg_marks=[[37, 85, 1078, 63]], kicker="2 健診のあとの期限", headline="健診のあとも続く",
         narration="所見のあった人には、3か月以内に、医師の意見を聴く決まりがあります。まだの人を並べて、早めに知らせます。答えを出すのは、医師です。",
         reading="所見のあった人には、さんかげつ以内に、医師の意見を聴く決まりがあります。まだの人を並べて、早めに知らせます。答えを出すのは、医師です。",
         telops=["意見は【3か月以内】", "答えを出すのは【医師】"]),
    dict(bg=f"{A}/s_houkoku.jpg", bg_marks=[[37, 149, 1078, 114]], kicker="3 報告の忘れを防ぐ", headline="知らせる人になる",
         narration="監督署への報告が、まだのものも分かります。出すのは工場。健診機関は、忘れないように声をかける。それが、毎月の仕事になります。",
         reading="監督署への報告が、まだのものも分かります。出すのは、工場。健診機関は、忘れないように声をかける。それが、毎月の仕事になります。",
         telops=["報告するのは【工場】", "声をかけるのが【仕事】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、収支の見本、健診の結果をだれが見るか、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、34冊目です。",
         reading="売る相手、収支の見本、健診の結果をだれが見るか、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、さんじゅうよんさつめです。",
         telops=["【だれが見るか】に1章", "シリーズ【34冊目】"]),
    dict(bg=H3, bg_start=4, kicker="健診機関の新規事業", headline="つながりはもうある",
         narration="工場とのつながりも、健康の情報を守る習慣も、もう健診機関にあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="工場とのつながりも、健康の情報を守る習慣も、もう、健診機関にあります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["つながりが【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】特殊健診の名簿にいない人がいる｜健診機関が期限を見る新規事業",
    "blog_url": BLOG,
    "summary": "工場に巡回健診や特殊健診を届けている健診機関が、有機溶剤や特定化学物質を使う工場の対象者名簿をそろえ、次の健診・医師の意見・労働基準監督署への報告の期限を見て知らせる仕事を、新しい事業として始められる。対象者と手当てを決め、報告するのは工場、所見と意見は医師で、健診機関とシステムは忘れないように支える側。土台は Kurage 特殊健診・作業環境測定台帳。電子書籍『健診機関が始める特殊健康診断の期限管理サービス』（シリーズ「AI時代に挑戦すべき新規事業」34冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["特殊健康診断", "健診機関", "有機溶剤 健康診断", "特定化学物質 健康診断", "健康診断個人票", "期限管理", "作業環境測定", "新規事業", "Kurage 特殊健診・作業環境測定台帳", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
