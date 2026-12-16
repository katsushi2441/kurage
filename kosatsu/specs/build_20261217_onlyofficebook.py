#!/usr/bin/env python3
"""2026-12-17 電子書籍『ONLYOFFICE 入門』の驚きショート（記事: ONLYOFFICE の編集画面を自社システムに組み込む）。
1・6場面目は H3（散らばった紙が宙で整い、薄い束に戻る）、2〜5場面目は記事の切り抜き・本の図・本のページ（価格の欄は外す）。
事実は kbook-kits/books/onlyoffice/manuscript/05_kumikomi.md・07_unyou.md のものだけ。画像は kurage/kosatsu/shot_full_20261217.py → crop_20261217.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_onlyofficebook.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-onlyofficebook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-onlyofficebook-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-onlyoffice-kumikomi-jwt-callback-key.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの落とし穴", headline="保存したのに前の版",
         narration="Word・Excelをブラウザで編集できるONLYOFFICEを、自社のシステムに組み込みました。保存した版を開いたのに、中身が前の版でした。",
         reading="ワード、エクセルを、ブラウザで編集できる、オンリーオフィスを、自社のシステムに組み込みました。保存した版を開いたのに、中身が、前の版でした。",
         telops=["編集画面を【自社のシステムに】", "開いたら【前の版】"]),
    dict(bg=f"{A}/s_status.jpg", bg_marks=[[0, 173, 1100, 42]], kicker="1 やりとりは3つ", headline="閉じると保存の知らせ",
         narration="皆が画面を閉じると、数秒でステータス2、保存しての知らせが届き、保存した版を受け取れました。",
         reading="皆が画面を閉じると、数秒で、ステータス2、保存しての知らせが届き、保存した版を、受け取れました。",
         telops=["閉じて【数秒で】届く", "【status 2】で保存版"]),
    dict(bg=f"{A}/s_samekey.jpg", bg_marks=[[540, 2, 330, 26], [0, 872, 160, 26]], kicker="2 同じkeyの罠", headline="題名だけ新しい",
         narration="ところが、同じkeyで別のファイルを開くと、題名だけ新しく、中身は前に開いた古い版。打った1行も無く、4ページのままでした。",
         reading="ところが、同じキーで、別のファイルを開くと、題名だけ新しく、中身は、前に開いた古い版。打った1行も無く、4ページのままでした。",
         telops=["題名だけ【新しい】", "中身は【前の版】"]),
    dict(bg=f"{A}/s_nginx.jpg", bg_marks=[], kicker="3 nginxの罠", headline="文書が読み込まれない",
         narration="前に置くnginxで、ホストの渡し方を1つ間違えると、ポート番号が落ちて、文書が灰色の線のまま読み込まれませんでした。",
         reading="前に置く、エンジンエックスで、ホストの渡し方を1つ間違えると、ポート番号が落ちて、文書が、灰色の線のまま、読み込まれませんでした。",
         telops=["【ポート番号】が落ちる", "文書が【灰色の線のまま】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を1冊に", headline="AIが読める入門書",
         narration="日本語のフォントの崩れの直し方から、組み込み、社内の生成AIまで。ONLYOFFICE入門は、AIが読める本です。",
         reading="日本語のフォントの崩れの直し方から、組み込み、社内の生成エーアイまで。オンリーオフィス入門は、エーアイが読める本です。",
         telops=["【ONLYOFFICE 入門】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="ONLYOFFICE 入門", headline="Word・Excelを自社で",
         narration="Word・Excelの文書を、自社のサーバーで崩さずに。ONLYOFFICE入門。続きは、エクスブリッジのブログで。",
         reading="ワード、エクセルの文書を、自社のサーバーで、崩さずに。オンリーオフィス入門。続きは、エクスブリッジのブログで。",
         telops=["【自社のサーバー】で編集", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】保存したのに前の版が出る｜ONLYOFFICE 入門",
    "blog_url": BLOG,
    "summary": "ONLYOFFICE Docs 10.0.0.1 の編集画面を自社のシステムに組み込むと、閉じて数秒で保存の知らせ（status 2）が届く。ところが同じ document.key で別のファイルを開くと、題名だけ新しく中身は前の版が出た。前に置く nginx で X-Forwarded-Host を $host にするとポート番号が落ち、文書が読み込まれなかった。電子書籍『ONLYOFFICE 入門』を1分で紹介するショート。",
    "keywords": ["ONLYOFFICE", "ONLYOFFICE 組み込み", "JWT", "callbackUrl", "document.key", "nginx", "ONLYOFFICE 入門", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
