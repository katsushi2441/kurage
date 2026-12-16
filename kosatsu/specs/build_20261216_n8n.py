#!/usr/bin/env python3
"""2026-12-16 n8n 日本語導入キットの記事（vibeblog 2026-12-15）の驚きショート。
1・6場面目は H3（町工場の事務所で自動で仕分けられるメッセージを見る人）、2〜5場面目は記事の画面。価格は入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_n8n.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-n8n"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-n8n-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの移し替え", headline="パスワードが戻らない",
         narration="業務の自動化をつないで作るn8n。別のサーバーに移そうと書き出したら、パスワードなどの認証情報が、ひとつも戻りませんでした。",
         reading="業務の自動化を、つないで作る、エヌエイトエヌ。別のサーバーに移そうと、書き出したら、パスワードなどの認証情報が、ひとつも、戻りませんでした。",
         telops=["業務の自動化【n8n】", "認証情報が【戻らない】"]),
    dict(bg=f"{A}/backup.jpg", bg_marks=[], kicker="鍵は2段", headline="データベースの中の鍵",
         narration="認証情報を暗号化している鍵は、データベースの中にありました。設定ファイルの鍵を渡しても、普通の書き出しでは戻せません。",
         reading="認証情報を、暗号化している鍵は、データベースの中に、ありました。設定ファイルの鍵を渡しても、普通の書き出しでは、戻せません。",
         telops=["鍵は【データベースの中】", "普通の書き出しでは【戻せない】"]),
    dict(bg=f"{A}/gamen.jpg", bg_marks=[], kicker="画面は英語だけ", headline="1万2千項目を日本語に",
         narration="n8nの画面は英語だけ。社内の生成AIで1万2千を超える項目を訳し、日本語の画面で動かしました。",
         reading="エヌエイトエヌの画面は、英語だけ。社内の生成エーアイで、いちまんにせんを超える項目を訳し、日本語の画面で、動かしました。",
         telops=["画面は【英語だけ】", "【1万2千項目】を日本語に"]),
    dict(bg=f"{A}/furiwake.jpg", bg_marks=[], kicker="社内のAIで", headline="10件中10件",
         narration="社内の生成AIで問い合わせ10件を振り分けると、全部正解。既定の考えごとを止めると、1件9.8秒が1.7秒になりました。",
         reading="社内の生成エーアイで、問い合わせ10件を振り分けると、全部正解。既定の考えごとを止めると、1件、きゅうてんはち秒が、いってんなな秒に、なりました。",
         telops=["振り分けは【10件中10件】", "9.8秒が【1.7秒】に"]),
    dict(bg=f"{A}/sjis.jpg", bg_marks=[], kicker="日本ならではの罠", headline="Shift_JISが読めない",
         narration="もうひとつの罠は、基幹システムのShift_JISのCSV。読む操作に選択肢が無く、書き出しは指定してもUTF-8で出ました。",
         reading="もうひとつの罠は、基幹システムの、シフトジスの、シーエスブイ。読む操作に、選択肢が無く、書き出しは、指定しても、ユーティーエフエイトで、出ました。",
         telops=["【Shift_JIS】が読めない", "書き出しは【UTF-8】のまま"]),
    dict(bg=H3, bg_start=4, kicker="n8n 日本語導入キット", headline="社内のAIで自動化",
         narration="日本語の画面と社内のAIで、業務を自動化する。n8n日本語導入キット。続きは、エクスブリッジのブログで。",
         reading="日本語の画面と、社内のエーアイで、業務を自動化する。エヌエイトエヌ、日本語導入キット。続きは、エクスブリッジのブログで。",
         telops=["日本語の画面と【社内のAI】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】n8n を移したら認証情報が全部戻らなかった｜n8n を日本語で使う",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-15-n8n-nihongo-local-ai-dounyu-kit.html",
    "summary": "業務の自動化をつないで作る n8n を、日本語の画面と社内の生成AI（gemma4）で実測。別のサーバーへ移すと認証情報が戻らないのは、鍵がデータベースの中にあるから。問い合わせ10件の振り分けが全部正解、考えごとを止めて9.8秒が1.7秒、Shift_JIS の CSV の罠を1分で紹介するショート。",
    "keywords": ["n8n", "n8n 日本語", "業務自動化", "ローカルLLM", "gemma4", "Shift_JIS", "バックアップ"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
