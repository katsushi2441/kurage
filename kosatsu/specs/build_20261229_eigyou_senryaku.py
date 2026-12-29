#!/usr/bin/env python3
"""2026-12-29 vibeblog「営業経験者を4人雇っても、営業戦略は出てこなかった」のショート。引用は社長日記の原文。最後に『AIシステム基盤の作り方』を案内する。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_eigyou_senryaku.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-eigyou-senryaku"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-eigyou-senryaku-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="営業経験者を4人雇った", headline="営業戦略が出てこない",
         narration="営業の経験者を4人雇いました。けれど、会議で出てくるのは、テレアポと飛び込みを頑張ります、という話だけでした。",
         reading="営業の経験者を、よにん雇いました。けれど、会議で出てくるのは、テレアポと、とびこみを頑張ります、という話だけでした。",
         telops=["営業経験者を【4人】雇った", "出てくるのは【頑張ります】"]),
    dict(bg=f"{A}/s_senryaku.jpg", bg_marks=[], kicker="2008年の社長日記", headline="目新しい戦略なし",
         narration="2008年の社長日記にも、今回も目新しい戦略なし、と書いています。何でも自由に決められる小さな会社なのに、案が出ませんでした。",
         reading="にせんはちねんの社長日記にも、今回も、目新しい戦略なし、と書いています。何でも自由に決められる、小さな会社なのに、案が出ませんでした。",
         telops=["【その場で決まる】会社", "それでも【案が出ない】"]),
    dict(bg=f"{A}/s_tenjikai.jpg", bg_marks=[], kicker="接点の作り方", headline="売らずに仕入れる",
         narration="展示会では、通販で売れる商品を探しています、と話します。販路を探している会社だから、前向きに聞いてもらえます。提案は、そのあとです。",
         reading="展示会では、通販で売れる商品を探しています、と話します。はんろを探している会社だから、前向きに聞いてもらえます。提案は、そのあとです。",
         telops=["相手は【販路】を探している", "システムの提案は【そのあと】"]),
    dict(bg=f"{A}/s_kiku.jpg", bg_marks=[], kicker="商談の席で", headline="先に困りごとを聞く",
         narration="会社概要と全商品を説明し続けても、仕事にはつながりません。相手の課題を聞いて、解決策を提案できるかどうかです。",
         reading="会社概要と、ぜんしょうひんを説明し続けても、仕事にはつながりません。相手の課題を聞いて、解決策を提案できるかどうかです。",
         telops=["【全商品の説明】より", "【課題】を聞いて提案する"]),
    dict(bg=f"{A}/s_hon.jpg", bg_marks=[], kicker="AIシステム基盤の作り方", headline="差は「決める力」",
         narration="作るところは、AIに任せられます。困りごとから何を作るかを決めて、AIに渡すまでを、電子書籍、AIシステム基盤の作り方に書きました。",
         reading="作るところは、エーアイに任せられます。困りごとから、何を作るかを決めて、エーアイに渡すまでを、電子書籍、エーアイシステム基盤の作り方に書きました。",
         telops=["作るのは【AI】", "何を作るかを【決めるのは人】"]),
    dict(bg=H3, bg_start=4, kicker="営業もSEも同じ", headline="問題を見つける仕事",
         narration="経験の年数より、問題を見つけて解決することを、自分の仕事にしているか。続きは、エクスブリッジのブログで。",
         reading="経験の年数より、問題を見つけて解決することを、自分の仕事にしているか。続きは、エクスブリッジのブログで。",
         telops=["【経験の年数】より", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "営業経験者を4人雇った｜営業戦略が出てこなかった理由",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-eigyou-senryaku-keikensha-4nin.html",
     "summary": "営業経験者を4人雇っても、営業戦略を立てられる人はいなかったという、名古屋のシステム会社の社長の話。2008年の社長日記を引用し、展示会では売り込まずに通販の仕入れ先を探す側として接点を作ること、商談では会社概要や全商品の説明より先に相手の課題を聞くことを話す。困りごとから何を作るかを決めてAIに渡すまでは、電子書籍『AIシステム基盤の作り方』に書いている。",
     "keywords": ["営業戦略", "中小企業", "営業経験者", "採用", "展示会", "ヒアリング", "課題解決", "AI経営", "AIシステム基盤の作り方", "社長日記", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
