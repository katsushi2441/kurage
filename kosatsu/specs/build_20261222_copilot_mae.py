#!/usr/bin/env python3
"""2026-12-22 電子書籍『Copilot を入れる前に読む本』の驚きショート（記事: vibeblog の copilot-hitsuyou-ka… と X-Direct ブログ copilot-donyu-mae-ni-yomu-hon-5tsu-no-toi）。
1・6場面目は H3（朝の事務所で、光が流れて書類がひとりでに積み上がる。文字もロゴも写さない）、2〜5場面目は記事の箇条書き。
切り出しは assets/2026-12-22-copilot-mae/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_copilot_mae.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-copilot-mae"
A = f"kurage/kosatsu/assets/{SLUG}"
# H3 の元（h3-kosatsu-copilotmae-8s.mp4）には他社のロゴと壁紙に似た画面が写り込んだので、写らない上半分・後半だけを切り出してゆっくりにしたものを使う
# ffmpeg -ss 4.7 -t 3.3 -i …8s.mp4 -vf "crop=432:756:250:0,scale=768:1344:flags=lanczos,setpts=2.4*PTS,minterpolate=fps=24:mi_mode=mci" …crop.mp4
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-copilotmae-crop.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-copilot-hitsuyou-ka-yuuisei-gyomu-jidouka.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="Officeを開かない",
         narration="Copilot の強みは、AI で業務を自動化すると、薄れていきます。なぜでしょうか。",
         reading="コパイロットの強みは、エーアイで業務を自動化すると、薄れていきます。なぜでしょうか。",
         telops=["【Copilot】の強みが薄れる？", "業務を【自動化】すると"]),
    dict(bg=f"{A}/s_tsuyomi.jpg", bg_marks=[[0, 4, 966, 60]], kicker="1 強みは4つ", headline="もう会社にある",
         narration="Copilot の強みは、性能ではありません。もう会社に入っていて、社内のメールやファイルに、最初から届くことです。",
         reading="コパイロットの強みは、性能ではありません。もう会社に入っていて、社内のメールやファイルに、最初から届くことです。",
         telops=["強みは【性能ではない】", "【もう会社に入っている】こと"]),
    dict(bg=f"{A}/s_zentei.jpg", bg_marks=[[0, 104, 560, 28]], kicker="2 強みの前提", headline="人が開く間だけ",
         narration="ただ、その強みは、人が Word や Excel を開いて作業することが前提です。画面の中のボタンは、人が開いている間しか使われません。",
         reading="ただ、その強みは、人がワードやエクセルを開いて、作業することが前提です。画面の中のボタンは、人が開いている間しか、使われません。",
         telops=["前提は【人が Office を開く】こと", "ボタンは【開いている間だけ】"]),
    dict(bg=f"{A}/s_toi.jpg", bg_marks=[[0, 4, 470, 34]], kicker="3 入れる前に", headline="5つの問い",
         narration="入れる前に確かめたいのは、今の仕事を速くしたいのか、仕事そのものを無くしたいのか、です。",
         reading="入れる前に確かめたいのは、今の仕事を速くしたいのか、仕事そのものを無くしたいのか、です。",
         telops=["【速くしたい】のか", "【無くしたい】のか"]),
    dict(bg=f"{A}/s_hantei.jpg", bg_marks=[[0, 62, 644, 66]], kicker="4 判定は3つ", headline="急がなくてよい会社",
         narration="業務のデータが、基幹システムや Excel の台帳にある会社は、急がなくてかまいません。先に、データの置き場所を整えます。",
         reading="業務のデータが、基幹システムや、エクセルの台帳にある会社は、急がなくてかまいません。先に、データの置き場所を整えます。",
         telops=["データが【Excel の台帳】にある会社", "【急がなくてよい】"]),
    dict(bg=H3, bg_start=3, kicker="Copilot を入れる前に", headline="向かう先を決める",
         narration="AI が業務を進めれば、人は Office を開かなくなります。続きは、エクスブリッジのブログで。",
         reading="エーアイが業務を進めれば、人はオフィスを開かなくなります。続きは、エクスブリッジのブログで。",
         telops=["人は【Office を開かなくなる】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】Copilot の強みは、業務を自動化すると薄れる？｜人が Office を開かなくなる会社の話",
    "blog_url": BLOG,
    "summary": "Microsoft 365 Copilot の強みは、性能ではなく、もう会社に入っていること。ただ、その強みは人が Word や Excel を開いて作業することが前提で、AI で業務そのものを自動化すると、強みを受け取る場面が減っていく。入れる前に確かめたいのは、今の仕事を速くしたいのか、仕事そのものを無くしたいのか。電子書籍『Copilot を入れる前に読む本』の中身を1分で紹介するショート。",
    "keywords": ["Copilot 必要か", "Copilot 導入", "Microsoft 365 Copilot", "業務自動化", "脱Excel"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
