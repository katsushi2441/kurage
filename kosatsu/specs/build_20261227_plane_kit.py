#!/usr/bin/env python3
"""2026-12-27 Excel の工程表を Plane に取り込む（記事: vibeblog の plane-excel-koutei-hyou-import・guide の excel-koutei-hyou-ikou-tejun）。中身は記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_plane_kit.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-plane-kit"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-plane-kit-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="Excelの工程表", headline="色は移せない",
         narration="Excelの工程表を、プロジェクト管理のシステムに移したい。でも、マスを塗った色は、CSVには残りません。",
         reading="エクセルのこうていひょうを、プロジェクト管理のシステムに移したい。でも、マスを塗った色は、シーエスブイには残りません。",
         telops=["塗った【色】は残らない", "先に【表を直す】"]),
    dict(bg=f"{A}/s_sheet.jpg", bg_marks=[], kicker="1 表を直す", headline="1行に1つの作業",
         narration="まず、1行を1つの作業にします。始まりと終わりの日付を2列に書き、結合したセルは解いておきます。",
         reading="まず、いちぎょうをひとつの作業にします。始まりと終わりの日付をにれつに書き、結合したセルは解いておきます。",
         telops=["日付は【2列】に書く", "【結合】は解く"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[[50, 336, 2270, 128]], kicker="2 確認だけ", headline="年のない日付",
         narration="次に、確認だけの実行です。1月7日とだけ書いた日付は、何年か分かりません。行の番号を出して、1件も登録せずに止まります。",
         reading="次に、確認だけの実行です。いちがつなのかとだけ書いた日付は、何年か分かりません。ぎょうの番号を出して、いっけんも登録せずに止まります。",
         telops=["【年】のない日付で止まる", "【1件も】登録しない"]),
    dict(bg=f"{A}/s_list.jpg", bg_marks=[], kicker="3 取り込む", headline="2回でも増えない",
         narration="直したら取り込みます。管理番号で見分けるので、同じ表をもう一度実行しても、作業は増えません。",
         reading="直したら取り込みます。管理番号で見分けるので、同じひょうをもう一度実行しても、作業は増えません。",
         telops=["【管理番号】で見分ける", "もう一度でも【増えない】"]),
    dict(bg=f"{A}/s_timeline.jpg", bg_marks=[], kicker="4 工程表で見る", headline="開始日の順に",
         narration="取り込んだ作業は、工程表の形でも見られます。順番がばらばらなら、並び順を開始日にします。",
         reading="取り込んだ作業は、こうていひょうの形でも見られます。順番がばらばらなら、並び順を開始日にします。",
         telops=["【棒】で見られる", "並び順は【開始日】"]),
    dict(bg=H3, bg_start=4, kicker="まとめ", headline="案件1つから",
         narration="全部を移さず、動いている案件を1つだけ。前のExcelは、更新を終わりにします。続きは、エクスブリッジのブログで。",
         reading="全部を移さず、動いている案件をひとつだけ。前のエクセルは、更新を終わりにします。続きは、エクスブリッジのブログで。",
         telops=["まず【案件1つ】だけ", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "Excelの工程表をプロジェクト管理へ移す｜塗りつぶしと年のない日付を先に直す",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-27-plane-excel-koutei-hyou-import.html",
     "summary": "Excelの工程表を、オープンソースのプロジェクト管理Planeへ移す手順を1分ほどで話すショート。塗りつぶしや結合セルの直し方、登録の前に確認だけを実行すること、管理番号で二重登録を防ぐこと、工程表の形で見るときの並び順。",
     "keywords": ["工程表", "Excel", "Plane", "プロジェクト管理", "ガントチャート", "CSV", "オープンソース", "自社サーバー"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
