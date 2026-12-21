#!/usr/bin/env python3
"""2026-12-22 電子書籍『溝口勇児とリアルバリュー』の驚きショート。
推測しない・判定しない・政治家や事務所が「関与した」と言わない・人物の写真を使わない・からかわない（kbook-mizoguchi-yuji/STYLE.md）。
1・6場面目は H3（夜の報道の机と年表。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_mizoguchi.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-mizoguchi"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mizoguchi-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="報道と国会の記録で", headline="サナエトークンとは",
         narration="サナエトークンとは、何だったのか。報道と、国会の会議録だけで、確かめ直しました。",
         reading="サナエトークンとは、何だったのか。報道と、国会の会議録だけで、確かめ直しました。",
         telops=["【サナエトークン】とは", "【報道と国会の会議録】で"]),
    dict(bg=f"{A}/s_keii.jpg", bg_marks=[], kicker="2026年2月〜3月", headline="発行から中止まで",
         narration="2月25日に発行。3月2日に高市首相が X で否定し、3月4日に謝罪、3月5日に中止が発表されました。",
         reading="にがつにじゅうごにちに発行。さんがつふつかに、たかいち首相が、エックスで否定し、さんがつよっかに謝罪、さんがついつかに、中止が発表されました。",
         telops=["2月25日に【発行】", "3月5日に【中止】"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="出どころで違う", headline="説明が食い違う",
         narration="中止を公表した日も、補償の対象も、出どころによって違います。本では違ったまま並べ、どちらが正しいかは書いていません。",
         reading="中止を公表した日も、補償の対象も、出どころによって違います。本では違ったまま並べ、どちらが正しいかは、書いていません。",
         telops=["説明が【食い違う】", "【判定しない】"]),
    dict(bg=f"{A}/s_iibun.jpg", bg_marks=[], kicker="REAL VALUE", headline="三人の言い分",
         narration="リアルバリューをめぐる三崎優太氏との件も、三崎氏、溝口氏、堀江氏の言い分を、だれがどこで言ったか付きで並べました。",
         reading="リアルバリューをめぐる、みさきゆうたしとの件も、みさき氏、みぞぐち氏、ほりえ氏の言い分を、だれがどこで言ったか付きで、並べました。",
         telops=["【リアルバリュー】をめぐる件", "言い分を【並べるだけ】"]),
    dict(bg=f"{A}/s_shirabekata.jpg", bg_marks=[], kicker="調べ方", headline="推測は書かない",
         narration="材料は、本人の著書と発信、編集部のある報道、役所の資料だけ。引用は全部、元の文と照らしました。",
         reading="材料は、本人の著書と発信、編集部のある報道、役所の資料だけ。引用は全部、元の文と照らしました。",
         telops=["【報道と公表資料】だけ", "引用は【全部照合】"]),
    dict(bg=H3, bg_start=4, kicker="溝口勇児とリアルバリュー", headline="FiNCからの歩みを1冊に",
         narration="FiNC から BreakingDown、リアルバリュー、そしてサナエトークンまで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="フィンクから、ブレイキングダウン、リアルバリュー、そしてサナエトークンまで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【溝口勇児とリアルバリュー】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】サナエトークンは首相の投稿から3日で中止に｜溝口勇児とリアルバリュー",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-sanae-token-mizoguchi-yuji-nani-ga-atta.html",
    "summary": "サナエトークンは2026年2月25日に発行され、3月2日の高市首相の X の投稿のあと、3月4日に謝罪、3月5日に中止が発表された。NoBorder 側・設計した会社の側・首相の事務所の説明は食い違っていて、本では判定せずに並べた。溝口勇児氏の FiNC からの歩みを報道と国会の記録でたどった電子書籍『溝口勇児とリアルバリュー』を1分で紹介するショート。",
    "keywords": ["サナエトークン", "溝口勇児", "リアルバリュー", "REAL VALUE", "NoBorder", "FiNC", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
