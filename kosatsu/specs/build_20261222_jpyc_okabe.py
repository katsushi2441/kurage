#!/usr/bin/env python3
"""2026-12-22 電子書籍『岡部典孝とJPYC』の驚きショート。
推測しない・判定しない・投資を勧めない・値上がりや将来の規模を言わない・人物の写真や JPYC のロゴを使わない（kbook-jpyc-okabe/STYLE.md）。
数字は会社の発表で、出どころを添える。1・6場面目は H3（夜の机と書類・人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_jpyc_okabe.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-jpyc-okabe"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jpyc-okabe-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="日本円ステーブルコイン", headline="JPYCの1年",
         narration="日本円のステーブルコイン、JPYC。発行から1年で何があったのかを、本人の言葉と報道で確かめました。",
         reading="日本円のステーブルコイン、ジェイピーワイシー。発行からいちねんで何があったのかを、本人の言葉と報道で確かめました。",
         telops=["【JPYC】の発行から1年", "【本人の言葉と報道】で"]),
    dict(bg=f"{A}/s_ayumi.jpg", bg_marks=[], kicker="2021年〜2025年", headline="電子決済手段へ",
         narration="2021年に前払式として出たJPYCは、法律が変わり、資金移動業の登録を経て、2025年10月27日に電子決済手段として出ました。",
         reading="にせんにじゅういちねんに、前払い式として出たジェイピーワイシーは、法律が変わり、資金移動業の登録を経て、にせんにじゅうごねん、じゅうがつにじゅうななにちに、電子決済手段として出ました。",
         telops=["2021年は【前払式】", "2025年に【電子決済手段】"]),
    dict(bg=f"{A}/s_ichinen.jpg", bg_marks=[], kicker="会社の発表では", headline="累計100億円を超えた",
         narration="会社の発表では、累計の発行額は2026年9月18日時点で100億円を超えました。それでも1年目、岡部社長は率直に、伸びてないなと思っている、と語っています。",
         reading="会社の発表では、累計の発行額は、にせんにじゅうろくねん、くがつじゅうはちにち時点で、ひゃくおくえんを超えました。それでもいちねんめ、おかべ社長は、率直に、伸びてないなと思っている、と語っています。",
         telops=["累計【100億円】超（会社の発表）", "「率直に、【伸びてない】なと」"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="出どころで違う", headline="数字が食い違う",
         narration="1周年の流通の額も、資金調達の総額も、媒体によって数字が違います。本では違ったまま並べ、どれが正しいかは書いていません。",
         reading="いっしゅうねんの流通の額も、資金調達の総額も、媒体によって数字が違います。本では違ったまま並べ、どれが正しいかは、書いていません。",
         telops=["数字が【食い違う】", "【並べるだけ】"]),
    dict(bg=f"{A}/s_shirabekata.jpg", bg_marks=[], kicker="調べ方", headline="予想は書かない",
         narration="材料は、本人の発信、会社の発表、編集部のある報道、金融庁の資料だけ。値上がりの予想も、投資の勧めも書いていません。",
         reading="材料は、本人の発信、会社の発表、編集部のある報道、金融庁の資料だけ。値上がりの予想も、投資の勧めも、書いていません。",
         telops=["【発表と報道】だけ", "【予想】は書かない"]),
    dict(bg=H3, bg_start=4, kicker="岡部典孝とJPYC", headline="歩みを1冊に",
         narration="ゲームの中のお金の事業から、JPYCを出すまで、そして発行から1年まで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="ゲームの中のお金の事業から、ジェイピーワイシーを出すまで、そして発行からいちねんまで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【岡部典孝とJPYC】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】JPYCは発行1年で累計100億円、それでも社長は「伸びてない」｜岡部典孝とJPYC",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-jpyc-okabe-hakkou-ichinen-nani-ga-atta.html",
    "summary": "日本円ステーブルコインの JPYC は、2021年に前払式支払手段として出て、改正資金決済法と資金移動業者の登録を経て、2025年10月27日に電子決済手段として発行された。会社の発表では累計発行額は2026年9月18日時点で100億円を超え、発行1年の NADA NEWS のインタビューで岡部典孝氏は「率直に、伸びてないなと思っている。」と語った。媒体で食い違う数字は並べるだけにした電子書籍『岡部典孝とJPYC』を1分で紹介するショート。",
    "keywords": ["JPYC", "岡部典孝", "日本円ステーブルコイン", "ステーブルコイン", "電子決済手段", "資金決済法", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
