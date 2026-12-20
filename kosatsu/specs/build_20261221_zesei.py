#!/usr/bin/env python3
"""2026-12-21 Kurage 是正処置・なぜなぜ分析台帳の驚きショート（記事: vibeblog の管理図の係数を NIST と JIS で突き合わせた記事と、X-Direct ブログのなぜなぜ分析のやり方）。
1・6場面目は H3（明るい工場で部品を光にかざす品質の担当者）、2〜5場面目は公開デモ（架空の「くらげ樹脂工業」）の画面。
事実は kzesei の README・data/NOTICE.md・デモのものだけ。価格は書かない。
画像は kzesei-sales/kosatsu/caps.py・caps2.py → crop.py。H3 のプロンプトは kzesei-sales/kosatsu/h3_zesei_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_zesei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-zesei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-zesei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-kanrizu-keisuu-jis-nist-nazenaze-bunseki-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="係数が1つだけ違う",
         narration="管理図の係数を、NISTの表とJIS Z 9020-2の原案で1つずつ比べると、群の大きさ5のD4だけが違いました。NISTは2.115、原案は2.114です。",
         reading="管理図の係数を、ニストの表と、ジス・ゼット・きゅうぜろにぜろのにの原案で、ひとつずつ比べると、群の大きさごの、ディーよんだけが違いました。ニストは、にてんいちいちご、原案は、にてんいちいちよんです。",
         telops=["n=5 の D4 だけ【違う】", "NIST【2.115】・原案【2.114】"]),
    dict(bg=f"{A}/s_chart.jpg", bg_marks=[[640, 30, 240, 90]], kicker="1 異常判定のルール", headline="印は調べるきっかけ",
         narration="X̄-R管理図は、管理限界の外と、JISの附属書Bの8つのルールから選んだものに印を付けます。原案の計算例と同じ限界が出ることも試験で確かめています。",
         reading="エックスバー・アール管理図は、管理限界の外と、ジスの附属書ビーの、やっつのルールから選んだものに印を付けます。原案の計算例と同じ限界が出ることも、試験で確かめています。",
         telops=["【8つのルール】から選ぶ", "計算例と【同じ限界】"]),
    dict(bg=f"{A}/s_why.jpg", bg_marks=[[150, 250, 1000, 60], [50, 375, 1100, 55]], kicker="2 なぜなぜ分析", headline="5段・枝分かれ",
         narration="なぜは5段まで重ね、枝分かれもできます。作ってしまった原因と、見つけられなかった原因の2本に、根本原因の印を付けます。",
         reading="なぜは、ごだんまで重ね、枝分かれもできます。作ってしまった原因と、見つけられなかった原因の、にほんに、根本原因の印を付けます。",
         telops=["なぜを【5段】まで", "根本原因は【2本】でもいい"]),
    dict(bg=f"{A}/s_ai.jpg", bg_marks=[[18, 85, 1115, 365]], kicker="3 AIは候補だけ", headline="採るのは人",
         narration="AIは、なぜの候補と確かめ方を出すだけです。人が選んだものだけが記録に入り、AIの候補から、という印が残ります。",
         reading="エーアイは、なぜの候補と、確かめ方を出すだけです。人が選んだものだけが記録に入り、エーアイの候補から、という印が残ります。",
         telops=["AIは【候補と確かめ方】", "選んだものだけ【記録に】"]),
    dict(bg=f"{A}/s_8d.jpg", bg_marks=[[0, 0, 1152, 40]], kicker="4 同じ記録から", headline="8Dの報告書も",
         narration="是正処置報告書は、ISO 9001の10.2に合わせた書式と、8Dの書式の両方を、同じ記録から印刷します。",
         reading="是正処置報告書は、アイエスオー、きゅうせんいちの、じゅってんにに合わせた書式と、エイトディーの書式の両方を、同じ記録から印刷します。",
         telops=["【ISO 9001】の10.2に合わせた書式", "【8D】も同じ記録から"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 是正処置・なぜなぜ分析台帳", headline="原因を決めるのは人",
         narration="原因を決め、処置を選ぶのは人です。その記録を、自社のサーバーの1つの台帳で。続きは、エクスブリッジのブログで。",
         reading="原因を決め、処置を選ぶのは人です。その記録を、自社のサーバーの、ひとつの台帳で。続きは、エクスブリッジのブログで。",
         telops=["決めるのは【人】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】管理図の係数はNISTとJIS原案で1つ違う｜なぜなぜ分析の台帳",
    "blog_url": BLOG,
    "summary": "X̄-R 管理図の係数 A2・D3・D4 を NIST/SEMATECH e-Handbook の表と JIS Z 9020-2 の原案の表 2 で突き合わせると、n=5 の D4 だけが違った（NIST 2.115・原案 2.114。台帳は NIST の値）。Kurage 是正処置・なぜなぜ分析台帳は、原案 附属書 A の計算例と同じ管理限界が出ることを試験で確かめ、附属書 B の8つの異常判定ルールから選んだものに印を付ける。なぜなぜ分析は5段・枝分かれ・根本原因の印、AI はなぜの候補と確かめ方を出すだけで採るのは人。是正処置報告書は ISO 9001 の 10.2 に合わせた書式と 8D を同じ記録から印刷する。原因を決め、処置を選ぶのは人。",
    "keywords": ["なぜなぜ分析", "管理図", "特性要因図", "FMEA", "是正処置", "8D", "JIS Z 9020-2", "Kurage 是正処置・なぜなぜ分析台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
