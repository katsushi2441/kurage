#!/usr/bin/env python3
"""2026-12-27 電子書籍『地域の広告会社が始めるネット広告の運用代行』（シリーズ70冊目）のショートの spec を書く。
中身は本と記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。画面は架空の広告主の見本の作り物の数字。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_chiiki_koukoku.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-chiiki-koukoku-net-unyou-shinjigyou"
A = lambda n: f"kurage/kosatsu/assets/{SLUG}/{n}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-chiikikoukoku-8s.mp4"
j = {
 "slug": SLUG,
 "title": "地域の広告会社が始めるネット広告の運用代行｜システムが指摘し、人が承認して変える",
 "blog_url": "https://www.exdirect.net/guide/chiiki-koukoku-net-unyou-shinjigyou",
 "summary": "折込チラシやフリーペーパーの広告を地元の店や会社と作ってきた地域の広告会社が、お客様の Google 広告を預かって毎日手入れし、月ごとに報告する運用代行を、新しい事業として始める。地元の広告主と取引口座と表現の知識をもう持っている広告会社なら、システムが毎朝の数字から指摘と提案を出し、人が承認したものだけ変える分担で始められる、というシリーズ70冊目の本の要点を1分ほどで話すショート。",
 "keywords": ["ネット広告 運用代行", "Google広告", "リスティング広告", "地域の広告会社", "広告代理店 新規事業", "承認制", "Kurage 広告AI分析"],
 "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17,
 "scenes": [
  dict(bg=H3, bg_start=0, kicker="地域の広告会社の新しい仕事", headline="ネット広告の運用",
       narration="チラシの打ち合わせで、広告主から聞かれる一言があります。ネットの広告も、やってくれない？",
       reading="チラシの打ち合わせで、広告主から聞かれる一言があります。ネットの広告も、やってくれない？",
       telops=["広告主の一言", "【ネットの広告も？】"]),
  dict(bg=A("s_teire.png"), bg_marks=[], kicker="1 毎日の手入れ", headline="出して終わりではない",
       narration="ネット広告は、出したら終わりではありません。毎日数字を見て、検索語を除き、予算を見直す。小さな店には、その時間がありません。",
       reading="ネット広告は、出したら終わりではありません。毎日数字を見て、検索語を除き、予算を見直す。小さな店には、その時間がありません。",
       telops=["毎日の【手入れ】", "店には【時間が無い】"]),
  dict(bg=A("s_motteru.png"), bg_marks=[], kicker="2 もう持っている", headline="広告主と口座",
       narration="地域の広告会社は、地元の広告主と、取引口座と、表現の知識を、もう持っています。足りなかったのは、毎朝の数字を見る人手と、システムです。",
       reading="地域の広告会社は、地元の広告主と、取引口座と、表現の知識を、もう持っています。足りなかったのは、毎朝の数字を見る人手と、システムです。",
       telops=["【広告主】と【取引口座】", "足りないのは【システム】"]),
  dict(bg=A("s_shiteki.jpg"), bg_marks=[], kicker="3 毎朝の指摘", headline="規則が見つける",
       narration="毎朝、システムが数字を取り込み、決めた規則で、費用の急な増え方や、お金だけ使う検索語を見つけます。数字を作るのは規則です。",
       reading="毎朝、システムが数字を取り込み、決めた規則で、費用の急な増え方や、お金だけ使う検索語を見つけます。数字を作るのは、規則です。",
       telops=["毎朝の【日報】", "数字は【規則】が作る"]),
  dict(bg=A("s_teian.jpg"), bg_marks=[], kicker="4 変えるのは人", headline="承認したものだけ",
       narration="除外や予算の見直しは、提案として並ぶだけ。担当が読んで、お客様と決めた範囲で承認したものだけが、広告に反映されます。",
       reading="除外や予算の見直しは、提案として並ぶだけ。担当が読んで、お客様と決めた範囲で承認したものだけが、広告に反映されます。",
       telops=["システムは【提案だけ】", "変えるのは【人の承認】"]),
  dict(bg=H3, bg_start=4, kicker="まとめ", headline="小嶋に相談",
       narration="ネット広告の運用代行を始めたい地域の広告会社は、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       reading="ネット広告の運用代行を始めたい地域の広告会社は、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       telops=["システムは【エクスブリッジ】が作る", "続きは【エクスブリッジのブログ】で"]),
 ]}
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
