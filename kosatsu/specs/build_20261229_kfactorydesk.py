#!/usr/bin/env python3
"""2026-12-29 Kurage Factory Desk（生産管理システム）のショート（Kurage 考察ショート）。
数字は記事（vibeblog 2026-12-29-oss-seisan-kanri-system-frepple-or-tools）にある見本での実測だけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_kfactorydesk.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kfactorydesk"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kfactorydesk-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="受注生産の工場", headline="工程表を手で直さない",
         narration="飛び込みの受注が1件入ると、Excelの工程表を開いて、後ろの受注を1つずつずらしていく。この組み直しを、システムに任せます。",
         reading="飛び込みの受注が、いっけん入ると、エクセルの工程表を開いて、後ろの受注を、ひとつずつ、ずらしていく。この組み直しを、システムに任せます。",
         telops=["飛び込みが【1件】入るたびに", "【組み直し】をシステムに"]),
    dict(bg=f"{A}/s_drag.jpg", bg_marks=[[880, 112, 104, 52]], kicker="1 帯を動かす", headline="まわりを組み直す",
         narration="計画ボードで工程の帯をつかんで動かすと、まわりの工程を、なるべく動かさずに組み直します。見本の工場では、0.6秒ほどでした。",
         reading="計画ボードで、工程の帯をつかんで動かすと、まわりの工程を、なるべく動かさずに組み直します。見本の工場では、れいてんろくびょうほどでした。",
         telops=["帯を【つかんで動かす】", "まわりは【なるべく動かさない】"]),
    dict(bg=f"{A}/s_procure.jpg", bg_marks=[[27, 300, 1000, 50]], kicker="2 材料を見立てる", headline="いつ発注すれば間に合う",
         narration="材料がいつそろうかは、オープンソースのfrePPLeが見立てます。足りない分は、いつ、いくつ発注すればよいかの案になります。",
         reading="材料が、いつそろうかは、オープンソースの、フレップルが見立てます。足りない分は、いつ、いくつ発注すればよいかの、案になります。",
         telops=["材料は【frePPLe】が見立てる", "足りない分は【発注の案】に"]),
    dict(bg=f"{A}/s_shift.jpg", bg_marks=[], kicker="3 機械の順番を決める", headline="段取りも交替勤務も",
         narration="機械の上の順番は、GoogleのOR-Toolsが決めます。段取り替え、代わりの機械、人と金型、交替勤務まで、計画に入れられます。",
         reading="機械の上の順番は、グーグルの、オーアールツールズが決めます。段取り替え、代わりの機械、人と金型、交替勤務まで、計画に入れられます。",
         telops=["順番は【OR-Tools】が決める", "【段取り替え】も【交替勤務】も"]),
    dict(bg=f"{A}/s_labels.jpg", bg_marks=[], kicker="4 現場はバーコード", headline="受注番号でつながる",
         narration="看板とラベルは、受注番号で作ります。現場でバーコードを読めば、工程の進み具合も、箱がどの棚にあるかも分かります。",
         reading="看板とラベルは、受注番号で作ります。現場でバーコードを読めば、工程の進み具合も、箱がどの棚にあるかも、分かります。",
         telops=["看板もラベルも【受注番号】", "箱が【どの棚にあるか】まで"]),
    dict(bg=H3, bg_start=4, kicker="Kurage Factory Desk", headline="生産管理を1つに",
         narration="受注から計画、棚、出荷までを1つに。データは自社のサーバーに置けます。続きは、エクスブリッジのブログで。",
         reading="受注から計画、棚、出荷までを、ひとつに。データは、自社のサーバーに置けます。続きは、エクスブリッジのブログで。",
         telops=["受注から【出荷まで】を1つに", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "Excelの工程表を手で組み直さない｜オープンソースで作った生産管理システム Kurage Factory Desk",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-oss-seisan-kanri-system-frepple-or-tools.html",
     "summary": "受注生産の工場向けの生産管理システム Kurage Factory Desk の話。計画ボードで工程の帯を動かすと、まわりをなるべく動かさずに組み直す。材料がいつそろうかはオープンソースの frePPLe、機械の上の順番は OR-Tools が決め、段取り替え・代わりの機械・人と金型・交替勤務まで計画に入る。現場はバーコードを読み、受注番号で工程・棚・出荷がつながる。時間は見本の受注16件での実測で、受注が千件を超える規模では測っていない。",
     "keywords": ["生産管理システム", "工程管理", "生産スケジューラ", "倉庫管理", "受注生産", "frePPLe", "OR-Tools", "オープンソース", "ガントチャート", "Kurage Factory Desk", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
