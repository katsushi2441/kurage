#!/usr/bin/env python3
"""2026-12-31 電子書籍『AI駆動 見積から納品・入金までの進め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社・品・数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261231_mitsumori_nyukin_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-31-mitsumori-nyukin-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mitsumori-nyukin-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="見積から入金まで", headline="だれの番か",
         narration="仕入先に在庫を聞いたまま、返事が来ていないことに気づかない。案件は、待っている間に止まります。",
         reading="仕入れ先に在庫を聞いたまま、返事が来ていないことに、気づかない。案件は、待っているあいだに止まります。",
         telops=["返事が来ないと【気づかない】", "案件は【待つ間に】止まる"]),
    dict(bg=f"{A}/s_ban.png", bg_marks=[], kicker="1 案件を1行に", headline="番が決まる",
         narration="案件を1行にして、段階を選びます。段階が決まれば、自社、お客様、仕入先の、だれの番かも決まります。",
         reading="案件を、いちぎょうにして、段階を選びます。段階が決まれば、自社、お客様、仕入れ先の、だれの番かも決まります。",
         telops=["案件を【1行】にする", "段階で【だれの番か】が決まる"]),
    dict(bg=f"{A}/s_tomaru.png", bg_marks=[], kicker="2 止まった日を数える", headline="期日で見る",
         narration="8日待っていても、返事を聞く日を決めてあれば大丈夫。急ぐのは、期日を過ぎた6日のほうです。架空の例です。",
         reading="ようか待っていても、返事を聞く日を決めてあれば、大丈夫。急ぐのは、期日を過ぎた、むいかのほうです。架空の例です。",
         telops=["日数より【期日】を見る", "急ぐのは【過ぎたほう】"]),
    dict(bg=f"{A}/s_ai.png", bg_marks=[], kicker="3 AIにメールを読ませる", headline="2台か3台か",
         narration="本文は2台、注文書は3台。架空のメールをAIに読ませると、違いを記録し、確認してから発注すると書きました。",
         reading="本文はにだい、注文書はさんだい。架空のメールを、エーアイに読ませると、違いを記録し、確認してから発注する、と書きました。",
         telops=["本文2台・注文書【3台】", "【確認してから】発注"]),
    dict(bg=f"{A}/s_nyukin.png", bg_marks=[], kicker="4 人が確かめる", headline="入金は通帳で",
         narration="振り込みました、というメールは、まだ入金ではありません。通帳を見るのも、発注するのも、人の仕事です。",
         reading="振り込みました、というメールは、まだ入金ではありません。通帳を見るのも、発注するのも、人の仕事です。",
         telops=["メールは【入金ではない】", "通帳と発注は【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 見積から納品・入金までの進め方", headline="下書きを公開中",
         narration="まず、送信済みのメールを2週間分、見返してみてください。続きは、エクスブリッジのブログで。",
         reading="まず、送信済みのメールを、にしゅうかんぶん、見返してみてください。続きは、エクスブリッジのブログで。",
         telops=["【送信済み】を2週間分見る", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "見積から入金まで、いまだれの番か｜電子書籍『AI駆動 見積から納品・入金までの進め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-31-mitsumori-nyukin-mail-ai-hacchuu-hito.html",
     "summary": "電子書籍『AI駆動 見積から納品・入金までの進め方』の紹介。案件を1行にして段階を選ぶと、だれの番かが決まる。止まった日数は期日と一緒に見る。注文のメールと注文書の数の違いは、AIが記録し、人が確かめてから発注する。入金は通帳で見る。画面の会社・品・数はすべて架空。",
     "keywords": ["見積管理", "受注管理", "入金確認", "受発注", "注文書", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
