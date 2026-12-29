#!/usr/bin/env python3
"""2026-12-30 Kurage 表アプリのショート（Kurage 考察ショート）。中身は vibeblog の記事と、デモの見本だけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_khyouapp.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-khyouapp"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-khyouapp-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="Excelの表を2人で直す", headline="どちらを残す？",
         narration="同じ表の、同じ行を、2人が同時に直したら。あとから保存した人が、先の人の分を消してしまいます。",
         reading="同じ表の、同じ行を、ふたりが同時に直したら。あとから保存した人が、先の人の分を、消してしまいます。",
         telops=["【同じ行】を2人が直す", "先の人の分が【消える】"]),
    dict(bg=f"{A}/s_nokosu.jpg", bg_marks=[], kicker="1 違う欄を直していた", headline="両方とも残す",
         narration="2人が別々の欄を直したのなら、両方を残します。画面を開いたときの値と比べると、だれがどこを直したかが分かります。",
         reading="ふたりが、別々の欄を直したのなら、両方を残します。画面を開いたときの値と比べると、だれがどこを直したかが、わかります。",
         telops=["別々の欄なら【両方を残す】", "【開いたときの値】と比べる"]),
    dict(bg=f"{A}/s_eranda.jpg", bg_marks=[], kicker="2 同じ欄を直していた", headline="人が選ぶ",
         narration="同じ欄に違うことを書いたときだけ、2人の値を並べて聞きます。どちらが正しいかは、人にしか分かりません。",
         reading="同じ欄に、違うことを書いたときだけ、ふたりの値を並べて聞きます。どちらが正しいかは、人にしか、わかりません。",
         telops=["ぶつかった欄だけ【人に聞く】", "正しいほうは【人が知っている】"]),
    dict(bg=f"{A}/s_an.jpg", bg_marks=[], kicker="3 AIが直したいとき", headline="出せるのは案まで",
         narration="AIにも、行を直す案を出してもらえます。表に入るのは、人が、反映する、を押したときだけです。",
         reading="エーアイにも、行を直す案を、出してもらえます。表に入るのは、人が、反映する、を押したときだけです。",
         telops=["AIが出すのは【直す案】", "【人が押す】まで表は変わらない"]),
    dict(bg=f"{A}/s_fix.jpg", bg_marks=[], kicker="4 アプリに替える前に", headline="表の乱れを直す",
         narration="いまのExcelを読み込むと、年の無い日付や、同じ番号が出ます。直すところが0になってから、アプリになります。",
         reading="いまのエクセルを読み込むと、年の無い日付や、同じ番号が出ます。直すところが、ゼロになってから、アプリになります。",
         telops=["【年の無い日付】が見つかる", "【直すところ0】でアプリに"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 表アプリ", headline="2台で試してみる",
         narration="いまの表は、2人で同時に直すと、どうなりますか。続きは、エクスブリッジのブログで。",
         reading="いまの表は、ふたりで同時に直すと、どうなりますか。続きは、エクスブリッジのブログで。",
         telops=["【2人で同時に】直すと？", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "Excelの同じ行を2人が直したら｜どちらの直しも消さない",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-excel-douji-henshuu-3tsu-hikaku-ai-an.html",
     "summary": "いま使っているExcelの表を読み込み、スマホで入力する社内アプリにする Kurage 表アプリの話。同じ行を2人が直したとき、違う欄なら両方を残し、同じ欄なら2人の値を並べて人が選ぶ。AIが出すのは直す案までで、人が反映するまで表は変わらない。画面は架空の会社の見本で、実際の会社の表では、まだ試していない。",
     "keywords": ["Excel", "同時編集", "上書き", "スマホ入力", "社内アプリ", "業務効率化", "AI", "MCP", "Claude Code", "Kurage 表アプリ", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
