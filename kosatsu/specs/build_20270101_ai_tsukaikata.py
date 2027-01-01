#!/usr/bin/env python3
"""2027-01-01 電子書籍『AI駆動 社員のAIの使い方をそろえる方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社は架空。10回の数は kbook-ai-tsukaikata/jikken/kekka.json。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_ai_tsukaikata.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-ai-tsukaikata-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ai-tsukaikata-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="社員のAIの使い方", headline="人によって、ばらばら",
         narration="1行で頼む人。お客様のメールを、名前ごと貼る人。会社が決めていないと、AIの使い方は、人の数だけできます。",
         reading="いちぎょうで頼む人。お客様のメールを、名前ごと貼る人。会社が決めていないと、エーアイの使い方は、人の数だけできます。",
         telops=["1行で【頼む人】", "名前ごと【貼る人】"]),
    dict(bg=f"{A}/s_kimari.png", bg_marks=[], kicker="1 はじめの7日", headline="決まりは1枚",
         narration="使ってよいAI、渡してよいもの、渡さないものを、紙1枚に書きます。渡してしまったときに、だれへ知らせるかも書きます。",
         reading="使ってよいエーアイ、渡してよいもの、渡さないものを、紙いちまいに書きます。渡してしまったときに、だれへ知らせるかも書きます。",
         telops=["渡してよいものを【先に】", "知らせる人を【書く】"]),
    dict(bg=f"{A}/s_tamesu.png", bg_marks=[], kicker="2 試してみると", headline="言っていない理由",
         narration="在庫が無いので、お断りのメールを書いて。社内の小さなAIに10回頼むと、3回は、言っていない理由が付きました。",
         reading="在庫が無いので、お断りのメールを書いて。社内の小さなエーアイに、じゅっかい頼むと、さんかいは、言っていない理由が付きました。",
         telops=["同じ文を【10回】", "3回は【理由が増えた】"]),
    dict(bg=f"{A}/s_fuda.png", bg_marks=[], kicker="3 帳に残す", headline="頼み方を札にする",
         narration="足してほしくないことを書き、毎回変わる所を穴にします。何と見比べて確かめるかも、同じ札に書きます。",
         reading="足してほしくないことを書き、毎回変わる所を、穴にします。何と見比べて確かめるかも、同じ、ふだに書きます。",
         telops=["変わる所だけ【穴】に", "見比べる先を【書く】"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="4 渡す前に", headline="名前と番号を見る",
         narration="電話番号や、会社が決めた言葉は、AIに渡す前にプログラムで探せます。見落としもあるので、最後は人が読みます。",
         reading="電話番号や、会社が決めた言葉は、エーアイに渡す前に、プログラムで探せます。見落としもあるので、最後は、人が読みます。",
         telops=["渡す前に【点検】", "最後は【人が読む】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 社員のAIの使い方をそろえる方法", headline="下書きを公開中",
         narration="最初の30日の進め方を、本にしました。認めるのは人です。続きは、エクスブリッジのブログで。",
         reading="最初の、さんじゅうにちの進め方を、本にしました。認めるのは、人です。続きは、エクスブリッジのブログで。",
         telops=["認めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "社員のAIの使い方がばらばらになったら｜電子書籍『AI駆動 社員のAIの使い方をそろえる方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-ai-tanomikata-tenken-prompt-kyouyuu.html",
     "summary": "電子書籍『AI駆動 社員のAIの使い方をそろえる方法』の紹介。はじめの7日で会社の決まりを1枚にし、3つの仕事で試し、頼み方を確かめ方と一緒に帳へ残す。同じ文を社内の小さなAIに10回頼んだ結果と、AIに渡す前に電話番号や会社が決めた言葉を探す点検も紹介。点検には見落としがあり、認めるのは人。画面の会社はすべて架空。",
     "keywords": ["生成AI", "社内ルール", "プロンプト", "情報漏えい", "中小企業", "総務", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
