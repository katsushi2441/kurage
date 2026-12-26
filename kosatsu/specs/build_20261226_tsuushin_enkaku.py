#!/usr/bin/env python3
"""2026-12-26 電子書籍『電話・通信工事会社が始める遠隔サポートとパスワード管理の支援』（シリーズ49冊目）の驚きショート。
切り口は「窓を閉じても、遠隔操作は切れていなかった」。試したのは RustDesk の Linux 版（kbook-…/tests/test_rustdesk.py）なので、そのことを必ず言う。
1・6場面目は H3（ガラス戸の外で待ち、内側から開けてもらう技術者）、2場面目は承諾の窓（架空の見本）、3・4場面目は表、5場面目は Mind の本のページ（価格は外した）。
画像は kbook-…/kosatsu/caps.py。H3 のプロンプトは kbook-…/kosatsu/h3_tsuushin_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-tsuushin-enkaku-support-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tsuushin-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-tsuushin-enkaku-support-rustdesk-vaultwarden-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="閉じても切れてない？",
         narration="遠隔サポートが終わって、パソコンの窓を閉じました。もう切れたと思いますよね。閉じた窓によっては、つながったままでした。",
         reading="遠隔サポートが終わって、パソコンの、窓を閉じました。もう切れたと、思いますよね。閉じた窓によっては、つながったままでした。",
         telops=["窓を【閉じた】", "でも【つながったまま】"]),
    dict(bg=f"{A}/s_shoudaku.jpg", bg_marks=[[610, 442, 138, 34]], kicker="1 つなぐとき", headline="承諾まで映らない",
         narration="ラストデスクのリナックス版で試しました。承諾だけでつなぐ設定にすると、画面の前の人が承諾を押すまで、相手には何も映りません。",
         reading="ラストデスクの、リナックス版で、試しました。承諾だけで、つなぐ設定にすると、画面の前の人が、承諾を押すまで、相手には、何も映りません。",
         telops=["押すまで【映らない】", "断れば【つながらない】"]),
    dict(bg=f"{A}/s_mado.jpg", bg_marks=[[684, 206, 270, 66]], kicker="2 終わるとき", headline="窓は2つある",
         narration="終わるときは、窓が2つあります。承諾の窓を閉じると切れました。本体の窓を閉じても、つながったまま。だから、切断のボタンを押します。",
         reading="終わるときは、窓が、ふたつ、あります。承諾の窓を閉じると、切れました。本体の窓を閉じても、つながったまま。だから、切断のボタンを、押します。",
         telops=["本体の窓は【切れない】", "終わりは【切断】を押す"]),
    dict(bg=f"{A}/s_mieru.jpg", bg_marks=[[764, 206, 164, 156]], kicker="3 会社のパスワード", headline="見ない・預からない",
         narration="会社のパスワードの保管庫も、お客様の側に置きます。支援する会社の管理画面に出るのは、名前と件数まで。パスワードは出ませんでした。",
         reading="会社の、パスワードの保管庫も、お客様の側に置きます。支援する会社の、管理画面に出るのは、名前と、件数まで。パスワードは、出ませんでした。",
         telops=["持ち主は【お客様】", "中身は【預からない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 192]], kicker="4 本にまとめた", headline="電話工事会社の新事業",
         narration="この2つを、電話や通信の工事会社の新しい事業にする本を書きました。事業計画から導入手順まで。シリーズ、AI時代に挑戦すべき新規事業の、49冊目です。",
         reading="このふたつを、電話や、通信の工事会社の、新しい事業にする本を書きました。事業計画から、導入手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、よんじゅうきゅうさつめです。",
         telops=["計画から【導入】まで", "シリーズ【49冊目】"]),
    dict(bg=H3, bg_start=4, kicker="電話・通信工事会社の新規事業", headline="開けてもらって、入る",
         narration="遠隔サポートも、玄関と同じです。開けてもらって入り、終わったら帰る。続きは、エクスブリッジのブログで。",
         reading="遠隔サポートも、玄関と同じです。開けてもらって、はいり、終わったら、帰る。続きは、エクスブリッジのブログで。",
         telops=["玄関と【同じ】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】窓を閉じても遠隔操作は切れていなかった｜電話・通信工事会社が始める遠隔サポート",
    "blog_url": BLOG,
    "summary": "遠隔サポートの終わりに、RustDesk（Linux 版で試験）の承諾の窓を閉じると切れたが、本体の窓を閉じてもつながったままだった。終わりは「切断」を押す。承諾だけでつなぐ設定にすると、画面の前の人が承諾を押すまで相手に画面は映らない。会社のパスワードの保管庫（Vaultwarden）はお客様の側に置き、支援する会社は中身を見ない・預からない。電子書籍『電話・通信工事会社が始める遠隔サポートとパスワード管理の支援』（シリーズ「AI時代に挑戦すべき新規事業」49冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["遠隔サポート", "リモートデスクトップ", "RustDesk", "パスワード管理", "Vaultwarden", "ビジネスフォン", "LAN工事", "新規事業", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
