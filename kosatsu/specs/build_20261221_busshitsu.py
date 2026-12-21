#!/usr/bin/env python3
"""2026-12-21 化学物質の法規制一覧（kappstore /busshitsu/・2,641物質）の驚きショート（記事: vibeblog の PHP 1本で2,641ページの記事と、X-Direct ブログの PRTR 対象物質とリスクアセスメント対象物の調べ方）。
1・6場面目は H3（明るい事務所で台帳とPCの一覧を見比べる人）、2〜5場面目は公開ページの画面。
事実は公開ページ・kappstore の busshitsu.php / kapp_busshitsu.php と、記事に書いた数え直しのものだけ。価格は書かない。物質の有害性・用途・取り扱い方は書かない。
画像は kkagaku-sales/kosatsu/caps_busshitsu.py。H3 のプロンプトは kkagaku-sales/kosatsu/h3_busshitsu_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_busshitsu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-busshitsu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-busshitsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-kagaku-busshitsu-houkisei-ichiran-php-2641-page-canonical.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="見る一覧は2つある",
         narration="PRTRの対象物質と、SDSを渡す義務の対象物は、別々の法令の一覧に載っています。片方だけ調べると、もう片方の届出や記録を見落とします。",
         reading="ピーアールティーアールの対象物質と、エスディーエスを渡す義務の対象物は、別々の法令の一覧に載っています。片方だけ調べると、もう片方の、とどけでや、記録を見落とします。",
         telops=["PRTRと【SDSの義務】", "一覧は【別々の法令】"]),
    dict(bg=f"{A}/s_index.jpg", bg_marks=[[14, 80, 956, 24]], kicker="1 1物質1ページに", headline="2641物質を束ねた",
         narration="化管法の649物質と、安衛法の一覧にだけある1,992物質。合わせて2,641物質を、1物質1ページにしました。",
         reading="かかんほうの、ろっぴゃくよんじゅうきゅう物質と、あんえいほうの一覧にだけある、せんきゅうひゃくきゅうじゅうに物質。合わせて、にせんろっぴゃくよんじゅういち物質を、いちぶっしつ、いちページにしました。",
         telops=["合わせて【2,641物質】", "【1物質1ページ】"]),
    dict(bg=f"{A}/s_toluene.jpg", bg_marks=[[14, 147, 776, 40], [14, 384, 776, 40]], kicker="2 2つの扱いを並べる", headline="トルエンは両方に",
         narration="トルエンは、化管法の第一種、政令番号1の347で、安衛則の別表第2の1437にも載っています。2つの扱いが1ページに並びます。",
         reading="トルエンは、かかんほうの第一種、せいれいばんごう、いちの、さんびゃくよんじゅうななで、あんえいそくの、べっぴょうだいにの、せんよんひゃくさんじゅうななにも載っています。二つの扱いが、いちページに並びます。",
         telops=["政令番号【1-347】", "安衛則 別表第2【1437】"]),
    dict(bg=f"{A}/s_1002.jpg", bg_marks=[[14, 229, 776, 83], [14, 467, 776, 41]], kicker="3 名前の字をそろえる", headline="ダッシュの字が違う",
         narration="同じ物でも、法令によって漢数字とダッシュの字が違います。字をそろえると、2つの一覧で結べる物が405から509に増えました。",
         reading="同じ物でも、法令によって、かんすうじと、ダッシュの字が違います。字をそろえると、二つの一覧で結べる物が、よんひゃくごから、ごひゃくきゅうに増えました。",
         telops=["漢数字と【ダッシュの字】", "【405→509】に増えた"]),
    dict(bg=f"{A}/s_disclaimer.jpg", bg_marks=[[14, 53, 776, 25], [14, 170, 776, 26]], kicker="4 載せるものを絞る", headline="番号と名称だけ",
         narration="載せるのは、番号と名称と、一覧に入る日だけ。CAS番号は再配布に許可が要るので載せず、結び付けは名称の一致による目安です。",
         reading="載せるのは、番号と名称と、一覧に入る日だけ。キャス番号は、再配布に許可が要るので載せず、結び付けは、名称の一致による目安です。",
         telops=["【番号と名称】だけ", "CASは【載せない】"]),
    dict(bg=H3, bg_start=4, kicker="化学物質の法規制一覧", headline="判断は管理者",
         narration="対象かどうかの最終判断は、化学物質管理者が行います。調べる入り口は、2,641物質の一覧で。続きは、エクスブリッジのブログで。",
         reading="対象かどうかの最終判断は、かがくぶっしつかんりしゃが行います。調べる入り口は、にせんろっぴゃくよんじゅういち物質の一覧で。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【化学物質管理者】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】PRTRとSDSの義務対象は別々の一覧｜化学物質の法規制一覧",
    "blog_url": BLOG,
    "summary": "化管法（PRTR）の指定化学物質と、労働安全衛生法でラベル表示・SDS 交付の義務の対象になる物（リスクアセスメント対象物）は、別々の法令の一覧に載っている。Kurage App Store の「化学物質の法規制一覧」は、化管法の 649 物質と安衛法の一覧にだけある 1,992 物質、合わせて 2,641 物質を1物質1ページにした。トルエンは化管法の第一種（政令番号 1-347）で、安衛則 別表第2 の 1437 にも載る。2つの一覧は法令の名称で結び、全角半角とダッシュの字をそろえると結べる物が 405 から 509 に増えた。載せるのは番号・名称・一覧に入る日だけで、CAS 番号は載せない。結び付けは目安で、最終判断は化学物質管理者。",
    "keywords": ["化学物質 法規制", "PRTR 対象物質", "リスクアセスメント対象物", "第一種指定化学物質", "化管法", "安衛法", "化学物質の法規制一覧"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
