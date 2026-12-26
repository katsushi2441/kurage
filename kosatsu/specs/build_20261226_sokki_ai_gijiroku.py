#!/usr/bin/env python3
"""2026-12-26 電子書籍『速記・文字起こし会社が始めるAI議事録サービス』（シリーズ「AI時代に挑戦すべき新規事業」37冊目）の驚きショート。
切り口は「AI は間違いをきれいな文に整える」。1・6場面目は H3（録音を聞き直す文字起こしの専門の人）、2場面目は当社が試した聞き違いの表、
3・4場面目は手元に置いた Kurage AI MOM の画面（架空の会話）、5場面目は Mind の本のページ（価格の欄は外した）。
正確さを約束しない。議事録を作るのは団体。価格は出さない。画像は kbook-…/kosatsu/caps.py → crop.py。
H3 のプロンプトは kaimom-sales/kosatsu/h3_sokkigijiroku_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-sokki-ai-gijiroku-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sokkigijiroku-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-sokki-ai-gijiroku-shinjigyou-naosu-koutei-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="きれいな文ほど危ない",
         narration="AIの議事録は、読みやすい文で出てきます。でも、読みやすいことと、合っていることは別です。変に見えない間違いが、混ざっています。",
         reading="エーアイの議事録は、読みやすい文で出てきます。でも、読みやすいことと、合っていることは、別です。変に見えない間違いが、混ざっています。",
         telops=["読みやすい≠【正しい】", "変に見えない【間違い】"]),
    dict(bg=f"{A}/s_card.jpg", bg_marks=[[590, 98, 252, 70]], kicker="1 まず聞き違える", headline="9月30日が消えた",
         narration="試しに、短い読み上げを文字にしました。9月30日は、9月3時末に。受注管理は、募集管理に。間違いは、日付と名前に出ていました。",
         reading="試しに、短い読み上げを、文字にしました。くがつさんじゅうにちは、くがつさんじまつに。受注管理は、募集管理に。間違いは、日付と名前に、出ていました。",
         telops=["間違いは【日付】と【名前】", "【受注】が【募集】に"]),
    dict(bg=f"{A}/s_m3.jpg", bg_marks=[[38, 420, 574, 84]], kicker="2 次に整えてしまう", headline="間違いが決定事項に",
         narration="怖いのは、次です。要点をまとめるAIが、おかしな言葉を、自然な文に直します。9月3時末は、9月末に。手がかりが消え、決定事項に並びました。",
         reading="怖いのは、次です。要点をまとめるエーアイが、おかしな言葉を、自然な文に直します。くがつさんじまつは、くがつまつに。手がかりが消え、決定事項に並びました。",
         telops=["おかしな言葉が【自然な文】に", "【手がかり】が消える"]),
    dict(bg=f"{A}/s_m5.jpg", bg_marks=[[268, 204, 230, 44]], kicker="3 聞き違いが無くても", headline="500円の意味が変わる",
         narration="500円の値上げを決めた会議です。下書きは、金額を500円とし、と書きました。駐車場代が500円に読めます。だから、人が録音に戻ります。",
         reading="ごひゃくえんの値上げを決めた会議です。下書きは、金額をごひゃくえんとし、と書きました。駐車場代が、ごひゃくえんに読めます。だから、人が、録音に戻ります。",
         telops=["値上げの【幅】のはずが…", "人が【録音に戻る】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 434, 172]], kicker="4 本にまとめた", headline="直す仕事を新事業に",
         narration="録音に戻って直し、確かな下書きを渡す。議事録を作って署名するのは、団体です。録音の同意と消去まで書いた、AI時代に挑戦すべき新規事業の、37冊目です。",
         reading="録音に戻って直し、確かな下書きを渡す。議事録を作って署名するのは、団体です。録音の同意と、消去まで書いた、エーアイ時代に挑戦すべき新規事業の、さんじゅうななさつめです。",
         telops=["作るのは【団体】", "シリーズ【37冊目】"]),
    dict(bg=H3, bg_start=4, kicker="速記・文字起こし会社の新規事業", headline="最後は人の耳で",
         narration="聞き直す習慣のある人の仕事は、AIの時代にこそ要ります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="聞き直す習慣のある人の仕事は、エーアイの時代にこそ、要ります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["聞き直す【習慣】が強み", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AI議事録は間違いをきれいな文に整える｜速記・文字起こし会社が始めるAI議事録サービス",
    "blog_url": BLOG,
    "summary": "AI の文字起こしは日付や名前を聞き違え、要点をまとめる AI がその間違いを自然な文に整えてしまう。録音に戻って聞き直す習慣のある速記・反訳・文字起こしの会社が、団体・組合・理事会のある法人のために、AI の下書きを直して渡すサービスを新しい事業として始められる。議事録を作って確定し署名するのは団体で、文字起こしの正確さを約束するものではない。土台は Kurage AI MOM。電子書籍『速記・文字起こし会社が始めるAI議事録サービス』（シリーズ「AI時代に挑戦すべき新規事業」37冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["AI議事録", "文字起こし", "理事会 議事録", "総会 議事録", "速記", "反訳", "Whisper", "新規事業", "Kurage AI MOM", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
