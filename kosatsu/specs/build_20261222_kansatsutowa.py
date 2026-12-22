#!/usr/bin/env python3
"""2026-12-22 解説記事「特別防衛監察とは」の驚きショート（記事: vibeblog 2026-12-22-tokubetsu-boei-kansatsu-towa）。
1・6場面目は H3（朝の記録保管室の机に虫眼鏡と綴じた書類。人・制服は写さない）、2〜4場面目は記事の画面
（定義の答弁・権限の答弁・過去の件）、5場面目は Mind の本のページ（価格の欄は外す）。
事実は記事に書いたもの（会議録 API で照らした答弁と、FNN・日テレの報道）だけ。亡くなった方・逮捕された人の名前は出さない。判定の言葉を使わない。本の価格は書かない。
画像は kbook-rikuji-kunren/kosatsu/caps_towa.py → crop_towa.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_kansatsutowa.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-kansatsu-towa"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kansatsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-tokubetsu-boei-kansatsu-towa.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="大臣は対象外",
         narration="特別防衛監察は、大臣が命じて行う監察です。ところが、命じた大臣自身は、監察の対象にならないと、国会で答弁されています。",
         reading="とくべつぼうえいかんさつは、大臣が命じておこなう監察です。ところが、命じた大臣自身は、監察の対象にならないと、国会で答弁されています。",
         telops=["命じるのは【大臣】", "大臣は【対象外】"]),
    dict(bg=f"{A}/s_teigi.jpg", bg_marks=[], kicker="1 だれが調べる", headline="元検事長がトップ",
         narration="調べるのは、大臣直属の防衛監察本部。元検事長をトップに、現役の検事も勤める、独立した組織だと答弁されています。",
         reading="調べるのは、大臣直属の、ぼうえいかんさつほんぶ。もとけんじちょうをトップに、現役の検事も勤める、独立した組織だと答弁されています。",
         telops=["【防衛監察本部】が調べる", "トップは【元検事長】"]),
    dict(bg=f"{A}/s_kengen.jpg", bg_marks=[], kicker="2 何をする", headline="権限は3つ",
         narration="説明や報告を求める。書類を出させる。現場に立ち入って調べる。関係者には、協力する義務があります。",
         reading="説明や報告を求める。書類を出させる。現場に立ち入って調べる。関係者には、協力する義務があります。",
         telops=["説明・書類・【立ち入り】", "関係者は【協力の義務】"]),
    dict(bg=f"{A}/s_kako.jpg", bg_marks=[], kicker="3 いつ結果が出る", headline="4か月から1年",
         narration="過去の例では、南スーダンの日報が約4か月、ハラスメントが約11か月、潜水艦の修理契約は約1年かかっています。",
         reading="過去の例では、南スーダンの日報が、やくよんかげつ、ハラスメントが、やくじゅういっかげつ、潜水艦の修理契約は、やくいちねんかかっています。",
         telops=["日報は【約4か月】", "潜水艦は【約1年】"]),
    dict(bg=f"{A}/s_konkai.jpg", bg_marks=[], kicker="4 今回は", headline="初期報告はいつ",
         narration="今回、大臣は、最終報告を待たずに、公表できるものはそのつど公表していくべきだと述べたと報じられています。",
         reading="今回、大臣は、最終報告を待たずに、公表できるものは、そのつど公表していくべきだと述べたと報じられています。",
         telops=["最終報告を【待たずに】", "公表は【そのつど】"]),
    dict(bg=H3, bg_start=4, kicker="特別防衛監察とは", headline="答弁の原文で読む",
         narration="国会の答弁の原文と、過去の特別防衛監察の中身をまとめました。続きは、エクスブリッジのブログで。",
         reading="国会の答弁の原文と、過去の、とくべつぼうえいかんさつの中身をまとめました。続きは、エクスブリッジのブログで。",
         telops=["答弁を【原文で】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】特別防衛監察、命じた大臣は対象外｜特別防衛監察とは",
    "blog_url": BLOG,
    "summary": "特別防衛監察とは、大臣が命じて防衛監察本部が行う監察。元検事長をトップに、現役の検事も勤める独立した組織が調べるが、命じた大臣自身は監察の対象にならないと国会で答弁されている。権限は説明・報告を求める、書類を出させる、立ち入って調べるの3つで、関係者には協力の義務がある。過去の例では結果が出るまで約4か月から約1年。陸自の「私的訓練」の件で実施が決まった今回の監察について、大臣は最終報告を待たずに公表できるものはそのつど公表すべきだと述べたと報じられた。国会の答弁の原文で読む解説のショート。",
    "keywords": ["特別防衛監察とは", "防衛監察本部", "特別防衛監察 何をする", "特別防衛監察 いつ", "陸自 私的訓練", "国会 答弁", "Kurage 国会トラッカー"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
