#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 法人営業の始め方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の「見本精工」は架空の会社。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_houjin_eigyou_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-houjin-eigyou-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-houjin-eigyou-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="法人営業の始め方", headline="だれに何を売るか",
         narration="電話の数や、訪ねた数の話はする。でも、だれに何を売るかは決まっていない。そこから始める法人営業の本を書きました。",
         reading="電話の数や、訪ねた数の話はする。でも、だれに何を売るかは、決まっていない。そこから始める、法人営業の本を書きました。",
         telops=["【だれに何を売るか】を決める", "そこから始める【法人営業】"]),
    dict(bg=f"{A}/s_yowai.png", bg_marks=[], kicker="1 点検する", headline="どの会社でも言える文",
         narration="高い品質と、柔軟な対応力。どの会社の名前を入れても通る文です。AIに点検させると、10項目のうち9つに、バツが付きました。",
         reading="高い品質と、柔軟な対応力。どの会社の名前を入れても、通る文です。エーアイに点検させると、じゅっこうもくのうち、ここのつに、バツが付きました。",
         telops=["【どの会社でも言える】文", "10項目のうち【9つに×】"]),
    dict(bg=f"{A}/s_senryaku.png", bg_marks=[], kicker="2 1枚にする", headline="相手と最初のお願い",
         narration="今までの商談を10件書き出し、売る相手と困りごとを絞ります。最初にお願いすることは、相手がその場で返事できる大きさにします。",
         reading="今までの商談を、じゅっけん書き出し、売る相手と、困りごとを絞ります。最初にお願いすることは、相手がその場で返事できる大きさにします。",
         telops=["商談を【10件】書き出す", "【その場で返事できる】お願い"]),
    dict(bg=f"{A}/s_consult.png", bg_marks=[], kicker="3 相談する", headline="1枚を根拠にAIが答える",
         narration="書いた1枚を、商談のシステムに入れます。次に会うとき何を聞くか。AIは、その1枚と商談の記録を読んで答えます。",
         reading="書いた一枚を、商談のシステムに入れます。次に会うとき、何を聞くか。エーアイは、その一枚と、商談の記録を読んで答えます。",
         telops=["【次に何を聞くか】を相談", "根拠は【自社の1枚】"]),
    dict(bg=f"{A}/s_draft.png", bg_marks=[], kicker="4 記録する", headline="下書きはAI、承認は人",
         narration="打ち合わせのメモから、AIが記録を下書きします。この例では、期日が間違っていました。日付と金額は、人が確かめてから承認します。",
         reading="打ち合わせのメモから、エーアイが記録を下書きします。この例では、期日が間違っていました。日付と金額は、人が確かめてから、承認します。",
         telops=["この例は【期日が間違い】", "【人が確かめて】承認する"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 法人営業の始め方", headline="下書きを公開中",
         narration="部品の加工や食品の卸など、5つの業種のひな形も付けました。続きは、エクスブリッジのブログで。",
         reading="部品の加工や、食品のおろしなど、いつつの業種の、ひながたも付けました。続きは、エクスブリッジのブログで。",
         telops=["【5業種】のひな形つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "だれに何を売るかを1枚に決めてから始める法人営業｜電子書籍『AI駆動 法人営業の始め方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-shoudan-kiroku-ai-shitagaki-hito-shounin.html",
     "summary": "電子書籍『AI駆動 法人営業の始め方』の紹介。今までの商談を10件書き出し、だれに何を売るかを1枚に決め、10項目で点検し、最初の営業文と提案書を作り、商談の記録と見直しを続けるまでを書いた本。AIの下書きは人が確かめて承認する。5業種の営業戦略・営業文・提案書のひな形を付けた。画面の会社はすべて架空。",
     "keywords": ["法人営業", "営業戦略", "提案書", "商談管理", "営業メール", "電子書籍", "オープンソース", "Kurage Deal Desk", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
