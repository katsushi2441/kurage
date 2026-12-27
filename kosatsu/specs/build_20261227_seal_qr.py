#!/usr/bin/env python3
"""2026-12-27 電子書籍『シール印刷会社が始めるQRを読むとAIが答える商品ラベル』（シリーズ「AI時代に挑戦すべき新規事業」59冊目）の考察ショート。
1・6場面目は H3（ラベルの印刷の作業場）、2〜4場面目は Kurage AI案内（架空の会社の見本・答えは本物の AI）、5場面目は Mind の本のページ（価格の欄は外した）。
AI のページが食品表示の代わりになるとは言わない。体に合うかを答えるとは言わない。先に始めた会社の名前は出さない。価格は出さない。
画像は kannai-sales/kosatsu/caps_app.py と caps_book.py。H3 のプロンプトは kannai-sales/kosatsu/h3_seal_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-seal-qr-ai-label-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-seal-qr-ai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-27-shouhin-label-qr-ai-tagengo-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="シール印刷会社の新規事業", headline="ラベルに入らない話",
         narration="商品のラベルは、狭い。いれ方も、英語も、作り手の話も、入りきらずに、消えていきます。",
         reading="商品のラベルは、狭い。いれかたも、英語も、つくりての話も、はいりきらずに、消えていきます。",
         telops=["ラベルは【狭い】", "入らない話は【消えていく】"]),
    dict(bg=f"{A}/s_ans.jpg", bg_marks=[[50, 146, 1046, 110]], kicker="1 QRコードを読む", headline="商品のことに答える",
         narration="ラベルのQRコードをスマホで読んで、アイスにできますか、と聞く。登録した説明をもとに、AIが答えます。答えの下には、もとの文も出ます。",
         reading="ラベルのキューアールコードを、スマホで読んで、アイスにできますか、と聞く。登録した説明をもとに、エーアイが答えます。答えの下には、もとの文も、出ます。",
         telops=["買った人の質問に【答える】", "【もとの文】も一緒に出る"]),
    dict(bg=f"{A}/s_zh.jpg", bg_marks=[[50, 146, 1046, 110]], kicker="2 日本語の説明1つで", headline="外国語の質問にも",
         narration="登録するのは、日本語の説明だけ。英語、中国語、韓国語で聞かれたら、その言葉で返します。",
         reading="登録するのは、日本語の説明だけ。英語、中国語、韓国語で聞かれたら、その言葉で、返します。",
         telops=["登録は【日本語だけ】", "【聞かれた言葉】で返す"]),
    dict(bg=f"{A}/s_un.jpg", bg_marks=[[50, 154, 1046, 112]], kicker="3 答えないことを決める", headline="体のことは人の窓口へ",
         narration="アレルギーがあるけれど食べられるか。体のことは、AIに判断させず、メーカーの窓口へ。原材料の表示も、いままでどおり、ラベルに刷ります。",
         reading="アレルギーがあるけれど、食べられるか。体のことは、エーアイに判断させず、メーカーの窓口へ。原材料の表示も、いままでどおり、ラベルに、すります。",
         telops=["体のことは【窓口へ】", "決まった表示は【ラベルに刷る】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[304, 2, 432, 162]], kicker="4 本にまとめた", headline="資金とエンジニアの壁",
         narration="この仕組みは、もうラベルの見本市で発表されています。小さなシール印刷会社に足りなかったのは、開発の資金とエンジニア。そこを、土台のシステムとAIと、小嶋で補う進め方を、59冊目の本に書きました。",
         reading="この仕組みは、もう、ラベルの見本市で、発表されています。小さなシール印刷会社に、足りなかったのは、開発の資金と、エンジニア。そこを、土台のシステムと、エーアイと、こじまで、補う進めかたを、ごじゅうきゅうさつめの本に、書きました。",
         telops=["【事業計画】と【導入手順】", "シリーズ【59冊目】"]),
    dict(bg=H3, bg_start=4, kicker="シール印刷会社の新規事業", headline="ラベルの隅の、25mm",
         narration="いちばん話の長い社長の商品は、どれでしょうか。まず1つから。続きは、エクスブリッジのブログで。",
         reading="いちばん、話の長い社長の商品は、どれでしょうか。まず、ひとつから。続きは、エクスブリッジのブログで。",
         telops=["まず【商品1つ】から", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "商品ラベルのQRコードを読むと、AIが4つの言葉で答える｜シール印刷会社が始めるQRを読むとAIが答える商品ラベル",
    "blog_url": BLOG,
    "summary": "商品ラベルのQRコードをスマホで読むと、登録した日本語の説明をもとに AI が日本語・英語・中国語（簡体字）・韓国語で答え、書いていないことは「分かりません」と答えて、メーカーの窓口を案内する。体に合うかどうかは答えさせず、体の具合の言葉には、AI に聞く前に、使うのを止める案内を出す。AI のページは食品表示の代わりにはならず、決まった表示はラベルに刷る。AI の答えはまちがえることがあるので、もとの文を一緒に出す。電子書籍『シール印刷会社が始めるQRを読むとAIが答える商品ラベル』（シリーズ「AI時代に挑戦すべき新規事業」59冊目）は、小さなシール印刷会社に足りなかった開発の資金とエンジニアを、土台のシステム Kurage AI案内と AI と小嶋で補う進め方を、事業計画と導入手順でまとめた。QRコードは株式会社デンソーウェーブの登録商標です。",
    "keywords": ["シール印刷 新規事業", "商品ラベル QRコード", "ラベル印刷", "AIチャットボット", "多言語", "食品表示", "印刷会社 AI", "新規事業", "Kurage AI案内", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes), H3)
