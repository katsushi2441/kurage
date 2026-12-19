#!/usr/bin/env python3
"""2026-12-19 電子書籍『ITベンダーへの不満と交渉術』の驚きショート
（記事: vibeblog の vendor-lockin-taisaku-odbc-source-code）。
1・6場面目は H3（鎖で巻かれたサーバーラックの鎖がほどけて落ちる）、2〜4場面目は記事の画面
（ODBC の3つの理由・頼むもの4つ・27条28条）、5場面目は Mind の本のページ（価格の欄は外す）。
数字は本の原稿（第4章の公取委2022年報告書・第5章・第6章）と記事にあるものだけ。会社名・本の価格は書かない。
画像は kbook-it-vendor-fuman/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261219_itvendor.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-19-itvendor"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-itvendor-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-19-vendor-lockin-taisaku-odbc-source-code.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="98.9%が同じベンダー",
         narration="公正取引委員会の2022年の調査では、官公庁の98.9%が、既存のベンダーと再び契約していました。理由の最多は、既存ベンダーしか機能の詳細を把握できなかった、です。",
         reading="こうせいとりひきいいんかいの、にせんにじゅうにねんの調査では、官公庁の、きゅうじゅうはってんきゅうパーセントが、既存のベンダーと、再び契約していました。理由の最多は、既存ベンダーしか、機能の詳細を把握できなかった、です。",
         telops=["官公庁の【98.9%】", "既存ベンダーしか【分からない】"]),
    dict(bg=f"{A}/s_odbc.jpg", bg_marks=[[15, 90, 940, 110]], kicker="1 ODBCで保守対象外？", headline="理由は3つに分かれる",
         narration="ODBCで参照するだけでも保守できない、と言われたら、理由を書き換え、負荷、ライセンスの3つに分けて聞きます。読むだけなら、書き換えの心配はほぼ当たりません。",
         reading="オーディービーシーで参照するだけでも保守できない、と言われたら、理由を、書き換え、負荷、ライセンスの、みっつに分けて聞きます。読むだけなら、書き換えの心配は、ほぼ当たりません。",
         telops=["書き換え・負荷・【ライセンス】", "読むだけなら【書き換えない】"]),
    dict(bg=f"{A}/s_tanomu.jpg", bg_marks=[[15, 95, 1090, 55], [15, 165, 1090, 90]], kicker="2 頼むものは4つ", headline="読み取り専用で頼む",
         narration="頼むのは、読み取り専用の利用者、ビュー、複製したデータベース、夜間の書き出しの4つ。どれもOracleにもSQLサーバーにも、昔からある仕組みです。",
         reading="頼むのは、読み取り専用の利用者、ビュー、複製したデータベース、夜間の書き出しの、よっつ。どれも、オラクルにも、エスキューエルサーバーにも、昔からある仕組みです。",
         telops=["【読み取り専用】の利用者", "ビュー・複製・【夜間の書き出し】"]),
    dict(bg=f"{A}/s_27.jpg", bg_marks=[[15, 95, 1090, 90]], kicker="3 ソースコードの著作権", headline="27条・28条まで書く",
         narration="開発費を払っても、著作権は自動では移りません。著作権を譲ると書いても、作り変える権利の27条と28条は、特に書かないと作った側に残ると推定されます。",
         reading="開発費を払っても、著作権は自動では移りません。著作権を譲ると書いても、作り変える権利の、にじゅうななじょうと、にじゅうはちじょうは、特に書かないと、作った側に残ると推定されます。",
         telops=["著作権は【自動では移らない】", "【27条・28条】を書く"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 けんかにしない交渉術", headline="言いなりをやめる本",
         narration="ネットに並ぶ不満の声と、公取委の報告書、判決から始めて、契約の前、見直し、乗り換えでの頼み方を、AIが読める本にまとめました。",
         reading="ネットに並ぶ不満の声と、こうとりいの報告書、判決から始めて、契約の前、見直し、乗り換えでの頼み方を、エーアイが読める本にまとめました。",
         telops=["不満の声と【公取委の報告書】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="ITベンダーへの不満と交渉術", headline="口を開けてもらう",
         narration="お金を出して作ったのは自社です。ソースコードとデータの口を、けんかにせず、理由を聞いて頼む。続きは、エクスブリッジのブログで。",
         reading="お金を出して作ったのは自社です。ソースコードと、データの口を、けんかにせず、理由を聞いて頼む。続きは、エクスブリッジのブログで。",
         telops=["作ったのは【自社】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】官公庁の98.9%が同じベンダーと再契約｜ITベンダーへの不満と交渉術",
    "blog_url": BLOG,
    "summary": "公正取引委員会の2022年の報告書では、官公庁の98.9%が既存のベンダーと再び契約し、理由の最多は「既存ベンダーしか機能の詳細を把握できなかった」（48.3%）。「ODBC で参照するだけでも保守できない」と言われたら理由を書き換え・負荷・ライセンスに分けて聞き、読み取り専用の利用者・ビュー・複製・夜間の書き出しを頼む。ソースコードの著作権は27条・28条まで契約に書く。電子書籍『ITベンダーへの不満と交渉術』を1分で紹介するショート。",
    "keywords": ["ITベンダー 不満", "ベンダーロックイン", "ODBC", "読み取り専用", "ソースコード 著作権", "保守契約", "公正取引委員会", "電子書籍", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
