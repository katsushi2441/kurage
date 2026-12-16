#!/usr/bin/env python3
"""2026-12-17 電子書籍『高いシステム保守料金を下げる方法』と X-Direct Kurage 保守サービスの驚きショート（記事: vibeblog 2026-12-17-nenkan-hoshu-ryokin-sageru-jikan-ticket）。
1・6場面目は H3（厚い年間契約を脇へ置き、薄いカードを手に取る）、2〜5場面目は保守サービスのページ・デモの画面・本のページ（価格の欄は外す）。
相場や効果の数字は書かない（kbook-hoshu-cost-down/STYLE.md）。画像は kurage/kosatsu/shot_20261217_hoshu.py → crop_20261217_hoshu.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_hoshucostdown.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-hoshucostdown"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hoshucostdown-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-nenkan-hoshu-ryokin-sageru-jikan-ticket.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのシステム保守料金", headline="システム保守を時間で",
         narration="外注したシステムに、毎年払っている高いシステム保守料金。ソースコードがあれば、使った時間だけの精算に変えられます。去年1年で、実際に何回、直しを頼んだか、数えたことはありますか。",
         reading="外注したシステムに、毎年払っている高いシステム保守料金。ソースコードがあれば、使った時間だけの精算に変えられます。去年いちねんで、実際に何回、直しを頼んだか、数えたことはありますか。",
         telops=["毎年払う【高いシステム保守料金】", "使った【時間だけ】の精算に", "去年【何回】頼んだ？"]),
    dict(bg=f"{A}/s_accept.jpg", bg_marks=[], kicker="1 中身を分ける", headline="使う時間だけ買う",
         narration="年間のシステム保守料金には、窓口、待機、監視、小さな直しが混ざっています。直しの分だけを、使う時間で買う形に切り出せます。",
         reading="年間のシステム保守料金には、窓口、待機、監視、小さな直しが混ざっています。直しの分だけを、使う時間で買う形に、切り出せます。",
         telops=["中身を【分けて見る】", "直しは【使う時間で買う】"]),
    dict(bg=f"{A}/s_howto.jpg", bg_marks=[], kicker="2 他社が作ったものでも", headline="ソースがあれば頼める",
         narration="鍵は、ソースコードとサーバーのアカウントを、自社の手元に置くこと。そうすれば、作った会社でなくても直しを頼めます。",
         reading="鍵は、ソースコードと、サーバーのアカウントを、自社の手元に置くこと。そうすれば、作った会社でなくても、直しを頼めます。",
         telops=["【ソースコード】を手元に", "作った会社でなくても【頼める】"]),
    dict(bg=f"{A}/s_remain.jpg", bg_marks=[], kicker="3 残りが見える", headline="使った時間がはっきり",
         narration="時間で買えば、何に何時間使ったかが、毎回の記録で残ります。残り時間も、いつでも確かめられます。",
         reading="時間で買えば、何に何時間使ったかが、毎回の記録で残ります。残り時間も、いつでも確かめられます。",
         telops=["何に【何時間】使ったか", "残り時間を【いつでも】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 確かめ方を1冊に", headline="AIが読める入門書",
         narration="契約書の確かめ方から、依頼の書き方、年間の費用の比べ方まで。時間で買う方が高くなる場合も、はっきり書きました。",
         reading="契約書の確かめ方から、依頼の書き方、年間の費用の比べ方まで。時間で買う方が高くなる場合も、はっきり書きました。",
         telops=["【高いシステム保守料金を下げる方法】", "高くなる場合も【はっきり】"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct Kurage 保守サービス", headline="他社製も引き受け",
         narration="ソースコードがあれば、他社が作ったシステムでも、エクスブリッジがシステム保守をお受けします。年間の定額ではなく、使った時間だけの精算です。続きは、エクスブリッジのブログで。",
         reading="ソースコードがあれば、他社が作ったシステムでも、エクスブリッジがシステム保守をお受けします。年間の定額ではなく、使った時間だけの精算です。続きは、エクスブリッジのブログで。",
         telops=["他社製も【ソースコードがあれば】", "【使った時間だけ】の精算", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】去年、システム保守を何回頼んだ？｜高いシステム保守料金を下げる方法",
    "blog_url": BLOG,
    "summary": "外注したシステムの年間のシステム保守料金には、窓口・待機・監視・小さな直しが混ざっている。直しの分を使う時間で買う形に切り出し、ソースコードとサーバーのアカウントを自社の手元に置けば、作った会社でなくても直しを頼める。時間で買う方が高くなる場合もある。電子書籍『高いシステム保守料金を下げる方法』を1分で紹介するショート。",
    "keywords": ["システム保守 費用", "保守費用 削減", "システム保守料金", "保守契約 見直し", "X-Direct Kurage 保守サービス", "高いシステム保守料金を下げる方法", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
