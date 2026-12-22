#!/usr/bin/env python3
"""2026-12-22 電子書籍『AI自動収益化は、どこまでできるのか』の驚きショート。
収益を約束しない・「完全自動で稼げる」と言わない・当社が試したと言わない・価格を言わない（kbook-ai-jidou-shuueki/STYLE.md）。
1・6場面目は H3（夜の机で AI の下書きを読み、投稿の前でためらう人）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_ai_jidou_shuueki.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-ai-jidou-shuueki"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aijidou-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="AI に記事を書かせて", headline="AI自動収益化",
         narration="AI に記事を書かせて、自動で収益化。その仕事を作業に分けて、どこまで AI に任せられるかを確かめました。",
         reading="エーアイに記事を書かせて、自動で収益化。その仕事を作業に分けて、どこまでエーアイに任せられるかを確かめました。",
         telops=["【AI自動収益化】", "どこまで【AI に任せられる】？"]),
    dict(bg=f"{A}/s_sagyou.jpg", bg_marks=[], kicker="紹介の仕事", headline="10の作業に分ける",
         narration="条件を読む、価格を読む、紹介リンクを貼る、成約を確かめる。正しく読む作業は、AI の方が人より確実です。",
         reading="条件を読む、価格を読む、紹介リンクを貼る、成約を確かめる。正しく読む作業は、エーアイの方が、人より確実です。",
         telops=["【10の作業】に分ける", "読む作業は【AI が確実】"]),
    dict(bg=f"{A}/s_sutema.jpg", bg_marks=[[20, 497, 900, 50]], kicker="ステマ規制", headline="冒頭に #PR",
         narration="2023年10月から、ステルスマーケティングは景品表示法で規制されています。紹介の記事は、冒頭に PR と、何の広告かを書きます。",
         reading="にせんにじゅうさんねん、じゅうがつから、ステルスマーケティングは、景品表示法で規制されています。紹介の記事は、冒頭にピーアールと、何の広告かを書きます。",
         telops=["【ステマ規制】は2023年10月から", "冒頭に【#PR】"]),
    dict(bg=f"{A}/s_note.jpg", bg_marks=[[20, 345, 1040, 90]], kicker="note の規約", headline="機械では読めなかった",
         narration="note の規約のページは、機械で読もうとすると、確認の画面で止まりました。投稿まで機械に任せるのは、慎重に考えるべきことです。",
         reading="ノートの規約のページは、機械で読もうとすると、確認の画面で止まりました。投稿まで機械に任せるのは、慎重に考えるべきことです。",
         telops=["規約のページは【機械で読めない】", "投稿の自動化は【慎重に】"]),
    dict(bg=f"{A}/s_toukou.jpg", bg_marks=[[20, 130, 1040, 45]], kicker="だから", headline="投稿は人が押す",
         narration="下書きと、価格の読み直しまでは AI。何を紹介するか選ぶこと、投稿すること、広告の表示の責任は、人に残ります。",
         reading="下書きと、価格の読み直しまではエーアイ。何を紹介するか選ぶこと、投稿すること、広告の表示の責任は、人に残ります。",
         telops=["下書きまでは【AI】", "投稿と責任は【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI自動収益化は、どこまでできるのか", headline="買うのは読んだ人",
         narration="売れるかどうかを決めるのは、読んだ人です。収益の約束はしない手順の本にしました。続きは、エクスブリッジのブログで。",
         reading="売れるかどうかを決めるのは、読んだ人です。収益の約束はしない、手順の本にしました。続きは、エクスブリッジのブログで。",
         telops=["【AI自動収益化は、どこまでできるのか】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AI自動収益化でも、投稿のボタンは人が押す｜AI自動収益化は、どこまでできるのか",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-ai-jidou-shuueki-doko-made-note-pr-sutema.html",
    "summary": "AI に記事を書かせて自動で収益化する、という紹介の仕事を10の作業に分けると、条件・価格・紹介リンク・成約を読む作業は AI の方が確実だった。けれども、2023年10月からのステマ規制で紹介の記事には冒頭に #PR が要り、note の規約のページは機械では読めなかった。下書きと価格の読み直しまでは AI、何を紹介するか選ぶこと・投稿・広告の表示の責任は人に残る。収益の約束をしない手順の電子書籍『AI自動収益化は、どこまでできるのか』を1分で紹介するショート。",
    "keywords": ["AI自動収益化", "アフィリエイト", "note", "ステマ規制", "#PR", "MCP", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
