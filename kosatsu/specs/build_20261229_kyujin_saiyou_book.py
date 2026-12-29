#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 求人票と採用ページの作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・条件は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_kyujin_saiyou_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kyujin-saiyou-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kyujin-saiyou-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="求人票と採用ページ", headline="求人に人が来ない",
         narration="求人を出しても、電話が来ない。応募する人が知りたいのは、何時に終わり、何が大変で、だれが教えてくれるかです。",
         reading="求人を出しても、電話が来ない。応募する人が知りたいのは、何時に終わり、何が大変で、だれが教えてくれるかです。",
         telops=["求人を出しても【来ない】", "知りたいのは【本当の1日】"]),
    dict(bg=f"{A}/s_dokodemo.png", bg_marks=[], kicker="1 困りごと", headline="どこでも同じ文",
         narration="AIに求人の文を頼むと、どの会社でも同じ文や、伝えていない話が返ってくることがあります。載せたら、約束になります。",
         reading="エーアイに求人の文を頼むと、どの会社でも同じ文や、伝えていない話が、返ってくることがあります。載せたら、約束になります。",
         telops=["【どの会社でも】同じ文", "載せたら【約束】になる"]),
    dict(bg=f"{A}/s_gamen.png", bg_marks=[], kicker="2 聞いて書く", headline="1日を時刻で書く",
         narration="働いている人に、昨日のことを聞きます。始まりから終わりまでを、時刻で書く。AIはその答えだけで、ページを組みます。",
         reading="働いている人に、昨日のことを聞きます。始まりから終わりまでを、時刻で書く。エーアイは、その答えだけで、ページを組みます。",
         telops=["【昨日の1日】を聞く", "【答えだけ】でページを組む"]),
    dict(bg=f"{A}/s_taihen.png", bg_marks=[], kicker="3 先に伝える", headline="大変なことも書く",
         narration="大変なことは、数で書きます。体力に自信のある方、ではなく、10キロの荷物を、1日に140箱。読んだ人が、自分で決められます。",
         reading="大変なことは、数で書きます。体力に自信のあるかた、ではなく、じゅっキロの荷物を、いちにちに、ひゃくよんじゅっぱこ。読んだ人が、自分で決められます。",
         telops=["大変なことは【数で】書く", "読んだ人が【自分で決める】"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="4 点検する", headline="出す前に見つける",
         narration="足りない固定残業代や、面接で聞かない質問を、出す前に知らせます。応募した人の履歴書は、AIに渡しません。選ぶのは、人です。",
         reading="足りない固定残業代や、面接で聞かない質問を、出す前に知らせます。応募した人の履歴書は、エーアイに渡しません。選ぶのは、人です。",
         telops=["【条件の間違い】を知らせる", "選ぶのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 求人票と採用ページの作り方", headline="下書きを公開中",
         narration="まず、最近入った人に、思っていたのと違ったことを聞いてみませんか。続きは、エクスブリッジのブログで。",
         reading="まず、最近入った人に、思っていたのと違ったことを、聞いてみませんか。続きは、エクスブリッジのブログで。",
         telops=["まず【最近入った人】に聞く", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "求人票と採用ページは働く人の本当の1日から書く｜電子書籍『AI駆動 求人票と採用ページの作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-kyujinhyou-ai-kotei-zangyou-saitei-chingin-tenken.html",
     "summary": "電子書籍『AI駆動 求人票と採用ページの作り方』の紹介。AIに求人の文を丸ごと頼むと、どの会社でも同じ文や伝えていない話が返ることがある。働く人の1日と大変なことを先に聞いて書き、AIが求人票と採用ページに組み、足りない固定残業代や面接で聞かない質問を出す前に点検する。応募した人の履歴書はAIに渡さず、選ぶのは人。画面の会社と条件はすべて架空。",
     "keywords": ["求人票", "採用ページ", "人手不足", "AI", "面接", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
