#!/usr/bin/env python3
"""2026-12-25 電子書籍『美容ディーラーが始めるサロンの予約とお客様の声の支援』（シリーズ「AI時代に挑戦すべき新規事業」26冊目）の驚きショート。
切り口は「美容ディーラーが、美容室の予約とお客様の声を支える側になれる」。1・6場面目は H3（美容室に商品を届ける担当者）、
2・4場面目は公開デモ、3場面目は手元の見本の店（美容室の設問）、5場面目は Mind の本のページ（価格の欄は外した）。
「つながる」「来店が増える」と言わない。価格と実在の社名は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
プロンプトは kanketo-sales/kosatsu/h3_biyousalon_prompt.txt。"""
import json, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-biyou-dealer-salon-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
Q = "kpvgen/outputs/h3_queue/h3-kosatsu-biyousalon-8s"
H3 = Q + ("-nologo.mp4" if os.path.exists(f"/home/kojima/work/{Q}-nologo.mp4") else ".mp4")
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-biyou-dealer-salon-shinjigyou-yoyaku-anketo-line-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="美容室の予約を支える",
         narration="カラーの途中で、電話が鳴る。手袋を外して、予約を書く。その困りごとに答える仕事を、シャンプーを届けてきた美容ディーラーが始められます。",
         reading="カラーの途中で、電話が鳴る。手袋を外して、予約を書く。その困りごとに答える仕事を、シャンプーを届けてきた、びようディーラーが、始められます。",
         telops=["カラーの途中で【電話が鳴る】", "【美容ディーラー】が支える"]),
    dict(bg=f"{A}/s_yoyaku.jpg", bg_marks=[[45, 750, 1230, 110]], kicker="1 来る前", headline="空き時間を見て予約",
         narration="メニュー、日、時間、名前。お店が閉まっている時間も、空きを見て予約できます。電話で受けた予約も、同じ画面に手で入れます。",
         reading="メニュー、日にち、時間、名前。お店が閉まっている時間も、空きを見て、予約できます。電話で受けた予約も、同じ画面に、手で入れます。",
         telops=["店が【閉まっている時間】も", "電話の予約も【同じ画面】"]),
    dict(bg=f"{A}/s_anketo.jpg", bg_marks=[[48, 205, 830, 145]], kicker="2 来ている間", headline="名前を書かずに感想を",
         narration="QRコードから、名前を書かずに答えるアンケート。口コミの案内は、星の数で分けません。良い評価だけを集めることは、Googleが禁じています。",
         reading="キューアールコードから、名前を書かずに答える、アンケート。口コミの案内は、星の数で分けません。良い評価だけを集めることは、グーグルが、禁じています。",
         telops=["名前は【聞かない】", "案内は【全員に同じ】"]),
    dict(bg=f"{A}/s_line.jpg", bg_marks=[[20, 125, 240, 52], [20, 298, 240, 52]], kicker="3 来た後", headline="返し忘れが上に並ぶ",
         narration="LINEに届いた連絡は、返していない人が上に並びます。新しい連絡が来れば、自動で未対応に戻ります。画面は、架空の見本です。",
         reading="ラインに届いた連絡は、返していない人が、上に並びます。新しい連絡が来れば、自動で、みたいおうに戻ります。画面は、架空の見本です。",
         telops=["【未対応】が上に並ぶ", "3つは【別々のシステム】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[612, 8, 860, 312]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="商品の作り方、収支の見本、口コミの決まり、個人情報の確認書の見本、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、26冊目です。",
         reading="商品の作り方、収支の見本、口コミの決まり、個人情報の、確認書の見本、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうろくさつめです。",
         telops=["【確認書の見本】つき", "シリーズ【26冊目】"]),
    dict(bg=H3, bg_start=4, kicker="美容ディーラーの新規事業", headline="訪問先はもうある",
         narration="取引先の美容室も、通う習慣も、もうあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="取引先の美容室も、かよう習慣も、もう、あります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["通う習慣が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】美容ディーラーが美容室の予約と口コミを支える時代｜新規事業",
    "blog_url": BLOG,
    "summary": "シャンプーやカラー剤を美容室に納めている美容ディーラーが、取引先のサロンに、予約の受付、QRコードのお客様アンケート、LINE の連絡の台帳のうち合うものを入れ、訪問の中で使い方を手伝うサービスを始められる。口コミの案内は星の数に関係なく全員に同じにする。良い評価だけを選んで集めることや見返りを付けることは Google が禁じている。土台は Kurage 予約・受付、Kurage お客様アンケート、Kurage LINE CRM で、3つは別々に動くシステム。電子書籍『美容ディーラーが始めるサロンの予約とお客様の声の支援』（シリーズ「AI時代に挑戦すべき新規事業」26冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["美容ディーラー", "美容室 予約システム", "美容室 アンケート", "QRコード アンケート", "美容室 口コミ", "LINE 顧客管理", "LINE公式アカウント", "新規事業", "Kurage お客様アンケート", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes), H3)
