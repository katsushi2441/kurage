#!/usr/bin/env python3
"""2026-12-20 電子書籍『Stray Kids と K-POP の AI 活用』の驚きショート（記事: vibeblog の straykids-ai-ongaku-saiseisu）。
1・6場面目は H3（夜の自宅の音楽スタジオ。人・手・画面の文字は写さない）、2〜4場面目は再生数のカード、5場面目は Mind の本のページ（価格の欄は外す）。
数字は kbook-kpop-ai/materials/yt_skz_stats.md・early_stats.md のとおり。メンバーの写真・歌詞は使わない。公認と読める言い方をしない。本の価格は書かない。
画像は kbook-kpop-ai/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_kpopai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-kpopai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kpopai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-straykids-ai-ongaku-saiseisu.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="伸びたのは曲じゃない",
         narration="AIで作った曲に、Stray Kidsの名前を付けて上げてみました。いちばん見られたのは、曲ではありませんでした。",
         reading="エーアイで作った曲に、ストレイキッズの名前を付けて上げてみました。いちばん見られたのは、曲ではありませんでした。",
         telops=["AIの曲に【Stray Kids】の題名", "1位は【曲じゃなかった】"]),
    dict(bg=f"{A}/s_top.jpg", bg_marks=[], kicker="1 題名に入れた22本", headline="1位は6,215回",
         narration="1位は、AIのラジオでStray Kidsの世界観を語った番組で、6,215回。曲の最多は860回でした。",
         reading="いちいは、エーアイのラジオで、ストレイキッズの世界観を語った番組で、ろくせんにひゃくじゅうごかい。曲の最多は、はっぴゃくろくじゅっかいでした。",
         telops=["番組は【6,215回】", "曲の最多は【860回】"]),
    dict(bg=f"{A}/s_same.jpg", bg_marks=[], kicker="2 曲どうしで比べる", headline="ほぼ同じだった",
         narration="名前を入れた曲の真ん中の値は364回。名前のない曲は360回で、ほとんど変わりません。",
         reading="名前を入れた曲の、真ん中の値は、さんびゃくろくじゅうよんかい。名前のない曲は、さんびゃくろくじゅっかいで、ほとんど変わりません。",
         telops=["名前あり【364回】", "名前なし【360回】"]),
    dict(bg=f"{A}/s_famous.jpg", bg_marks=[], kicker="3 効いたのは", headline="知られた言葉",
         narration="差が出たのは、知られた名前かどうか。有名な作品名の題名は、抽象的な題名の2倍以上でした。",
         reading="差が出たのは、知られた名前かどうか。有名な作品名の題名は、抽象的な題名の、にばい以上でした。",
         telops=["知られた名前【412回】", "抽象的な題名【163回】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめた", headline="業界のAIと戦略も",
         narration="K-POPの事務所のAI活用と、Stray Kidsの戦略も調べて、AIが読める電子書籍にまとめました。",
         reading="ケーポップの事務所のエーアイ活用と、ストレイキッズの戦略も調べて、エーアイが読める電子書籍にまとめました。",
         telops=["HYBE・SM・JYPの【AI】", "Stray Kidsの【戦略】"]),
    dict(bg=H3, bg_start=4, kicker="Stray Kids と K-POP の AI 活用", headline="効いたのは言葉",
         narration="伸びたのはAIの出来ではなく、言葉の強さでした。続きは、エクスブリッジのブログで。",
         reading="伸びたのは、エーアイの出来ではなく、言葉の強さでした。続きは、エクスブリッジのブログで。",
         telops=["AIの出来より【言葉の強さ】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIの曲に「Stray Kids」と付けたら？いちばん見られたのは曲じゃなかった",
    "blog_url": BLOG,
    "summary": "AI 音楽のサービス Suno で作った曲に Stray Kids の名前を付けて YouTube に上げた22本の再生数（2026年12月20日に読んだ数字）。合計14,049回、1位は AI のラジオで Stray Kids の世界観を語った番組の6,215回、曲の最多は860回。名前を入れた曲の中央値364回、同じ時期の名前のない曲360回でほぼ同じ。知られた作品名の題名は412回、抽象的な題名は162.5回。伸びたのは AI の出来ではなく言葉の強さだった。電子書籍『Stray Kids と K-POP の AI 活用』を1分で紹介するショート。公認ではない。",
    "keywords": ["Stray Kids", "Stray Kids AI", "K-POP AI", "AI 音楽", "Suno", "HYBE", "JYP", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
