#!/usr/bin/env python3
"""2026-12-21 Kurage 悪用された脆弱性トラッカー（exbridge.jp/vuln/・CISA KEV 1,861件）の驚きショート
（記事: vibeblog の「CISA KEV の 1,861件を CVE・製品・メーカーの3層で日本語のページに」と、X-Direct ブログの「悪用された脆弱性の調べ方」）。
1・6場面目は H3（明るい事務所で、紙の機器の一覧とPCの画面の一覧を見比べる人）、2〜5場面目は公開ページの画面。
事実は公開ページと data/vuln/items.json（KEV 版 2026.12.18）で数えたものだけ。価格は書かない。攻撃の手順・方法は書かない。特定の製品をけなさない。
画像は kvcart-sales/kosatsu/caps_vuln.py。H3 のプロンプトは kvcart-sales/kosatsu/h3_vuln_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_vuln.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-vuln"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-vuln-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-cisa-kev-zeijakusei-tracker-cve-seihin-vendor-2947-page.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="悪用はごく一部",
         narration="脆弱性は、毎年数万件見つかります。そのうち、実際の攻撃で悪用が確認され、一覧に載っているのは、これまでに1,861件です。",
         reading="ぜいじゃくせいは、毎年、すうまんけん見つかります。そのうち、実際の攻撃で悪用が確認され、一覧に載っているのは、これまでに、せんはっぴゃくろくじゅういっけんです。",
         telops=["毎年【数万件】見つかる", "悪用の確認は【1,861件】"]),
    dict(bg=f"{A}/s_kev.jpg", bg_marks=[[858, 62, 216, 26], [30, 88, 142, 26]], kicker="1 KEVという一覧", headline="まず直す目安",
         narration="アメリカのCISAが、悪用を確かめた脆弱性だけを、KEVという一覧にしています。まず直すものの目安として使われています。",
         reading="アメリカのシサが、悪用を確かめた、ぜいじゃくせいだけを、ケブという一覧にしています。まず直すものの目安として使われています。",
         telops=["悪用を【確かめた】ものだけ", "【まず直す】目安"]),
    dict(bg=f"{A}/s_numbers.jpg", bg_marks=[[14, 84, 790, 24]], kicker="2 日本語で引ける", headline="製品名で引ける",
         narration="その1,861件を、CVEごと、製品ごと、メーカーごとに、日本語のページにしました。774の製品、310のメーカーです。",
         reading="その、せんはっぴゃくろくじゅういっけんを、シーブイイーごと、製品ごと、メーカーごとに、日本語のページにしました。ななひゃくななじゅうよんの製品、さんびゃくじゅうのメーカーです。",
         telops=["【1,861件】を日本語で", "【774製品】310メーカー"]),
    dict(bg=f"{A}/s_cve.jpg", bg_marks=[[20, 298, 1068, 82]], kicker="3 期限の読み方", headline="期限は米国の官庁向け",
         narration="ページには、深刻度と、対応の期限が出ます。期限はアメリカの連邦政府機関に求められたもので、日本の会社に義務はありません。直す早さの目安です。",
         reading="ページには、しんこくどと、対応の期限が出ます。期限は、アメリカの連邦政府機関に求められたもので、日本の会社に義務はありません。直す早さの目安です。",
         telops=["深刻度と【対応の期限】", "日本の会社に【義務はない】"]),
    dict(bg=f"{A}/s_note.jpg", bg_marks=[[40, 130, 880, 28]], kicker="4 件数で決めない", headline="件数は良し悪しでない",
         narration="件数が多いのは、その製品が広く使われ、狙われやすいことの表れでもあります。件数だけで、製品の良し悪しは決まりません。",
         reading="件数が多いのは、その製品が広く使われ、狙われやすいことの表れでもあります。件数だけで、製品の良し悪しは決まりません。",
         telops=["広く使われる【表れ】でもある", "件数で【良し悪しは決まらない】"]),
    dict(bg=H3, bg_start=4, kicker="悪用された脆弱性トラッカー", headline="使う製品で引く",
         narration="自社で使っている製品の名前で引いて、メーカーの公表に沿って直す。一覧は毎日取り込み直しています。続きは、エクスブリッジのブログで。",
         reading="自社で使っている製品の名前で引いて、メーカーの公表に沿って直す。一覧は、毎日取り込み直しています。続きは、エクスブリッジのブログで。",
         telops=["【製品の名前】で引く", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】攻撃に使われた脆弱性は1,861件｜Kurage 悪用された脆弱性トラッカー",
    "blog_url": BLOG,
    "summary": "脆弱性は毎年数万件見つかるが、実際の攻撃で悪用が確認されたものは、米国 CISA の KEV カタログに載る 1,861件（版 2026.12.18）。KEV は「まず直すもの」の目安として使われている。株式会社エクスブリッジの「Kurage 悪用された脆弱性トラッカー」（exbridge.jp/vuln/）は、その 1,861件を CVE ごと・製品ごと 774・メーカーごと 310 の日本語のページにした。ページには深刻度（CVSS）と対応の期限が出るが、期限は米国の連邦政府機関に求められたもので、日本の会社に義務はない。件数の多さは製品が広く使われている表れでもあり、件数で良し悪しは決まらない。",
    "keywords": ["CISA KEV", "脆弱性", "悪用された脆弱性", "CVE", "CVSS", "脆弱性情報", "Kurage 悪用された脆弱性トラッカー"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
