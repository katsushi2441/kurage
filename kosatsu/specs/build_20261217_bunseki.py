#!/usr/bin/env python3
"""2026-12-17 Kurage 分析データ台帳（kbunseki）の驚きショート。
1・6場面目は H3（夜の分析室。GC・LC・SEM から光の糸が1冊の台帳へ流れる）、
2〜5場面目はデモ（proto.exbridge.jp/kbunseki/）の画面: 試料の画面・GC-MS の TIC・SEM の像と条件・EDS／「Si」で探す。
画面の撮り方は kbunseki-sales/kosatsu/caps.py・crop.py。数字・事実は kbunseki の README・docs と記事のものだけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_bunseki.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-bunseki"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-bunseki-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-bunseki-data-kanri-gcms-hplc-sem-eds.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの分析データ管理", headline="機器ごとの結果を1冊に",
         narration="GC-MS、HPLC、SEM、EDS。結果は機器ごとのパソコンとUSBメモリに分かれています。それを試料ごとの台帳に、まとめて取り込むシステムを開発しました。",
         reading="ジーシーエムエス、エイチピーエルシー、セム、イーディーエス。結果は、機器ごとのパソコンと、ユーエスビーメモリに分かれています。それを、試料ごとの台帳に、まとめて取り込むシステムを開発しました。",
         telops=["結果は【機器ごと】にばらばら", "【試料ごとの台帳】にまとめる"]),
    dict(bg=f"{A}/s_sample.jpg", bg_marks=[], kicker="1 まとめてドラッグ", headline="形式は中身で見分ける",
         narration="機器が書き出したファイルを、まとめてドラッグするだけ。拡張子が同じでも、ファイルの中身で形式を見分けて、試料ごとに並べます。",
         reading="機器が書き出したファイルを、まとめてドラッグするだけ。拡張子が同じでも、ファイルの中身で形式を見分けて、試料ごとに並べます。",
         telops=["ファイルを【まとめてドラッグ】", "形式は【中身で見分ける】"]),
    dict(bg=f"{A}/s_gcms.jpg", bg_marks=[], kicker="2 GC-MS", headline="メーカーのソフトなしで",
         narration="島津のGCMSsolutionやLabSolutionsの書き出し、AIAのnetCDFを、機器メーカーのソフトを使わずに読みます。クロマトグラムとピーク、マススペクトルが出ます。",
         reading="島津の、ジーシーエムエス、ソリューションや、ラボソリューションズの書き出し、エーアイエーの、ネットシーディーエフを、機器メーカーのソフトを使わずに読みます。クロマトグラムとピーク、マススペクトルが出ます。",
         telops=["【メーカーのソフト】を使わない", "クロマトグラムと【マススペクトル】"]),
    dict(bg=f"{A}/s_sem.jpg", bg_marks=[], kicker="3 SEM", headline="像と撮影の条件を組に",
         narration="日本電子のSEMは、画像と同じ名前の条件のファイルを組にします。倍率や加速電圧と並べ、1画素の長さは保存した画像の大きさに合わせて換算します。",
         reading="日本電子の、セムは、画像と同じ名前の、条件のファイルを組にします。倍率や、加速電圧と並べ、いち画素の長さは、保存した画像の大きさに合わせて、換算します。",
         telops=["画像と【条件のファイル】を組に", "1画素の長さを【換算し直す】"]),
    dict(bg=f"{A}/s_find.jpg", bg_marks=[], kicker="4 過去の試料を探す", headline="元素や化合物名で探す",
         narration="去年、同じものが出た試料があったはず。化合物名や元素記号で探すと、候補に出たピークや山が、試料ごとに一覧で出ます。",
         reading="去年、同じものが出た試料があったはず。化合物名や、元素記号で探すと、候補に出たピークや山が、試料ごとに一覧で出ます。",
         telops=["【元素記号】で探す", "【過去の試料】が一覧で出る"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 分析データ台帳", headline="探すのは、台帳から",
         narration="同定はせず、決めるのは人。そのかわり、過去の結果をすぐ探せます。Kurage 分析データ台帳。続きは、エクスブリッジのブログで。",
         reading="同定はせず、決めるのは人。そのかわり、過去の結果を、すぐ探せます。クラゲ、分析データ台帳。続きは、エクスブリッジのブログで。",
         telops=["【決めるのは人】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】GC-MS・SEM・EDSの結果を1冊の台帳に｜Kurage 分析データ台帳",
    "blog_url": BLOG,
    "summary": "GC-MS・HPLC・SEM・EDS が書き出したファイルを、試料ごとの台帳に取り込む分析データ管理システム。形式はファイルの中身で見分け、島津 GCMSsolution・LabSolutions の ASCII、AIA（netCDF）、日本電子 SEM の条件ファイル、EMSA を機器メーカーのソフトなしで読む。化合物名や元素で過去の試料を探せる。Kurage 分析データ台帳を1分で紹介するショート。",
    "keywords": ["分析データ管理", "Kurage 分析データ台帳", "GC-MS", "HPLC", "SEM", "EDS", "試料管理", "GCMSsolution"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
