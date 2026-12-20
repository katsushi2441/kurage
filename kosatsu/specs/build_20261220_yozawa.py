#!/usr/bin/env python3
"""2026-12-20 電子書籍『与沢翼の20年』の驚きショート。
生きている人の本なので、からかう調子にしない・本人の写真を使わない・推し量ることを言わない（kbook-yozawa-tsubasa/STYLE.md）。
1・6場面目は H3（夜の机の上の年表の巻物と新聞、そばに浮かぶクラゲ。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_yozawa.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-yozawa"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-yozawa-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="出どころで確かめる", headline="20年を調べ直した",
         narration="与沢翼さんに、何があったのか。検索すると、出どころの無い話が、たくさん出てきます。そこで、20年を、本人の言葉と報道だけで、調べ直しました。",
         reading="よざわつばささんに、何があったのか。検索すると、出どころの無い話が、たくさん出てきます。そこで、にじゅうねんを、本人の言葉と、報道だけで、調べ直しました。",
         telops=["【出どころの無い話】が多い", "【本人の言葉と報道】だけで"]),
    dict(bg=f"{A}/s_zairyo.jpg", bg_marks=[], kicker="材料は3つだけ", headline="うわさは使わない",
         narration="使った材料は、3つだけです。本人の著書、本人の発信、編集部のある媒体の報道。資産の額は、どれも本人が語った数字として、書きました。",
         reading="使った材料は、みっつだけです。本人の著書、本人の発信、編集部のある媒体の報道。資産の額は、どれも、本人が語った数字として、書きました。",
         telops=["【著書・発信・報道】の3つ", "数字は【本人の申告】"]),
    dict(bg=f"{A}/s_hasan.jpg", bg_marks=[], kicker="2014年4月26日", headline="本人の文は破産せず",
         narration="2014年の出来事は、いまも、破産と語られます。けれども、本人の文は、破産せず、でした。媒体の書き方は、13通り。本では、食い違ったまま、並べています。",
         reading="にせんじゅうよねんの出来事は、いまも、はさんと語られます。けれども、本人の文は、はさんせず、でした。媒体の書き方は、じゅうさんとおり。本では、食い違ったまま、並べています。",
         telops=["本人の文は【破産せず】", "媒体の書き方は【13通り】"]),
    dict(bg=f"{A}/s_nenpyo.jpg", bg_marks=[], kicker="2006年から2026年", headline="数字を公開し続けた",
         narration="学生起業、資金ショート、海外での投資。年表にすると、良いときも、悪いときも、数字を自分で公開し続けてきた、20年でした。",
         reading="学生起業、資金ショート、海外での投資。年表にすると、良いときも、悪いときも、数字を、自分で公開し続けてきた、にじゅうねんでした。",
         telops=["【起業・資金ショート・投資】", "数字を【自分で公開】し続けた"]),
    dict(bg=f"{A}/s_wakaranai.jpg", bg_marks=[], kicker="2026年12月20日時点", headline="分からないと書く",
         narration="2026年のことは、報じられた事実と、分かっていないことを、分けました。12月20日の時点で、警察の発表や、逮捕の報道は、確認できていません。",
         reading="にせんにじゅうろくねんのことは、報じられた事実と、分かっていないことを、分けました。じゅうにがつはつかの時点で、警察の発表や、逮捕の報道は、確認できていません。",
         telops=["【事実】と【分かっていないこと】", "逮捕の報道は【確認できていない】"]),
    dict(bg=H3, bg_start=4, kicker="与沢翼の20年", headline="推測は広めない",
         narration="調べたことを、1冊の本にしました。与沢翼の20年。出どころの無い話は、どうか、広めないでください。続きは、エクスブリッジのブログで。",
         reading="調べたことを、いっさつの本にしました。よざわつばさの、にじゅうねん。出どころの無い話は、どうか、広めないでください。続きは、エクスブリッジのブログで。",
         telops=["【与沢翼の20年】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】与沢翼の「破産」は、本人の言葉では破産ではなかった｜与沢翼の20年",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-20-yozawa-tsubasa-nani-ga-atta-20nen.html",
    "summary": "与沢翼氏に何があったのかを、本人の著書・発信と編集部のある媒体の報道だけで確かめ直した。2014年の出来事は、本人の文では「破産せず」で、媒体の書き方は13通り。2026年12月20日時点で、警察の発表や逮捕の報道は確認できていない。うわさと推測を書かずに20年をたどった電子書籍『与沢翼の20年』を1分で紹介するショート。",
    "keywords": ["与沢翼", "与沢翼 何があった", "与沢翼 現在", "資金ショート", "年表", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
