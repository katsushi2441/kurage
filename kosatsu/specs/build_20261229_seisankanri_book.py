#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 生産管理システムの始め方』のショート（Kurage 考察ショート）。
数字は本と記事（vibeblog 2026-12-29-seisan-scheduler-keikaku-tenken-kensho）にあるものだけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_seisankanri_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-seisankanri-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-seisankanri-book-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="受注生産の工場", headline="生産管理を自社で持つ",
         narration="工程表はExcel、進み具合は電話、箱の場所は人の記憶。受注生産の工場の計画を、自社のサーバーのシステムに移すまでを、1冊の本にしました。",
         reading="工程表はエクセル、進み具合は電話、箱の場所は人の記憶。受注生産の工場の計画を、自社のサーバーのシステムに移すまでを、いっさつの本にしました。",
         telops=["工程表は【Excel】のまま", "自社のサーバーに【移すまで】"]),
    dict(bg=f"{A}/s_board.jpg", bg_marks=[], kicker="1 全体をつかむ", headline="受注番号でつなぐ",
         narration="第1部は、システムの全体です。受注、工程、計画、棚、出荷を、受注番号でつなぎます。デモの工場で、計画を組み直すところまで一巡します。",
         reading="第一部は、システムの全体です。受注、工程、計画、棚、出荷を、受注番号でつなぎます。デモの工場で、計画を組み直すところまで、一巡します。",
         telops=["受注から【出荷まで】を1つに", "デモの工場で【一巡】する"]),
    dict(bg=f"{A}/s_shift.jpg", bg_marks=[], kicker="2 計画の中の作り", headline="frePPLeとOR-Tools",
         narration="第2部は、計画を組む部分の中身です。材料はfrePPLeが見立て、機械の順番はOR-Toolsが決めます。段取り、交替勤務、分納を、どんな式で入れたかを書きました。",
         reading="第二部は、計画を組む部分の中身です。材料は、フレップルが見立て、機械の順番は、オーアールツールズが決めます。段取り、交替勤務、分納を、どんな式で入れたかを書きました。",
         telops=["材料は【frePPLe】", "機械の順番は【OR-Tools】"]),
    dict(bg=f"{A}/s_procure.jpg", bg_marks=[], kicker="3 計画を確かめる", headline="15の小さな例で試す",
         narration="出てきた計画が正しいかは、エンジンとは別のコードで点検します。式は、答えが分かっている15の小さな例で試します。その確かめ方も書いています。",
         reading="出てきた計画が正しいかは、エンジンとは別のコードで点検します。式は、答えが分かっている、じゅうごの小さな例で試します。その確かめ方も書いています。",
         telops=["エンジンとは【別のコード】で点検", "【15の例】で式を試す"]),
    dict(bg=f"{A}/s_labels.jpg", bg_marks=[], kicker="4 現場と導入", headline="AIと一緒に置く",
         narration="第3部は、現場のバーコードと、自社サーバーへの置き方です。この本をAIに読ませると、AIが手順を説明しながら、導入を手伝います。",
         reading="第三部は、現場のバーコードと、自社サーバーへの置き方です。この本を、エーアイに読ませると、エーアイが手順を説明しながら、導入を手伝います。",
         telops=["看板と【バーコード】", "本を【AIに読ませて】導入"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 生産管理システムの始め方", headline="下書きを公開中",
         narration="まだ無い機能と、測っていない規模も、本の中に書きました。続きは、エクスブリッジのブログで。",
         reading="まだ無い機能と、測っていない規模も、本の中に書きました。続きは、エクスブリッジのブログで。",
         telops=["【まだ無いもの】も書いた", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "生産管理システムを自社サーバーに置くまでを1冊に｜電子書籍『AI駆動 生産管理システムの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-seisan-scheduler-keikaku-tenken-kensho.html",
     "summary": "電子書籍『AI駆動 生産管理システムの始め方』の紹介。受注生産の工場の受注・工程・計画・棚・出荷を受注番号でつなぐシステムを、自社のサーバーに置くまでを書いた本。第1部はシステムの全体とデモ、第2部は frePPLe と OR-Tools を組み合わせた計画のエンジンの作りと確かめ方、第3部は現場のバーコードと導入。AI に読ませると導入を手伝える。まだ無い機能と、受注が千件を超える規模では測っていないことも本に書いている。",
     "keywords": ["生産管理システム", "工程管理", "生産スケジューラ", "電子書籍", "受注生産", "frePPLe", "OR-Tools", "オープンソース", "Kurage Factory Desk", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
