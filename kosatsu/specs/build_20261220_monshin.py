#!/usr/bin/env python3
"""2026-12-20 Kurage AI 問診カルテの驚きショート
（記事: vibeblog の ai-monshin-system-byomei-kakasenai・X-Direct ブログの seitai-shinkyu-karte-ai-monshin）。
1・6場面目は H3（朝の診療所の待合で、スマホから受付の小さなパソコンへ光が流れる）、
2〜3場面目はデモの下書き（A と P は空ける・食い違いは質問に）、4場面目は X-Direct ブログの節（名前を送らない）、5場面目は施術の記録。
事実はデモの実際の画面とプログラム（kmonshin.php）にあるものだけ。価格は書かない。画像は kmonshin-sales/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_monshin.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-monshin"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-monshin-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-ai-monshin-system-byomei-kakasenai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="AIに病名を書かせない",
         narration="スマホで答えた問診を、院内で動くAIがカルテの下書きにまとめます。なのに、そのAIには、病名も、治療の提案も、書かせません。",
         reading="スマホで答えた問診を、院内で動くエーアイが、カルテの下書きにまとめます。なのに、そのエーアイには、病名も、治療の提案も、書かせません。",
         telops=["スマホの問診を【カルテの下書き】に", "病名も治療も【書かせない】"]),
    dict(bg=f"{A}/s_soap.jpg", bg_marks=[[20, 165, 300, 100]], kicker="1 AとPは空けておく", headline="AとPは医師が書く",
         narration="AIが書くのは、患者さんの訴えをまとめたSの欄だけ。評価のAと計画のPには、システムが「医師が記入」と入れて、空けておきます。",
         reading="エーアイが書くのは、患者さんの訴えをまとめた、エスの欄だけ。評価のエーと、計画のピーには、システムが、医師が記入、と入れて、空けておきます。",
         telops=["AIが書くのは【S】だけ", "AとPは【医師が記入】"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[[30, 60, 860, 52]], kicker="2 食い違いは質問に", headline="決めつけずに聞く",
         narration="答えに「2〜3日前」と「おとといの夜から」が混ざっていると、AIはどちらかに決めず、いつから始まりましたか、と患者さんに聞く質問を出します。",
         reading="答えに、にさんにちまえ、と、おとといのよるから、が混ざっていると、エーアイは、どちらかに決めず、いつから始まりましたか、と、患者さんに聞く質問を出します。",
         telops=["食い違いは【決めつけない】", "患者さんに【聞く質問】へ"]),
    dict(bg=f"{A}/s_soto.jpg", bg_marks=[[10, 246, 900, 64]], kicker="3 名前は送らない", headline="AIは院内で動く",
         narration="AIは、院内のパソコンで動くOllamaを基本にしました。AIに送るのは、問診の答えと年齢だけ。名前も生年月日も送りません。",
         reading="エーアイは、院内のパソコンで動く、オラマを基本にしました。エーアイに送るのは、問診の答えと、年齢だけ。名前も、生年月日も、送りません。",
         telops=["AIは【院内】で動く", "名前・生年月日は【送らない】"]),
    dict(bg=f"{A}/s_visit.jpg", bg_marks=[], kicker="4 整体・鍼灸にも", headline="施術の記録まで",
         narration="整体院や鍼灸院では、問診から、お客様の台帳と施術の記録を作れます。診療所なら、ORCAの患者番号で照合も。ORCAからは読むだけです。",
         reading="せいたいいんや、しんきゅういんでは、問診から、お客様の台帳と、施術の記録を作れます。診療所なら、オルカの患者番号で照合も。オルカからは、読むだけです。",
         telops=["整体・鍼灸の【施術の記録】", "ORCAは【読むだけ】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage AI 問診カルテ", headline="下書きは人が直す",
         narration="AIが作るのは、あくまで下書き。最後は、医師や施術者が読んで直します。続きは、エクスブリッジのブログで。",
         reading="エーアイが作るのは、あくまで下書き。最後は、医師や施術者が、読んで直します。続きは、エクスブリッジのブログで。",
         telops=["最後は【人が読んで直す】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIに病名を書かせないAI問診｜Kurage AI 問診カルテ",
    "blog_url": BLOG,
    "summary": "スマホで答えた問診を、院内で動く AI がカルテの S（患者さんの訴え）の下書きと確認の質問にまとめる Kurage AI 問診カルテ。AI には病名・治療の提案を書かせず、A と P はシステムが「医師が記入」と入れて空ける。答えの食い違いは決めつけずに質問へ。AI は院内の Ollama が基本で、名前と生年月日は送らない。整体・鍼灸の施術の記録、ORCA の患者番号での照合（読むだけ）にも対応。",
    "keywords": ["AI問診", "問診 AI", "電子カルテ AI", "SOAP", "整体 カルテ", "鍼灸 電子カルテ", "ORCA", "Ollama", "Kurage AI 問診カルテ"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
