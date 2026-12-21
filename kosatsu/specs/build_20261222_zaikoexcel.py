#!/usr/bin/env python3
"""2026-12-22 vibeblog「在庫管理 エクセル｜在庫管理表の作り方とテンプレート」の驚きショート。
1・5場面目は H3（明るい倉庫でタブレットの表を見ながら部品を数え、バーコードを読む担当者）、2〜4場面目は
ダウンロードできる在庫管理表（vwork/blog/assets/2026-12-22-zaiko-excel/）を LibreOffice で再計算して書き出したシートの画像。
画像は vwork/scripts/check_zaiko_excel.py が作る。H3 のプロンプトは kvcart-sales/kosatsu/h3_zaikoexcel_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_zaikoexcel.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-zaikoexcel"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-zaikoexcel-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-zaiko-kanri-excel-hyo-tsukurikata.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="在庫の数は書かない",
         narration="エクセルの在庫管理表で、数が合わなくなりやすいのは、在庫の数を手で書き換える作りです。",
         reading="エクセルの在庫管理表で、数が合わなくなりやすいのは、在庫の数を、手で書き換える作りです。",
         telops=["在庫の数を【書き換えない】", "数が【合わなくなる】"]),
    dict(bg=f"{A}/nyushukko.png", bg_marks=[[625, 58, 200, 488]], kicker="1 入出庫記録", headline="1行ずつ記録する",
         narration="書くのは、いつ、何が、いくつ入った、出たか、だけ。通帳と同じで、行が積み上がって残高が決まります。",
         reading="書くのは、いつ、何が、いくつ入った、出たか、だけ。通帳と同じで、行が積み上がって、残高が決まります。",
         telops=["入庫・出庫を【1行ずつ】", "通帳と【同じ作り】"]),
    dict(bg=f"{A}/zaiko-ichiran.png", bg_marks=[[1130, 168, 125, 106]], kicker="2 在庫一覧", headline="現在庫はSUMIFS",
         narration="現在庫は、サムイフズで入庫の合計から出庫の合計を引いて出します。発注点を下回ると、要発注と出ます。",
         reading="現在庫は、サムイフズで、入庫の合計から、出庫の合計を引いて出します。発注点を下回ると、要発注と出ます。",
         telops=["現在庫は【数式で出す】", "発注点で【要発注】"]),
    dict(bg=f"{A}/tanaoroshi.png", bg_marks=[[730, 88, 278, 26]], kicker="3 棚卸表", headline="差異は調整の行で",
         narration="棚卸で数がずれても、表の数字は直しません。調整の行を足して合わせるので、いつずれたかが残ります。",
         reading="たなおろしで、数がずれても、表の数字は直しません。調整の行を足して合わせるので、いつずれたかが残ります。",
         telops=["表の数字は【直さない】", "【調整の行】を足す"]),
    dict(bg=H3, bg_start=4, kicker="替えどき", headline="使い方が変わったら",
         narration="同時に書く人や拠点が増えた、その場で記録できない。そうなったら、システムに替える目安です。続きは、エクスブリッジのブログで。",
         reading="同時に書く人や、拠点が増えた、その場で記録できない。そうなったら、システムに替える目安です。続きは、エクスブリッジのブログで。",
         telops=["その場で【記録できない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】在庫の数は書き換えない｜エクセルの在庫管理表の作り方",
    "blog_url": BLOG,
    "summary": "エクセルの在庫管理表は、在庫の数を手で書き換えず、入庫・出庫・調整を1行ずつ記録して、現在庫を SUMIFS で出す作りにすると崩れにくい。品目マスタ・入出庫記録・在庫一覧・棚卸表の4枚に分け、発注点以下で「要発注」と出し、棚卸の差異は調整の行で直す。同時に書く人や拠点が増えた、その場で記録できない、受注や発注とつなぎたい、といったときがシステムに替える目安。数式入りの在庫管理表（.xlsx）を記事からダウンロードできる。",
    "keywords": ["在庫管理 エクセル", "在庫管理表", "SUMIFS", "発注点", "棚卸表", "在庫管理システム"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
