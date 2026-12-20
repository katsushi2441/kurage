#!/usr/bin/env python3
"""2026-12-20 国会トラッカー PFAS のページの驚きショート（記事: vibeblog「PFAS の国会質疑を会議録の API で集める」と、X-Direct ブログ「PFAS は国会でどう議論されてきたか」）。
1・6場面目は H3（国会の委員会室のような部屋で、机の資料から光の糸が集まる）、2〜5場面目は https://xb4g.com/giin/tracker/pfas の画面。
数字・事実はトラッカーのページと DB（tracker_speech・tracker='pfas'）と、説明文の出典（2026-12-04 衆議院安全保障委員会の答弁・環境省「水道水質基準について」）のものだけ。
健康への影響の話は入れない。判定・賛否は言わない。
画像は kurage/kosatsu/work_pfas_20261220/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_pfas.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-pfas"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-pfas-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-pfas-kokkai-kaigiroku-api.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="PFASの質疑888件",
         narration="PFASについて、国会で議員が質問した発言は、2016年から今年12月までに888件。政府の答弁は786件ありました。",
         reading="ピーファスについて、国会で議員が質問した発言は、にせんじゅうろくねんから、ことしの十二月までに、はっぴゃくはちじゅうはっけん。政府の答弁は、ななひゃくはちじゅうろっけんありました。",
         telops=["議員の質疑【888件】", "政府の答弁【786件】"]),
    dict(bg=f"{A}/s_stats.jpg", bg_marks=[[30, 385, 414, 115]], kicker="1 会議録から集める", headline="108人が質問",
         narration="国会トラッカーは、国会会議録のAPIから、PFASにふれた発言を集めて並べます。質問した議員は108人。要約も、賛否の判定もしません。",
         reading="国会トラッカーは、国会かいぎろくの、エーピーアイから、ピーファスにふれた発言を集めて並べます。質問した議員は、ひゃくはちにん。要約も、さんぴの判定もしません。",
         telops=["会議録の【APIで集める】", "質問した議員【108人】"]),
    dict(bg=f"{A}/s_years.jpg", bg_marks=[[0, 372, 900, 133]], kicker="2 年ごとの件数", headline="2025年が最多",
         narration="質疑は2023年に199件と大きく増え、2025年の228件が最も多くなりました。2017年は1件もありません。",
         reading="質疑は、にせんにじゅうさんねんに、ひゃくきゅうじゅうきゅうけんと大きく増え、にせんにじゅうごねんの、にひゃくにじゅうはっけんが、最も多くなりました。にせんじゅうななねんは、いっけんもありません。",
         telops=["2023年に【急増】", "最多は【2025年の228件】"]),
    dict(bg=f"{A}/s_gov.jpg", bg_marks=[[270, 258, 500, 32]], kicker="3 制度の動き", headline="水道水質基準に",
         narration="PFOSとPFOAは、国内での製造と輸入が原則禁止。水道水では、守る義務と検査の義務がある水質基準になり、2026年4月1日から施行されています。",
         reading="ピーフォスとピーフォアは、国内での製造と輸入が、原則禁止。水道水では、守る義務と、検査の義務がある、水質基準になり、にせんにじゅうろくねん四月一日から、施行されています。",
         telops=["製造・輸入は【原則禁止】", "【2026年4月1日】から水質基準"]),
    dict(bg=f"{A}/s_questions.jpg", bg_marks=[[50, 80, 660, 30]], kicker="4 繰り返し出る論点", headline="4つの問い",
         narration="地下水や基地周辺の調査、浄水の技術、血中濃度の調査を国が行うか。会議録には、同じ問いが繰り返し出てきます。",
         reading="地下水や、基地周辺の調査、じょうすいの技術、けっちゅうのうどの調査を、国が行うか。かいぎろくには、同じ問いが、繰り返し出てきます。",
         telops=["地下水・【基地周辺】の調査", "同じ問いが【繰り返し】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 国会トラッカー", headline="原文は会議録で",
         narration="どの立場が正しいかは判定せず、発言はすべて会議録のリンクから原文で確かめられます。続きは、エクスブリッジのブログで。",
         reading="どの立場が正しいかは判定せず、発言はすべて、かいぎろくのリンクから、原文で確かめられます。続きは、エクスブリッジのブログで。",
         telops=["賛否は【判定しない】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】PFASの国会質疑は888件｜だれが問い、政府はどう答えたか",
    "blog_url": BLOG,
    "summary": "PFAS（有機フッ素化合物）にふれた国会の発言を会議録の API で集めると、2016年2月25日から2026年12月9日までに議員の質疑888件・政府の答弁786件、質問した議員は108人。質疑は2023年に199件と増え、2025年の228件が最多。PFOS・PFOA は国内での製造・輸入が原則禁止（2026年12月4日 衆議院安全保障委員会の環境省答弁）で、水道水は守る義務と検査の義務がある水道水質基準（合算0.00005mg/L）が2026年4月1日から施行（環境省「水道水質基準について」）。Kurage 国会トラッカーの PFAS のページを1分で紹介するショート。賛否は判定しない。",
    "keywords": ["PFAS", "PFAS 国会", "有機フッ素化合物", "PFOS", "PFOA", "水道水質基準", "国会会議録", "Kurage 国会トラッカー"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
