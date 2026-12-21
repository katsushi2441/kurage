#!/usr/bin/env python3
"""2026-12-21 Kurage 安全書類台帳の驚きショート（記事: vibeblog の施工体制台帳を全建統一様式を写さずに印刷する記事と、X-Direct ブログのグリーンファイルとは）。
1・6場面目は H3（現場事務所で緑のファイルを棚に揃える現場監督）、2〜5場面目は公開デモ（架空の「くらげ建設」）の画面。
事実は kanzen の README・data/NOTICE.md・デモのものだけ。価格は書かない。
画像は kanzen-sales/kosatsu/caps.py・caps2.py → crop.py。H3 のプロンプトは kanzen-sales/kosatsu/h3_anzen_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_anzen.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-anzen"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-anzen-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-sekou-taisei-daichou-zenken-yoshiki-utsusanai-egov-php.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="その様式、写せない",
         narration="グリーンファイルでよく使われる全建統一様式は、書籍として頒布されています。全建のホームページは、事前の許可なく複製・転載することを禁じています。",
         reading="グリーンファイルでよく使われる、ぜんけんとういつようしきは、書籍として頒布されています。ぜんけんのホームページは、事前の許可なく、複製、転載することを禁じています。",
         telops=["全建統一様式は【書籍で頒布】", "許可なく【複製・転載は禁止】"]),
    dict(bg=f"{A}/s_rules.jpg", bg_marks=[[10, 32, 1090, 62]], kicker="1 条文から書式を決める", headline="独自の書式で印刷",
         narration="そこで書式は、建設業法施行規則の記載事項から決めました。全建統一様式で何号に当たるかの番号と名称だけを表示します。",
         reading="そこで書式は、けんせつぎょうほう、せこうきそくの、記載事項から決めました。ぜんけんとういつようしきで、何号に当たるかの番号と名称だけを表示します。",
         telops=["【施行規則の記載事項】から", "様式は【番号と名称だけ】"]),
    dict(bg=f"{A}/s_site.jpg", bg_marks=[[16, 3, 1078, 62]], kicker="2 台帳が要るかの目安", headline="5000万円の線",
         narration="1次の下請代金の合計が5,000万円以上、建築一式工事なら8,000万円以上で、施工体制台帳が要るかの目安を出します。公共工事は金額にかかわらず作ります。",
         reading="いちじの下請代金の合計が、ごせんまんえん以上、けんちくいっしき工事なら、はっせんまんえん以上で、せこうたいせいだいちょうが要るかの目安を出します。公共工事は、金額にかかわらず作ります。",
         telops=["【5,000万円】以上で目安", "公共工事は【金額にかかわらず】"]),
    dict(bg=f"{A}/s_return.jpg", bg_marks=[[10, 208, 1090, 86]], kicker="3 下請は URL で提出", headline="差し戻しは理由つき",
         narration="下請には会社ごとの入力のURLを渡します。提出されたら、元請が確かめて受け付けるか、理由をつけて差し戻します。",
         reading="下請には、会社ごとの入力のユーアールエルを渡します。提出されたら、元請が確かめて受け付けるか、理由をつけて差し戻します。",
         telops=["下請ごとの【入力URL】", "【理由つき】で差し戻し"]),
    dict(bg=f"{A}/s_due.jpg", bg_marks=[[22, 186, 95, 28], [22, 584, 95, 28]], kicker="4 入場の前に気づく", headline="過ぎた期限を一覧に",
         narration="建設業許可の満了が近い会社、健康診断から1年たった人、資格の期限を、一覧にして印刷とCSVで出します。",
         reading="建設業許可の満了が近い会社、健康診断から、いちねんたった人、資格の期限を、一覧にして、印刷と、シーエスブイで出します。",
         telops=["許可の【満了】", "健康診断から【1年】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 安全書類台帳", headline="判断は元請",
         narration="一覧は目安で、最終判断は元請の担当者が行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="一覧は目安で、最終判断は、元請の担当者が行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【元請の担当者】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】全建統一様式は勝手に写せない｜グリーンファイルの台帳",
    "blog_url": BLOG,
    "summary": "建設現場の安全書類（グリーンファイル）で広く使われる全建統一様式は書籍として頒布され、全建のホームページの利用条件は事前の許可なく複製・転載することを禁じている。Kurage 安全書類台帳は全建統一様式を複製せず、建設業法施行規則 第14条の2〜第14条の6 の記載事項から欄を決めた独自の書式で、施工体制台帳・再下請負通知書・施工体系図・作業員名簿など13の書類を印刷する。1次の下請代金の合計（5,000万円・建築一式工事は8,000万円・公共工事は金額にかかわらず）から施工体制台帳が要るかの目安を出し、下請には会社ごとの入力 URL を渡して提出→差し戻し→受け付けで集める。許可の満了・健康診断から1年・資格の期限を一覧に出す。一覧は目安で、最終判断は元請の担当者。",
    "keywords": ["グリーンファイル", "施工体制台帳", "作業員名簿", "再下請負通知書", "施工体系図", "全建統一様式", "Kurage 安全書類台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
