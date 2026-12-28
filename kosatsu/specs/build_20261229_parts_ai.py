#!/usr/bin/env python3
"""2026-12-29 『機械部品商社が始めるAIから注文できる部品店』のショート（Kurage 考察ショート）。
数字は記事（本の第1章・出典つき）と、見本での実測（kweborder/docs/measure.md）だけ。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_parts_ai.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kikai-buhin-ai-chuumon-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-parts-ai-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIが部品を頼む時代", headline="だれが、止める？",
         narration="ベアリングの6204には、すきまの違うものがあります。電話なら、あの機械はC3ですよね、と止めてもらえた。頼むのがAIになったら、だれが止めるのでしょう。",
         reading="ベアリングの、ろくにいまるよんには、すきまの違うものがあります。電話なら、あの機械はシースリーですよね、と止めてもらえた。頼むのがエーアイになったら、だれが止めるのでしょう。",
         telops=["見た目は同じ、【すきまが違う】", "頼むのが【AI】になったら？"]),
    dict(bg=f"{A}/s_diff.jpg", bg_marks=[[165, 128, 300, 104]], kicker="1 違いを並べる", headline="似た品番と、どこが違う",
         narration="得意先のAIが、その会社の値段で見積を取ります。そのとき、すきまや材質と、似た品番との違いを、聞かれなくても並べます。",
         reading="得意先のエーアイが、その会社の値段で見積を取ります。そのとき、すきまや材質と、似た品番との違いを、聞かれなくても並べます。",
         telops=["【その会社の値段】で見積", "似た品番との【違いを並べる】"]),
    dict(bg=f"{A}/s_rules.jpg", bg_marks=[[36, 210, 1130, 146]], kicker="2 人が承認する", headline="AIは申し込みまで",
         narration="AIができるのは、申し込みまで。上限の額を超えたり、はじめての品番だったりすれば、得意先の人が承認するまで、商社に届きません。",
         reading="エーアイができるのは、申し込みまで。上限の額を超えたり、はじめての品番だったりすれば、得意先の人が承認するまで、商社に届きません。",
         telops=["AIができるのは【申し込みまで】", "【はじめての品番】は人が見る"]),
    dict(bg=f"{A}/s_order.jpg", bg_marks=[[36, 177, 474, 38]], kicker="3 商社が受ける", headline="受けたときに、成立",
         narration="見本のAIに24件頼ませると、無い品番の代わりを選んだのが2件。どちらも承認待ちで止まりました。最後は商社が在庫を見て受けたときに、注文が成り立ちます。",
         reading="見本のエーアイに、にじゅうよんけん頼ませると、無い品番の代わりを選んだのが、にけん。どちらも承認待ちで止まりました。最後は、商社が在庫を見て受けたときに、注文が成り立ちます。",
         telops=["代わりを選んだ2件は【承認待ち】で停止", "成立は【商社が受けたとき】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 本にまとめた", headline="部品商社の新規事業",
         narration="どの機械に何が入っているかを知っている、機械部品の商社だからできる店です。事業計画とシステムの入れ方をまとめました。AI時代に挑戦すべき新規事業の、76冊目です。",
         reading="どの機械に何が入っているかを知っている、機械部品の商社だからできる店です。事業計画と、システムの入れかたを、まとめました。エーアイ時代に挑戦すべき新規事業の、ななじゅうろくさつめです。",
         telops=["機械を【知っている】商社へ", "シリーズ【76冊目】"]),
    dict(bg=H3, bg_start=4, kicker="機械部品商社の新規事業", headline="AIから注文できる店",
         narration="AIが探し、人が決める。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="エーアイが探し、人が決める。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["AIが探し、【人が決める】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIが部品を頼む時代、だれが間違いを止めるのか｜機械部品商社が始めるAIから注文できる部品店",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-mcp-ai-agent-buhin-chuumon-sekkei.html",
     "summary": "得意先の AI が、その会社の値段で軸受やベルトを探し、見積を取り、注文を申し込む部品店の話。似た品番との違いを並べ、上限額やはじめての品番は得意先の人が承認し、商社が受けたときに注文が成立する。見本の38品番で AI に24件頼ませ、無い品番の代わりを選んだ2件は承認待ちで止まった。本物の得意先との取引では測っていない。電子書籍『機械部品商社が始めるAIから注文できる部品店』（シリーズ「AI時代に挑戦すべき新規事業」76冊目）は、事業計画と Kurage Web Order の導入手順をまとめた。",
     "keywords": ["AIエージェント", "発注", "機械部品", "ベアリング", "6204 C3", "BtoB", "受発注システム", "MCP", "商社", "新規事業", "Kurage Web Order", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
