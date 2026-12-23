#!/usr/bin/env python3
"""2026-12-24 電子書籍『IT革命で日本は幸せな社会になったのか』の驚きショート（記事: vibeblog の it-kakumei-shiawase-ushinawareta-30nen-toukei）。
1・6場面目は H3（1990年代のパソコンからクラゲの触手のような光の網へ。人・顔・文字・ロゴは写さない）、
2〜4場面目は統計のカード（数字は原稿の第4・10・9章のとおり）、5場面目は Mind の本のページ（価格の欄は外す）。
企業名・ロゴは使わない。誰が得をしたかは言い切らない。価格は書かない。
画像は kbook-it-kakumei-shiawase/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261224_itkakumei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-24-itkakumei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-itkakumei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-24-it-kakumei-shiawase-ushinawareta-30nen-toukei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="IT革命の30年",
         narration="1995年にWindows95が発売され、2000年には「IT革命」が流行語になりました。それから30年、暮らしは楽になったのでしょうか。",
         reading="せんきゅうひゃくきゅうじゅうごねんに、ウィンドウズきゅうじゅうごが発売され、にせんねんには、アイティー革命が流行語になりました。それから三十年、暮らしは楽になったのでしょうか。",
         telops=["1995年【Windows95】", "2000年【IT革命】が流行語に"]),
    dict(bg=f"{A}/s_chingin.jpg", bg_marks=[], kicker="1 給料", headline="実質賃金は下がった",
         narration="実質賃金指数は、1996年の116.5がいちばん高く、2025年は98.0です。給料で買えるものは、むしろ減ってきました。",
         reading="実質賃金指数は、せんきゅうひゃくきゅうじゅうろくねんの、ひゃくじゅうろくてんごが、いちばん高く、にせんにじゅうごねんは、きゅうじゅうはちてんぜろです。給料で買えるものは、むしろ減ってきました。",
         telops=["1996年【116.5】", "2025年【98.0】"]),
    dict(bg=f"{A}/s_kigyou.jpg", bg_marks=[], kicker="2 会社のお金", headline="配当は約10.9倍",
         narration="法人企業統計で1997年度と2025年度を比べると、経常利益は約4.5倍、配当金は約10.9倍。人件費は約1.16倍でした。",
         reading="法人企業統計で、せんきゅうひゃくきゅうじゅうななねんどと、にせんにじゅうごねんどを比べると、経常利益は、やく四てんご倍、配当金は、やく十てんきゅう倍。人件費は、やく一てんいちろく倍でした。",
         telops=["配当金は【約10.9倍】", "人件費は【約1.16倍】"]),
    dict(bg=f"{A}/s_digital.jpg", bg_marks=[], kicker="3 海外へ", headline="デジタル赤字6.6兆円",
         narration="クラウドやネット広告など、海外のサービスに払うデジタル関連の赤字は、2014年の2.0兆円から、2025年には約6.6兆円になりました。",
         reading="クラウドやネット広告など、海外のサービスに払う、デジタル関連の赤字は、にせんじゅうよねんの、にてんぜろ兆円から、にせんにじゅうごねんには、やく、ろくてんろく兆円になりました。",
         telops=["2014年【2.0兆円】", "2025年【約6.6兆円】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 電子書籍に", headline="政府の統計で確かめる",
         narration="こうした数字を、政府の統計の表を開いて1つずつ確かめ、出どころを付けて、AIが読める電子書籍にまとめました。",
         reading="こうした数字を、政府の統計の表を開いて、ひとつずつ確かめ、出どころを付けて、エーアイが読める電子書籍にまとめました。",
         telops=["数字は【政府の統計】で", "出どころの【URL】つき"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 出版", headline="AIは分かち合うもの",
         narration="AI革命では、同じ失敗をしない。AIの力を多くの人のものに。続きは、エクスブリッジのブログで。",
         reading="エーアイ革命では、同じ失敗をしない。エーアイの力を、多くの人のものに。続きは、エクスブリッジのブログで。",
         telops=["AI革命では【同じ失敗をしない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】配当は約10.9倍、人件費は約1.16倍｜IT革命の30年を政府の統計で確かめる",
    "blog_url": BLOG,
    "summary": "1995年の Windows95 と2000年の「IT革命」から30年。実質賃金指数（2020年＝100）は1996年の116.5がいちばん高く2025年は98.0。法人企業統計（金融業と保険業を除く全産業）で1997年度と2025年度を比べると、経常利益は約4.5倍、配当金は約10.9倍、人件費は約1.16倍。デジタル関連の赤字は2014年の2.0兆円から2025年に約6.6兆円。政府の統計で確かめた数字を出どころ付きでまとめた電子書籍『IT革命で日本は幸せな社会になったのか』と、AI革命を多くの人のものにするための Kurage 出版の考えを1分で紹介するショート。",
    "keywords": ["IT革命", "失われた30年", "実質賃金", "デジタル赤字", "法人企業統計", "AI革命", "Kurage 出版", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
