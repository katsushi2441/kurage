#!/usr/bin/env python3
"""2026-12-28 非エンジニアのAI活用広場の紹介。中身は公開ページと記事に書いたことだけ。収入を約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261228_hiroba.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-28-hiroba"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hiroba-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AI活用", headline="何から始める？",
         narration="AIを仕事に使いたい。でも、エンジニアではないし、まわりに聞ける人もいない。そういう方のための広場を作りました。",
         reading="エーアイを仕事に使いたい。でも、エンジニアではないし、まわりに聞けるひともいない。そういうかたのための広場を作りました。",
         telops=["【エンジニアでない】方へ", "【AI活用広場】を作った"]),
    dict(bg=f"{A}/s_taishou.jpg", bg_marks=[], kicker="4つの入口", headline="自分の立場から入る",
         narration="入口は4つです。経営者の方。パソコンに詳しいだけで情シスになった方。AIの副業に興味がある方。在宅で仕事をしたい方。",
         reading="入口はよっつです。経営者のかた。パソコンに詳しいだけで、じょうシスになったかた。エーアイの副業に興味があるかた。在宅で仕事をしたいかた。",
         telops=["【経営者】と【ひとり情シス】", "【副業】と【在宅】"]),
    dict(bg=f"{A}/s_kei.jpg", bg_marks=[], kicker="最初の仕事", headline="仕事を先に選ぶ",
         narration="最初に決めるのは、ソフトの名前ではなく、任せる仕事です。毎週くり返していて、正解を人が見て分かる仕事から始めます。",
         reading="最初に決めるのは、ソフトの名前ではなく、任せる仕事です。毎週くり返していて、正解をひとが見てわかる仕事から始めます。",
         telops=["【毎週くり返す】仕事から", "【正解が見て分かる】仕事を"]),
    dict(bg=f"{A}/s_ans.jpg", bg_marks=[], kicker="AI活用相談", headline="AIがその場で答える",
         narration="いまの仕事を書くと、任せやすい作業を3つと、始め方を、AIがその場で答えます。書いた文は保存しません。",
         reading="いまの仕事を書くと、任せやすい作業をみっつと、始めかたを、エーアイがその場で答えます。書いた文は保存しません。",
         telops=["任せやすい【作業を3つ】", "書いた文は【保存しない】"]),
    dict(bg=f"{A}/s_mado.jpg", bg_marks=[], kicker="人に相談する", headline="LINEで話せる",
         narration="人と話したいときは、LINEのオープンチャットへ。見ているだけでも構いません。会社の中の話は、1対1の公式LINEで。",
         reading="ひとと話したいときは、ラインのオープンチャットへ。見ているだけでも構いません。会社の中の話は、いったいいちの公式ラインで。",
         telops=["気軽な話は【オープンチャット】", "会社の話は【公式LINE】"]),
    dict(bg=H3, bg_start=4, kicker="まとめ", headline="まず1つの仕事から",
         narration="まず、1つの仕事を、1人で試すところから。続きは、エックスダイレクト クラゲ ビジネスと、エクスブリッジのブログで。",
         reading="まず、ひとつの仕事を、ひとりで試すところから。続きは、エックスダイレクト クラゲ ビジネスと、エクスブリッジのブログで。",
         telops=["まず【1つの仕事】を【1人】で", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AI活用は何から始める？｜エンジニアでない人が相談できる広場を作りました",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-28-hi-engineer-ai-katsuyou-soudan-sekkei.html",
     "summary": "AIを仕事に使いたい、エンジニアでない方のための広場の紹介。経営者、ひとり情シス、副業、在宅の4つの入口と、最初に任せる仕事の選び方、AIがその場で答えるAI活用相談、LINEで話せる X-Direct Kurage Mind AI倶楽部を、1分ほどで話すショート。",
     "keywords": ["AI活用", "非エンジニア", "ひとり情シス", "経営者", "AI導入", "AI副業"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
