#!/usr/bin/env python3
"""2026-12-20 Kurage 危険物 指定数量台帳の驚きショート（記事: vibeblog の指定数量の倍数の記事と、X-Direct ブログの指定数量とは）。
1・6場面目は H3（塗料の倉庫で、缶やドラムが灯って光が集まる）、2〜5場面目は公開デモ（架空の「くらげ塗装工業」）の画面。
事実は kkikenbutsu の README・docs/03_houki.md・デモのものだけ。価格は書かない。
画像は kkikenbutsu-sales/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_kikenbutsu.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-kikenbutsu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kikenbutsu-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-shitei-suuryou-baisuu-keisan-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="半分と半分で1倍",
         narration="ガソリン100リットルは指定数量の半分、灯油500リットルも半分。どちらも足りないように見えますが、同じ場所に置くと、足して1倍。指定数量以上として扱われます。",
         reading="ガソリンひゃくリットルは、していすうりょうの半分。とうゆごひゃくリットルも半分。どちらも足りないように見えますが、同じ場所に置くと、足していちばい。していすうりょう以上として扱われます。",
         telops=["1つずつなら【半分】", "足すと【1倍】"]),
    dict(bg=f"{A}/s_t4.jpg", bg_marks=[], kicker="1 第4類は引火点で決まる", headline="50Lから1万L",
         narration="塗料やシンナーの第4類は、引火点で品名が決まり、指定数量が50リットルから1万リットルまで変わります。同じ第一石油類でも、水に溶けるかで2倍違います。",
         reading="とりょうやシンナーの、だいよんるいは、いんかてんで品名が決まり、していすうりょうが、ごじゅうリットルから、いちまんリットルまで変わります。同じ、だいいちせきゆるいでも、水に溶けるかで、にばい違います。",
         telops=["品名は【引火点】で決まる", "指定数量は【50L〜1万L】"]),
    dict(bg=f"{A}/s_items.jpg", bg_marks=[[725, 220, 170, 32]], kicker="2 kgで買った塗料も", headline="比重で換算",
         narration="塗料はキログラムで買うのに、第4類の指定数量はリットル。比重を入れれば換算して、場所ごとに在庫割る指定数量を足します。",
         reading="とりょうはキログラムで買うのに、だいよんるいの、していすうりょうはリットル。ひじゅうを入れればかんさんして、場所ごとに、ざいこわる、していすうりょうを足します。",
         telops=["kgで買って【Lで数える】", "【比重】で自動換算"]),
    dict(bg=f"{A}/s_home.jpg", bg_marks=[[14, 210, 1024, 94]], kicker="3 保管場所ごとに", headline="超えそうが上に",
         narration="作業場にシンナーがたまって、少量危険物の届出の範囲に近づくと、超えそうな場所として一覧の上に出ます。",
         reading="さぎょうばにシンナーがたまって、しょうりょうきけんぶつの、とどけでの範囲に近づくと、超えそうな場所として、一覧の上に出ます。",
         telops=["作業場に【たまる】", "超えそうな場所が【上に出る】"]),
    dict(bg=f"{A}/s_chart.jpg", bg_marks=[], kicker="4 入出庫のたびに", headline="倍数が残る",
         narration="入れる、使う、捨てる、棚卸しのたびに、そのときの倍数が記録に残り、推移をグラフで見られます。",
         reading="入れる、使う、捨てる、たなおろしのたびに、そのときの、ばいすうが記録に残り、すいいをグラフで見られます。",
         telops=["そのときの【倍数を記録】", "推移は【グラフ】で"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 危険物 指定数量台帳", headline="倍数は目安",
         narration="区分は倍数から出した目安で、届出や許可は所轄の消防に確認します。その確認の下書きを、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="区分は、ばいすうから出した目安で、とどけでや許可は、しょかつの消防に確認します。その確認の下書きを、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["届出は【所轄の消防に確認】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】指定数量の半分と半分で1倍｜危険物の倍数の計算",
    "blog_url": BLOG,
    "summary": "ガソリン100L（指定数量200L）と灯油500L（指定数量1,000L）は、それぞれ指定数量の半分でも、同じ場所に置くと足して1.0倍で指定数量以上になる（消防法第10条第2項）。第4類は引火点で品名が決まり指定数量は50L〜10,000L。kg で持つ塗料は比重で換算する。保管場所ごとに倍数を自動で計算する Kurage 危険物 指定数量台帳を1分で紹介するショート。区分は目安で、届出・許可は所轄の消防に確認。",
    "keywords": ["指定数量", "指定数量の倍数", "指定数量 計算", "引火点", "危険物 第4類", "第4類危険物 一覧", "少量危険物", "Kurage 危険物 指定数量台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
