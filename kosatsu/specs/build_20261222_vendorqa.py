#!/usr/bin/env python3
"""2026-12-22 システム外注の疑問Q&A（exbridge.jp/vendor-qa/）の驚きショート
（記事: vibeblog の「請負と準委任の違い・SES 契約・ベンダーロックイン｜外注先への不満は用語で調べられている…」）。
1・6場面目は H3（明るい事務所で、契約書のバインダーとノートパソコンの Q&A を見比べる担当者）、2〜5場面目は公開ページの画面。
事実は公開ページ・kpayload/data/vendor-qa/qa.json・googleads/outputs/vendor_fuman_kw_volume.json のものだけ。
価格・保守料率・相場の数字は書かない。特定の会社や製品を悪く書かない。問いの数は書かない（変わる数）。
画像は kvcart-sales/kosatsu/caps_vendorqa.py。H3 のプロンプトは kvcart-sales/kosatsu/h3_vendorqa_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_vendorqa.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-vendor-qa"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-vendorqa-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-ukeoi-junin-chigai-ses-keiyaku-vendor-lockin-gaichuu-qa.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="「不満」は検索ゼロ",
         narration="「ITベンダー 不満」「システム保守 高い」。外注先への不満を言う言葉は、Googleの月の検索数が0件でした。担当者は、不満ではなく、用語で調べています。",
         reading="アイティーベンダー、ふまん。システムほしゅ、たかい。外注先への不満を言う言葉は、グーグルの、つきの検索数が、ゼロけんでした。担当者は、不満ではなく、用語で調べています。",
         telops=["「ITベンダー 不満」は【月0件】", "調べるのは【用語】"]),
    dict(bg=f"{A}/s_index.jpg", bg_marks=[[0, 0, 490, 62]], kicker="1 用語を入口に", headline="1問1ページ",
         narration="「ベンダーロックイン」は月2,900件、「請負 準委任 違い」は1,900件。検索される用語を入口に、外注の困りごとを1問1ページにしました。",
         reading="ベンダーロックインは、つきにせんきゅうひゃくけん、うけおい、じゅんいにん、ちがいは、せんきゅうひゃくけん。検索される用語を入口に、外注の困りごとを、いちもん、いちページにしました。",
         telops=["ベンダーロックイン【月2,900件】", "困りごとを【1問1ページ】"]),
    dict(bg=f"{A}/s_ukeoi.jpg", bg_marks=[[8, 140, 830, 62]], kicker="2 答えを先に", headline="条文はe-Govで",
         narration="ページの先頭に、2〜3文の短い答えを置きました。条文はe-Govで確かめた写しだけ。判例は裁判所と日付で書き、会社名は出しません。",
         reading="ページの先頭に、にさんぶんの短い答えを置きました。条文は、イーガブで確かめた写しだけ。判例は、裁判所と日付で書き、会社名は出しません。",
         telops=["答えは【2〜3文】で先に", "判例は【裁判所と日付】で"]),
    dict(bg=f"{A}/s_case.jpg", bg_marks=[[150, 98, 540, 34]], kicker="3 お客様の事例", headline="読むだけで保守不可?",
         narration="「OracleにODBCで参照するだけでも、保守できなくなります」。当社のお客様が、ベンダーにそう言われた相談も、会社名を伏せて載せました。",
         reading="オラクルに、オーディービーシーで参照するだけでも、保守できなくなります。当社のお客様が、ベンダーにそう言われた相談も、会社名を伏せて載せました。",
         telops=["読むだけでも【保守できない】?", "会社名は【伏せて】"]),
    dict(bg=f"{A}/s_mail.jpg", bg_marks=[[40, 405, 460, 85]], kicker="4 送る文の例", headline="責めずに聞く",
         narration="心配しているのは、書き換えか、負荷か、ライセンスか。相手を責めずに、理由と内訳を書面でもらう文の例を、コピーして使えます。",
         reading="心配しているのは、書き換えか、負荷か、ライセンスか。相手を責めずに、理由と内訳を、書面でもらう文の例を、コピーして使えます。",
         telops=["書き換え・負荷・【ライセンス】", "理由と内訳を【書面で】"]),
    dict(bg=H3, bg_start=4, kicker="システム外注の疑問Q&A", headline="用語で引ける入口",
         narration="請負と準委任、SES契約、EOL対応も、1問ずつ答えています。個別の判断は専門家へ、と添えています。続きは、エクスブリッジのブログで。",
         reading="うけおいと、じゅんいにん、エスイーエス契約、イーオーエル対応も、いちもんずつ答えています。個別の判断は専門家へ、と添えています。続きは、エクスブリッジのブログで。",
         telops=["SES契約・【EOL対応】も", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「ITベンダー 不満」は月0件｜担当者は用語で調べていた",
    "blog_url": BLOG,
    "summary": "外注のシステム開発会社・ソフトハウス・IT ベンダーへの疑問に1問1ページで答える「システム外注の疑問Q&A」（exbridge.jp/vendor-qa/）を作った。Google 広告のキーワードプランナーで測ると「ITベンダー 不満」「システム保守 高い」は月0件で、「ベンダーロックイン」2,900件・「請負 準委任 違い」1,900件のように、担当者は用語で調べている。そこで用語を入口に困りごとを1問1ページにした。先頭に2〜3文の答え、条文は e-Gov で確かめた写しだけ、判例は裁判所と日付で書いて会社名は出さない。お客様の「ODBC で参照するだけでも保守できない」と言われた相談を会社名を伏せて載せ、理由と内訳を書面でもらう送る文の例を付けた。個別の判断は専門家へと添えている。",
    "keywords": ["請負 準委任 違い", "ベンダーロックイン", "SES 契約", "EOL 対応", "ひとり情シス", "システム外注"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
