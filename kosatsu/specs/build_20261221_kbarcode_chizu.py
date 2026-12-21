#!/usr/bin/env python3
"""2026-12-21 Kurage バーコード照合の倉庫の棚の地図の驚きショート（記事: vibeblog の location-kanri-barcode-tana-chizu-monitor）。
1・6場面目は H3（朝の工場の倉庫・スマホでバーコードを撮るとモニターの地図の1つが光る。文字は写さない）、2〜5場面目は くらげ製作所の見本データの画面。
画像は kbarcode-sales/kosatsu/shots_chizu.py で撮り、切り出しは assets/2026-12-21-kbarcode-chizu/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_kbarcode_chizu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-kbarcode-chizu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kbarcode-chizu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-location-kanri-barcode-tana-chizu-monitor.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="棚の地図がモニターに",
         narration="スマホで棚と箱のバーコードを撮るだけで、倉庫のどこに何があるかが、事務所のモニターの地図に出ます。",
         reading="スマホで、棚と箱のバーコードを撮るだけで、倉庫のどこに何があるかが、事務所のモニターの地図に出ます。",
         telops=["スマホで【棚と箱を撮る】", "モニターの【地図に出る】"]),
    dict(bg=f"{A}/s_map.jpg", bg_marks=[], kicker="1 棚の並びのまま", headline="どこに何があるか",
         narration="棚の並びのとおりに、いまある品名とケースの数を出します。5秒ごとに新しくなります。",
         reading="棚の並びのとおりに、いまある品名と、ケースの数を出します。ごびょうごとに、新しくなります。",
         telops=["棚ごとに【品名と数】", "【5秒ごと】に新しく"]),
    dict(bg=f"{A}/s_search.jpg", bg_marks=[], kicker="2 探し回らない", headline="探すと棚が光る",
         narration="品名で探すと、その品がある棚の色が変わります。2つの棚に分かれていても、両方とも分かります。",
         reading="品名で探すと、その品がある棚の色が変わります。ふたつの棚に分かれていても、両方とも分かります。",
         telops=["品名で探すと【棚の色が変わる】", "分かれていても【両方】"]),
    dict(bg=f"{A}/s_phone.jpg", bg_marks=[], kicker="3 撮った瞬間に", headline="優先して移す品",
         narration="箱を撮ったとき、注残がある品や在庫が少ない品なら、出荷場へ優先して移すように出ます。",
         reading="箱を撮ったとき、ちゅうざんがある品や、在庫が少ない品なら、出荷場へ、優先して移すように出ます。",
         telops=["【注残あり】【在庫が少ない】", "出荷場へ【優先して移す】"]),
    dict(bg=f"{A}/s_stock.jpg", bg_marks=[], kicker="4 数は持たない", headline="在庫はCSVで読む",
         narration="在庫と注残は、基幹システムの CSV を取り込むだけです。数を増やしたり減らしたりはしません。",
         reading="在庫と、ちゅうざんは、基幹システムの、シーエスブイを取り込むだけです。数を、増やしたり減らしたりはしません。",
         telops=["基幹システムの【CSVを読むだけ】", "数は【基幹システム】が正"]),
    dict(bg=H3, bg_start=4, kicker="Kurage バーコード照合", headline="場所はスマホで",
         narration="在庫の数は基幹システムで、どこにあるかはスマホのバーコードで。続きは、エクスブリッジのブログで。",
         reading="在庫の数は基幹システムで、どこにあるかは、スマホのバーコードで。続きは、エクスブリッジのブログで。",
         telops=["置き場所は【スマホで記録】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】倉庫のどこに何があるか、モニターの地図に出る？バーコードで棚と箱を撮るだけ",
    "blog_url": BLOG,
    "summary": "スマホのブラウザでバーコードを撮る Kurage バーコード照合に、倉庫の棚の地図を足した。棚のバーコード、箱のバーコードの順に撮ると、どの棚に何をしまったかが残り、棚の並びのままの地図に品名とケースの数が5秒ごとに出る。品名で探すと棚の色が変わる。基幹システムの在庫・注残の CSV を取り込むと、撮ったときに「注残あり → 出荷場へ優先して移す」と出る。在庫の数はこのシステムでは持たない、という分け方を1分で紹介するショート。",
    "keywords": ["ロケーション管理 バーコード", "倉庫 棚 地図", "モニター", "在庫 注残", "スマホ バーコード", "Kurage バーコード照合"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
