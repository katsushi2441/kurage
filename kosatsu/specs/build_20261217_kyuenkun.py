#!/usr/bin/env python3
"""2026-12-17 防煙マスク「救煙くんマスク」10個セットの驚きショート（記事: X-Direct ブログ exdirect.net/guide/bouen-mask-kyuenkun-kasai-hinan）。
1・6場面目は H3（煙の流れる夜の廊下を、床の誘導灯に沿って明るい出口へ・人は出さない）、2〜5場面目は記事と商品ページの画面（価格の欄は外す）。
事実はメーカーの資料（kvcart-sales/kyuenkun_20261216/dl/mask.pdf）と商品ページのものだけ。価格・仕入先は書かない。効果を保証する言い方をしない。
画像は kvcart-sales/guide_kyuenkunmask_20261217/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_kyuenkun.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-kyuenkun"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kyuenkun-8s.mp4"
BLOG = "https://www.exdirect.net/guide/bouen-mask-kyuenkun-kasai-hinan"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="マスクが酸素を作る",
         narration="火災の煙の中を避難するためのマスクに、酸素を作る装置が入っています。メーカーの資料では、息に含まれる二酸化炭素と湿気から酸素を作り、15分以上使えます。",
         reading="火災の煙の中を避難するためのマスクに、さんそを作る装置が入っています。メーカーの資料では、息に含まれる、にさんかたんそと、しっけから、さんそを作り、じゅうごふん以上使えます。",
         telops=["息から【酸素を作る】", "【15分以上】使える"]),
    dict(bg=f"{A}/s_o2.jpg", bg_marks=[], kicker="1 内側の四角い部品", headline="酸素発生装置",
         narration="開発のきっかけは、2003年に韓国の大邱で起きた地下鉄の火災です。マスクの内側にある四角い部品が、酸素発生装置です。",
         reading="開発のきっかけは、にせんさんねんに、韓国のテグで起きた、地下鉄の火災です。マスクの内側にある、しかくい部品が、さんそはっせいそうちです。",
         telops=["きっかけは【地下鉄の火災】", "内側に【酸素発生装置】"]),
    dict(bg=f"{A}/s_filter.jpg", bg_marks=[], kicker="2 5層のフィルター", headline="有毒ガスを遮る",
         narration="生地は、KF94のフィルターと活性炭を含む生地を重ねた5層です。一酸化炭素やシアン化水素など4種類のガスで、メーカーは破過濃度試験を行っています。",
         reading="生地は、ケーエフきゅうじゅうよんのフィルターと、かっせいたんを含む生地を重ねた、ごそうです。いっさんかたんそや、シアンかすいそなど、よんしゅるいのガスで、メーカーは、はかのうど試験を行っています。",
         telops=["KF94と活性炭の【5層】", "【4種類のガス】で試験"]),
    dict(bg=f"{A}/s_howto.jpg", bg_marks=[], kicker="3 使い方は4つ", headline="2〜3秒で着ける",
         narration="使い方は、袋を開けて、酸素発生器のカバーをはがし、顔に密着させて、低い姿勢で避難する、の4つです。メーカーは、2〜3秒で使えるとしています。",
         reading="使い方は、袋を開けて、さんそはっせいきのカバーをはがし、顔にみっちゃくさせて、低い姿勢で避難する、のよっつです。メーカーは、にさんびょうで使えるとしています。",
         telops=["開ける・はがす・【着ける】", "【2〜3秒】で使える"]),
    dict(bg=f"{A}/s_place.jpg", bg_marks=[], kicker="4 会社の備えに", headline="10個を配って置く",
         narration="X-Directでは、10個入りのセットで扱っています。事務所のデスクや工場、寮、宿泊施設など、人のいる場所の近くに分けて置けます。",
         reading="エックスダイレクトでは、じっこいりのセットで扱っています。事務所のデスクや、こうじょう、りょう、しゅくはくしせつなど、人のいる場所の近くに分けて置けます。",
         telops=["【10個入り】のセット", "事務所・工場・【寮】に"]),
    dict(bg=H3, bg_start=4, kicker="防煙マスク 救煙くんマスク", headline="煙の中を出口へ",
         narration="日本では、2026年の冬に販売が始まった新しい防煙マスクです。続きは、エクスブリッジのブログで。",
         reading="日本では、にせんにじゅうろくねんの冬に販売が始まった、新しい、ぼうえんマスクです。続きは、エクスブリッジのブログで。",
         telops=["【2026年冬】に販売開始", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】息から酸素を作るマスク｜防煙マスク「救煙くんマスク」で火災の煙の中を避難",
    "blog_url": BLOG,
    "summary": "GoodAgency の防煙マスク「救煙くんマスク」は、息に含まれる二酸化炭素と湿気との化学反応で酸素を作る装置を内蔵し、メーカーの資料では15分以上使える。KF94 と活性炭を重ねた5層のフィルター、2〜3秒で着けられる4つの手順、会社の事務所・工場・寮に10個入りのセットで備える使い方を1分で紹介するショート。",
    "keywords": ["防煙マスク", "火災 避難 マスク", "救煙くん", "救煙くんマスク", "酸素発生マスク", "防災用品", "GoodAgency", "X-Direct"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
