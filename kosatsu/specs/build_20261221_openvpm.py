#!/usr/bin/env python3
"""2026-12-21 OpenVPM 日本語版（動物病院の電子カルテ）の公開デモ proto.exbridge.jp/openvpm/ の驚きショート
（記事: vibeblog「動物病院の電子カルテ OpenVPM を、誰でも触れる公開デモにした」と、X-Direct ブログ「動物病院の電子カルテ・予約システムの選び方」）。
1・6場面目は H3（明るい動物病院の受付の PC と紙カルテ、奥で休む元気な犬）、2〜5場面目は公開デモの画面。
事実は公開デモと見本のデータ（packages/db/seed-ja.ts）・導入キットで確かめたものだけ。価格は書かない。病気・治療の助言は書かない。他社の電子カルテに触れない。
画像は openvpm-jp-kit-sales/kosatsu/caps_openvpm.py。H3 のプロンプトは openvpm-jp-kit-sales/kosatsu/h3_openvpm_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_openvpm.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-openvpm"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-openvpm-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-openvpm-koukai-demo-subpath-mihon-reset.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="電子カルテをすぐ試せる",
         narration="動物病院の電子カルテを、サーバーを用意しなくても、ブラウザで触れるようにしました。ボタンを押すだけで、見本の動物病院に入れます。",
         reading="動物病院の電子カルテを、サーバーを用意しなくても、ブラウザで触れるようにしました。ボタンを押すだけで、見本の動物病院に入れます。",
         telops=["サーバー【なし】で試せる", "ボタン【1つ】で入れる"]),
    dict(bg=f"{A}/s_login.jpg", bg_marks=[[50, 263, 348, 96]], kicker="1 見本の病院", headline="架空の病院で試す",
         narration="入るのは、架空のみほん動物病院です。スタッフ8人、飼い主25人、患者40頭。書き換えても、毎朝もとの見本に戻ります。",
         reading="入るのは、架空の、みほん動物病院です。スタッフはちにん、飼い主にじゅうごにん、患者よんじゅっとう。書き換えても、毎朝もとの見本に戻ります。",
         telops=["患者【40頭】の見本", "毎朝【もとに戻る】"]),
    dict(bg=f"{A}/s_schedule.jpg", bg_marks=[[90, 57, 926, 53]], kicker="2 予約表", headline="獣医師ごとの予約表",
         narration="予約表には、今日の予約が獣医師ごとの列に並びます。受付から診察中、会計まで、状態を変えながら追えます。",
         reading="予約表には、今日の予約が、獣医師ごとの列に並びます。受付から、診察中、会計まで、状態を変えながら追えます。",
         telops=["【獣医師ごと】の列", "受付から【会計】まで"]),
    dict(bg=f"{A}/s_vaccine.jpg", bg_marks=[[1, 416, 990, 140]], kicker="3 ワクチン", headline="次回の期限も残る",
         narration="患者のカルテには、ワクチンの接種日と次回の期限、ロット、投与した先生が残ります。接種の証明書も出せます。",
         reading="患者のカルテには、ワクチンの接種日と、次回の期限、ロット、投与した先生が残ります。接種の証明書も出せます。",
         telops=["接種日と【次回の期限】", "【証明書】も出せる"]),
    dict(bg=f"{A}/s_patients.jpg", bg_marks=[[580, 88, 70, 26]], kicker="4 紙カルテから", headline="エクセルから移せる",
         narration="紙カルテは、表計算ソフトに打ち込めば、日本語の列名や和暦の日付のまま取り込めます。データは自院のサーバーに残ります。",
         reading="紙カルテは、表計算ソフトに打ち込めば、日本語の列名や、和暦の日付のまま取り込めます。データは、自院のサーバーに残ります。",
         telops=["【和暦】のまま取り込める", "データは【自院のサーバー】"]),
    dict(bg=H3, bg_start=4, kicker="OpenVPM 日本語版", headline="まずデモで触る",
         narration="予約表とカルテを開いて、自院の1日の流れに当てはめてみてください。続きは、エクスブリッジのブログで。",
         reading="予約表とカルテを開いて、自院の、いちにちの流れに当てはめてみてください。続きは、エクスブリッジのブログで。",
         telops=["【自院の1日】に当てはめる", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】動物病院の電子カルテがボタン1つで試せる｜OpenVPM 日本語版",
    "blog_url": BLOG,
    "summary": "動物病院向けのオープンソースの電子カルテ OpenVPM を株式会社エクスブリッジが日本語にした OpenVPM 日本語版を、proto.exbridge.jp/openvpm/ でブラウザから触れる公開デモにした。ログインの画面のボタンで、架空の「みほん動物病院」（スタッフ8人・飼い主25人・患者40頭）に獣医師か受付として入れる。見本は毎朝もとに戻り、メールや SMS は送られない。獣医師ごとの予約表、ワクチンの接種日と次回の期限、診療記録、会計を確かめられる。紙カルテは表計算ソフトの CSV で、日本語の列名や和暦の日付のまま取り込め、データは自院のサーバーに残る。",
    "keywords": ["動物病院 電子カルテ", "動物病院 予約システム", "動物病院 カルテ", "OpenVPM", "OpenVPM 日本語版", "紙カルテ 電子化"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
