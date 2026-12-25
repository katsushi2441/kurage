#!/usr/bin/env python3
"""2026-12-22 vibeblog『名古屋で事務所のリフォームをお願いできる会社を探しています』の驚きショート。
価格は出さない（s2 は税別の行を外した s2b）。事務所の場所は「名古屋市内」まで（区・住所は出さない・ユーザー決定）。
1・6場面目は H3（人のいないマンションの部屋・床にアイランドの位置を示すテープ）、2〜5場面目は記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_reform.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-reform"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-reform-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="名古屋で募集", headline="リフォーム会社を探す",
         narration="名古屋でシステム開発をしている会社が、事務所のリフォームをお願いできる、リフォーム会社を探しています。",
         reading="なごやで、システム開発をしている会社が、事務所のリフォームを、お願いできる、リフォーム会社を、探しています。",
         telops=["【事務所のリフォーム】", "名古屋の【リフォーム会社】を探しています"]),
    dict(bg=f"{A}/s1.png", bg_marks=[], kicker="お願いしたい工事", headline="壁付けをアイランドに",
         narration="事務所にしている、マンションの2LDK。そのLDKをリフォームして、壁に向かう今のキッチンを、アイランドキッチンにしたいと考えています。",
         reading="事務所にしている、マンションの、にエルディーケー。そのエルディーケーをリフォームして、壁に向かう今のキッチンを、アイランドキッチンにしたいと考えています。",
         telops=["2LDKの【LDK】をリフォーム", "【アイランドキッチン】にしたい"]),
    dict(bg=f"{A}/s2b.png", bg_marks=[], kicker="お互いがお客さん", headline="AI導入を考える会社へ",
         narration="こちらがリフォームの施主になり、リフォーム会社さんには、2日で一緒につくるAI業務システムか、AI導入のお試しで、当社のAIを試していただく。同じくらいの条件なら、そういう会社にお願いしたい、という告知です。",
         reading="こちらが、リフォームの施主になり、リフォーム会社さんには、ふつかで一緒につくる、エーアイ業務システムか、エーアイ導入のおためしで、当社のエーアイを、試していただく。同じくらいの条件なら、そういう会社にお願いしたい、という告知です。",
         telops=["【お互いがお客さん】", "AIを試してくれる会社を【優先】"]),
    dict(bg=f"{A}/s3.png", bg_marks=[], kicker="リフォーム会社の仕事", headline="見積と工程をAIに",
         narration="過去の見積、図面と現場写真、工程と職人さんの予定、施主とのやりとり。こうした仕事をシステムにして、AIが読んだり書いたりできるようにします。",
         reading="過去の見積、図面と現場写真、工程と職人さんの予定、施主とのやりとり。こうした仕事を、システムにして、エーアイが、読んだり書いたりできるようにします。",
         telops=["【見積・図面・写真】", "【工程と施主とのやりとり】も"]),
    dict(bg=f"{A}/s4.png", bg_marks=[], kicker="マンションの注意点", headline="排水とダクトを確かめる",
         narration="マンションで壁付けをアイランドにするときは、管理規約、排水の勾配と床下の高さ、換気ダクトの通り道を、現地で確かめる必要があります。",
         reading="マンションで、壁付けを、アイランドにするときは、管理規約、排水のこうばいと、床下の高さ、換気ダクトの通り道を、現地で確かめる必要があります。",
         telops=["【管理規約】と届け出", "【排水の勾配】と【換気ダクト】"]),
    dict(bg=H3, bg_start=4, kicker="ご連絡をお待ちしています", headline="リフォーム会社さんへ",
         narration="AIの導入を考えている、名古屋のリフォーム会社さん。問い合わせフォームから、ご連絡ください。続きは、エクスブリッジのブログで。",
         reading="エーアイの導入を考えている、なごやの、リフォーム会社さん。問い合わせフォームから、ご連絡ください。続きは、エクスブリッジのブログで。",
         telops=["【AIの導入】を考えている会社さん", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】システム開発の会社が、名古屋のリフォーム会社を探している｜アイランドキッチンとAI導入",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-nagoya-reform-island-kitchen-ai-it-komon.html",
    "summary": "名古屋でシステム開発をしているエクスブリッジが、事務所にしているマンション2LDKのLDKを、キッチンをアイランドキッチンにすることを中心にリフォームする工事をお願いできる会社を探している。2日で一緒につくるAI業務システムかAI導入のお試しで、当社のAIを試してくれるリフォーム会社を優先したい。見積・図面・工程をAIが扱える形にする話と、マンションでアイランドにするときに確かめることを1分で紹介するショート。",
    "keywords": ["名古屋", "リフォーム会社", "アイランドキッチン", "マンション リフォーム", "AI導入", "AI導入のお試し"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
