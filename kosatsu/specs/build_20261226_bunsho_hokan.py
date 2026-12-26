#!/usr/bin/env python3
"""2026-12-26 電子書籍『文書保管会社が始める紙の書類の電子化と検索サービス』（シリーズ「AI時代に挑戦すべき新規事業」36冊目）の驚きショート。
切り口は「電子化しても、紙を捨ててよいとは限らない／画面で消しても写しは残る」。1・6場面目は H3（書類保管の倉庫）、2場面目は架空の見本の検索の画面、
3・4場面目は表、5場面目は Mind の本のページ（価格の欄は外した）。法律を断定しない。OCR の数字・価格は出さない。
画像は kbook-…/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-…/kosatsu/h3_bunsho_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-bunsho-hokan-denshika-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-bunsho-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-bunsho-hokan-denshika-ocr-kensaku-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="電子化＝捨ててよい？",
         narration="紙の書類を、全部電子化しました。では、紙はもう捨てていいのでしょうか。答えは、書類によって違います。",
         reading="紙の書類を、全部、電子化しました。では、紙はもう、捨てていいのでしょうか。答えは、書類によって違います。",
         telops=["紙は【捨てていい？】", "答えは【書類ごと】"]),
    dict(bg=f"{A}/s_genpon.jpg", bg_marks=[[570, 98, 340, 56]], kicker="1 紙の原本", headline="書類ごとに違う決まり",
         narration="税の書類を画像で残すには、いくつもの条件があります。契約書は、もめたときの証拠になります。捨てる前に、税理士や弁護士に確かめます。",
         reading="税の書類を、画像で残すには、いくつもの条件があります。契約書は、もめたときの、証拠になります。捨てる前に、税理士や、弁護士に、確かめます。",
         telops=["税の書類は【条件が多い】", "捨てる前に【確かめる】"]),
    dict(bg=f"{A}/s_search.jpg", bg_marks=[[122, 82, 80, 28]], kicker="2 残したまま探す", headline="箱を動かさず見つかる",
         narration="そこで、紙は倉庫に残したまま、中身を文字で探せるようにします。業務委託と打つと、契約書が出ます。原本の箱の番号も、つないでおきます。",
         reading="そこで、紙は倉庫に残したまま、中身を、文字で探せるようにします。業務委託と打つと、契約書が出ます。原本の、箱の番号も、つないでおきます。",
         telops=["中身を【文字で探す】", "原本は【棚に残す】"]),
    dict(bg=f"{A}/s_kesu.jpg", bg_marks=[[570, 174, 250, 56]], kicker="3 もう1つの驚き", headline="消しても写しは残る",
         narration="もう1つ。画面で削除しても、写しはごみ箱やバックアップに残ります。預かった書類だから、どこから消したかを記録し、証明書を渡します。",
         reading="もうひとつ。画面で削除しても、写しは、ごみ箱や、バックアップに残ります。預かった書類だから、どこから消したかを記録し、証明書を渡します。",
         telops=["写しは【あちこちに】残る", "消去を【証明】する"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="文書保管会社の新事業",
         narration="この仕事を、箱を預かる文書保管会社の新しい事業にする本を書きました。事業計画から導入手順まで。シリーズ、AI時代に挑戦すべき新規事業の、36冊目です。",
         reading="この仕事を、箱を預かる、文書保管会社の、新しい事業にする本を書きました。事業計画から、導入手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、さんじゅうろくさつめです。",
         telops=["計画から【導入】まで", "シリーズ【36冊目】"]),
    dict(bg=H3, bg_start=4, kicker="文書保管会社の新規事業", headline="残すから見つかるへ",
         narration="箱は、もう手元にあります。まず自社の古い箱を、1つ開けてみてください。続きは、エクスブリッジのブログで。",
         reading="箱は、もう、手元にあります。まず、自社の古い箱を、ひとつ、開けてみてください。続きは、エクスブリッジのブログで。",
         telops=["箱は【もう手元にある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】電子化しても紙を捨ててよいとは限らない｜文書保管会社が始める書類の電子化と検索",
    "blog_url": BLOG,
    "summary": "書類の箱を預かっている文書保管会社が、中の紙の書類を電子化し、文字で探せるようにするサービスを新しい事業として始められる。紙の原本を捨ててよいかは書類ごとに決まりが違い、税理士や弁護士に確かめる。画面で削除しても写しはごみ箱やバックアップに残るので、消した場所を記録して証明書を渡す。土台はオープンソースの OCRmyPDF と paperless-ngx。電子書籍『文書保管会社が始める紙の書類の電子化と検索サービス』（シリーズ「AI時代に挑戦すべき新規事業」36冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["書類の電子化", "文書保管", "OCR", "スキャナ保存", "紙の原本", "OCRmyPDF", "paperless-ngx", "新規事業", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
