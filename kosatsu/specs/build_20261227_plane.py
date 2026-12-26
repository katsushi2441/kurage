#!/usr/bin/env python3
"""2026-12-27 Plane を日本語で自社サーバーに入れる（記事: vibeblog の plane-nihongo-self-host）。中身は記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_plane.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-plane"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-plane-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="案件の進み具合", headline="Excelの工程表",
         narration="案件の進み具合を、Excelの工程表で追っていませんか。直した人だけが、今の状態を知っています。",
         reading="案件の進みぐあいを、エクセルのこうていひょうで追っていませんか。直した人だけが、今の状態を知っています。",
         telops=["【Excel】の工程表", "今の状態を【だれが】知ってる？"]),
    dict(bg=f"{A}/s_kanban.jpg", bg_marks=[], kicker="1 Plane", headline="全員が同じ画面",
         narration="オープンソースのPlaneを、自社のサーバーに置くと、だれが何をいつまでにやるのかを、全員が同じ画面で見られます。",
         reading="オープンソースのプレーンを、自社のサーバーに置くと、だれが何をいつまでにやるのかを、全員が同じ画面で見られます。",
         telops=["【担当者】と【期限】を付ける", "終わったら【列を動かす】"]),
    dict(bg=f"{A}/s_auth.jpg", bg_marks=[[34, 200, 1852, 150]], kicker="2 公開の前に", headline="登録を止める",
         narration="ただし、入れたままだと、招待していない人でも登録できました。管理者の画面のスイッチで、先に止めます。",
         reading="ただし、入れたままだと、招待していない人でも登録できました。管理者の画面のスイッチで、さきに止めます。",
         telops=["初めは【だれでも登録】できる", "このスイッチを【オフ】に"]),
    dict(bg=f"{A}/s_cycle.jpg", bg_marks=[[36, 166, 256, 54]], kicker="3 日本の時刻", headline="1日はみ出す",
         narration="1月15日までと決めた期間が、16日の朝まで続いていました。時刻の設定が、世界標準時のままだからです。",
         reading="いちがつじゅうごにちまでと決めた期間が、じゅうろくにちの朝まで続いていました。時刻の設定が、世界標準時のままだからです。",
         telops=["15日までが【16日】に", "先に【東京】に直す"]),
    dict(bg=f"{A}/s_item.jpg", bg_marks=[], kicker="4 バックアップ", headline="戻せるか試す",
         narration="データを全部消してから、バックアップで復元しました。作業もコメントも、添付ファイルも、元の件数で戻りました。",
         reading="データを全部消してから、バックアップで復元しました。作業もコメントも、添付ファイルも、もとの件数で戻りました。",
         telops=["【全部消して】から復元", "【元の件数】で戻った"]),
    dict(bg=H3, bg_start=4, kicker="まとめ", headline="先に閉めて直す",
         narration="登録を止めて、時刻を直して、復元を試す。使い始める前に、この3つです。続きは、エクスブリッジのブログで。",
         reading="登録を止めて、時刻を直して、復元を試す。使い始める前に、このみっつです。続きは、エクスブリッジのブログで。",
         telops=["始める前に【3つ】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "Excelの工程表をやめて、Planeを自社サーバーに｜使い始める前に直す3つのこと",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-27-plane-nihongo-self-host.html",
     "summary": "オープンソースのプロジェクト管理Planeを自社サーバーで動かして確かめたことを1分ほどで話すショート。招待していない人でも登録できる初期設定の止め方、世界標準時のままだと期間が1日はみ出すこと、データを全部消してからの復元の結果。",
     "keywords": ["Plane", "プロジェクト管理", "工程表", "Excel", "オープンソース", "自社サーバー", "カンバン", "バックアップ"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
