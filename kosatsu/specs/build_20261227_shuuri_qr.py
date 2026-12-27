#!/usr/bin/env python3
"""2026-12-27 電子書籍『修理会社が始めるQRからの修理受付とAIの一次回答』（シリーズ「AI時代に挑戦すべき新規事業」56冊目）の考察ショート。
1・6場面目は H3（夜の厨房で、機械のシールをスマホで読む人）、2〜4場面目は Kurage AI案内（架空の会社の見本・答えは本物の AI）、5場面目は Mind の本のページ（価格の欄は外した）。
故障の診断とは言わない。電話や故障が減るとは言わない。先に始めた会社の名前は出さない。価格は出さない。
画像は kannai-sales/kosatsu/caps_app.py と caps_book.py。H3 のプロンプトは kannai-sales/kosatsu/h3_shuuri_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-shuuri-qr-uketsuke-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shuuri-qr-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-27-qr-toriatsukai-setsumeisho-ai-shuuri-uketsuke-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="修理会社の新規事業", headline="夜中に機械が止まったら",
         narration="夜の厨房で、機械が止まりました。取扱説明書は見つからない。修理の会社の電話は、朝までつながらない。",
         reading="夜のちゅうぼうで、機械が、止まりました。とりあつかい説明書は、見つからない。修理の会社の電話は、朝まで、つながらない。",
         telops=["説明書は【見つからない】", "電話は【朝まで】つながらない"]),
    dict(bg=f"{A}/s_ans.jpg", bg_marks=[[56, 146, 1120, 110]], kicker="1 QRコードを読む", headline="説明書をもとに答える",
         narration="機械のシールをスマホで読んで、E1と出ました、と聞くと、給水の栓を確かめてください、と返ってきます。答えの下には、もとにした説明書の文も出ます。",
         reading="機械のシールを、スマホで読んで、イーいちと出ました、と聞くと、きゅうすいのせんを、確かめてください、と返ってきます。答えの下には、もとにした、説明書の文も、出ます。",
         telops=["夜でも、外国語でも【答える】", "【もとの文】も一緒に出る"]),
    dict(bg=f"{A}/s_stop.jpg", bg_marks=[[60, 150, 960, 60]], kicker="2 直し方は教えない", headline="危ないときは止める",
         narration="焦げくさい、と書かれたら、AIに聞く前に、使うのを止める案内を出します。分解のやり方は、説明書に書いてあっても、案内しません。",
         reading="こげくさい、と書かれたら、エーアイに聞く前に、使うのを止める、案内を出します。分解のやりかたは、説明書に書いてあっても、案内しません。",
         telops=["まず【使うのを止める】", "分解のやり方は【案内しない】"]),
    dict(bg=f"{A}/s_un.jpg", bg_marks=[[30, 20, 1000, 70]], kicker="3 分からないは、人へ", headline="答えられない質問が残る",
         narration="書いていないことは、分かりません、と答えて、電話と修理の受付へ。答えられなかった質問は一覧に残り、説明を足す材料になります。",
         reading="書いていないことは、分かりません、と答えて、電話と、修理の受付へ。答えられなかった質問は、一覧に残り、説明を足す、材料になります。",
         telops=["だめなら【そのまま修理を頼む】", "残った質問が【次の説明】に"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[304, 2, 432, 162]], kicker="4 本にまとめた", headline="資金とエンジニアの壁",
         narration="大きな会社は、もう始めています。中小の修理会社に足りなかったのは、開発の資金とエンジニア。そこを、土台のシステムとAIと、小嶋で補う進め方を、56冊目の本に書きました。",
         reading="大きな会社は、もう始めています。中小の修理会社に、足りなかったのは、開発の資金と、エンジニア。そこを、土台のシステムと、エーアイと、こじまで、補う進めかたを、ごじゅうろくさつめの本に、書きました。",
         telops=["【事業計画】と【導入手順】", "シリーズ【56冊目】"]),
    dict(bg=H3, bg_start=4, kicker="修理会社の新規事業", headline="機械の横に、1枚のシール",
         narration="いちばんよく電話の来る機械は、どれでしょうか。まず1台から。続きは、エクスブリッジのブログで。",
         reading="いちばんよく、電話の来る機械は、どれでしょうか。まず、いちだいから。続きは、エクスブリッジのブログで。",
         telops=["まず【1台】から", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "機械のQRコードを読むと、取扱説明書をもとにAIが答える｜修理会社が始めるQRからの修理受付とAIの一次回答",
    "blog_url": BLOG,
    "summary": "機械に貼ったQRコードをスマホで読むと、登録した取扱説明書をもとに AI が答え、書いていないことは「分かりません」と答えて、電話と修理の受付へ渡す。焦げくさい・煙が出たなどの言葉には、AI に聞く前に使うのを止める案内を出し、分解のやり方は案内しない。故障の診断はしない。AI の答えはまちがえることがあるので、もとの文を一緒に出す。電子書籍『修理会社が始めるQRからの修理受付とAIの一次回答』（シリーズ「AI時代に挑戦すべき新規事業」56冊目）は、中小の修理会社に足りなかった開発の資金とエンジニアを、土台のシステム Kurage AI案内と AI と小嶋で補う進め方を、事業計画と導入手順でまとめた。QRコードは株式会社デンソーウェーブの登録商標です。",
    "keywords": ["修理会社 新規事業", "QRコード 修理受付", "取扱説明書 AI", "AIチャットボット", "一次対応", "保守サービス", "多言語", "厨房機器", "新規事業", "Kurage AI案内", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes), H3)
