#!/usr/bin/env python3
"""2026-12-17 電子書籍『n8n 入門』の驚きショート（記事: n8n で CSV が文字化けする）。
1・6場面目は H3（本から光のノードの鎖が伸び、封筒が仕分けられる）、2〜5場面目は記事の切り抜き・本のページ（価格の欄は外す）。
事実は kbook-kits/books/n8n/manuscript/06_sjis_csv.md のものだけ。画像は kurage/kosatsu/shot_full_20261217.py → crop_20261217.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_n8nbook.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-n8nbook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-n8nbook-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-n8n-csv-mojibake-shift-jis.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの文字化け", headline="CSVが読めない",
         narration="基幹システムや会計ソフトとやりとりする、Shift_JISのCSV。業務の自動化のn8nで読むと、文字化けしました。",
         reading="基幹システムや、会計ソフトとやりとりする、シフトジスの、シーエスブイ。業務の自動化の、エヌエイトエヌで読むと、文字化けしました。",
         telops=["基幹システムの【Shift_JIS】", "n8n で読むと【文字化け】"]),
    dict(bg=f"{A}/s_table.jpg", bg_marks=[[0, 133, 1100, 66]], kicker="1 4つのやり方で確かめた", headline="選択肢に無い",
         narration="CSVを読む操作の、文字コードの選択肢に、Shift_JISがありません。",
         reading="シーエスブイを読む操作の、文字コードの選択肢に、シフトジスが、ありません。",
         telops=["選択肢に【Shift_JIS が無い】", "【4つのやり方】で確かめた"]),
    dict(bg=f"{A}/s_table.jpg", bg_marks=[[0, 268, 1100, 40]], kicker="2 書き出しも", headline="指定してもUTF-8",
         narration="書き出しはもっと分かりにくく、Shift_JISを指定しても、BOM付きのUTF-8で出てきました。画面では指定できているので、気づきにくい罠です。",
         reading="書き出しは、もっと分かりにくく、シフトジスを指定しても、ボム付きの、ユーティーエフエイトで出てきました。画面では指定できているので、気づきにくい罠です。",
         telops=["指定しても【UTF-8】で出た", "画面では【気づけない】"]),
    dict(bg=f"{A}/s_code.jpg", bg_marks=[], kicker="3 直し方", headline="テキストで読んで分ける",
         narration="直し方は、CSVの操作を使わないことです。Shift_JISのテキストとして読み書きし、行と列はCodeノードで扱うと、正しく扱えました。",
         reading="直し方は、シーエスブイの操作を、使わないことです。シフトジスのテキストとして読み書きし、行と列は、コードノードで扱うと、正しく扱えました。",
         telops=["【テキスト】として読み書き", "行と列は【Codeノード】で"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を1冊に", headline="AIが読める入門書",
         narration="日本語の画面での導入、社内のAIでの問い合わせの振り分け、戻せるバックアップまで。n8n入門は、AIが読める本です。",
         reading="日本語の画面での導入、社内のエーアイでの、問い合わせの振り分け、戻せるバックアップまで。エヌエイトエヌ入門は、エーアイが読める本です。",
         telops=["【n8n 入門】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="n8n 入門", headline="日本のデータで自動化",
         narration="日本の会社のデータで、業務の自動化を自社で。n8n入門。続きは、エクスブリッジのブログで。",
         reading="日本の会社のデータで、業務の自動化を、自社で。エヌエイトエヌ入門。続きは、エクスブリッジのブログで。",
         telops=["業務の自動化を【自社で】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】n8n で CSV が文字化け｜n8n 入門",
    "blog_url": BLOG,
    "summary": "業務の自動化の n8n（3.5.6）で Shift_JIS の CSV を扱うと、読む操作に Shift_JIS の選択肢が無く文字化けし、Shift_JIS を指定して書き出しても BOM 付きの UTF-8 で出た。テキストとして Shift_JIS で読み書きし、行と列を Code ノードで扱うと正しく扱えた。電子書籍『n8n 入門』を1分で紹介するショート。",
    "keywords": ["n8n", "CSV 文字化け", "Shift_JIS", "業務の自動化", "Code ノード", "n8n 入門", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
