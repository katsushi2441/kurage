#!/usr/bin/env python3
"""2026-12-23 電子書籍『自動車整備工場が始める社用車管理とアルコールチェック記録の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」17冊目）の驚きショート
（記事: vibeblog の「整備工場が取引先の社用車とアルコールチェックの記録を預かるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「車検で車を預かる整備工場が、取引先のアルコールチェックの記録と社用車の期限を支えるサービスを売れる」。
1・6場面目は H3（整備工場で、モニターの一覧を見る社長と出ていく社用車）、2・3場面目は公開デモ（架空の「くらげ自動車整備」と取引先3社）の画面、
4場面目は X-Direct ブログの記事の看板、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿・ksharyo の README と NOTICE.md のものだけ。価格は書かない。
画像は kbook-seibi-sharyo-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは ksharyo-sales/kosatsu/h3_seibisharyo_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_seibi_sharyo_shinjigyou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-seibi-sharyo-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-seibisharyo-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-seibi-sharyo-shinjigyou-alcohol-check-daicho.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="記録も預かる整備工場",
         narration="車検で社用車を預かる整備工場が、取引先のアルコールチェックの記録と、車の期限の管理を、新しいサービスとして支えられる時代になりました。",
         reading="車検で社用車を預かる整備工場が、取引先のアルコールチェックの記録と、車の期限の管理を、新しいサービスとして支えられる時代になりました。",
         telops=["【アルコールチェック】を支える", "大手の会社【だけではない】"]),
    dict(bg=f"{A}/s_company.jpg", bg_marks=[[24, 106, 900, 30], [24, 356, 1076, 40]], kicker="1 本拠ごとに数える", headline="管理者の要る目安",
         narration="安全運転管理者は、営業所ごとに選びます。乗車定員11人以上の車は1台から、その他は5台から。台数を数えて、選ばれていない営業所を赤で出します。",
         reading="あんぜんうんてんかんりしゃは、営業所ごとに選びます。じょうしゃていいん、じゅういちにん以上の車は、いちだいから、その他は、ごだいから。台数を数えて、選ばれていない営業所を、赤で出します。",
         telops=["定員11人以上は【1台から】", "その他は【5台から】"]),
    dict(bg=f"{A}/s_checks.jpg", bg_marks=[[24, 70, 1076, 36], [24, 120, 1076, 76]], kicker="2 記録の抜けに気づく", headline="運転のあとも確かめる",
         narration="酒気帯びの確認は、運転の前とあとの両方です。記録は1年保存。あとの記録が無い日や、検知器を使っていない記録を、取引先に知らせます。",
         reading="しゅきおびの確認は、運転の前と、あとの両方です。記録は、いちねん保存。あとの記録が無い日や、検知器を使っていない記録を、取引先に知らせます。",
         telops=["運転の【前とあと】", "記録は【1年保存】"]),
    dict(bg=f"{A}/s_guide.jpg", bg_marks=[[46, 90, 514, 70]], kicker="3 線を引いて始める", headline="確認は取引先がする",
         narration="酒気帯びの確認も、届出も、取引先の安全運転管理者の仕事です。整備工場は、記録の仕組みと、知らせと、月次の報告まで。その線引きも本に書きました。",
         reading="しゅきおびの確認も、届出も、取引先のあんぜんうんてんかんりしゃの仕事です。整備工場は、記録の仕組みと、知らせと、月次の報告まで。その線引きも、本に書きました。",
         telops=["確認と届出は【取引先】", "記録・知らせ・【報告まで】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 190]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の17冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律と契約の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、じゅうななさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【17冊目】"]),
    dict(bg=H3, bg_start=4, kicker="整備工場の新規事業", headline="顧客はもういる",
         narration="社用車の期限と記録に追われる会社は、もう整備工場のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="社用車の期限と記録に追われる会社は、もう整備工場のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["社用車の会社は【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】整備工場がアルコールチェックの記録を預かる時代｜整備工場の新規事業",
    "blog_url": BLOG,
    "summary": "自動車整備工場が、取引先の会社の社用車の車検・定期点検・任意保険・免許証の期限と、白ナンバーのアルコールチェックの記録を新しいサービスとして支えられる。安全運転管理者は使用の本拠ごとに選び（乗車定員11人以上の車は1台から、その他は5台から）、酒気帯びの確認は運転の前とあとに行い、記録は1年保存する。確認と届出は取引先が行い、サービスは記録の仕組み・知らせ・月次の報告まで。土台は Kurage 社用車台帳。電子書籍『自動車整備工場が始める社用車管理とアルコールチェック記録の支援サービス』（シリーズ「AI時代に挑戦すべき新規事業」17冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["アルコールチェック", "社用車管理", "安全運転管理者", "車検 管理", "自動車整備工場", "新規事業", "Kurage 社用車台帳", "自動車整備工場が始める社用車管理とアルコールチェック記録の支援サービス", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
