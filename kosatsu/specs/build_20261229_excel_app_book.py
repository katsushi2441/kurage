#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 Excelの表を社内アプリにする方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社と人は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_excel_app_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-excel-app-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-excel-app-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="Excelの表を社内アプリに", headline="上書きで消えるのを止める",
         narration="いま、だれか開いてる？ 1つのExcelを何人もで使うと、この声が増えます。その表を、社内アプリに替えます。",
         reading="いま、だれか開いてる？ひとつのエクセルを、何人もで使うと、この声が増えます。その表を、社内アプリに替えます。",
         telops=["【いま、だれか開いてる？】", "表を【社内アプリ】に替える"]),
    dict(bg=f"{A}/s_kieru.png", bg_marks=[], kicker="1 困りごと", headline="だれも悪くないのに消える",
         narration="2人が同じ行を開き、順に保存します。あとの人の画面は古いままなので、先に書いた日付が消えます。アプリに替えただけでは、同じことが起きます。",
         reading="ふたりが同じ行を開き、順に保存します。あとの人の画面は古いままなので、先に書いた日付が、消えます。アプリに替えただけでは、同じことが起きます。",
         telops=["あとの保存で【先の分が消える】", "アプリに替えても【同じこと】"]),
    dict(bg=f"{A}/s_doujini.png", bg_marks=[], kicker="2 止める", headline="違っていたら保存しない",
         narration="開いたときの版の番号を覚えておき、違っていたら保存を止めます。いまの値を並べて見せるので、書いたものは無駄になりません。",
         reading="開いたときの、はんの番号を覚えておき、違っていたら、保存を止めます。いまの値を並べて見せるので、書いたものは、無駄になりません。",
         telops=["【版の番号】を比べる", "【いまの値】を並べて見せる"]),
    dict(bg=f"{A}/s_midare.png", bg_marks=[], kicker="3 整える", headline="表の乱れを先に直す",
         narration="年の無い日付、壊れた番号、途中の合計。入れる前に見つけます。分からない値は、AIに埋めさせず、人に聞きます。",
         reading="年の無い日付、壊れた番号、途中の合計。入れる前に見つけます。分からないあたいは、エーアイに埋めさせず、人に聞きます。",
         telops=["【年の無い日付】を見つける", "分からない値は【人に聞く】"]),
    dict(bg=f"{A}/s_ichiran.png", bg_marks=[], kicker="4 使う", headline="期限切れを一番上に",
         narration="スマホでは、1行が1枚の札になります。返す日が過ぎたものは、一番上に赤く出ます。だれが何を直したかも残ります。",
         reading="スマホでは、いちぎょうが、いちまいの、ふだになります。返す日が過ぎたものは、一番上に赤く出ます。だれが何を直したかも、残ります。",
         telops=["スマホで【1行が1枚の札】", "【だれが直したか】も残る"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 Excelの表を社内アプリにする方法", headline="下書きを公開中",
         narration="工具の貸出や修理の受付など、5つの表のひな形も付けました。続きは、エクスブリッジのブログで。",
         reading="工具の貸し出しや、修理の受付など、いつつの表の、ひながたも付けました。続きは、エクスブリッジのブログで。",
         telops=["【5つの表】のひな形つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "Excelの上書きで消えるのを社内アプリで止める｜電子書籍『AI駆動 Excelの表を社内アプリにする方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-excel-shanai-app-uwagaki-doujini-hozon.html",
     "summary": "電子書籍『AI駆動 Excelの表を社内アプリにする方法』の紹介。1つのExcelを何人もで使うと、先に書いた人の分が上書きで消える。開いたときの版の番号を比べて保存を止め、いまの値を並べて見せる。年の無い日付や壊れた番号を入れる前に見つけ、スマホで入力し、期限が過ぎた行を上に出す。5つの表のひな形付き。画面の会社と人はすべて架空。",
     "keywords": ["Excel", "上書き", "社内アプリ", "複数人", "スマホ入力", "業務効率化", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
