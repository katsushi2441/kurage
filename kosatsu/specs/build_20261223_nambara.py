#!/usr/bin/env python3
"""2026-12-23 電子書籍『マネーの虎 南原竜樹の経歴』の驚きショート。
本人のインタビュー・著書の書誌・本人のサイト・報道で確かめたことだけを言う。政治・家族・住まい・資産・健康を言わない。
人物の写真・番組の映像・ロゴを使わない。X の投稿は「アカウントの投稿」として扱い、本人の言葉と言わない。価格は言わない（kbook-nambara-tatsuki/STYLE.md）。
1・6場面目は H3（夕方の輸入車のショールーム。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_nambara.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-nambara"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-nambara-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="インタビューと報道で", headline="マネーの虎 南原竜樹",
         narration="『マネーの虎』で「冷徹な虎」と呼ばれた南原竜樹氏。その経歴を、本人のインタビューと報道でたどりました。",
         reading="マネーのとらで、れいてつなとら、と呼ばれた、なんばらたつき氏。その経歴を、本人のインタビューと、報道でたどりました。",
         telops=["「【冷徹な虎】」と呼ばれた", "経歴を【出どころ】でたどる"]),
    dict(bg=f"{A}/s_keireki.jpg", bg_marks=[], kicker="報道によれば", headline="学生で輸入車の起業",
         narration="報道によれば、1984年、大学に在学中に高級外車の並行輸入で起業。1988年に会社を作り、英国のMGとローバーの輸入元になりました。2005年、そのMGローバーが経営破綻します。",
         reading="報道によれば、せんきゅうひゃくはちじゅうよねん、大学に在学中に、高級外車の並行輸入で起業。せんきゅうひゃくはちじゅうはちねんに会社を作り、英国のエムジーと、ローバーの輸入元になりました。にせんごねん、そのエムジーローバーが、経営破綻します。",
         telops=["【1984年】学生で起業", "【2005年】MGローバーが破綻"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="出どころで違う", headline="抱えた額が記事ごとに",
         narration="このとき会社が抱えた額は、記事によって違います。20億円の特別損失、25億円の負債、約30億円の借入金。本では1つに決めず、出どころごとに並べました。",
         reading="このとき会社が抱えた額は、記事によって違います。にじゅうおくえんの特別損失、にじゅうごおくえんの負債、やくさんじゅうおくえんの借入金。本では、ひとつに決めず、出どころごとに並べました。",
         telops=["【20億】・【25億】・【約30億】", "1つに決めず【並べる】"]),
    dict(bg=f"{A}/s_xpost.jpg", bg_marks=[], kicker="誰の言葉か", headline="Xは運用代行",
         narration="X のアカウントは、投稿を運用代行に任せていると返信しています。そこで本では、X の投稿を、本人の言葉とは分けて書きました。",
         reading="エックスのアカウントは、投稿を、運用代行に任せている、と返信しています。そこで本では、エックスの投稿を、本人の言葉とは分けて書きました。",
         telops=["投稿は【運用代行】に", "本人の言葉と【分ける】"]),
    dict(bg=f"{A}/s_kakunin.jpg", bg_marks=[], kicker="確かめられなかったこと", headline="公式の沿革が無い",
         narration="会社の公式の沿革は見つからず、設立の日付を書いていたのは、1つの記事だけでした。確かめられなかったことは、一覧にして本に残しています。",
         reading="会社の公式の沿革は見つからず、設立の日付を書いていたのは、ひとつの記事だけでした。確かめられなかったことは、一覧にして、本に残しています。",
         telops=["設立日は【1つの記事だけ】", "確かめられないことは【一覧に】"]),
    dict(bg=H3, bg_start=4, kicker="マネーの虎 南原竜樹の経歴", headline="顧問とYouTube",
         narration="いまは顧問業とYouTubeに力を入れていると報じられています。その経歴を出どころでたどり、1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="いまは、顧問業と、ユーチューブに力を入れていると、報じられています。その経歴を、出どころでたどり、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["いまは【顧問業】と【YouTube】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】抱えた額が記事ごとに違う｜マネーの虎 南原竜樹の経歴",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-23-moneynotora-nambara-keireki-dareno-kotoba.html",
    "summary": "『¥マネーの虎』で「冷徹な虎」と呼ばれた南原竜樹氏は、報道によれば1984年に大学在学中に輸入車の並行輸入で起業し、英国の MG と Rover の輸入元になった。2005年に MGローバーが経営破綻したとき会社が抱えた額は、記事によって20億円の特別損失、25億円の負債、約30億円の借入金と違う。X のアカウントの投稿は運用代行に任せていると返信しているので本人の言葉とは分け、確かめられなかったことは一覧にした電子書籍『マネーの虎 南原竜樹の経歴』を1分で紹介するショート。",
    "keywords": ["南原竜樹", "マネーの虎", "経歴", "MGローバー", "顧問", "電子書籍", "MCP"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
