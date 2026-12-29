#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 倉庫管理システムの始め方』のショート（Kurage 考察ショート）。
中身は本と記事（vibeblog 2026-12-29-tanaoroshi-sai-keisan-zaiko-ugoku）にあるものだけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_soukokanri_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-soukokanri-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-soukokanri-book-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="自社の倉庫", headline="倉庫管理を自社で持つ",
         narration="どの棚に何が幾つあるかは、表と人の記憶。そんな倉庫の在庫を、自社のサーバーのシステムに移すまでを、1冊の本にしました。",
         reading="どの棚に、何がいくつあるかは、表と人の記憶。そんな倉庫の在庫を、自社のサーバーのシステムに移すまでを、いっさつの本にしました。",
         telops=["在庫は【表と記憶】のまま", "自社のサーバーに【移すまで】"]),
    dict(bg=f"{A}/s_stocks.jpg", bg_marks=[], kicker="1 全体をつかむ", headline="品目×棚×ロット",
         narration="第1部は、システムの全体です。在庫を、品目と棚とロットで持ちます。デモの倉庫で、入荷から棚卸しまでを一巡します。",
         reading="第一部は、システムの全体です。在庫を、品目と、棚と、ロットで持ちます。デモの倉庫で、入荷から棚卸しまでを、一巡します。",
         telops=["【品目・棚・ロット】で持つ", "デモの倉庫で【一巡】する"]),
    dict(bg=f"{A}/s_pick.jpg", bg_marks=[], kicker="2 仕組み", headline="引当とピッキング",
         narration="第2部は、仕組みです。引当は、期限の近い順、先に入った順。現場の画面は、読んだ番号を見分け、合わないときは理由を出して断ります。",
         reading="第二部は、仕組みです。引当は、期限の近い順、先に入った順。現場の画面は、読んだ番号を見分け、合わないときは、理由を出して断ります。",
         telops=["【期限の近い順】に引き当てる", "合わないときは【断る】"]),
    dict(bg=f"{A}/s_stocktake.jpg", bg_marks=[], kicker="3 棚卸し", headline="差だけを在庫に入れる",
         narration="棚卸しは、数えた数で上書きしません。数えたときの帳簿との差だけを、責任者が承認して在庫に入れます。数えている間に在庫が動いても合う作りです。",
         reading="棚卸しは、数えた数で上書きしません。数えたときの帳簿との差だけを、責任者が承認して、在庫に入れます。数えている間に在庫が動いても、合う作りです。",
         telops=["数えた数で【上書きしない】", "【差だけ】を承認して入れる"]),
    dict(bg=f"{A}/s_labels.jpg", bg_marks=[], kicker="4 導入", headline="AIと一緒に置く",
         narration="第3部は、自社サーバーへの置き方と、棚番や品目の合わせ方です。この本をAIに読ませると、AIが手順を説明しながら、導入を手伝います。",
         reading="第三部は、自社サーバーへの置き方と、棚番や品目の合わせ方です。この本を、エーアイに読ませると、エーアイが手順を説明しながら、導入を手伝います。",
         telops=["棚番と【バーコード】のラベル", "本を【AIに読ませて】導入"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 倉庫管理システムの始め方", headline="下書きを公開中",
         narration="まだ無い機能と、測っていない規模も、本の中に書きました。続きは、エクスブリッジのブログで。",
         reading="まだ無い機能と、測っていない規模も、本の中に書きました。続きは、エクスブリッジのブログで。",
         telops=["【まだ無いもの】も書いた", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "倉庫管理システムを自社サーバーに置くまでを1冊に｜電子書籍『AI駆動 倉庫管理システムの始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-tanaoroshi-sai-keisan-zaiko-ugoku.html",
     "summary": "電子書籍『AI駆動 倉庫管理システムの始め方』の紹介。在庫を品目・棚・ロットで持ち、入荷・引当・ピッキング・棚卸しをバーコードで回す倉庫管理システムを、自社のサーバーに置くまでを書いた本。第1部は全体とデモ、第2部は仕組み、第3部は導入。AI に読ませると、AI が導入を手伝う。",
     "keywords": ["倉庫管理システム", "在庫管理", "ピッキング", "棚卸し", "バーコード", "電子書籍", "オープンソース", "Kurage Warehouse Desk", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
