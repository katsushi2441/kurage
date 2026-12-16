#!/usr/bin/env python3
"""2026-12-16 Dify 日本語導入キットの記事（vibeblog 2026-12-15）の驚きショート。
1・6場面目は H3（社内のサーバーの前で規程の綴じを持つ人）、2〜5場面目は記事の画面。価格は入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_dify.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-dify"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-dify-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの当たり", headline="選び方で当たりが倍",
         narration="社内の規程にAIが答えるしくみを、Difyと社内の生成AIで作りました。驚いたのは、文書を探すモデルの選び方ひとつで、当たりが倍違ったことです。",
         reading="社内の規程に、エーアイが答えるしくみを、ディファイと、社内の生成エーアイで作りました。驚いたのは、文書を探すモデルの選び方ひとつで、当たりが、倍違ったことです。",
         telops=["社内の規程に【AIが答える】", "当たりが【倍違った】"]),
    dict(bg=f"{A}/embed.jpg", bg_marks=[], kicker="埋め込みモデル", headline="10問中5問と10問",
         narration="言い換えた質問10問で比べると、定番の英語向けモデルは、正しい規程を1番目に引けたのが5問。多言語のbge-m3は10問全部でした。",
         reading="言い換えた質問、10問で比べると、定番の、英語向けモデルは、正しい規程を、1番目に引けたのが、5問。多言語の、ビージーイー、エムスリーは、10問全部でした。",
         telops=["英語向けは【10問中5問】", "多言語は【10問中10問】"]),
    dict(bg=f"{A}/think.jpg", bg_marks=[], kicker="既定のままだと", headline="答えが英語の考えごと",
         narration="gemma4を既定のままつなぐと、答えの大半が英語の考えごとでした。止めると、答えだけ約95字、1問8秒から12秒です。",
         reading="ジェンマフォーを、既定のままつなぐと、答えの大半が、英語の考えごとでした。止めると、答えだけ、やく、きゅうじゅうご字、1問、8秒から12秒です。",
         telops=["答えの大半が【英語の考えごと】", "止めると【答えだけ】"]),
    dict(bg=f"{A}/chat.jpg", bg_marks=[], kicker="規程に無いことは", headline="作り話をしない",
         narration="終電のタクシー代は、経費規程どおりに答えました。規程に無い質問には、作り話をせず、総務課に確認してくださいと答えます。",
         reading="終電の、タクシー代は、経費規程どおりに、答えました。規程に無い質問には、作り話をせず、総務課に、確認してください、と答えます。",
         telops=["【規程どおり】に答える", "無いことは【作り話をしない】"]),
    dict(bg=f"{A}/backup.jpg", bg_marks=[], kicker="バックアップの罠", headline="控えが4.8KB",
         narration="もうひとつの罠はバックアップ。普通にまとめると、ナレッジの索引が読めずに抜け落ち、控えはたった4.8キロバイトでした。",
         reading="もうひとつの罠は、バックアップ。普通にまとめると、ナレッジの索引が読めずに、抜け落ち、控えは、たった、よんてんはち、キロバイトでした。",
         telops=["ナレッジの索引が【抜け落ちる】", "控えは【4.8KB】"]),
    dict(bg=H3, bg_start=4, kicker="Dify 日本語導入キット", headline="社内のAIで社内文書に",
         narration="データを外に出さず、社内のAIで社内文書に答える。Dify日本語導入キット。続きは、エクスブリッジのブログで。",
         reading="データを外に出さず、社内のエーアイで、社内文書に答える。ディファイ、日本語導入キット。続きは、エクスブリッジのブログで。",
         telops=["データを【外に出さない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIの当たりがモデル選びで倍違った｜Dify をローカルLLMで使う",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-15-dify-local-llm-rag-nihongo-dounyu-kit.html",
    "summary": "Dify と社内の生成AI（Ollama の gemma4）で、社内規程に答えるしくみを作って実測。文書を探す埋め込みモデルを英語向けから多言語の bge-m3 に替えると、正しい規程を引けた数が10問中5問から10問に。gemma4 の考えごと、規程に無い質問への答え方、索引が抜け落ちるバックアップの罠を1分で紹介するショート。",
    "keywords": ["Dify", "ローカルLLM", "RAG", "Ollama", "gemma4", "bge-m3", "社内文書"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
