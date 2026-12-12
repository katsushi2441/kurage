#!/usr/bin/env python3
"""2026-12-12 電子書籍『AIシステム基盤の作り方』第1章「人をむしばむ働き方」の紹介ショート。
1・5場面目は H3 の実写風（深夜のオフィスの技術者）、4場面目は H3（夜の病院の看護師）、多重下請けと人月は assets の html から作った図。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261212_hito_mushibamu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-12-hito-mushibamu"
A = f"kurage/kosatsu/assets/{SLUG}"
OFFICE = "kpvgen/outputs/h3_queue/h3-kosatsu-hito-mushibamu-office-8s.mp4"
BYOIN = "kpvgen/outputs/h3_queue/h3-kosatsu-hito-mushibamu-byoin-8s.mp4"

scenes = [
    dict(bg=OFFICE, bg_start=0, kicker="この社会の問題", headline="人をむしばむ働き方",
         narration="心も体もむしばむ働き方が、いまの社会にはあふれています。私は30年、システム開発の現場で見てきました。",
         reading="こころも、からだも、むしばむ働き方が、いまの社会には、あふれています。私は、さんじゅうねん、システム開発の現場で、見てきました。",
         telops=["心も体も【むしばむ働き方】", "【30年】現場で見てきた"]),
    dict(bg=f"{A}/shitauke.png", bg_marks=[], kicker="多重下請け", headline="遅れは現場で埋める",
         narration="遅れが出れば、いちばん下の現場に、人と時間を足して埋める。私はその現場で、パニック障害になりました。",
         reading="遅れが出れば、いちばん下の現場に、人と、時間を足して、埋める。私は、その現場で、パニック障害に、なりました。",
         telops=["遅れは【いちばん下の現場】で", "私は【パニック障害】に"]),
    dict(bg=f"{A}/ningetsu.png", bg_marks=[], kicker="人月の仕組み", headline="売上が減る仕組み",
         narration="人の数と月の数で売上が決まり、速く終えるほど売上が減る。雇う側に回っても、満足な給料は払えませんでした。",
         reading="ひとの数と、つきの数で、売上が決まり、はやく終えるほど、売上が減る。やとう側に回っても、満足な給料は、払えませんでした。",
         telops=["速く終えるほど【売上が減る】", "雇う側も【給料を上げられない】"]),
    dict(bg=BYOIN, bg_start=0, kicker="病院の現場", headline="激務が事故を生む",
         narration="父を医療事故で亡くし、看護助手として2年、夜の病院で働きました。事故は激務だから起きるのだと分かりました。",
         reading="ちちを、医療事故で亡くし、看護助手として、にねん、夜の病院で、働きました。事故は、激務だから、起きるのだと、分かりました。",
         telops=["夜の病院で【2年】働いた", "事故は【激務だから】起きる"]),
    dict(bg=OFFICE, bg_start=4, kicker="ITでは", headline="変えられなかった",
         narration="ITは仕事を速くしました。けれど、入れる人、確かめる人、つなぐ人は残り、仕事は形を変えて、人の手に残ったのです。",
         reading="アイティーは、仕事を速くしました。けれど、入れる人、確かめる人、つなぐ人は、残り、仕事は、形を変えて、人の手に、残ったのです。",
         telops=["仕事は【形を変えて】残った", "AIなら【変えられる】"]),
    dict(bg=f"{A}/cover.jpg", bg_marks=[], kicker="電子書籍 準備中", headline="人を労働から解放",
         narration="人を労働から解放するには、AIと、AIが働ける基盤がいる。電子書籍、AIシステム基盤の作り方、第1章です。",
         reading="ひとを、労働から解放するには、エーアイと、エーアイが働ける、きばんがいる。電子書籍、エーアイシステムきばんの作り方、だいいっしょうです。",
         telops=["人を【労働から解放】する", "電子書籍【準備中】"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【衝撃】速く終えるほど売上が減る？｜多重下請けと人月、夜の病院で見た「人をむしばむ働き方」",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-11-ai-system-kiban-ebook.html",
    "summary": "速く終えるほど売上が減る、人月と多重下請けの仕組み。遅れはいちばん下の現場で埋められ、雇う側に回っても満足な給料は払えない。父を医療事故で亡くし、看護助手として2年働いた夜の病院で見た、激務が事故を生む現場。ITでは変えられなかった働き方を、AIと、AIが働ける基盤で変える。電子書籍『AIシステム基盤の作り方』第1章「人をむしばむ働き方」を1分で紹介するショート。",
    "keywords": ["多重下請け", "人月", "働き方", "看護師 激務", "業務効率化", "AIシステム基盤", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
