#!/usr/bin/env python3
"""2026-12-23 Kurage 勤怠管理（vibeblog と X-Direct ブログの2本）の驚きショート。
切り口は「打刻は丸めず、直しても消さない」。お客様の名前・他社の製品名・価格は書かない。画面は架空の会社の見本。
1・6場面目は H3（朝の事務所で打刻する光景）、2〜5場面目は公開デモの画面（kurage/kosatsu/assets/2026-12-23-kattend/crop.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_kattend.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-kattend"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kattend-8s-blur.mp4"   # H3 がガラスに意味のない時刻の数字を出したので、全体をぼかした版（ffmpeg gblur=sigma=16）
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-kintai-kanri-system-marumenai-dakoku-tsuki-no-shime-laravel.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの設計", headline="打刻を丸めない",
         narration="出勤の時刻を、5分や15分で丸めません。秒まで残します。勤怠管理システム、Kurage 勤怠管理を作ったときに決めたことです。",
         reading="出勤の時刻を、五分や十五分で丸めません。秒まで残します。勤怠管理システム、クラゲ勤怠管理を作ったときに決めたことです。",
         telops=["打刻は【丸めない】", "時刻は【秒まで】残す"]),
    dict(bg=f"{A}/s_punch.jpg", bg_marks=[[538, 114, 470, 58]], kicker="1 打刻", headline="押せるボタンだけ出る",
         narration="打刻はブラウザで押します。いま勤務中なら、出せるのは休憩と退勤だけ。二重に出勤を押すことはできません。",
         reading="打刻はブラウザで押します。いま勤務中なら、出せるのは休憩と退勤だけ。二重に出勤を押すことはできません。",
         telops=["打刻は【ブラウザで】", "押せるのは【いまの状態の分だけ】"]),
    dict(bg=f"{A}/s_reject.jpg", bg_marks=[[10, 133, 62, 24], [8, 275, 190, 28]], kicker="2 直すとき", headline="元の打刻は消さない",
         narration="打刻を忘れたら、本人が修正を申請し、責任者が承認します。元の打刻は消さずに取り消しの印を付けます。差し戻すには理由が要ります。",
         reading="打刻を忘れたら、本人が修正を申請し、責任者が承認します。元の打刻は消さずに取り消しの印を付けます。差し戻すには理由が要ります。",
         telops=["直すのは【申請と承認】で", "元の打刻は【消さない】"]),
    dict(bg=f"{A}/s_close.jpg", bg_marks=[[878, 8, 152, 40]], kicker="3 月の締め", headline="締めた月は直せない",
         narration="月末に管理者が締めると、その月は打刻も申請も入りません。解除するには理由を書き、記録に残ります。給与に渡したあとで数字が変わりません。",
         reading="月末に管理者が締めると、その月は打刻も申請も入りません。解除するには理由を書き、記録に残ります。給与に渡したあとで数字が変わりません。",
         telops=["締めた月は【直せない】", "解除は【理由つき】"]),
    dict(bg=f"{A}/s_close.jpg", bg_marks=[[12, 363, 1015, 30]], kicker="4 夜勤", headline="夜勤も1日にまとめる",
         narration="夜の9時から朝6時の夜勤も、1日として数えます。1日の区切りを勤務パターンごとに決められるので、朝の退勤も同じ日に入ります。画面は架空の会社の見本です。",
         reading="夜の九時から朝六時の夜勤も、一日として数えます。一日の区切りを勤務パターンごとに決められるので、朝の退勤も同じ日に入ります。画面は架空の会社の見本です。",
         telops=["夜勤も【1日】に", "区切りは【勤務パターンごと】"]),
    dict(bg=H3, bg_start=4, kicker="勤怠管理システム", headline="AIに承認させない",
         narration="AIは勤務表を読み、締めの前に点検し、本人の申請の下書きを作れます。でも承認と締めはできません。数字を決めるのは人です。続きは、エクスブリッジのブログで。",
         reading="エーアイは勤務表を読み、締めの前に点検し、本人の申請の下書きを作れます。でも承認と締めはできません。数字を決めるのは人です。続きは、エクスブリッジのブログで。",
         telops=["承認と締めは【人が押す】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】打刻を丸めない、直しても消さない｜勤怠管理システム Kurage 勤怠管理",
    "blog_url": BLOG,
    "summary": "勤怠管理システム Kurage 勤怠管理を作った。打刻はブラウザで押し、時刻は秒まで残して丸めない。押せるボタンはいまの状態の分だけ。直すときは本人が申請して責任者が承認し、元の打刻は消さずに取り消しの印を付ける。締めた月は直せず、解除は理由つき。夜勤も勤務パターンごとの1日の区切りで1日にまとめる。AI は読む・点検・下書きだけで、承認と締めはできない。",
    "keywords": ["勤怠管理システム", "打刻", "丸めない", "月の締め", "夜勤", "有給休暇", "Kurage 勤怠管理", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
