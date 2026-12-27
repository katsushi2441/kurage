#!/usr/bin/env python3
"""2026-12-27 電子書籍『写真スタジオが始めるネット通販の商品登録代行』（シリーズ65冊目）のショートの spec を書く。
中身は本と記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。画面は架空の商品（見本）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_photo_studio.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-photo-studio-shouhin-touroku-shinjigyou"
A = lambda n: f"kurage/kosatsu/assets/{SLUG}/{n}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-photostudio-8s.mp4"
j = {
 "slug": SLUG,
 "title": "写真スタジオが始める商品登録代行｜AIが説明文を下書きし、人が実物と見比べて保存する",
 "blog_url": "https://www.exdirect.net/guide/photo-studio-shouhin-touroku-shinjigyou",
 "summary": "昔から地元で営業してきた写真スタジオが、ネット通販をする会社や店から商品を預かり、撮影・採寸・説明文・登録までを引き受ける商品登録代行を、新しい事業として始める。撮影の腕と地元のお客様と取引口座をもう持っているスタジオなら、AI が説明文を下書きし人が実物と見比べて直す分担で始められる、というシリーズ65冊目の本の要点を1分ほどで話すショート。",
 "keywords": ["商品登録代行", "ささげ業務", "写真スタジオ", "商品撮影", "商品説明文", "AI 下書き", "新規事業", "Kurage Vibe-Cart"],
 "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17,
 "scenes": [
  dict(bg=H3, bg_start=0, kicker="写真スタジオの新しい仕事", headline="商品登録代行",
       narration="ネット通販の店で、入荷した商品が、ページができるのを待って棚に並んでいる。その手間を、写真スタジオが引き受けます。",
       reading="ネット通販の店で、入荷した商品が、ページができるのを待って、棚に並んでいる。その手間を、写真スタジオが引き受けます。",
       telops=["ページを待つ【商品】", "引き受けるのは【写真スタジオ】"]),
  dict(bg=A("s_sasage.png"), bg_marks=[], kicker="1 ささげ業務", headline="撮る・測る・書く",
       narration="商品1点を店に出すには、撮る、測る、説明を書く、登録する。撮影、採寸、原稿の頭文字で、ささげ業務と呼ばれます。",
       reading="商品1点を店に出すには、撮る、測る、説明を書く、登録する。撮影、採寸、原稿の頭文字で、ささげ業務と呼ばれます。",
       telops=["撮影・採寸・原稿", "【ささげ業務】"]),
  dict(bg=A("s_motteru.png"), bg_marks=[], kicker="2 もう持っている", headline="腕と取引口座",
       narration="写真スタジオは、撮影の腕と、地元のお客様と、取引口座を、もう持っています。足りなかったのは、説明文を書く人手と、それを回すシステムです。",
       reading="写真スタジオは、撮影の腕と、地元のお客様と、取引口座を、もう持っています。足りなかったのは、説明文を書く人手と、それを回すシステムです。",
       telops=["【撮影の腕】と【取引口座】", "足りないのは【システム】"]),
  dict(bg=A("s_draft.jpg"), bg_marks=[], kicker="3 AIが下書き", headline="入力にある数だけ",
       narration="写真と採寸、素材を入れると、AI が説明文を下書きします。寸法と素材は、入力に書いたものだけ。中古のほつれも、隠さずに書きます。",
       reading="写真と採寸、素材を入れると、エーアイが説明文を下書きします。寸法と素材は、入力に書いたものだけ。中古のほつれも、隠さずに書きます。",
       telops=["寸法は【入力にあるものだけ】", "傷も【隠さない】"]),
  dict(bg=A("s_blocked.jpg"), bg_marks=[[282, 168, 80, 36]], kicker="4 保存するのは人", headline="言い切りに印",
       narration="日本一のような言い切りの言葉には印が付き、残したまま保存しようとすると止まります。人が実物と見比べて、保存するまで、店のページは変わりません。",
       reading="日本一のような言い切りの言葉には印が付き、残したまま保存しようとすると止まります。人が実物と見比べて、保存するまで、店のページは変わりません。",
       telops=["言い切りの言葉に【印】", "保存するのは【人】"]),
  dict(bg=H3, bg_start=4, kicker="まとめ", headline="小嶋に相談",
       narration="商品登録代行を始めたい写真スタジオは、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       reading="商品登録代行を始めたい写真スタジオは、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       telops=["システムは【エクスブリッジ】が作る", "続きは【エクスブリッジのブログ】で"]),
 ]}
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
