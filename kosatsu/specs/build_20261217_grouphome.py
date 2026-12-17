#!/usr/bin/env python3
"""2026-12-17 電子書籍『障害者グループホームの選び方』の驚きショート（記事: vibeblog の grouphome の記事）。
1・6場面目は H3（夕方の住宅街で、明かりのともる小さな家へ親子が歩いていく）、2〜5場面目は
Kurage 障害者グループホームナビ（都道府県のページの数のカードと推移・事業所ページの「入居を考えている方へ」の欄）と
Mind の本のページ（価格の欄は外す）。実在の事業所・法人の名前は写さない。
事実は kbook-grouphome/sources（厚労省の資料・kghome の集計）と kghome の README・コードのものだけ。本の価格は書かない。
画像は kbook-grouphome/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_grouphome.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-grouphome"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-grouphome-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-shogaisha-grouphome-erabikata-koukai-data.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="定員が載っていない",
         narration="国が公表している障害者グループホームのデータには、1万6千か所以上、どこにも定員が載っていません。空いているかどうかも、公表されていないんです。",
         reading="国が公表している障害者グループホームのデータには、いちまんろくせんかしょ以上、どこにも定員が載っていません。空いているかどうかも、公表されていないんです。",
         telops=["全国【16,022か所】", "定員も空きも【公表なし】"]),
    dict(bg=f"{A}/s_pref.jpg", bg_marks=[[15, 20, 210, 112]], kicker="1 公表データの中身", headline="聞くしかない",
         narration="短期入所や入所施設には定員が出ますが、グループホームの欄はすべて「公表なし」。入れるかどうかは、事業所に直接たずねるしかありません。",
         reading="短期入所や入所施設には定員が出ますが、グループホームの欄はすべて、公表なし。入れるかどうかは、事業所に直接たずねるしかありません。",
         telops=["グループホームは【定員の公表なし】", "空きは【事業所に聞く】"]),
    dict(bg=f"{A}/s_trend.jpg", bg_marks=[], kicker="2 数の読み方", headline="1.6倍の落とし穴",
         narration="公表件数は4年半で1.6倍。でも、自治体の登録が進んだぶんも混ざるので、事業所がそのまま1.6倍に増えたとは読めません。",
         reading="公表件数はよねんはんで、いってんろくばい。でも、自治体の登録が進んだぶんも混ざるので、事業所がそのまま、いってんろくばいに増えたとは読めません。",
         telops=["公表件数は【1.60倍】", "事業所数と【同じではない】"]),
    dict(bg=f"{A}/s_nyukyo.jpg", bg_marks=[], kicker="3 費用の見方", headline="上限は決まっている",
         narration="支援への自己負担には月の上限があり、グループホームで暮らす人は0円か3万7200円。家賃には、月1万円までの補足給付もあります。",
         reading="支援への自己負担には月の上限があり、グループホームで暮らす人は、ゼロ円か、さんまんななせんにひゃくえん。家賃には、月いちまんえんまでの補足給付もあります。",
         telops=["自己負担は【0円か37,200円】", "家賃は【月1万円まで】の補足給付"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 見学と体験", headline="AIが読める本",
         narration="見学で聞くこと、体験利用で確かめることを、ご家族向けの本にまとめました。AIに読ませると、候補の比較表も一緒に作れます。",
         reading="見学で聞くこと、体験利用で確かめることを、ご家族向けの本にまとめました。エーアイに読ませると、候補の比較表も一緒に作れます。",
         telops=["見学で【聞くこと】", "【AIが読める】電子書籍"]),
    dict(bg=H3, bg_start=4, kicker="障害者グループホームの選び方", headline="見学で確かめる",
         narration="データで分かることと、見学と体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         reading="データで分かることと、見学と体験で確かめるしかないことを、分けて考える。続きは、エクスブリッジのブログで。",
         telops=["データと【見学】を分ける", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】障害者グループホームは定員が公表されていない｜選び方と見学で聞くこと",
    "blog_url": BLOG,
    "summary": "国が公表している障害者グループホーム（共同生活援助）16,022か所のデータには、定員も空き状況も載っていない。公表件数は4年半で1.60倍だが、事業所数がそのまま増えたとは読めない。自己負担の上限は0円か37,200円、家賃には月1万円までの補足給付。見学と体験で確かめることをまとめた電子書籍『障害者グループホームの選び方』を1分で紹介するショート。",
    "keywords": ["障害者グループホーム", "グループホーム 選び方", "共同生活援助", "定員", "空き", "家賃補助", "見学", "体験利用", "Kurage 障害者グループホームナビ", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
