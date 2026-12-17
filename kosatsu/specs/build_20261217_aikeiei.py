#!/usr/bin/env python3
"""2026-12-17 電子書籍（見出しは文字幅 880 以下に＝5字前後。縁の光が端に触れないように）『AI駆動経営の始め方』の驚きショート（記事: vibeblog 2026-12-17-ai-agent-kengen-yomu-shitagaki-kakutei）。
1・6場面目は H3（社長の机のまわりでクラゲの光が仕事をする）、2〜5場面目は Mind の本のページと Kurage AI Mail の公開デモ（価格の欄・宛先の行は外す）。
事実は kbook-ai-keiei/manuscript と kaimail・kplaybook のコードのものだけ。画像は kurage/kosatsu/shot_20261217_aikeiei.py → crop_20261217_aikeiei.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_aikeiei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-aikeiei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aikeiei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-ai-agent-kengen-yomu-shitagaki-kakutei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの会社", headline="仕事はAIへ",
         narration="名古屋のエクスブリッジでは、ネット通販から会計、メール対応まで、会社の仕事をAIが進めています。社長がするのは、決めることと確かめることです。",
         reading="名古屋のエクスブリッジでは、ネット通販から会計、メール対応まで、会社の仕事をエーアイが進めています。社長がするのは、決めることと確かめることです。",
         telops=["会社の仕事を【AIが進める】", "社長は【決めて確かめる】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="1 通販から総務まで", headline="6つの仕事",
         narration="ネット通販、財務会計、マーケティング、プロモーション、総務、メール対応。どのシステムで、AIが何をして、社長が何を決めるかを本にまとめました。",
         reading="ネット通販、財務会計、マーケティング、プロモーション、総務、メール対応。どのシステムで、エーアイが何をして、社長が何を決めるかを本にまとめました。",
         telops=["【6つの仕事】を AI に", "社長が【決めること】も"]),
    dict(bg=f"{A}/s_stop.jpg", bg_marks=[], kicker="2 手順書で進める", headline="確認を待つ",
         narration="AIは手順書を選んで、1行ずつ確かめて記録します。止まる行では、社長の確認を待ちます。",
         reading="エーアイは手順書を選んで、一行ずつ確かめて記録します。止まる行では、社長の確認を待ちます。",
         telops=["【1行ずつ】確かめて記録", "止まる行で【確認を待つ】"]),
    dict(bg=f"{A}/s_aikotoba.jpg", bg_marks=[], kicker="3 見せた文だけ送る", headline="合言葉つき",
         narration="メールは、下書きの全文と合言葉が出て、社長が送ってと言ったときだけ送られます。1字でも変われば、合言葉が合わずに送れません。",
         reading="メールは、下書きの全文と合言葉が出て、社長が、送って、と言ったときだけ送られます。一字でも変われば、合言葉が合わずに送れません。",
         telops=["下書きの【全文を見せる】", "1字違えば【送れない】"]),
    dict(bg=f"{A}/s_bookai.jpg", bg_marks=[], kicker="4 AIが読める本", headline="任せる順番",
         narration="この本をAIに読ませれば、自社のどの仕事から任せるか、どのシステムを入れるかを、AIと一緒に決められます。",
         reading="この本をエーアイに読ませれば、自社のどの仕事から任せるか、どのシステムを入れるかを、エーアイと一緒に決められます。",
         telops=["AIが【読める本】", "【AI駆動経営の始め方】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動経営", headline="確定は社長",
         narration="読むことと下書きはAIに。確定と外に出すものは社長が。続きは、エクスブリッジのブログで。",
         reading="読むことと下書きはエーアイに。確定と外に出すものは社長が。続きは、エクスブリッジのブログで。",
         telops=["下書きまで【AI】・確定は【社長】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】会社の仕事を全部AIに任せた会社｜AI駆動経営の始め方",
    "blog_url": BLOG,
    "summary": "名古屋の株式会社エクスブリッジは、ネット通販・財務会計・マーケティング・プロモーション・総務・メール対応の仕事を AI に任せている。AI に渡すのは読むことと下書きまでで、確定と外に出すものは社長が決める。AI は手順書を1行ずつ確かめて記録し、止まる行で確認を待つ。メールは下書きの全文と合言葉が出て、1字でも変われば送れない。電子書籍『AI駆動経営の始め方』を1分で紹介するショート。",
    "keywords": ["AIエージェント 権限", "AI 業務自動化 中小企業", "AI駆動経営", "手順書", "Kurage AI Mail", "Kurage AI 手順書", "AI駆動経営の始め方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
