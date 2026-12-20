#!/usr/bin/env python3
"""2026-12-21 Kurage 石綿事前調査台帳の驚きショート（記事: vibeblog の報告システムに入れる値を台帳から作る記事と、X-Direct ブログのアスベスト事前調査の報告が要る工事とは）。
1・6場面目は H3（改修前の空き家で天井を確かめる調査者）、2〜5場面目は公開デモ（架空の「くらげ解体工業」）の画面。
事実は ksekimen の README・data/NOTICE.md・デモ・ksekimen-sales/body.md のものだけ。価格は書かない。国の報告システムを自社製品と混同させない。
画像は ksekimen-sales/kosatsu/caps.py（--2 も）→ crop.py。H3 のプロンプトは ksekimen-sales/kosatsu/h3_sekimen_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_sekimen.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-sekimen"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sekimen-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-ishiwata-jizen-chousa-houkoku-csv-jouken-shiken-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="改修は100万円で報告",
         narration="建物の改修は、床面積に関係なく、請負代金が100万円以上なら、石綿の事前調査の結果を国の報告システムで報告します。解体は床面積80㎡以上です。",
         reading="建物の改修は、床面積に関係なく、うけおいだいきんが、ひゃくまんえん以上なら、いしわたの事前調査の結果を、国の報告システムで報告します。解体は、床面積、はちじゅう平方メートル以上です。",
         telops=["改修は請負代金【100万円以上】", "解体は床面積【80㎡以上】"]),
    dict(bg=f"{A}/s_judge.jpg", bg_marks=[[16, 225, 1080, 95]], kicker="1 境目を試験に", headline="80㎡ちょうどは要る",
         narration="80㎡ちょうどは要る、79.99㎡は当たらない。境目の両側を試験に書き、数はe-Govの条文と版で突き合わせています。",
         reading="はちじゅう平方メートルちょうどは要る、ななじゅうきゅうてんきゅうきゅう平方メートルは当たらない。境目の両側を試験に書き、数は、イーガブの条文と版で突き合わせています。",
         telops=["【80㎡】は要る", "【79.99㎡】は当たらない"]),
    dict(bg=f"{A}/s_materials.jpg", bg_marks=[[316, 95, 50, 405]], kicker="2 判定はしない", headline="有無は調査者が決める",
         narration="部位と建材ごとに、有・みなし・無と、その根拠や分析の結果を写真と一緒に残します。石綿があるかを、システムが判定することはありません。",
         reading="部位と建材ごとに、あり、みなし、なしと、その根拠や分析の結果を、写真と一緒に残します。いしわたがあるかを、システムが判定することはありません。",
         telops=["有・【みなし】・無", "判定するのは【調査者】"]),
    dict(bg=f"{A}/s_rrs.jpg", bg_marks=[[16, 160, 1080, 95]], kicker="3 国のシステムへは送らない", headline="APIが無いから",
         narration="国の報告システムには、外から送るAPIがありません。入れる値を項目の順に並べ、一括申請用のCSVも作りますが、取り込めるかは未確認です。送るのは人です。",
         reading="国の報告システムには、外から送る、エーピーアイがありません。入れる値を項目の順に並べ、いっかつしんせい用の、シーエスブイも作りますが、取り込めるかは、未確認です。送るのは人です。",
         telops=["外から送る【APIが無い】", "CSVの取り込みは【未確認】"]),
    dict(bg=f"{A}/s_sign.jpg", bg_marks=[[28, 300, 1100, 82]], kicker="4 掲示はA3", headline="42.0×29.7cm以上",
         narration="現場の掲示板は、長さ42.0cm、幅29.7cm以上と決まっています。ちょうどA3なので、A3の横で印刷します。",
         reading="現場の掲示板は、長さ、よんじゅうにてんれいセンチ、幅、にじゅうきゅうてんななセンチ以上と決まっています。ちょうど、エーさんなので、エーさんの横で印刷します。",
         telops=["【42.0×29.7cm】以上", "ちょうど【A3】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 石綿事前調査台帳", headline="最終判断は人",
         narration="報告や届出が要るかの表示は目安で、最終判断は調査者と元請が行います。その調査の記録を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="報告や届出が要るかの表示は目安で、最終判断は、調査者と、もとうけが行います。その調査の記録を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【調査者と元請】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】改修は100万円から石綿の報告｜アスベスト事前調査の台帳",
    "blog_url": BLOG,
    "summary": "石綿の事前調査の結果を国の石綿事前調査結果報告システム（厚生労働省・環境省）で報告するのは、建築物の解体で床面積の合計80㎡以上、建築物の改修で請負代金100万円以上の工事（石綿則第4条の2・大防則第16条の11）。Kurage 石綿事前調査台帳は、境目の両側（80㎡と79.99㎡、100万円と999,999円）を試験に書き、数を e-Gov の条文と版で突き合わせる。部位・建材ごとの有・みなし・無は調査者の判断を記録し、システムは判定しない。報告システムには外から送る API が無いので送信せず、入れる値の画面と一括申請用 CSV を作る（取り込めるかは未確認）。掲示は長さ42.0cm×幅29.7cm以上なので A3 横で印刷する。表示は目安で、最終判断は調査者と元請。",
    "keywords": ["アスベスト 事前調査", "石綿 事前調査結果報告システム", "建設リサイクル法", "石綿則", "一括申請 CSV", "Kurage 石綿事前調査台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
