#!/usr/bin/env python3
"""2026-12-21 Kurage 特殊健診・作業環境測定台帳の驚きショート（記事: vibeblog の特殊健診と作業環境測定の台帳を条文と版で作った記事と、X-Direct ブログの特殊健康診断とは）。
1・6場面目は H3（工場の衛生管理の事務所で個人票のバインダーを棚に揃える人）、2〜5場面目は公開デモ（架空の「くらげ塗装メッキ工業」）の画面。
事実は ktokken の README・data/NOTICE.md・デモのものだけ。価格は書かない。所見の判定・管理区分の計算・医学的な助言は書かない。
画像は ktokken-sales/kosatsu/caps.py → crop.py。H3 のプロンプトは ktokken-sales/kosatsu/h3_tokken_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_tokken.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-tokken"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tokken-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-tokushu-kenshin-sagyou-kankyou-sokutei-daichou-egov-kanwa-joken.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="健診を1年に1回へ",
         narration="有機溶剤の特殊健康診断は6月以内ごとに1回。でも令和5年4月から、条件を満たせば1年以内ごとに1回にできるようになりました。",
         reading="ゆうきようざいの、とくしゅけんこうしんだんは、ろっかげつ以内ごとに、いっかい。でも、れいわごねん、しがつから、条件を満たせば、いちねん以内ごとに、いっかいに、できるようになりました。",
         telops=["6月ごと→【1年ごと】に", "令和5年4月から【条件つき】"]),
    dict(bg=f"{A}/s_relax.jpg", bg_marks=[[540, 50, 540, 160]], kicker="1 条件は3つ", headline="記録で数える",
         narration="作業場所の評価が3回続けて第1管理区分、健診が3回続けて所見なし、作業方法を変えていない。台帳が記録から数えて、満たすかを出します。",
         reading="作業場所の評価が、さんかい続けて、だいいち管理区分。健診が、さんかい続けて、所見なし。作業方法を変えていない。台帳が記録から数えて、満たすかを出します。",
         telops=["【第1管理区分】が3回", "【所見なし】が3回"]),
    dict(bg=f"{A}/s_relax.jpg", bg_marks=[[10, 190, 300, 70]], kicker="2 決めるのは人", headline="自動で変えない",
         narration="ただし、新たな異常所見が無いかを判断するのは医師です。だから台帳は自動で1年にせず、使うかどうかは人が印を付けて決めます。",
         reading="ただし、新たな異常所見が無いかを判断するのは、医師です。だから台帳は、自動で、いちねんにせず、使うかどうかは、人が印を付けて決めます。",
         telops=["判断するのは【医師】", "【人が印を付けて】決める"]),
    dict(bg=f"{A}/s_k3.jpg", bg_marks=[[0, 192, 1096, 340]], kicker="3 第3管理区分", headline="措置が増えた",
         narration="令和6年4月からは、第3管理区分の場所で、専門家の意見、効果の測定、保護具の濃度の測定、フィットテストまで求められます。どこまで済んだかを1行ずつ残します。",
         reading="れいわろくねん、しがつからは、だいさん管理区分の場所で、専門家の意見、効果の測定、保護具の濃度の測定、フィットテストまで求められます。どこまで済んだかを、いちぎょうずつ残します。",
         telops=["令和6年4月から【措置が増えた】", "【フィットテスト】まで"]),
    dict(bg=f"{A}/s_laws.jpg", bg_marks=[[0, 50, 560, 300]], kicker="4 13の法令", headline="条文と版で確かめる",
         narration="健診の間隔や保存の年数は、有機則、特化則、じん肺法など13の法令の条文と版を、e-Govで突き合わせて確かめています。",
         reading="健診の間隔や、保存の年数は、ゆうきそく、とっかそく、じんぱいほうなど、じゅうさんの法令の条文と版を、イーガブで突き合わせて確かめています。",
         telops=["【13の法令】", "e-Govで【版まで】確かめる"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 特殊健診・作業環境測定台帳", headline="判断は産業医",
         narration="期限も条件も目安で、最終判断は産業医と衛生管理者が行います。健診と測定の台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="期限も条件も目安で、最終判断は、さんぎょうい と、えいせいかんりしゃが行います。健診と測定の台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【産業医・衛生管理者】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】特殊健診が1年に1回でよくなる条件｜特殊健康診断の台帳",
    "blog_url": BLOG,
    "summary": "有機溶剤・特定化学物質・鉛の特殊健康診断は6月以内ごとに1回だが、令和5年4月から、作業環境測定の評価が直近3回とも第1管理区分、直近3回の健診で新たな異常所見なし、作業方法の変更なし、の条件を満たせば1年以内ごとにできる。Kurage 特殊健診・作業環境測定台帳は、この条件を台帳の記録で数えて目安を出し、使うかどうかは人が決める。令和6年4月から第3管理区分の場所で求められる措置を順に記録し、13の法令の条文と版を e-Gov で突き合わせている。期限・条件は目安で、最終判断は産業医・衛生管理者。",
    "keywords": ["特殊健康診断", "作業環境測定", "有機溶剤 健康診断", "特定化学物質 健康診断", "第3管理区分", "化学物質管理者", "Kurage 特殊健診・作業環境測定台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
