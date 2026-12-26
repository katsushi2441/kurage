#!/usr/bin/env python3
"""2026-12-26 電子書籍『経営コンサルタントが始める入札参加の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」39冊目）の驚きショート。
切り口は「分類で絞ると16件が2件になる」。1・6場面目は H3（書類の山を前に話す顧問と社長）、2・3場面目は入札情報ナビの公開ページ
（2026-12-26 の件数・担当官の名前の入る説明は外した）、4場面目は分担の表、5場面目は Mind の本のページ（価格の欄は外した）。
落札を約束しない。書類を作るのは顧問先。価格は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
H3 のプロンプトは knyusatsu-sales/kosatsu/h3_consulnyusatsu_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-consul-nyusatsu-shien-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-consulnyusatsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-consul-nyusatsu-shien-shinjigyou-koukoku-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="公告は誰でも読める",
         narration="役所の仕事の公告は、誰でも読めます。それでも多くの会社が、入り口で止まります。足りないのは情報ではなく、毎週見てくれる人です。",
         reading="役所の仕事の公告は、だれでも読めます。それでも、多くの会社が、入り口で止まります。足りないのは、情報ではなく、毎週、見てくれる人です。",
         telops=["入札の公告は【公開】", "足りないのは【見る人】"]),
    dict(bg=f"{A}/s_all.jpg", bg_marks=[[24, 8, 384, 48]], kicker="1 公告をまとめて探す", headline="清掃だけで16件",
         narration="公告は、役所ごとに別々のページに出ます。国のポータルのデータを毎日集めれば、まとめて探せます。愛知県の清掃で、16件ありました。",
         reading="公告は、役所ごとに、別々のページに出ます。国のポータルのデータを、毎日集めれば、まとめて探せます。愛知県の清掃で、じゅうろっけん、ありました。",
         telops=["公告を【毎日】集める", "愛知県の清掃【16件】"]),
    dict(bg=f"{A}/s_ekimu.jpg", bg_marks=[[24, 8, 434, 48]], kicker="2 ここに落とし穴", headline="絞ると2件に減った",
         narration="ところが、分類を役務に絞ると、2件に減ります。残りの14件は、分類の欄が空だったからです。便利な絞り込みが、見落としを作っていました。",
         reading="ところが、分類を、えきむに絞ると、にけんに減ります。残りのじゅうよんけんは、分類の欄が、からだったからです。便利な絞り込みが、見落としを作っていました。",
         telops=["分類が【空】の公告", "絞ると【見落とす】"]),
    dict(bg=f"{A}/s_card.jpg", bg_marks=[[606, 254, 300, 48]], kicker="3 守る線", headline="書類は会社が作る",
         narration="コンサルタントは、公告を知らせ、資格と期限を見守ります。出るかどうかと金額を決め、書類を作るのは、顧問先の会社です。金額は、聞きません。",
         reading="コンサルタントは、公告を知らせ、資格と期限を見守ります。出るかどうかと、金額を決め、書類を作るのは、顧問先の会社です。金額は、聞きません。",
         telops=["決めるのは【顧問先】", "金額は【聞かない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="行政書士の業務との線、公正な入札の守り方、収支の見本、導入の手順まで。落札を約束する本ではありません。シリーズ、AI時代に挑戦すべき新規事業の、39冊目です。",
         reading="行政書士の業務との線、公正な入札の守り方、収支の見本、導入の手順まで。落札を約束する本ではありません。シリーズ、エーアイ時代に挑戦すべき新規事業の、さんじゅうきゅうさつめです。",
         telops=["【公正な入札】に1章", "シリーズ【39冊目】"]),
    dict(bg=H3, bg_start=4, kicker="経営コンサルタントの新規事業", headline="隣で読む人になる",
         narration="顧問先の数字も、人の手の数も、もう知っています。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="顧問先の数字も、人の手の数も、もう、知っています。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["顧問先を【もう知っている】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】入札の公告は絞ると見落とす｜経営コンサルタントが始める入札参加の支援",
    "blog_url": BLOG,
    "summary": "中小企業の顧問をしている経営コンサルタントが、官公庁の仕事を取りたい顧問先のために、合う入札公告を見つけて知らせ、入札参加資格と期限を見守る支援を新しい事業として始められる。官公需情報ポータルサイトのデータは分類の欄が空の公告が多く、分類で絞ると見落とす。出るかどうかと金額を決め、書類を作るのは顧問先で、落札を約束するものではない。土台は Kurage 入札情報ナビと Kurage 申請書記入アシスト。電子書籍『経営コンサルタントが始める入札参加の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」39冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["入札参加資格", "入札 支援", "経営コンサルタント", "入札情報", "官公需", "全省庁統一資格", "新規事業", "Kurage 入札情報ナビ", "Kurage 申請書記入アシスト", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
