#!/usr/bin/env python3
"""2026-12-19 電子書籍『ハザードマップと防災AIチャットボットを作って分かったこと』の驚きショート
（記事: vibeblog の hazardmap-bousai-ai-chatbot-tsukutte-wakatta）。
1・6場面目は H3（大雨の夕方、水位の上がった町の川と家並みを、スマホを手に見る人）、2〜4場面目は記事の画面
（愛知県85行の更新年月・100m格子の比較表・住所6件中5件）、5場面目は Mind の本のページ（価格の欄は外す）。
数字は本の原稿（第1章・第2章・第3章）と記事にあるものだけ。個人の名前・本の価格は書かない。自治体を責める言い方をしない。
画像は kbook-hazardmap-bousai-ai/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261219_hazardmap.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-19-hazardmap-bousai-ai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hazardmap-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-19-hazardmap-bousai-ai-chatbot-tsukutte-wakatta.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="最新版に入っていない",
         narration="国の洪水データの最新版、2025年度版。それなのに、愛知県が2025年3月21日に指定した植田川などの浸水想定区域は、入っていませんでした。",
         reading="国の洪水データの最新版、にせんにじゅうごねんどばん。それなのに、愛知県が、にせんにじゅうごねん、さんがつにじゅういちにちに指定した、うえだがわなどの浸水想定区域は、入っていませんでした。",
         telops=["国の【最新版】の洪水データ", "県の新しい指定が【入っていない】"]),
    dict(bg=f"{A}/s_aichi.jpg", bg_marks=[[15, 110, 1060, 95]], kicker="1 年度と時点は別", headline="85行すべて2024年",
         narration="全国データの河川一覧で、愛知県の85行は、更新年月がすべて2024年6月1日のままでした。年度は配る単位で、中の資料の時点までそろうわけではありません。",
         reading="全国データの河川一覧で、愛知県のはちじゅうごぎょうは、更新年月が、すべて、にせんにじゅうよねん、ろくがつついたちのままでした。年度は配る単位で、中の資料の時点までそろうわけではありません。",
         telops=["愛知県の【85行】", "すべて【2024年6月1日】"]),
    dict(bg=f"{A}/s_grid.jpg", bg_marks=[[545, 120, 500, 160]], kicker="2 同じ点で比べた", headline="2,500点中138点",
         narration="国の画像の地図と、全国のGISを同じ100メートル格子で比べると、植田川周辺の2500点のうち138点で、画像には色があるのにGISでは区域外でした。",
         reading="国の画像の地図と、全国のジーアイエスを、同じひゃくメートルの格子で比べると、うえだがわ周辺の、にせんごひゃくてんのうち、ひゃくさんじゅうはちてんで、画像には色があるのに、ジーアイエスでは区域外でした。",
         telops=["植田川周辺【138点】", "堀川周辺【163点】"]),
    dict(bg=f"{A}/s_jusho.jpg", bg_marks=[[15, 188, 330, 44]], kicker="3 住所は一点", headline="6件中5件が区域外",
         narration="土砂災害の区域の中だと確かめた住所6件を、住所検索で座標に変えると、5件が区域外と出ました。返ってくるのは、町を代表する一点だからです。",
         reading="土砂災害の区域の中だと確かめた住所ろっけんを、住所検索で座標に変えると、ごけんが区域外と出ました。返ってくるのは、町を代表する一点だからです。",
         telops=["確かめた住所【6件中5件】", "代表の【一点】で判定"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作って分かったこと", headline="国と自治体への提言",
         narration="文字のないPDFでは、ブラウザで住所から自宅を引けないことも。データを集めて作って分かったことと、国と自治体への提言を、AIが読める本にまとめました。",
         reading="文字のないピーディーエフでは、ブラウザで住所から自宅を引けないことも。データを集めて作って分かったことと、国と自治体への提言を、エーアイが読める本にまとめました。",
         telops=["住所で引けない【PDF】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="ハザードマップを作って分かったこと", headline="いつの資料か確かめる",
         narration="区域外という表示は、安全の証明ではありません。その答えが、いつの、どのデータによるものかを確かめる。続きは、エクスブリッジのブログで。",
         reading="区域外という表示は、安全の証明ではありません。その答えが、いつの、どのデータによるものかを確かめる。続きは、エクスブリッジのブログで。",
         telops=["区域外は【安全の証明ではない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】国の最新版の洪水データに県の新しい指定が入っていない｜ハザードマップを作って分かったこと",
    "blog_url": BLOG,
    "summary": "国土数値情報の洪水浸水想定区域（後継A31bの2025年度版）でも、愛知県分の河川一覧85行の更新年月はすべて2024年6月1日で、県が2025年3月21日に指定した植田川などの区域は入っていなかった。国の画像の地図と全国GISを同じ100m格子で比べると、植田川周辺2,500点中138点、堀川周辺1,891点中163点で、画像に色があるのにGISでは区域外。土砂災害の区域と確かめた住所6件中5件は、住所検索の代表点が区域外に落ちた。電子書籍『ハザードマップと防災AIチャットボットを作って分かったこと』を1分で紹介するショート。",
    "keywords": ["ハザードマップ", "洪水浸水想定区域", "国土数値情報", "植田川", "住所検索", "土砂災害警戒区域", "防災AIチャット", "電子書籍", "Kurage 洪水・内水ハザードマップ"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
