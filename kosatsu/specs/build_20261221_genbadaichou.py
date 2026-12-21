#!/usr/bin/env python3
"""2026-12-21 電子書籍『AI駆動 現場の法定台帳の始め方』の驚きショート（記事: vibeblog の「現場の法定台帳をシステムにする設計」と X-Direct ブログの本の紹介）。
切り口は「6つの台帳は、記録・期限・報告・保存の同じ形」。同じ日の製品ごとのショート6本（全建統一様式・100万円・緩和・管理図の係数・定期調査の周期・90日の数え方）とは重ねない。
1・6場面目は H3（明るい現場事務所で6冊のバインダーをトレーに片づけてノートPCの一覧を見る人）、2〜4場面目は公開デモ（架空の会社の見本）の画面、5場面目は Mind の本のページ（価格の欄は外した）。
事実は6製品の README・NOTICE・コードと本の原稿のものだけ。価格は書かない。健診の所見・石綿の健康影響は書かない。
画像は kbook-genba-houtei-daichou/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-genba-houtei-daichou/kosatsu/h3_genbadaichou_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_genbadaichou.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-genba-houtei-daichou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-genbadaichou-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-genba-houtei-daichou-kigen-houkoku-hozon-jisha-server.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="6つの台帳は同じ形",
         narration="グリーンファイルも、アスベストの事前調査も、特殊健診も、法定点検も、マニフェストも。法令の台帳は、記録、期限、報告、保存の4つで、同じ形に並べられます。",
         reading="グリーンファイルも、アスベストの事前調査も、とくしゅけんしんも、ほうていてんけんも、マニフェストも。法令の台帳は、記録、期限、報告、保存の、よっつで、同じ形に並べられます。",
         telops=["6つの台帳は【同じ形】", "記録・期限・報告・【保存】"]),
    dict(bg=f"{A}/s_anzen.jpg", bg_marks=[[16, 665, 420, 120]], kicker="1 期限", headline="期限を人が覚えない",
         narration="建設業許可の満了日は、許可日から5年目を経過する日の前日。台帳が数えて、満了が近い会社と過ぎた会社を一覧に出します。",
         reading="けんせつぎょうきょかの満了日は、きょかびから、ごねんめを経過する日の前日。台帳が数えて、満了が近い会社と、過ぎた会社を、一覧に出します。",
         telops=["満了日を【台帳が数える】", "近い・【過ぎた】を一覧に"]),
    dict(bg=f"{A}/s_houtei.jpg", bg_marks=[[10, 480, 1130, 95]], kicker="2 報告", headline="報告がまだを一覧に",
         narration="役所への報告は、システムからは送りません。報告した日が空の記録を、報告がまだのものとして並べます。消防用設備等は、特定防火対象物なら1年に1回です。",
         reading="役所への報告は、システムからは送りません。報告した日が空の記録を、報告がまだのものとして並べます。しょうぼうようせつびとうは、とくていぼうかたいしょうぶつなら、いちねんにいっかいです。",
         telops=["役所へは【送らない】", "【報告がまだ】を並べる"]),
    dict(bg=f"{A}/s_sanpai.jpg", bg_marks=[[16, 112, 900, 40]], kicker="3 保存", headline="写しは5年残す",
         narration="マニフェストは、前の年度の交付の状況を、毎年6月30日までに報告します。契約書とマニフェストの写しは、5年保存です。",
         reading="マニフェストは、前の年度の交付の状況を、毎年ろくがつさんじゅうにちまでに報告します。契約書とマニフェストの写しは、ごねん保存です。",
         telops=["毎年【6月30日】までに報告", "写しは【5年】保存"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[315, 12, 410, 44]], kicker="4 AIと一緒に", headline="6つの台帳を本に",
         narration="期限の数字は、e-Govの条文と試験で突き合わせています。6つの台帳を自社サーバーに置く方法を電子書籍にまとめ、AIが本を読んで導入を手伝います。",
         reading="期限の数字は、イーガブの条文と試験で突き合わせています。むっつの台帳を、自社サーバーに置く方法を電子書籍にまとめ、エーアイが本を読んで、導入を手伝います。",
         telops=["数字は【条文と試験】で確かめる", "AIが【本を読んで】手伝う"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 現場の法定台帳の始め方", headline="決めるのは人",
         narration="期限や要否の表示は目安です。最終判断は、元請の担当者、調査者、産業医、建物の管理者、排出事業者が行います。続きは、エクスブリッジのブログで。",
         reading="期限や要否の表示は目安です。最終判断は、もとうけの担当者、調査者、さんぎょうい、建物の管理者、はいしゅつじぎょうしゃが行います。続きは、エクスブリッジのブログで。",
         telops=["表示は【目安】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】グリーンファイルもマニフェストも同じ形｜現場の法定台帳",
    "blog_url": BLOG,
    "summary": "建設現場の安全書類（グリーンファイル）、アスベストの事前調査、特殊健康診断と作業環境測定、なぜなぜ分析と是正処置、建物・設備の法定点検、産業廃棄物のマニフェスト。6つの台帳は「記録・期限・報告・保存」の同じ形に並べられる。Kurage の6つのシステムは、期限を条文の日数から数えて e-Gov の版と試験で突き合わせ、役所へは送らずに報告がまだのものを並べる。電子書籍『AI駆動 現場の法定台帳の始め方』は、その置き方と使い方を AI が読める形でまとめた。期限や要否の表示は目安で、最終判断は現場の担当者と所管の行政。",
    "keywords": ["法定台帳", "グリーンファイル", "アスベスト 事前調査", "特殊健康診断", "法定点検", "マニフェスト", "AI駆動 現場の法定台帳の始め方", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
