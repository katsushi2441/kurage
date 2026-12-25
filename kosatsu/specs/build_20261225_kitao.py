#!/usr/bin/env python3
"""2026-12-25 電子書籍『北尾吉孝とJPYSCとJPYC』の驚きショート（記事: vibeblog の kitao-yoshitaka-jpysc-jpyc-chigai）。
本の原稿と kbook-kitao-jpysc-jpyc/STYLE.md の範囲だけを言う。優劣・勝ち負け・値上がりを言わない。買収の話は「北尾氏が話したと報じられた」と言い、岡部氏の言葉を必ず並べる。
人物の写真・コインのロゴ・価格は使わない。1・6場面目は H3（夜の執務室の机に、無地の銀貨の山が2つ）、間は本の中身（kbook-kitao-jpysc-jpyc/kosatsu/caps.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_kitao.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-kitao"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kitao-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="名前がそっくり", headline="円のコインが2つ",
         narration="SBI グループの JPYSC と、先に出た JPYC。名前はそっくりですが、発行する会社も、法律の型も違います。",
         reading="エスビーアイグループの、ジェイピーワイエスシーと、先に出た、ジェイピーワイシー。名前はそっくりですが、発行する会社も、法律の型も違います。",
         telops=["【JPYSC】と【JPYC】", "発行する会社が【違う】"]),
    dict(bg=f"{A}/s_kata.jpg", bg_marks=[], kicker="1 だれが出しているか", headline="会社と信託銀行",
         narration="JPYC は、JPYC 株式会社が、2025年10月から発行しています。JPYSC は、信託銀行が、2026年6月に発行しました。",
         reading="ジェイピーワイシーは、ジェイピーワイシー株式会社が、にせんにじゅうごねん、じゅうがつから発行しています。ジェイピーワイエスシーは、信託銀行が、にせんにじゅうろくねん、ろくがつに発行しました。",
         telops=["JPYC は【資金移動業型】", "JPYSC は【信託型】"]),
    dict(bg=f"{A}/s_baishuu.jpg", bg_marks=[], kicker="2 驚きの話", headline="買収を持ちかけた",
         narration="SBI の北尾吉孝氏は、2026年5月の決算説明会で、JPYC の会社に買収を持ちかけたが、価格が折り合わずやめた、と話したと報じられました。",
         reading="エスビーアイの、きたおよしたか氏は、にせんにじゅうろくねん、ごがつの、決算説明会で、ジェイピーワイシーの会社に、買収を持ちかけたが、価格が折り合わず、やめた、と話したと、報じられました。",
         telops=["【2026年5月】の決算説明会", "時期と金額は【公表なし】"]),
    dict(bg=f"{A}/s_yell.jpg", bg_marks=[], kicker="3 言われた側は", headline="北尾さん流のエール",
         narration="JPYC の岡部典孝氏は、3週間後の発表会で、北尾さん流のエール、あるいは叱咤激励だと受け止めている、と答えています。",
         reading="ジェイピーワイシーの、おかべのりたか氏は、さんしゅうかんごの発表会で、きたおさんりゅうの、エール、あるいは、しった激励だと受け止めている、と答えています。",
         telops=["岡部氏の【受け止め】", "2人の言葉を【並べて】読む"]),
    dict(bg=f"{A}/s_basho.jpg", bg_marks=[], kicker="4 使える場所", headline="1月6日から外へ",
         narration="JPYSC は、いまは SBI VCトレードの口座の中だけ。2027年1月6日から、外のウォレットへ出せるようになる予定です。",
         reading="ジェイピーワイエスシーは、いまは、エスビーアイ、ブイシートレードの、口座の中だけ。にせんにじゅうななねん、いちがつ、むいかから、外のウォレットへ、出せるようになる予定です。",
         telops=["いまは【口座の中】だけ", "【1月6日】から外へ（予定）"]),
    dict(bg=H3, bg_start=4, kicker="北尾吉孝とJPYSCとJPYC", headline="出どころで確かめる",
         narration="野村證券から SBI、そして円のコインまで。本人の言葉と発表、報道でたどり、1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="のむらしょうけんから、エスビーアイ、そして、円のコインまで。本人の言葉と発表、報道でたどり、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["投資を【勧めない】本です", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】SBIはJPYCに買収を持ちかけていた｜北尾吉孝氏とJPYSC、JPYCとの違い",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-25-kitao-yoshitaka-jpysc-jpyc-chigai.html",
    "summary": "SBI グループの円建てステーブルコイン JPYSC と、先に出た JPYC は、発行者も法律の型も違う。JPYC は JPYC 株式会社の資金移動業型、JPYSC は SBI新生信託銀行の信託型。北尾吉孝氏は2026年5月の決算説明会で、JPYC 社に買収を持ちかけたが価格が折り合わずやめたと話した、と報じられた（時期と金額は公表なし）。岡部典孝氏は「北尾さん流のエール、あるいは叱咤激励だと受け止めている」と答えた。JPYSC は2027年1月6日から口座の外へ出せるようになる予定。電子書籍『北尾吉孝とJPYSCとJPYC』を1分ほどで紹介するショート。投資を勧めるものではない。",
    "keywords": ["北尾吉孝", "JPYSC", "JPYC", "SBI", "岡部典孝", "ステーブルコイン", "電子書籍", "MCP"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
