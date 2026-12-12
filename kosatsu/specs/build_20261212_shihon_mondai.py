#!/usr/bin/env python3
"""2026-12-12 電子書籍『AIシステム基盤の作り方』第2章「資本を持つ人が得をする社会 ── バブルと、成功の物語」の紹介ショート。
1・5場面目は H3 の実写風（夜の高層階のオフィスの資本家）、バブル・カブアンドの持ち分・あなたの資産は assets の html から作った図。
数字はカブアンドの有価証券届出書（2026-10-29）とブログ記事で確かめたもの。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261212_shihon_mondai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-12-shihon-mondai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shihon-mondai-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="資本主義の問題", headline="資本家が得をする",
         narration="資本を持つ人が得をし、いちばん下で働く人ほど報われない。私は、いまの資本主義には問題があると考えています。",
         reading="しほんを持つ人が、得をし、いちばん下で働く人ほど、報われない。私は、いまの資本主義には、問題があると、考えています。",
         telops=["資本を持つ人が【得をする】", "いちばん下は【報われない】"]),
    dict(bg=f"{A}/bubble.png", bg_marks=[], kicker="バブル", headline="物語で値が付く",
         narration="ライブドアの株式分割、リーマンショック、サナエトークン。どれも中身ではなく、話や名前で値が付きました。",
         reading="ライブドアの、株式分割、リーマンショック、サナエトークン。どれも、中身ではなく、話や、名前で、値が付きました。",
         telops=["中身ではなく【話や名前】で", "バブルは【くり返す】"]),
    dict(bg=f"{A}/mochibun.png", bg_marks=[], kicker="カブアンド", headline="101万人で約2割",
         narration="カブアンドの株主は約101万人。けれど持ち分は約2割で、議決権はありません。",
         reading="カブアンドの株主は、やく、ひゃくいちまんにん。けれど、持ち分は、やく、にわりで、議決権は、ありません。",
         telops=["持ち分は【約2割】", "【議決権なし】"]),
    dict(bg=f"{A}/shisan.png", bg_marks=[], kicker="あなたの資産", headline="4,224万円の正体",
         narration="「あなたの資産」4,224万円は、株価を上限の500円にした数字。8円なら約68万円です。",
         reading="あなたの資産、よんせんにひゃくにじゅうよんまんえんは、株価を、上限の、ごひゃくえんにした数字。はちえんなら、やく、ろくじゅうはちまんえんです。",
         telops=["上限【500円】の計算", "8円なら【約68万円】"]),
    dict(bg=H3, bg_start=4, kicker="成功の物語", headline="判断を奪う仕組み",
         narration="数字ではなく、成功者の物語を見て株主になる。詐欺ではないけれど、詐欺のように人の判断を奪う仕組みです。",
         reading="数字ではなく、成功者の、物語を見て、株主になる。詐欺ではないけれど、詐欺のように、人の判断を、奪う、仕組みです。",
         telops=["見ていたのは【成功者の物語】", "詐欺のように【判断を奪う】"]),
    dict(bg=f"{A}/cover.jpg", bg_marks=[], kicker="電子書籍 準備中", headline="物語より本当の価値",
         narration="物語ではなく、本当の価値を。電子書籍、AIシステム基盤の作り方、第2章です。",
         reading="物語ではなく、本当の価値を。電子書籍、エーアイシステムきばんの作り方、だいにしょうです。",
         telops=["物語より【本当の価値】", "電子書籍【準備中】"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【衝撃】カブアンド株主101万人の持ち分は約2割？｜資本主義の問題とバブル、成功の物語が判断を奪う",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-12-shihonshugi-mondai-kabuand-kakoku-rodo.html",
    "summary": "資本を持つ人が得をし、いちばん下で働く人ほど報われない。ライブドアの株式分割、リーマンショック、サナエトークン。中身ではなく話や名前で値が付くバブル。カブアンドの株主は約101万人でも持ち分は約2割で議決権は無く、「あなたの資産」4,224万円は株価を上限の500円にした数字。成功者の物語が人の判断を奪う。電子書籍『AIシステム基盤の作り方』第2章「資本を持つ人が得をする社会 ── バブルと、成功の物語」を1分で紹介するショート。",
    "keywords": ["資本主義の問題", "カブアンド", "バブル", "ライブドア", "サナエトークン", "AIシステム基盤", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
