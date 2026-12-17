#!/usr/bin/env python3
"""2026-12-17 ベンダーロックインの記事（お客様がお金を出して作った基幹システムに、ベンダーが制限をかける異常）の驚きショート。
1・6場面目は H3（経営者が鎖と錠で閉じた光る保管庫に手を伸ばし、鎖が外れて光が流れ出る）、2〜5場面目は記事の切り抜き。
数字・事実は vwork/blog/2026-12-17-vendor-lockin-kikan-system-data-seigen.md のものだけ。特定のベンダー・製品の名前は出さない。
画像は kurage/kosatsu/shot_20261217_vendorlockin.py → crop_20261217_vendorlockin.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_vendorlockin.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-vendorlockin"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-vendorlockin-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-vendor-lockin-kikan-system-data-seigen.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの基幹システム", headline="自社のデータが使えない",
         narration="お客様がお金を出して作った基幹システムなのに、経営者が自社のデータを自由に使えない。そんな会社がたくさんあります。",
         reading="お客様がお金を出して作った、基幹システムなのに、経営者が、自社のデータを、自由に使えない。そんな会社が、たくさんあります。",
         telops=["お金を出したのは【お客様】", "自社のデータが【使えない】"]),
    dict(bg=f"{A}/s_limits.jpg", bg_marks=[], kicker="1 ベンダーが口を閉じた", headline="つなぐと保守の対象外",
         narration="ODBCでつないだら保守の対象外。データベースのパスワードは教えない。データの出力は有償。ソースコードは渡さない。",
         reading="オーディービーシーで、つないだら、保守の対象外。データベースのパスワードは、教えない。データの出力は、有償。ソースコードは、渡さない。",
         telops=["つなぐと【保守の対象外】", "ソースコードは【渡さない】"]),
    dict(bg=f"{A}/s_tech.jpg", bg_marks=[], kicker="2 建前は技術で解ける", headline="参照だけなら壊れない",
         narration="本番が遅くなる、Excelが壊れる、切り分けられない。どれも、参照だけの利用者とビュー、読むだけの複製で解けます。",
         reading="本番が遅くなる、エクセルが壊れる、切り分けられない。どれも、参照だけの利用者と、ビュー、読むだけの複製で、解けます。",
         telops=["参照だけの【利用者とビュー】", "読むだけの【複製】を読ませる"]),
    dict(bg=f"{A}/s_loss.jpg", bg_marks=[], kicker="3 経営の損失", headline="判断が数週間遅れる",
         narration="数字を見たいと思ってから届くまでに数週間。データを使うたびに見積もりと発注。乗り換えもできず、高い保守料金を払い続けます。",
         reading="数字を見たいと思ってから、届くまでに、数週間。データを使うたびに、見積もりと発注。乗り換えもできず、高い保守料金を、払い続けます。",
         telops=["判断が【数週間遅れる】", "使うたびに【見積もりと発注】"]),
    dict(bg=f"{A}/s_ours.jpg", bg_marks=[], kicker="4 当社のやり方", headline="ソースコードも渡す",
         narration="エクスブリッジは、お客様のAIアカウントで、お客様の作業マシンとサーバーで開発し、ソースコードを付けて納めます。",
         reading="エクスブリッジは、お客様の、エーアイアカウントで、お客様の作業マシンと、サーバーで開発し、ソースコードを付けて、納めます。",
         telops=["お客様の【AIアカウント】で", "【ソースコード付き】で納める"]),
    dict(bg=H3, bg_start=4, kicker="ベンダーロックイン", headline="データはお客様のもの",
         narration="お金を出したお客様のシステムに、ベンダーが制限をかけるのは異常です。続きは、エクスブリッジのブログで。",
         reading="お金を出した、お客様のシステムに、ベンダーが制限をかけるのは、異常です。続きは、エクスブリッジのブログで。",
         telops=["制限をかけるのは【異常】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】自社のデータが使えない基幹システム｜ベンダーロックイン",
    "blog_url": BLOG,
    "summary": "お客様がお金を出して作った基幹システムに、ODBC でつなぐと保守の対象外、ソースコードは渡さない、データの出力は有償といった制限をかけるベンダーがある。負荷・構造の変更・切り分けといった建前は、参照だけの利用者・ビュー・読むだけの複製で技術的に解ける。エクスブリッジはお客様の AI アカウント・作業マシン・サーバーで開発し、ソースコード付きで納める。ベンダーロックインの異常を1分で話すショート。",
    "keywords": ["ベンダーロックイン", "基幹システム", "データ活用", "ODBC", "Access", "Excel", "ソースコード 納品", "システム保守"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
