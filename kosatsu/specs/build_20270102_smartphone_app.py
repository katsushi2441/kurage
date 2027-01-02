#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 スマホアプリの作り方と公開の準備』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。審査に通ると約束しない。会社とアプリは架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_smartphone_app.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-smartphone-app-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-smartphone-app-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIで作る、小さなスマホアプリ", headline="朝の持ち物",
         narration="現場へ出る前の持ち物チェック。こんな小さなアプリなら、AIに頼んで作れます。",
         reading="現場へ出る前の、持ち物チェック。こんな小さなアプリなら、エーアイに頼んで作れます。",
         telops=["【持ち物】を確かめる", "AIに【頼んで】作る"]),
    dict(bg=f"{A}/s_memo.png", bg_marks=[], kicker="1 頼みのメモ", headline="することは1つ",
         narration="先に、することを1つに決めます。残さないものと、作らないものも書いておきます。",
         reading="先に、することを、ひとつに決めます。残さないものと、作らないものも、書いておきます。",
         telops=["することは【1つ】", "【作らないもの】も書く"]),
    dict(bg=f"{A}/s_tamesu.png", bg_marks=[], kicker="2 手元でためす", headline="電波を切る",
         narration="動いたら、わざとこわします。電波を切って、開き直す。間違えて消して、戻してみる。",
         reading="動いたら、わざとこわします。電波を切って、開き直す。間違えて消して、戻してみる。",
         telops=["【電波】を切って開く", "消して【戻す】"]),
    dict(bg=f"{A}/s_miru.png", bg_marks=[], kicker="3 出す前に見比べる", headline="権限が残る",
         narration="位置は使わないと答えたのに、設定ファイルには位置の権限。外すか、答えを直すかは、人が決めます。",
         reading="位置は使わない、と答えたのに、設定ファイルには、位置の権限。外すか、答えを直すかは、人が決めます。",
         telops=["【答え】と【設定】が違う", "決めるのは【人】"]),
    dict(bg=f"{A}/s_setsumei.png", bg_marks=[], kicker="4 理由の文", headline="何のためか",
         narration="「位置情報を使用します」では、理由が分かりません。何のために使うのかを、画面の言葉で書きます。",
         reading="位置情報を使用します、では、理由が分かりません。何のために使うのかを、画面の言葉で書きます。",
         telops=["【何のため】かを書く", "【画面の言葉】で"]),
    dict(bg=H3, bg_start=4, kicker="『スマホアプリの作り方と公開の準備』", headline="見本つきの本",
         narration="電波が無くても使える見本のアプリを付けた、電子書籍にしました。続きは、エクスブリッジのブログで。",
         reading="電波が無くても使える、見本のアプリを付けた、電子書籍にしました。続きは、エクスブリッジのブログで。",
         telops=["【見本のアプリ】つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIで作ったアプリは、出す前に権限と説明を見比べる｜電子書籍『AI駆動 スマホアプリの作り方と公開の準備』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-app-koukai-settei-file-tenken.html",
     "summary": "電子書籍『AI駆動 スマホアプリの作り方と公開の準備 ― 小さく作って手元で動かし、権限とプライバシーの説明を見比べる』の紹介。することを1つに決めて頼みのメモを書き、ブラウザで動く小さなアプリをAIに作ってもらい、電波を切るなどしてためす。そのあと、使う情報を棚卸しし、設定ファイルに書かれた権限とプライバシーの説明の食い違いを見つける。例の会社とアプリは架空。ストアの審査に通る約束はしていない。",
     "keywords": ["スマホアプリ", "作り方", "PWA", "プライバシーポリシー", "権限", "Claude Code", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
