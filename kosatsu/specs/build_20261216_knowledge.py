#!/usr/bin/env python3
"""2026-12-16 電子書籍『AI駆動ナレッジ検索の始め方』（Fess＋bge-m3＋Kurage Light ChatBot）の驚きショート。
1・6場面目は H3（資料の棚のバインダーが光り、光の糸がノートPCへ流れる）、
2〜5場面目は Light ChatBot の問答（MP-250・グリストラップ。金額の行は外す）、実測の数字のカード、Mind の本のページ。
数字は kbook-knowledge-search/outputs/MEASURE.md のものだけ。画面の撮り方は kbook-knowledge-search/kosatsu/caps.py・crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_knowledge.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-knowledge"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-knowledge-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-16-shanai-bunsho-ai-kensaku-fess-bge-m3.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの社内検索", headline="過去の見積をAIに聞く",
         narration="あの資料に書いてあったはず。前に似た工事をいくらで見積もったか。記憶と手作業で探していたものを、AIに聞けば出典つきで答える仕組みにしました。",
         reading="あの資料に書いてあったはず。前に似た工事を、いくらで見積もったか。記憶と手作業で探していたものを、エーアイに聞けば、出典つきで答える仕組みにしました。",
         telops=["記憶と手作業で【探していた】", "AIに聞けば【出典つき】で"]),
    dict(bg=f"{A}/s_mp250.jpg", bg_marks=[], kicker="1 型番で聞く", headline="見積番号つきで答える",
         narration="MP-250のポンプの交換を、前にいくらで見積もったかと聞くと、AIが社内の資料を探して、見積番号を添えて答えます。",
         reading="エムピー、にひゃくごじゅうのポンプの交換を、前にいくらで見積もったかと聞くと、エーアイが社内の資料を探して、見積番号を添えて答えます。",
         telops=["AIが【社内の資料】を探す", "答えに【見積番号】を添える"]),
    dict(bg=f"{A}/s_grease.jpg", bg_marks=[], kicker="2 言い換えでも当たる", headline="言葉が違っても見つかる",
         narration="厨房の油を溜める設備、と聞いても、資料の言葉はグリストラップ。聞く言葉と資料の言葉が違っても、意味で探す検索を混ぜているので見つかります。",
         reading="ちゅうぼうの油を溜める設備、と聞いても、資料の言葉は、グリストラップ。聞く言葉と、資料の言葉が違っても、意味で探す検索を混ぜているので、見つかります。",
         telops=["資料の言葉は【グリストラップ】", "【意味で探す】から見つかる"]),
    dict(bg=f"{A}/s_mix.jpg", bg_marks=[], kicker="3 2つの検索を混ぜる", headline="24問すべてで上位5件",
         narration="言葉で探すFessだけでは14から15問、意味で探すbge-m3だけでは23問。2つの順位を混ぜると、24問すべてで正しい資料が上位5件に入りました。",
         reading="言葉で探す、フェスだけでは、じゅうよんから、じゅうごもん。意味で探す、ビージーイー、エムスリーだけでは、にじゅうさんもん。2つの順位を混ぜると、にじゅうよんもん、すべてで、正しい資料が、上位5件に入りました。",
         telops=["混ぜると【24問すべて】", "言葉と意味の【得意を合わせる】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を1冊に", headline="作り方を1冊の本に",
         narration="Fessとbge-m3を社内のサーバーに立て、Kurage Light ChatBotからつなぎ、過去の見積から見積のたたき台を作るまで。作り方を1冊の本にしました。",
         reading="フェスと、ビージーイー、エムスリーを、社内のサーバーに立て、クラゲ、ライト、チャットボットからつなぎ、過去の見積から、見積のたたき台を作るまで。作り方を、いっさつの本にしました。",
         telops=["【社内のサーバー】に立てる", "【見積のたたき台】まで"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動ナレッジ検索", headline="探すから、聞くへ",
         narration="資料を探すのではなく、AIに聞く。数字は資料のものだけで、決めるのは人。AI駆動ナレッジ検索の始め方。続きは、エクスブリッジのブログで。",
         reading="資料を探すのではなく、エーアイに聞く。数字は資料のものだけで、決めるのは人。エーアイくどう、ナレッジ検索の、はじめかた。続きは、エクスブリッジのブログで。",
         telops=["【AI駆動ナレッジ検索の始め方】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】過去の見積をAIに聞ける社内検索｜AI駆動ナレッジ検索の始め方",
    "blog_url": BLOG,
    "summary": "社内の技術資料と過去の見積を、AI に聞けば見積番号などの出典つきで答える仕組み。言葉で探す全文検索 Fess と意味で探す bge-m3 の順位を混ぜると、24問すべてで正しい資料が上位5件に入った（Fess だけ 14〜15問・bge-m3 だけ 23問）。Kurage Light ChatBot からつなぎ、見積のたたき台まで作る。電子書籍『AI駆動ナレッジ検索の始め方』を1分で紹介するショート。",
    "keywords": ["AI駆動ナレッジ検索", "社内文書 AI 検索", "Fess", "bge-m3", "全文検索", "見積", "Kurage Light ChatBot", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
