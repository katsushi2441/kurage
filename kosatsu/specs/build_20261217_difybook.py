#!/usr/bin/env python3
"""2026-12-17 電子書籍『Dify 入門』の驚きショート（記事: Dify で社内規程に答えるチャットボットを作る）。
1・6場面目は H3（本と規程の綴じから光の糸がノートPCへ流れ、社員がうなずく）、2〜5場面目は本の図と記事の切り抜き・本のページ（価格の欄は外す）。
数字・答えは kbook-kits/books/dify/manuscript/05_nihongo_knowledge.md のものだけ。画像は kurage/kosatsu/shot_full_20261217.py → crop_20261217.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_difybook.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-difybook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-difybook-v2-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-dify-chatbot-shanai-kitei-api.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの社内AI", headline="規程に無いことは断る",
         narration="経費は出るのか、何日休めるのか。社内規程に日本語で答えるAIを、Difyと社内のサーバーで作りました。規程に無いことは、作らずに断ります。",
         reading="経費は出るのか、何日休めるのか。社内規程に、日本語で答えるエーアイを、ディファイと、社内のサーバーで作りました。規程に無いことは、作らずに断ります。",
         telops=["社内規程に【日本語で答える】", "無いことは【作らずに断る】"]),
    dict(bg=f"{A}/s_chat.jpg", bg_marks=[], kicker="1 規程どおりに答える", headline="タクシー代も規程どおり",
         narration="終電を逃したときのタクシー代は請求できるか。AIは経費精算規程の第5条のとおり、領収書と利用理由を添えれば請求できると答えました。",
         reading="終電を逃したときの、タクシー代は請求できるか。エーアイは、経費精算規程の、第5条のとおり、領収書と利用理由を添えれば、請求できると答えました。",
         telops=["経費精算規程の【第5条どおり】", "答えの下に【根拠の規程】"]),
    dict(bg=f"{A}/s_prompt.jpg", bg_marks=[], kicker="2 決め手は一文", headline="答え方を一文で決める",
         narration="決め手は、プロンプトに入れた一文です。規程に無いことは、規程に書かれていません、総務課に確認してください、と答えさせます。",
         reading="決め手は、プロンプトに入れた、一文です。規程に無いことは、規程に書かれていません、総務課に確認してください、と答えさせます。",
         telops=["プロンプトに【一文だけ】", "推し量らず【聞く先を答える】"]),
    dict(bg=f"{A}/s_answers.jpg", bg_marks=[], kicker="3 無い質問は断る", headline="積立金は書かれていない",
         narration="社員旅行の積立金はいくらか、という規程に答えの無い質問には、規程に書かれていません、と答えました。それらしい作り話はしません。",
         reading="社員旅行の積立金はいくらか、という、規程に答えの無い質問には、規程に書かれていません、と答えました。それらしい作り話は、しません。",
         telops=["答えの無い質問は【断った】", "それらしい【作り話をしない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を1冊に", headline="AIが読める入門書",
         narration="Difyの導入から、社内のモデルのつなぎ方、日本語の検索の当たりの数え方、APIまで。AIが読める本にしたので、AIと一緒に作れます。",
         reading="ディファイの導入から、社内のモデルのつなぎ方、日本語の検索の当たりの数え方、エーピーアイまで。エーアイが読める本にしたので、エーアイと一緒に作れます。",
         telops=["【Dify 入門】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="Dify 入門", headline="社内規程にAIが答える",
         narration="社内の情報を外に出さずに、規程に答えるAIを自社で。Dify入門。続きは、エクスブリッジのブログで。",
         reading="社内の情報を外に出さずに、規程に答えるエーアイを、自社で。ディファイ入門。続きは、エクスブリッジのブログで。",
         telops=["【社内の情報】を外に出さない", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】規程に無いことは断る社内AI｜Dify 入門",
    "blog_url": BLOG,
    "summary": "就業規則や経費精算規程に日本語で答える社内のチャットボットを、Dify 1.21.0 と社内の Ollama（gemma4）で作った。プロンプトの一文で、規程に無い質問には「規程に書かれていません。総務課に確認してください」と答えさせる。タクシー代は経費精算規程の第5条どおりに答え、社員旅行の積立金は断った。電子書籍『Dify 入門』を1分で紹介するショート。",
    "keywords": ["Dify", "Dify チャットボット", "社内規程", "社内 チャットボット", "ローカルLLM", "gemma4", "Dify 入門", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
