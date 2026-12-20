#!/usr/bin/env python3
"""2026-12-21 Kurage 分析データ台帳の論文用の機能の驚きショート（記事: vibeblog の ronbun-zu-chromatogram-kasanegaki-svg）。
1・6場面目は H3（朝の研究室の机・光るクロマトグラムが重なって論文の図になる。人・文字は写さない）、2〜5場面目は公開のデモの画面。
画像は kbunseki-sales/kosatsu/shots_ronbun.py で撮り、切り出しは assets/2026-12-21-ronbun/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_ronbun.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-ronbun"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ronbun-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-ronbun-zu-chromatogram-kasanegaki-svg.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="論文の図が台帳から",
         narration="分析機器のデータを残す台帳から、論文にそのまま載せられる図が出せるようになりました。",
         reading="分析機器のデータを残す台帳から、論文にそのまま載せられる図が、出せるようになりました。",
         telops=["分析データの【台帳から】", "論文に載る【図が出る】"]),
    dict(bg=f"{A}/s_compare.jpg", bg_marks=[], kicker="1 試料をまたいで", headline="12本まで重ねる",
         narration="試料をまたいで、クロマトグラムを12本まで重ねられます。横軸の違うデータは、重ねずに止めます。",
         reading="試料をまたいで、クロマトグラムを、じゅうにほんまで重ねられます。横軸の違うデータは、重ねずに止めます。",
         telops=["クロマトグラムを【12本まで】", "横軸が違えば【止める】"]),
    dict(bg=f"{A}/s_fig85.jpg", bg_marks=[], kicker="2 投稿先の幅で", headline="幅85mmのSVG",
         narration="図は、雑誌の1段組の85ミリと、2段組の170ミリの幅で、SVGで保存します。英語の軸や白黒にもできます。",
         reading="図は、雑誌のいちだんぐみの、はちじゅうごミリと、にだんぐみの、ひゃくななじゅうミリの幅で、エスブイジーで保存します。英語の軸や、白黒にもできます。",
         telops=["1段組【85mm】・2段組【170mm】", "英語の軸と【白黒】も"]),
    dict(bg=f"{A}/s_matrix.jpg", bg_marks=[], kicker="3 統計に渡す", headline="試料×化合物の表",
         narration="試料ごとの化合物の面積や、元素の量を1つの表にして、CSVで出します。統計のソフトにそのまま渡せます。",
         reading="試料ごとの化合物の面積や、元素の量を、ひとつの表にして、シーエスブイで出します。統計のソフトに、そのまま渡せます。",
         telops=["試料×化合物の【量の表】", "CSVで【統計のソフトへ】"]),
    dict(bg=f"{A}/s_methods.jpg", bg_marks=[], kicker="4 方法も残す", headline="実験方法の下書き",
         narration="測定の条件と解析の記録から、実験方法のひな形を書き出します。元データ一式は、SHA-256付きのzipにまとめます。",
         reading="測定の条件と、解析の記録から、実験方法のひな形を書き出します。元データ一式は、シャーにごろく付きの、ジップにまとめます。",
         telops=["条件から【実験方法のひな形】", "補足資料は【zip】で"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 分析データ台帳", headline="残すのは台帳",
         narration="解析は研究者のソフトで、残して図と表にするのは台帳で。続きは、エクスブリッジのブログで。",
         reading="解析は研究者のソフトで、残して、図と表にするのは台帳で。続きは、エクスブリッジのブログで。",
         telops=["解析は【研究者のOSS】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】論文の図、分析データの台帳から出せる？クロマトグラムを重ねて幅85mmのSVGに",
    "blog_url": BLOG,
    "summary": "分析機器のデータを試料ごとに残す Kurage 分析データ台帳に、論文を書くときの機能を足した。試料をまたいでクロマトグラムを12本まで重ね、雑誌の1段組（85mm）・2段組（170mm）の幅の SVG で保存できる。英語の軸と白黒も選べる。試料 × 化合物・元素の量の表を CSV で出し、測定の条件と解析の記録から実験方法のひな形を書き出し、元データ一式を SHA-256 付きの zip にまとめる。解析は研究者の OSS、残して図と表にするのは台帳、という分け方を1分で紹介するショート。",
    "keywords": ["クロマトグラム 重ね書き", "論文 図", "SVG", "GC-MS", "HPLC", "補足資料", "実験方法", "Kurage 分析データ台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
