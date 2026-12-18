#!/usr/bin/env python3
"""2026-12-19 電子書籍『介護施設の選び方』の驚きショート（記事: vibeblog の kaigo-shisetsu の記事）。
1・6場面目は H3（秋の午後、娘と母が腕を組んで介護施設の入口へ歩いていく）、2〜5場面目は
Kurage 介護事業所ナビ（トップの説明・全国の数と定員のカード・愛知県のページの公表件数の推移）と
Mind の本のページ（価格の欄は外す）。実在の事業所・法人の名前は写さない。
事実は kbook-kaigo-shisetsu/manuscript・sources と kkaigo の README・llms.txt のものだけ。本の価格は書かない。
画像は kbook-kaigo-shisetsu/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261219_kaigoshisetsu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-19-kaigo-shisetsu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kaigoshisetsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-19-kaigo-shisetsu-erabikata-koukai-data.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="空きは載っていない",
         narration="国が公表している介護事業所のデータは、全国で17万6千か所あまり。でも、どの施設にも、空き状況と月の費用は載っていません。",
         reading="国が公表している介護事業所のデータは、全国で、じゅうななまんろくせんかしょあまり。でも、どの施設にも、空き状況と、月の費用は載っていません。",
         telops=["全国【176,342事業所】", "空きと費用は【公表なし】"]),
    dict(bg=f"{A}/s_cards.jpg", bg_marks=[[487, 10, 222, 143]], kicker="1 定員のデータ", headline="定員も半分だけ",
         narration="特養は全国に8527か所。そのうち定員が入っているのは3911か所で、半分以上は空欄です。訪問介護の定員の列には、日付のような値まで入っていました。",
         reading="特養は全国に、はっせんごひゃくにじゅうななかしょ。そのうち定員が入っているのは、さんぜんきゅうひゃくじゅういっかしょで、半分以上は空欄です。訪問介護の定員の列には、日付のような値まで入っていました。",
         telops=["特養【8,527か所】", "定員ありは【3,911か所】"]),
    dict(bg=f"{A}/s_hero.jpg", bg_marks=[[0, 112, 300, 32]], kicker="2 定員と空き", headline="定員は空きではない",
         narration="定員は、受け入れられる人数の上限で、いま空いている人数ではありません。入れるかどうかは、施設か地域包括支援センターに聞くしかありません。",
         reading="定員は、受け入れられる人数の上限で、いま空いている人数ではありません。入れるかどうかは、施設か、地域包括支援センターに聞くしかありません。",
         telops=["定員は【人数の上限】", "空きは【施設に聞く】"]),
    dict(bg=f"{A}/s_trend.jpg", bg_marks=[[163, 58, 330, 32]], kicker="3 数の読み方", headline="消えた理由は不明",
         narration="老健は1年半で差し引き57か所減りましたが、公表データから消えたのは117か所。廃止か、番号の付け替えか、理由は公表されていません。",
         reading="ろうけんは、いちねんはんで差し引きごじゅうななかしょ減りましたが、公表データから消えたのは、ひゃくじゅうななかしょ。廃止か、番号の付け替えか、理由は公表されていません。",
         telops=["消えたのは【117か所】", "理由は【公表なし】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 費用の見方", headline="補足給付の対象外",
         narration="有料老人ホームとサ高住は、居住費と食費の補足給付の対象外。費用の見方と、見学で聞くことを、ご家族向けの本にまとめました。",
         reading="有料老人ホームと、サこうじゅうは、居住費と食費の補足給付の対象外。費用の見方と、見学で聞くことを、ご家族向けの本にまとめました。",
         telops=["有料・サ高住は【補足給付なし】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="介護施設の選び方", headline="見学で確かめる",
         narration="データで分かることと、見学と体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         reading="データで分かることと、見学と体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         telops=["データと【見学】を分ける", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】介護施設の空きは公表されていない｜選び方と見学で聞くこと",
    "blog_url": BLOG,
    "summary": "国が公表している介護事業所のデータ（2026年6月末・17種別176,342事業所）には、空き状況も月の費用も載っていない。特養8,527か所のうち定員が入っているのは3,911か所で、定員は空きの数ではない。老健は1年半で117か所が公表データから消えたが、理由は公表されていない。有料老人ホームとサ高住は居住費・食費の補足給付の対象外。見学と体験で確かめることをまとめた電子書籍『介護施設の選び方』を1分で紹介するショート。",
    "keywords": ["介護施設 選び方", "特養", "老健", "有料老人ホーム", "サ高住", "定員", "空き", "補足給付", "見学", "Kurage 介護事業所ナビ", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
