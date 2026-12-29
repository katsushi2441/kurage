#!/usr/bin/env python3
"""2026-12-29 Kurage Warehouse Desk（倉庫管理システム）のショート（Kurage 考察ショート）。
中身は記事（vibeblog 2026-12-29-souko-kanri-system-zaiko-tana-lot-kiroku）にあることだけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_kwarehousedesk.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kwarehousedesk"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kwarehousedesk-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="小さな倉庫の在庫", headline="棚を人の記憶に頼らない",
         narration="どの棚に何が幾つあるかは、Excelの在庫表と、担当の人の頭の中。これを、棚番と品番のバーコードでつなぎます。",
         reading="どの棚に、何がいくつあるかは、エクセルの在庫表と、担当の人の頭の中。これを、棚番と品番の、バーコードでつなぎます。",
         telops=["どの棚に【何が幾つ】あるか", "【バーコード】でつなぐ"]),
    dict(bg=f"{A}/s_stocks.jpg", bg_marks=[], kicker="1 在庫の持ち方", headline="品目×棚×ロット",
         narration="在庫は、品目と棚とロットの組で持ちます。同じ品目でも、棚が違えば別の行、ロットが違えば別の行です。",
         reading="在庫は、品目と、棚と、ロットの組で持ちます。同じ品目でも、棚が違えば別の行、ロットが違えば、別の行です。",
         telops=["【品目・棚・ロット】で1行", "期限と【入った日】も分かる"]),
    dict(bg=f"{A}/s_pick.jpg", bg_marks=[], kicker="2 出荷の引当", headline="期限の近いものから",
         narration="出荷の指示に引き当てるときは、期限の近い順、先に入った順に在庫を押さえます。ピッキングの一覧は、棚番の順に並びます。",
         reading="出荷の指示に引き当てるときは、期限の近い順、先に入った順に、在庫を押さえます。ピッキングの一覧は、棚番の順に並びます。",
         telops=["【期限の近い順】に押さえる", "一覧は【棚番の順】"]),
    dict(bg=f"{A}/s_moves.jpg", bg_marks=[], kicker="3 動かした記録", headline="記録は消せない",
         narration="在庫を動かすたびに、いつ、だれが、どの棚からどの棚へ、幾つを記録します。この記録は、書き換えも削除もできません。",
         reading="在庫を動かすたびに、いつ、だれが、どの棚から、どの棚へ、いくつを、記録します。この記録は、書き換えも、削除もできません。",
         telops=["【いつ・だれが・どこへ】", "書き換えも【削除もできない】"]),
    dict(bg=f"{A}/s_stocktake.jpg", bg_marks=[], kicker="4 棚卸し", headline="帳簿を見ないで数える",
         narration="棚卸しは、帳簿の数を見せずに数えます。数えた数との差を、責任者が見て承認すると、在庫に入ります。",
         reading="棚卸しは、帳簿の数を見せずに数えます。数えた数との差を、責任者が見て承認すると、在庫に入ります。",
         telops=["帳簿の数は【見せない】", "差は【責任者が承認】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage Warehouse Desk", headline="入荷から出荷まで",
         narration="入荷から棚、ピッキング、出荷、棚卸しまで。データは自社のサーバーに置けます。続きは、エクスブリッジのブログで。",
         reading="入荷から、棚、ピッキング、出荷、棚卸しまで。データは、自社のサーバーに置けます。続きは、エクスブリッジのブログで。",
         telops=["【入荷から出荷・棚卸し】まで", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "どの棚に何が幾つあるかを人の記憶に頼らない｜倉庫管理システム Kurage Warehouse Desk",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-souko-kanri-system-zaiko-tana-lot-kiroku.html",
     "summary": "倉庫管理システム Kurage Warehouse Desk の話。在庫を品目・棚・ロットの組で持ち、出荷の引当は期限の近い順・先に入った順。現場は棚番と品番のバーコードを読み、違う棚や品目は読んだときに断る。在庫を動かした記録は書き換えも削除もできない。棚卸しは帳簿の数を見せずに数え、差を責任者が承認して在庫に入れる。データは自社のサーバーに置ける。",
     "keywords": ["倉庫管理システム", "在庫管理", "ロケーション管理", "ピッキング", "棚卸し", "バーコード", "先入れ先出し", "オープンソース", "Kurage Warehouse Desk", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
