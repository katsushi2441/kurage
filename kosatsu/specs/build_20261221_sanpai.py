#!/usr/bin/env python3
"""2026-12-21 Kurage 産廃 委託契約・マニフェスト台帳の驚きショート（記事: vibeblog の返送期限を条文から数える記事と、X-Direct ブログの電子マニフェストと紙マニフェストを1つの台帳に）。
1・6場面目は H3（工場の搬出口で収集運搬の運転手に票を渡す総務の人）、2〜5場面目は公開デモ（架空の「くらげ精密部品工業」）の画面。
事実は ksanpai の README・data/NOTICE.md・ksanpai_seido.php・デモのものだけ。価格は書かない。JWNET は国の情報処理センターのシステムで、当社は CSV を取り込むだけ。
画像は ksanpai-sales/kosatsu/caps.py・caps_contract.py → crop.py。H3 のプロンプトは ksanpai-sales/kosatsu/h3_sanpai_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_sanpai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-sanpai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sanpai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-sanpai-manifest-hensou-kigen-jwnet-csv-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="返送は翌日から90日",
         narration="紙マニフェストのB2票とD票は、交付の日から90日以内に返ってくることになっています。特別管理産業廃棄物は60日、最終処分のE票は180日。数えるのは交付日の翌日からです。",
         reading="紙マニフェストの、ビーツーひょうと、ディーひょうは、交付の日から、きゅうじゅうにち以内に返ってくることになっています。とくべつかんり、さんぎょうはいきぶつは、ろくじゅうにち、さいしゅうしょぶんの、イーひょうは、ひゃくはちじゅうにち。数えるのは、交付日の翌日からです。",
         telops=["B2票・D票は【90日】", "特管は【60日】・E票は【180日】"]),
    dict(bg=f"{A}/s_returns.jpg", bg_marks=[[798, 99, 152, 28], [910, 206, 154, 28], [798, 290, 146, 28]], kicker="1 届かない票を出す", headline="未着は赤で出る",
         narration="期限を過ぎても届いていない票を赤で出し、措置内容等報告書の目安の日を添えます。綴りをめくって確かめなくても、遅れている票が分かります。",
         reading="期限を過ぎても届いていない票を赤で出し、そちないようとう報告書の、目安の日を添えます。つづりをめくって確かめなくても、遅れている票が分かります。",
         telops=["期限を過ぎた票は【赤】", "【措置内容等報告書】の目安"]),
    dict(bg=f"{A}/s_contract.jpg", bg_marks=[[16, 255, 1078, 58]], kicker="2 契約書を点検", headline="記載事項は21項目",
         narration="委託契約書は、施行令と施行規則で決まっている記載事項21項目を、書いてある、該当しない、まだ、の3つで点検します。",
         reading="いたく契約書は、せこうれいと、せこうきそくで決まっている記載事項、にじゅういち項目を、書いてある、該当しない、まだ、の三つで点検します。",
         telops=["記載事項【21項目】", "書いてある／該当しない／【まだ】"]),
    dict(bg=f"{A}/s_jwnet.jpg", bg_marks=[[0, 45, 1080, 58]], kicker="3 電子マニフェストも", headline="CSVで同じ一覧に",
         narration="電子マニフェストは、ジェイダブリューネットから書き出したCSVを取り込み、登録の日から数えた期限を紙と同じ一覧に出します。システムどうしはつながず、ファイルで受け渡します。",
         reading="電子マニフェストは、ジェイダブリューネットから書き出した、シーエスブイを取り込み、登録の日から数えた期限を、紙と同じ一覧に出します。システムどうしはつながず、ファイルで受け渡します。",
         telops=["電子マニフェストは【CSVで取り込む】", "紙と【同じ一覧】に"]),
    dict(bg=f"{A}/s_report.jpg", bg_marks=[[14, 238, 1052, 26]], kicker="4 6月の報告書", headline="電子の分は数えない",
         narration="毎年6月30日までに出す交付等状況報告書に写す集計を出します。電子マニフェストの分は、情報処理センターが知事に報告するので数えません。",
         reading="毎年、ろくがつさんじゅうにちまでに出す、こうふとう状況報告書に写す集計を出します。電子マニフェストの分は、情報処理センターが知事に報告するので、数えません。",
         telops=["提出は【6月30日】まで", "電子の分は【数えない】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 産廃 委託契約・マニフェスト台帳", headline="判断は排出事業者",
         narration="期限も点検も、入れた記録と条文から出した目安で、最終判断は排出事業者が行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="期限も点検も、入れた記録と条文から出した目安で、最終判断は、はいしゅつじぎょうしゃが行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【排出事業者】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】マニフェストの返送は翌日から数えて90日｜産廃の台帳",
    "blog_url": BLOG,
    "summary": "紙マニフェストの B2票・D票は交付の日から90日（特別管理産業廃棄物は60日）、E票は180日以内に返ってくることになっている（廃棄物処理法施行規則 第8条の28）。日数は民法 第140条の初日不算入で交付日の翌日から数える。Kurage 産廃 委託契約・マニフェスト台帳は、期限を過ぎて届いていない票を一覧に出して措置内容等報告書の目安を添え、委託契約書の記載事項21項目を点検し、電子マニフェストは JWNET から書き出した CSV を取り込んで登録の日から数えた期限を同じ一覧に出す（JWNET には接続しない）。交付等状況報告書の転記用の集計では、情報処理センターが報告する電子マニフェストの分を数えない。表示は目安で、最終判断は排出事業者。",
    "keywords": ["産廃 マニフェスト", "電子マニフェスト", "マニフェスト 返送期限", "産業廃棄物 委託契約書", "交付等状況報告書", "措置内容等報告書", "Kurage 産廃 委託契約・マニフェスト台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
