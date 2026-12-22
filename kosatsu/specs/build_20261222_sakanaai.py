#!/usr/bin/env python3
"""2026-12-22 電子書籍『サカナクションとAI音楽』の驚きショート（記事: vibeblog の sakanaction-yamaguchi-ai-ongaku-kyouzon）。
1・6場面目は H3（開演前の誰もいない舞台とマイクと光るノート PC。人・顔・文字・ロゴは写さない）、2・3場面目は山口一郎さんの投稿の言葉（原文どおり）、
4場面目は業界の動き、5場面目は Mind の本のページ（価格の欄は外す）。サカナクションの曲・映像・写真・ロゴ・歌詞は使わない。公認と読める言い方をしない。価格は書かない。
画像は kbook-sakanaction-ai/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_sakanaai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-sakanaai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sakanaai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-sakanaction-yamaguchi-ai-ongaku-kyouzon.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="Xに9本の考察",
         narration="サカナクションの山口一郎さんが、AIと音楽についての考えを、Xに9本に分けて書きました。",
         reading="サカナクションの、やまぐちいちろうさんが、エーアイと音楽についての考えを、エックスに、きゅうほんに分けて書きました。",
         telops=["山口一郎さんが【9本】の投稿", "テーマは【AIと音楽】"]),
    dict(bg=f"{A}/s_kashi.jpg", bg_marks=[], kicker="1 日本語の歌詞", headline="AIはまだ届かない",
         narration="AIは音楽の構造には大きな可能性があるけれど、日本語の歌詞には、まだ十分に届いていないと感じる、と書いています。",
         reading="エーアイは、音楽の構造には大きな可能性があるけれど、日本語の歌詞には、まだ十分に届いていないと感じる、と書いています。",
         telops=["構造には【大きな可能性】", "日本語の歌詞は【まだ】"]),
    dict(bg=f"{A}/s_kyouzon.jpg", bg_marks=[], kicker="2 二つの音楽", headline="対立させない",
         narration="AIが作る音楽と、人が作る音楽。それぞれ違う価値を持って共存していけばいい、という考えです。",
         reading="エーアイが作る音楽と、人が作る音楽。それぞれ違う価値を持って、共存していけばいい、という考えです。",
         telops=["AIの音楽と【人の音楽】", "それぞれの価値で【共存】"]),
    dict(bg=f"{A}/s_gyokai.jpg", bg_marks=[], kicker="3 業界では", headline="線引きが進む",
         narration="同じころ業界では、AIの作曲サービスとレコード会社の和解や判決、YouTubeの新しい決まりが続いていました。",
         reading="同じころ業界では、エーアイの作曲サービスとレコード会社の和解や判決、ユーチューブの新しい決まりが続いていました。",
         telops=["和解と【判決】", "YouTubeの【新しい決まり】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめた", headline="本人の言葉で読む",
         narration="9本を本人の言葉のまま読み、業界の動きと並べて、AIが読める電子書籍にまとめました。",
         reading="きゅうほんを、本人の言葉のまま読み、業界の動きと並べて、エーアイが読める電子書籍にまとめました。",
         telops=["原文と【一字一句】照らす", "賛否は【判定しない】"]),
    dict(bg=H3, bg_start=4, kicker="サカナクションとAI音楽", headline="代替でなく拡張",
         narration="AIに創作を代わってもらうのではなく、AIで人の創作意欲を広げる。続きは、エクスブリッジのブログで。",
         reading="エーアイに創作を代わってもらうのではなく、エーアイで、人の創作意欲を広げる。続きは、エクスブリッジのブログで。",
         telops=["AIで【創作意欲を広げる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】サカナクション山口一郎さんがXに9本｜AIと音楽の「共存」、日本語の歌詞はまだ届かない",
    "blog_url": BLOG,
    "summary": "サカナクションの山口一郎さんが2026年12月22日の朝、X に AI と音楽についての考えを9本に分けて書いた。AI は音楽の構造には大きな可能性があるが、日本語の歌詞にはまだ十分に届いていないと感じる領域がある。AI が作る音楽と人間が作る音楽がそれぞれ異なる価値を持って共存していけばいい。同じころ業界では Suno とレコード会社の和解、ドイツの裁判所の判決（確定していない）、YouTube の新しい決まりが続いた。9本を本人の言葉のまま読み、業界の動きと並べた電子書籍『サカナクションとAI音楽』を1分で紹介するショート。公認ではない。",
    "keywords": ["サカナクション", "山口一郎", "AI 音楽", "生成 AI", "Suno", "著作権", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
