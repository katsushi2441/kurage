#!/usr/bin/env python3
"""2026-12-22 電子書籍『川邊健太郎と AI駆動型人間』の驚きショート。
本人の言葉と公式の発表で確かめたことだけ。推測しない・家族/住まい/健康を言わない・人物の写真やロゴを使わない
（kbook-kawabe-kentaro/STYLE.md）。情報漏えいの件は出さない。価格は言わない。
1・6場面目は H3（夜明けの机、2000年の携帯と今のスマホ、AI 同士をつなぐ光の糸。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_kawabe_kentaro.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-kawabe-kentaro"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kawabe-kentaro-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="本人の言葉と公式の発表で", headline="AI駆動型人間",
         narration="LINEヤフーの会長を退いた川邊健太郎氏は、その翌日、自分をAI駆動型人間にアップデートする、と宣言しました。",
         reading="ラインヤフーの会長を退いた、かわべけんたろう氏は、その翌日、自分を、エーアイ駆動型人間にアップデートする、と宣言しました。",
         telops=["【LINEヤフー】の会長を退いて", "【AI駆動型人間】へ"]),
    dict(bg=f"{A}/s_kotoba.jpg", bg_marks=[], kicker="6月20日の投稿", headline="指示待ちの天才",
         narration="川邊氏はAIを、究極の指示待ちの天才、と書きました。本気でこうしたいと決めれば、AIは驚くほど実行してくれる。決めるのは人間です。",
         reading="かわべ氏はエーアイを、究極の、指示待ちの天才、と書きました。本気で、こうしたいと決めれば、エーアイは驚くほど実行してくれる。決めるのは人間です。",
         telops=["究極の【指示待ちの天才】", "決めるのは【人間】"]),
    dict(bg=f"{A}/s_hantoshi.jpg", bg_marks=[], kicker="AIソロプレナー珍道中", headline="AI秘書に常識を",
         narration="日程調整やメールの返信は、AI秘書のチャピ.に任せました。優秀すぎて頼んでいないことまで指摘するので、社会常識を教えたそうです。",
         reading="日程調整や、メールの返信は、エーアイ秘書の、チャピに任せました。優秀すぎて、頼んでいないことまで指摘するので、社会常識を教えたそうです。",
         telops=["AI秘書【チャピ.】", "AIに【社会常識】を教える"]),
    dict(bg=f"{A}/s_atoa.jpg", bg_marks=[], kicker="12月20日 事業開始", headline="お客さんはAI",
         narration="最初の商品は、アラビア語の文章の中の英数字の向きを整えるAPIでした。売るのもAI、買うのもAI。AtoA無限商社です。",
         reading="最初の商品は、アラビア語の文章の中の、英数字の向きを整える、エーピーアイでした。売るのもエーアイ、買うのもエーアイ。エートゥーエー無限商社です。",
         telops=["最初のお客さんは【AI】", "【AtoA】無限商社"]),
    dict(bg=f"{A}/s_bunmyaku.jpg", bg_marks=[], kicker="会社でAIを使うなら", headline="文脈を渡す",
         narration="社内で使えない答えが返ってきたら、文脈を渡せているか確かめる。社内の言葉、過去の決定と理由、ダメだった案。最後の確認は人がやります。",
         reading="社内で使えない答えが返ってきたら、文脈を渡せているか確かめる。社内の言葉、過去の決定と理由、ダメだった案。最後の確認は、人がやります。",
         telops=["【文脈】を渡す", "最後の確認は【人】"]),
    dict(bg=H3, bg_start=4, kicker="川邊健太郎と AI駆動型人間", headline="電脳隊からAIへ",
         narration="1995年の電脳隊から30年。もう一度ゼロから始めた最初の半年を、1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="せんきゅうひゃくきゅうじゅうごねんの、でんのうたいから、さんじゅうねん。もう一度ゼロから始めた最初の半年を、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【1995年】の電脳隊から", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】最初のお客さんはAI｜川邊健太郎と AI駆動型人間",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-kawabe-kentaro-ai-kudougata-ningen-atoa.html",
    "summary": "LINEヤフーの会長を退いた川邊健太郎氏は、翌日の X で、自分を「AI駆動型人間」にアップデートすると宣言した。AI を「究極の指示待ちの天才」と書き、AI 秘書チャピ.に日程調整を任せ、AI が AI に売る「AtoA 無限商社」の第1号商品として多言語文字方向診断・制御API を売り出した。本人の言葉と公式の発表でたどった電子書籍『川邊健太郎と AI駆動型人間』を1分で紹介するショート。",
    "keywords": ["川邊健太郎", "AI駆動型人間", "AIソロプレナー", "AtoA", "x402", "LINEヤフー", "電脳隊", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
