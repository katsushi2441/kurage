#!/usr/bin/env python3
"""2026-12-22 vibeblog「業務のエクセル表 テンプレート｜出勤簿・シフト表・タスク管理表・請求書の作り方…」の驚きショート。
1・5場面目は H3（明るい事務所でエクセルの表と紙のシフト表を見比べてうなずく2人）、2〜4場面目は
exbridge.jp/excel/ の一覧と、各ページの表の画像（exbridge_jp/excel/img/）の切り出し。
画像は vwork/scripts/shot_excel_series.py が作る。H3 のプロンプトは kvcart-sales/kosatsu/h3_excelseries_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_excelseries.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-excelseries"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-excelseries-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-gyomu-excel-template-tsukurikata.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="合計を手で直さない",
         narration="エクセルの請求書で、合計が合わないからと数式の欄に数字を打つと、そのセルはもう計算されません。",
         reading="エクセルの請求書で、合計が合わないからと、数式の欄に数字を打つと、そのセルは、もう計算されません。",
         telops=["数式の欄を【上書き】", "もう【計算されない】"]),
    dict(bg=f"{A}/excel-index-cards.png", kicker="1 業務のエクセル表", headline="1業務1ページ",
         narration="請求書、出勤簿、シフト表など、業務のエクセル表を1業務1ページにまとめました。数式入りの表をダウンロードできます。",
         reading="請求書、出勤簿、シフト表など、業務のエクセル表を、いち業務いちページにまとめました。数式入りの表を、ダウンロードできます。",
         telops=["【1業務1ページ】", "数式入りの表を【ダウンロード】"]),
    dict(bg=f"{A}/shift.png", bg_marks=[[1185, 85, 198, 140]], kicker="2 シフト表", headline="記号を選ぶだけ",
         narration="シフト表は、早番や遅番の記号を選ぶだけで、人ごとの出勤日数と労働時間が出ます。",
         reading="シフト表は、早番や遅番の記号を選ぶだけで、人ごとの出勤日数と、労働時間が出ます。",
         telops=["記号を【選ぶだけ】", "労働時間が【自動で出る】"]),
    dict(bg=f"{A}/nyukin.png", bg_marks=[[1016, 160, 160, 122]], kicker="3 入金管理表", headline="期限超過が赤く出る",
         narration="入金管理表は、支払期限と入金を入れると、残高と、期限を過ぎた請求が赤く出ます。",
         reading="入金管理表は、支払い期限と入金を入れると、残高と、期限を過ぎた請求が、赤く出ます。",
         telops=["残高が【自動で出る】", "【期限超過】が赤く"]),
    dict(bg=H3, bg_start=4, kicker="替えどき", headline="同じ内容を何度も打つ",
         narration="同じ内容を何度も打ち直す、ファイルを集めて確かめるだけで月末が重い。そうなったら、システムに替える目安です。続きは、エクスブリッジのブログで。",
         reading="同じ内容を、何度も打ち直す、ファイルを集めて確かめるだけで、月末が重い。そうなったら、システムに替える目安です。続きは、エクスブリッジのブログで。",
         telops=["同じ内容を【何度も打つ】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】合計を手で直すと計算が止まる｜業務のエクセル表の作り方",
    "blog_url": BLOG,
    "summary": "請求書・出勤簿・シフト表・入金管理表など、中小企業の業務で使うエクセルの表を、数式入りの xlsx と作り方つきで1業務1ページにまとめた「業務のエクセル表（テンプレートと作り方）」の紹介。数式の欄を数字で上書きするとその欄は計算されなくなる、複数人の編集で直しが消える、同じ内容を何度も打つ、といったエクセルの崩れやすいところと、システムに替える目安を記事にまとめた。",
    "keywords": ["エクセル テンプレート", "シフト表 テンプレート", "出勤簿 テンプレート", "請求書 テンプレート エクセル", "入金管理表", "エクセル管理 限界"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
