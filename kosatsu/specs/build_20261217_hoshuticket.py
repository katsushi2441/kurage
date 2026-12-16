#!/usr/bin/env python3
"""2026-12-17 電子書籍『AI駆動 保守チケットの始め方』と Kurage Help の驚きショート（記事: vibeblog 2026-12-17-hoshu-ticket-kurage-help-nokori-jikan）。
1・5場面目は H3（作業のたびに砂時計の光が1つ減る）、2〜4場面目はデモの画面と本のページ（価格の欄は外す）。
事実は khelp のコードと kbook-hoshu-ticket/manuscript のものだけ。画像は kurage/kosatsu/shot_20261217_hoshu.py → crop_20261217_hoshu.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_hoshuticket.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-hoshuticket"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hoshuticket-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-hoshu-ticket-kurage-help-nokori-jikan.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの保守", headline="年間契約から時間へ",
         narration="システムの保守を、年間の契約ではなく、10時間のチケットで売る。作業のたびに、使った時間だけ減っていきます。",
         reading="システムの保守を、年間の契約ではなく、じゅう時間のチケットで売る。作業のたびに、使った時間だけ、減っていきます。",
         telops=["年間契約ではなく【時間のチケット】", "使った時間だけ【減る】"]),
    dict(bg=f"{A}/s_remain.jpg", bg_marks=[], kicker="1 お客様のページ", headline="残り時間がいつでも",
         narration="お客様は、専用のページで残り時間を確かめられます。残り時間は保存せず、買った時間と使った時間の記録から、毎回求めます。",
         reading="お客様は、専用のページで、残り時間を確かめられます。残り時間は保存せず、買った時間と、使った時間の記録から、毎回求めます。",
         telops=["残り時間を【いつでも】", "残りは【記録から求める】"]),
    dict(bg=f"{A}/s_work.jpg", bg_marks=[], kicker="2 消し込み", headline="1回1時間ずつ減らす",
         narration="作業を終えたら、管理画面で1時間を消し込むだけ。日付と件名と残り時間が、お客様にメールで届きます。",
         reading="作業を終えたら、管理画面で、いち時間を消し込むだけ。日付と、件名と、残り時間が、お客様にメールで届きます。",
         telops=["【1時間を消し込む】", "お客様に【メールで報告】"]),
    dict(bg="kurage/kosatsu/assets/2026-12-17-hoshucostdown/s_howto.jpg", bg_marks=[], kicker="3 自社でも使う", headline="自社の保守もこの形で",
         narration="エクスブリッジも、自社のシステム保守を、この仕組みで売っています。チケットを買うと、お客様専用のページが届きます。",
         reading="エクスブリッジも、自社のシステム保守を、この仕組みで売っています。チケットを買うと、お客様専用のページが届きます。",
         telops=["【自社のシステム保守】もこの形", "お客様専用の【ページが届く】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を1冊に", headline="AIが読める入門書",
         narration="時間の単位の決め方から、カードと振込の支払い、AIと一緒に回す決まりまで。AI駆動、保守チケットの始め方は、AIが読める本です。",
         reading="時間の単位の決め方から、カードと振込の支払い、エーアイと一緒に回す決まりまで。エーアイ駆動、保守チケットの始め方は、エーアイが読める本です。",
         telops=["【AI駆動 保守チケットの始め方】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="Kurage Help", headline="保守を時間で売る",
         narration="使った時間だけ、はっきり見える保守を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="使った時間だけ、はっきり見える保守を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["使った時間が【はっきり見える】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】年間の保守契約をやめて時間で売る｜AI駆動 保守チケットの始め方",
    "blog_url": BLOG,
    "summary": "システムの保守を年間の契約ではなく10時間のチケットで売り、作業のたびに1時間ずつ消し込む。残り時間は保存せず、買った時間と使った時間の記録から毎回求める。お客様は専用のページで残り時間を確かめられ、消し込むたびにメールが届く。電子書籍『AI駆動 保守チケットの始め方』と Kurage Help を1分で紹介するショート。",
    "keywords": ["保守チケット", "システム保守", "保守契約", "時間チケット", "Kurage Help", "AI駆動 保守チケットの始め方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
