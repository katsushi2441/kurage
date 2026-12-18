#!/usr/bin/env python3
"""2026-12-19 電子書籍『放課後等デイサービスの選び方』の驚きショート（記事: vibeblog の houkago-day の記事）。
1・6場面目は H3（夕方の町で、明かりのともる放課後の教室をのぞく親子）、2〜5場面目は
Kurage 放課後等デイサービスナビ（トップの全国の数・この4年10か月の推移・このサイトについての「何が分からないか」）と
Mind の本のページ（価格の欄は外す）。実在の事業所・法人の名前は写さない。
数字はナビ（2026年9月末時点・khoudei.sqlite）と本の第4章（こども家庭庁のページの負担上限月額）のものだけ。本の価格は書かない。
画像は kbook-houkago-day/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261219_houkagoday.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-19-houkago-day"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-houkagoday-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-19-houkago-day-erabikata-wam-opendata-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="定員10人は空きじゃない",
         narration="放課後等デイサービスは、定員が公表されている2万2千か所のうち、1万9千か所あまりが定員10人。でも、この10人は、いま空いている人数ではありません。",
         reading="放課後等デイサービスは、定員が公表されている、にまんにせんかしょのうち、いちまんきゅうせんかしょあまりが、定員じゅうにん。でも、このじゅうにんは、いま空いている人数ではありません。",
         telops=["【約9割】が定員10人", "定員は【空きではない】"]),
    dict(bg=f"{A}/s_kazu.jpg", bg_marks=[[12, 335, 420, 28]], kicker="1 定員の読み方", headline="1日あたりの定員",
         narration="公表データの定員は、1日に来られる子どもの数です。登録している子どもの数でも、いま受け入れられる人数でもありません。",
         reading="公表データの定員は、いちにちに来られる子どもの数です。登録している子どもの数でも、いま受け入れられる人数でもありません。",
         telops=["定員は【1日あたり】", "受け入れられる人数【ではない】"]),
    dict(bg=f"{A}/s_about.jpg", bg_marks=[], kicker="2 公表されていないこと", headline="空きも送迎も載らない",
         narration="空き状況も、送迎があるかも、どんな支援をしているかも、国の公表データには入っていません。電話と見学で確かめるしかないんです。",
         reading="空き状況も、送迎があるかも、どんな支援をしているかも、国の公表データには入っていません。電話と見学で確かめるしかないんです。",
         telops=["空き・送迎は【公表なし】", "【電話と見学】で確かめる"]),
    dict(bg=f"{A}/s_trend.jpg", bg_marks=[[640, 65, 315, 145]], kicker="3 数の読み方", headline="1.79倍の落とし穴",
         narration="公表件数は4年10か月で1.79倍。でも登録が進んだぶんも混ざります。同じ期間に、3673か所が公表データから消えていて、その理由は公表されていません。",
         reading="公表件数は、よねんじゅっかげつで、いってんななきゅうばい。でも登録が進んだぶんも混ざります。同じ期間に、さんぜんろっぴゃくななじゅうさんかしょが公表データから消えていて、その理由は公表されていません。",
         telops=["公表件数は【1.79倍】", "消えたのは【3,673か所】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 費用と本", headline="無償化の対象外",
         narration="3歳から5歳の無償化に、放課後等デイサービスは入っていません。費用は月の上限で決まります。違いと受給者証、見学で聞くことを、AIが読める本にまとめました。",
         reading="さんさいからごさいの無償化に、放課後等デイサービスは入っていません。費用は月の上限で決まります。違いと受給者証、見学で聞くことを、エーアイが読める本にまとめました。",
         telops=["放デイは【無償化の対象外】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="放課後等デイサービスの選び方", headline="見学で確かめる",
         narration="データで分かることと、電話と見学、体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         reading="データで分かることと、電話と見学、体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         telops=["データと【見学】を分ける", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】放課後等デイサービスの定員10人は空きではない｜選び方と見学で聞くこと",
    "blog_url": BLOG,
    "summary": "国が公表している放課後等デイサービスのデータ（2026年9月末時点・26,298か所）では、定員が公表されている22,046か所のうち19,201か所が定員10人。ただし定員は1日あたりの利用定員で、空きではない。空き・送迎・支援の内容は公表されていない。公表件数は4年10か月で1.79倍だが登録が進んだぶんも混ざり、同じ期間に3,673か所が公表データから消えた。3〜5歳の無償化は放課後等デイサービスを含まない。電子書籍『放課後等デイサービスの選び方』を1分で紹介するショート。",
    "keywords": ["放課後等デイサービス", "放課後等デイサービス 選び方", "児童発達支援", "受給者証", "定員", "空き", "送迎", "見学", "Kurage 放課後等デイサービスナビ", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
