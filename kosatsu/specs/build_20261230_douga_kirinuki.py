#!/usr/bin/env python3
"""2026-12-30 電子書籍『AI駆動 会社の動画を短く切って使う方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_douga_kirinuki.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-douga-kirinuki-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-douga-kirinuki-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社の動画を短く切る", headline="眠っている30分",
         narration="説明会や、社長の話。会社に眠っている長い動画から、AIに良い所を選ばせて、短い動画にします。",
         reading="説明会や、社長の話。会社に眠っている長い動画から、エーアイに良いところを選ばせて、短い動画にします。",
         telops=["長い動画が【眠っている】", "AIが【候補】を出す"]),
    dict(bg=f"{A}/s_kireru.png", bg_marks=[], kicker="1 起きたこと", headline="条件の前で切れた",
         narration="見本の動画で試すと、ただし、すり減った部品は、という条件の直前で終わりました。何でも測れるように聞こえます。",
         reading="見本の動画で試すと、ただし、すりへった部品は、という条件の直前で終わりました。なんでも、はかれるように聞こえます。",
         telops=["【ただし】の直前で終わる", "何でもできるように【聞こえる】"]),
    dict(bg=f"{A}/s_midashi.png", bg_marks=[], kicker="2 起きたこと", headline="言っていない見出し",
         narration="話した人が言っていない見出しも付きました。急ぎの枠は、基礎の枠という字に。どちらも、読むだけでは気づきません。",
         reading="話した人が言っていない、見出しも付きました。急ぎのわくは、基礎のわく、という字に。どちらも、読むだけでは気づきません。",
         telops=["【言っていない】見出し", "【急ぎ】が【基礎】に"]),
    dict(bg=f"{A}/s_tate.png", bg_marks=[], kicker="3 直す", headline="前と後を読む",
         narration="切った所の、前と後を3行ずつ並べて、人が読みます。条件まで入れても、19秒。3秒延びただけで、元の意味に戻りました。",
         reading="切ったところの、まえとあとを、さんぎょうずつ並べて、人が読みます。条件まで入れても、じゅうきゅう秒。さん秒延びただけで、元の意味に戻りました。",
         telops=["【前と後】を3行ずつ", "3秒延びて【元の意味】に"]),
    dict(bg=f"{A}/s_hito.png", bg_marks=[], kicker="4 聞く", headline="話した人が決める",
         narration="最後は、話した人に見てもらいます。使わないでほしい、も選べる紙にしました。返事が来るまで、公開しません。",
         reading="最後は、話した人に見てもらいます。使わないでほしい、も選べる紙にしました。返事が来るまで、公開しません。",
         telops=["【話した人】に見てもらう", "返事が来るまで【公開しない】"]),
    dict(bg=H3, bg_start=4, kicker="会社の動画を短く切って使う方法", headline="下書きを公開中",
         narration="AIが早くしてくれた分を、確かめることに使う本です。続きは、エクスブリッジのブログで。",
         reading="エーアイが早くしてくれた分を、確かめることに使う本です。続きは、エクスブリッジのブログで。",
         telops=["浮いた時間で【確かめる】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIの切り抜き動画は「ただし」の前で切れることがある｜電子書籍『AI駆動 会社の動画を短く切って使う方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-kirinuki-douga-ai-imi-kawaru-tenken.html",
     "summary": "電子書籍『AI駆動 会社の動画を短く切って使う方法』の紹介。会社の説明会をAIに切り抜かせると、条件の直前で話が終わったり、言っていない見出しが付いたりすることがある。切った所の前と後を3行ずつ並べて人が読み、話した人に見てもらってから公開する手順。動画を切るシステム Kurage 切り抜きの入れ方付き。画面の会社はすべて架空。",
     "keywords": ["切り抜き動画", "ショート動画", "AI動画編集", "会社の動画", "説明会", "テロップ", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
