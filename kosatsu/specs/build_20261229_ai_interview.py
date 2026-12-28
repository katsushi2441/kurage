#!/usr/bin/env python3
"""2026-12-29 『市場調査会社が始めるAIインタビュー調査』のショート（Kurage 考察ショート）。
画面は公開デモ（架空の調査）。人の回答では確かめていないことを場面3で言う。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_ai_interview.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-chousa-ai-interview-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kiku-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="アンケートの、その先", headline="「味がちょっと」の続き",
         narration="アンケートに、味がちょっと、と書いてある。もう一言聞ければ分かるのに、紙は聞き返せません。その一言を、AIが聞きます。",
         reading="アンケートに、味がちょっと、と書いてある。もう一言聞ければ分かるのに、紙は聞き返せません。そのひとことを、エーアイが聞きます。",
         telops=["紙は【聞き返せない】", "その一言を【AIが聞く】"]),
    dict(bg=f"{A}/s_ask.jpg", bg_marks=[], kicker="1 聞き返す", headline="もう一言、聞く",
         narration="味が濃くて、子どもに食べさせるのをためらう。そう答えた人に、どんな場面でそう感じたのかを聞き返します。順番と回数は、人が先に決めておきます。",
         reading="味が濃くて、子どもに食べさせるのをためらう。そう答えた人に、どんな場面でそう感じたのかを、聞き返します。順番と回数は、人が先に決めておきます。",
         telops=["【どんな場面で】と聞き返す", "回数は【人が決める】"]),
    dict(bg=f"{A}/s_consent.jpg", bg_marks=[], kicker="2 約束を先に", headline="聞くのは、AIです",
         narration="はじめに、質問するのがAIであること、見る人、消し方を伝えます。同意するまで何も保存しません。送ったあとも、本人が自分で消せます。",
         reading="はじめに、質問するのがエーアイであること、見る人、消しかたを伝えます。同意するまで、何も保存しません。送ったあとも、本人が自分で消せます。",
         telops=["【同意の前】は何も保存しない", "あとから【本人が消せる】"]),
    dict(bg=f"{A}/s_matome.jpg", bg_marks=[], kicker="3 人が読む", headline="元の発言に、戻れる",
         narration="話題に分けたあとも、番号を押せば、その人の発言に戻れます。試したのは、AIが作った架空の回答だけ。人の回答では、まだ確かめていません。",
         reading="話題に分けたあとも、番号を押せば、その人の発言に戻れます。試したのは、エーアイが作った架空の回答だけ。人の回答では、まだ確かめていません。",
         telops=["番号から【元の発言】へ", "【人の回答では未確認】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 本にまとめた", headline="市場調査会社の新規事業",
         narration="誘わない聞き方と、答えの読み方を知っている、市場調査の会社だからできる仕事です。まず社内の20人から始める計画を、本にまとめました。シリーズの80冊目です。",
         reading="誘わない聞きかたと、答えの読みかたを知っている、市場調査の会社だからできる仕事です。まず社内のにじゅうにんから始める計画を、本にまとめました。シリーズの、はちじゅっさつめです。",
         telops=["まず【社内の20人】から", "シリーズ【80冊目】"]),
    dict(bg=H3, bg_start=4, kicker="市場調査会社の新規事業", headline="AIインタビュー調査",
         narration="AIが聞き、人が読む。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="エーアイが聞き、人が読む。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["AIが聞き、【人が読む】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIインタビュー調査を自社のサーバーで｜市場調査会社が始めるAIインタビュー調査",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-ai-interview-kikikaeshi-sekkei.html",
     "summary": "アンケートの自由記述に、もう一言だけ聞き返す。AI が文字で質問し、答えに合わせて聞き返すインタビュー調査の話。設問と聞き返す回数は人が決め、同意の前には何も保存せず、本人があとから消せる。話題に分けたあとも元の発言に戻れる。システムを試したのは AI が作った架空の回答だけで、人の回答では確かめていない。電子書籍『市場調査会社が始めるAIインタビュー調査』（シリーズ「AI時代に挑戦すべき新規事業」80冊目）は、社内の20人から始める事業計画と Kurage AIインタビュー の導入手順をまとめた。",
     "keywords": ["AIインタビュー", "定性調査", "市場調査", "マーケティングリサーチ", "デプスインタビュー", "アンケート", "自由記述", "新規事業", "Kurage AIインタビュー", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
