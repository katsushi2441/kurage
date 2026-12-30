#!/usr/bin/env python3
"""2026-12-30 電子書籍『ハンドメイド作家から雑貨メーカーになる方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の品と数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_handmade_maker_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-handmade-maker-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-handmade-maker-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="作家から雑貨メーカーへ", headline="卸していくら残るか",
         narration="お店から、うちにも置きたいと言われた。卸値は、いくらにすればよいでしょう。まず、卸して1ついくら残るかを出します。",
         reading="お店から、うちにも置きたい、と言われた。おろしねは、いくらにすればよいでしょう。まず、おろして、ひとつ、いくら残るかを出します。",
         telops=["お店から【置きたい】と言われた", "卸して【いくら残る】"]),
    dict(bg=f"{A}/s_pouch.png", bg_marks=[], kicker="1 1品だけ調べる", headline="卸すと120円",
         narration="たとえば3,800円のポーチ。直に売れば1,640円残るのに、6掛けで卸すと、残りは120円でした。自分が作る45分を入れた数です。架空の例です。",
         reading="たとえば、さんぜんはっぴゃくえんのポーチ。じかに売れば、せんろっぴゃくよんじゅうえん残るのに、ろくがけでおろすと、残りは、ひゃくにじゅうえんでした。自分が作る、よんじゅうごふんを入れた数です。架空の例です。",
         telops=["直に売ると【1,640円】", "卸すと【120円】"]),
    dict(bg=f"{A}/s_kagen.png", bg_marks=[], kicker="2 下限を出す", headline="足さずに割る",
         narration="3割残したいなら、かかるお金を、残す分を引いた割合で割ります。この例の卸値の下限は3,086円。いまの卸値では足りません。",
         reading="さんわり残したいなら、かかるお金を、残す分を引いた割合で割ります。この例の、おろしねの下限は、さんぜんはちじゅうろくえん。いまのおろしねでは、足りません。",
         telops=["残す分で【割る】", "卸値の下限は【3,086円】"]),
    dict(bg=f"{A}/s_koutei.png", bg_marks=[], kicker="3 作り方を紙にする", headline="工程表から工賃",
         narration="作る順番を1行ずつ書き、自分がやるか、人に頼むかを決めます。頼む分の時間から、工賃の目安が出ます。上代も見直すと、残りが変わります。",
         reading="作る順番を、いちぎょうずつ書き、自分がやるか、人に頼むかを決めます。頼む分の時間から、こうちんの目安が出ます。じょうだいも見直すと、残りが変わります。",
         telops=["【自分か、頼むか】を1行ずつ", "頼む時間から【工賃の目安】"]),
    dict(bg=f"{A}/s_an.png", bg_marks=[], kicker="4 品が増えたら", headline="AIは案まで",
         narration="品が増えたら、かかるお金といまの卸値を突き合わせます。AIが出すのは案まで。卸値を決めるのは、作る人です。",
         reading="品が増えたら、かかるお金と、いまのおろしねを突き合わせます。エーアイが出すのは、案まで。おろしねを決めるのは、作る人です。",
         telops=["下限より安い品が【並ぶ】", "決めるのは【作る人】"]),
    dict(bg=H3, bg_start=4, kicker="ハンドメイド作家から雑貨メーカーになる方法", headline="下書きを公開中",
         narration="人に頼むとき、お店に卸すときの決まりは、確かめる先を本にまとめました。続きは、エクスブリッジのブログで。",
         reading="人に頼むとき、お店におろすときの決まりは、確かめる先を、本にまとめました。続きは、エクスブリッジのブログで。",
         telops=["決まりは【確かめる先】を本に", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "直に売れば残るポーチが卸すと120円｜電子書籍『ハンドメイド作家から雑貨メーカーになる方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-handmade-oroshine-genka-koutei-gaichuu-ai.html",
     "summary": "電子書籍『ハンドメイド作家から雑貨メーカーになる方法』の紹介。自分の時間まで入れて1つ作るのにかかるお金を出し、卸値の下限を割り算で決める。作る順番を工程表にして、人に頼む分の工賃の目安を出す。品が増えたら価格表を点検し、AIは卸値の案まで、決めるのは作る人。画面の品と数はすべて架空。",
     "keywords": ["ハンドメイド", "卸値", "掛け率", "原価計算", "外注", "雑貨メーカー", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
