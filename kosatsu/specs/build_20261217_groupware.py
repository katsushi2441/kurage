#!/usr/bin/env python3
"""2026-12-17 電子書籍『AI駆動グループウェアの始め方』の驚きショート（記事: vibeblog の groupware の記事）。
1・6場面目は H3（朝の事務所で小さなサーバーの扉を開けると、光が社員の机をつなぐ）、2〜5場面目は
Kurage Vibe Groupware のデモ（メニューの帯・施設予約・ワークフロー）と Mind の本のページ（価格の欄は外す）。
事実は kbook-groupware/manuscript と kvgw の README・コードのものだけ。価格は書かない。
画像は kbook-groupware/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_groupware.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-groupware"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-groupware-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-groupware-on-premise-jisha-server-php.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="月額はやめられる",
         narration="グループウェアは、社員の数だけ毎月の料金がかかり、使っている限り払い続けます。でも、自社のサーバーに置けば、人数が増えても月額の利用料はかかりません。",
         reading="グループウェアは、社員の数だけ毎月の料金がかかり、使っている限り払い続けます。でも、自社のサーバーに置けば、人数が増えても月額の利用料はかかりません。",
         telops=["人数分の【月額が続く】", "自社サーバーなら【月額なし】"]),
    dict(bg=f"{A}/s_menu.jpg", bg_marks=[], kicker="1 ひとつの画面に6つ", headline="中身は変わらない",
         narration="メッセージ、掲示板、施設予約、ToDo、ワークフロー、共有スケジュール。グループウェアの中身は、何十年も変わらない基本の業務です。",
         reading="メッセージ、掲示板、施設予約、トゥードゥー、ワークフロー、共有スケジュール。グループウェアの中身は、何十年も変わらない基本の業務です。",
         telops=["連絡・掲示・予約", "申請と承認まで【1画面】"]),
    dict(bg=f"{A}/s_facility.jpg", bg_marks=[], kicker="2 データベースなし", headline="FTPで置くだけ",
         narration="データベースは使いません。記録はファイルに鍵をかけて書くので、同じ会議室に2人が同時に予約しても、2つは入りません。",
         reading="データベースは使いません。記録はファイルに鍵をかけて書くので、同じ会議室にふたりが同時に予約しても、ふたつは入りません。",
         telops=["【データベース不要】", "同時の予約も【重ならない】"]),
    dict(bg=f"{A}/s_workflow.jpg", bg_marks=[], kicker="3 申請と承認", headline="稟議も画面で",
         narration="稟議書や休暇届は、フォームと承認の順番を画面で決めて回します。承認できるのは、いまの段の承認者だけです。",
         reading="りんぎしょや休暇届は、フォームと承認の順番を画面で決めて回します。承認できるのは、いまの段の承認者だけです。",
         telops=["フォームと経路を【画面で決める】", "承認は【自分の番だけ】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 AIと一緒に作り変える", headline="AIが読める本",
         narration="合わない機能は、定義ファイルを1枚置いて足せます。その作り方を、Claude Codeが読める本にまとめました。",
         reading="合わない機能は、定義ファイルをいちまい置いて足せます。その作り方を、クロード・コードが読める本にまとめました。",
         telops=["定義ファイル【1枚で機能追加】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動グループウェアの始め方", headline="自社に置く",
         narration="月額のサービスをやめて、自社のサーバーにグループウェアを構築する。データは自社に残ります。続きは、エクスブリッジのブログで。",
         reading="月額のサービスをやめて、自社のサーバーにグループウェアを構築する。データは自社に残ります。続きは、エクスブリッジのブログで。",
         telops=["データは【自社に残る】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】グループウェアの月額はやめられる｜オンプレミスで自社サーバーに構築",
    "blog_url": BLOG,
    "summary": "グループウェアは社員の数だけ月額がかかり続けるが、メッセージ・掲示板・施設予約・ToDo・ワークフロー・共有スケジュールは何十年も変わらない基本の業務。データベースを使わず PHP のファイルを置くだけで動く Kurage Vibe Groupware を自社サーバーに置けば、人数が増えても月額の利用料はかからない。電子書籍『AI駆動グループウェアの始め方』を1分で紹介するショート。",
    "keywords": ["グループウェア オンプレミス", "グループウェア 自社サーバー", "サイボウズ 代替", "ワークフロー", "施設予約", "Kurage Vibe Groupware", "AI駆動グループウェアの始め方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
