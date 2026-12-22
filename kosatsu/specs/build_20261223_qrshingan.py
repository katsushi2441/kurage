#!/usr/bin/env python3
"""2026-12-23 QRコードの真贋判定（TOPPAN「MaskTone」の実証実験）の驚きショート。
記事: vibeblog「QRコードの真贋判定｜TOPPAN「MaskTone」の実証実験で発表されたこと・まだ分からないこと」。
事実は TOPPAN のニュースリリース（2026-12-09）に書かれていることだけ。一致度の図は当社が計算で作ったイメージだと必ず言う。価格は出さない。
1・6場面目は H3（机の上の箱の QR にスマホをかざす）、2〜5場面目は記事の表と図。
画像は kurage/kosatsu/assets/2026-12-23-qrshingan/caps.py。H3 のプロンプトは同じフォルダの h3_qrshingan_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_qrshingan.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-qrshingan"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-qrshingan-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-qr-code-shingan-hantei-toppan-masktone-jisshou.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="2026年12月9日の発表", headline="QRで模造品を見分ける",
         narration="TOPPANが、スマホでQRコードを読むだけで模造品を見分けるサービス、MaskToneの実証実験を始めると発表しました。",
         reading="トッパンが、スマホで、キューアールコードを読むだけで、もぞうひんを見分けるサービス、マスクトーンの実証実験を始めると発表しました。",
         telops=["【TOPPAN】が発表", "【MaskTone】の実証実験"]),
    dict(bg=f"{A}/s_facts.jpg", bg_marks=[[8, 170, 1080, 68], [8, 238, 1080, 82]], kicker="1 発表された仕組み", headline="特殊なインクは不要",
         narration="コピーすると崩れる細かい印刷の模様を、QRコードに組み合わせます。特殊なインクも、専用のアプリも使わず、スマホのブラウザで判定します。",
         reading="コピーすると崩れる、細かい印刷の模様を、キューアールコードに組み合わせます。特殊なインクも、専用のアプリも使わず、スマホのブラウザで判定します。",
         telops=["【コピーすると崩れる】模様", "【アプリ不要】ブラウザで判定"]),
    dict(bg=f"{A}/s_degrade.jpg", bg_marks=[[370, 398, 290, 36], [728, 398, 290, 36]], kicker="2 なぜ見分けられるか", headline="コピーは2回崩れる",
         narration="本物は1回刷っただけです。コピーは写して刷り直すので、崩れが2回重なります。この図は当社が計算で作ったイメージで、実際に刷って測ったものではありません。",
         reading="本物は、いっかい刷っただけです。コピーは、写して刷り直すので、崩れが、にかい重なります。この図は、当社が計算で作ったイメージで、実際に刷って測ったものではありません。",
         telops=["本物は【1回】刷っただけ", "コピーは崩れが【2回】重なる"]),
    dict(bg=f"{A}/s_mihappyou.jpg", bg_marks=[[8, 48, 1080, 64], [8, 156, 1080, 42]], kicker="3 まだ発表されていないこと", headline="精度の数字はまだ",
         narration="見分けられる割合の数字、対応するスマホの条件、印刷の解像度の条件は、まだ発表されていません。実証実験は2027年3月までです。",
         reading="見分けられる割合の数字、対応するスマホの条件、印刷の解像度の条件は、まだ発表されていません。実証実験は、にせんにじゅうななねん、さんがつまでです。",
         telops=["【見分けられる割合】は未発表", "実証は【2027年3月】まで"]),
    dict(bg=f"{A}/s_houhou.jpg", bg_marks=[[20, 58, 1090, 64]], kicker="4 模様だけに頼らない", headline="照会の記録を重ねる",
         narration="精巧なコピーは見分けにくくなります。同じ番号が何度も、離れた場所から照会されたら知らせる、照会の記録を重ねておくのが安全です。",
         reading="精巧なコピーは、見分けにくくなります。同じ番号が何度も、離れた場所から照会されたら知らせる、照会の記録を重ねておくのが安全です。",
         telops=["【精巧なコピー】は見分けにくい", "【照会の記録】を重ねる"]),
    dict(bg=H3, bg_start=4, kicker="QRコードの真贋判定", headline="先に確かめること",
         narration="自社の印刷で細かい模様が刷れるか、お客様のスマホで写るか。導入の前に確かめることをまとめました。続きは、エクスブリッジのブログで。",
         reading="自社の印刷で、細かい模様が刷れるか、お客様のスマホで写るか。導入の前に確かめることをまとめました。続きは、エクスブリッジのブログで。",
         telops=["【自社の印刷】で刷れるか", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】QRコードで模造品を見分ける？｜TOPPANが実証実験",
    "blog_url": BLOG,
    "summary": "TOPPAN株式会社が2026年12月9日に、スマートフォンで QRコードを読み取るだけで模造品を見分けるサービス「MaskTone（マスクトーン）」の実証実験を始めると発表した。コピーすると崩れる細かい印刷の模様を QRコードに組み合わせ、撮った画像を解析して判定する。特殊なインク・ホログラム・IC タグ・専用のアプリは使わず、スマホのブラウザで判定する。実証実験は2026年12月から2027年3月まで、提供は2027年度から順次の予定。見分けられる割合・対応するスマホ・印刷の条件はまだ発表されていない。本物は1回刷っただけ、コピーは写して刷り直すので崩れが2回重なる、という見分け方の考え方と、導入の前に印刷とスマホの側で確かめること、照会の記録と重ねて使うことを記事にまとめた。",
    "keywords": ["真贋判定", "QRコード", "TOPPAN", "MaskTone", "模造品対策", "偽造防止", "コピー検知パターン"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
