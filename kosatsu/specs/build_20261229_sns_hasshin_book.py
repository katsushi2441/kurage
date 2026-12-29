#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 会社のSNS発信の続け方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・出来事は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_sns_hasshin_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-sns-hasshin-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sns-hasshin-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のSNSを続ける", headline="書くことがない",
         narration="会社のSNSを任されたけれど、2週間で書くことがなくなる。ネタは、毎日の仕事の中にあります。",
         reading="会社のエスエヌエスを任されたけれど、にしゅうかんで書くことがなくなる。ネタは、毎日の仕事の中にあります。",
         telops=["2週間で【書くことがない】", "ネタは【仕事の中】にある"]),
    dict(bg=f"{A}/s_dokodemo.png", bg_marks=[], kicker="1 困りごと", headline="どこでも通じる文",
         narration="AIに投稿を書いてと頼むと、どこの会社でも通じる文や、言っていない話が、返ってくることがあります。",
         reading="エーアイに、投稿を書いてと頼むと、どこの会社でも通じる文や、言っていない話が、返ってくることがあります。",
         telops=["【どこの会社でも】通じる文", "【言っていない話】が混ざる"]),
    dict(bg=f"{A}/s_neta.png", bg_marks=[], kicker="2 拾う", headline="何を聞かれたか",
         narration="今週、お客様に聞かれたこと。断ったこと。それを先に、事実として書き留めます。よその会社には、書けない話です。",
         reading="今週、お客様に聞かれたこと。断ったこと。それを先に、事実として書き留めます。よその会社には、書けない話です。",
         telops=["【聞かれたこと】を書き留める", "【断ったこと】もネタになる"]),
    dict(bg=f"{A}/s_gamen.png", bg_marks=[], kicker="3 下書きする", headline="元の話と見比べる",
         narration="AIが事実を文にします。投稿のすぐ下に、元の話を並べました。人が読んで確かめたものだけ、写すボタンが付きます。",
         reading="エーアイが、事実を文にします。投稿のすぐ下に、元の話を並べました。人が読んで確かめたものだけ、写すボタンが付きます。",
         telops=["下に【元の話】が並ぶ", "【確かめたもの】だけ写せる"]),
    dict(bg=f"{A}/s_tenken.png", bg_marks=[], kicker="4 点検する", headline="出す前に見つける",
         narration="元の話に無い数字、お客様の名前、違う曜日。出す前に知らせます。投稿は自動ではせず、人が出します。",
         reading="元の話に無い数字、お客様の名前、違う曜日。出す前に知らせます。投稿は自動ではせず、人が出します。",
         telops=["【無い数字】を知らせる", "出すのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 会社のSNS発信の続け方", headline="下書きを公開中",
         narration="まず1つ、今週聞かれたことを書いてみませんか。続きは、エクスブリッジのブログで。",
         reading="まずひとつ、今週聞かれたことを、書いてみませんか。続きは、エクスブリッジのブログで。",
         telops=["まず【今週聞かれたこと】を1つ", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のSNSはAIに話を作らせず仕事の中から書く｜電子書籍『AI駆動 会社のSNS発信の続け方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-ai-sns-toukou-neta-suuji-tenken.html",
     "summary": "電子書籍『AI駆動 会社のSNS発信の続け方』の紹介。AIに投稿を丸ごと頼むと、どこの会社でも通じる文や言っていない話が返ることがある。お客様に聞かれたことや断ったことを先に事実として書き留め、AIが文にし、元の話に無い数字、お客様の名前、違う曜日を出す前に点検する。投稿は自動ではせず人が出す。画面の会社と出来事はすべて架空。",
     "keywords": ["SNS", "企業アカウント", "AI", "Instagram", "X", "集客", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
