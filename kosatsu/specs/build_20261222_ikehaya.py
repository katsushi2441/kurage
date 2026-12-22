#!/usr/bin/env python3
"""2026-12-22 電子書籍『イケハヤと CryptoNinja』の驚きショート。
推測しない・判定しない・家族/住まい/健康を言わない・高知は拠点を移したとだけ・NFT の値段や投資の勧めを言わない・
人物の写真や CryptoNinja のキャラクター/ロゴを使わない（kbook-ikehaya/STYLE.md）。価格は言わない。
1・6場面目は H3（夕方の机と本と画面、窓の外の山。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_ikehaya.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-ikehaya"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ikehaya-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="本人の言葉と報道で", headline="イケハヤとは",
         narration="イケハヤ氏は何をしてきた人なのか。本人の発信と報道だけで、確かめ直しました。",
         reading="イケハヤ氏は、何をしてきた人なのか。本人の発信と報道だけで、確かめ直しました。",
         telops=["【イケハヤ】とは", "【本人の発信と報道】だけで"]),
    dict(bg=f"{A}/s_ayumi.jpg", bg_marks=[], kicker="2011年〜2026年", headline="ブログからAIへ",
         narration="2011年にプロブロガーとして独立し、2014年に高知へ拠点を移し、2021年にCryptoNinja。2026年はAIでゲームを作っています。",
         reading="にせんじゅういちねんに、プロブロガーとして独立し、にせんじゅうよねんに、高知へ拠点を移し、にせんにじゅういちねんに、クリプトニンジャ。にせんにじゅうろくねんは、エーアイでゲームを作っています。",
         telops=["2014年に【高知へ】", "2021年に【CryptoNinja】"]),
    dict(bg=f"{A}/s_cryptoninja.jpg", bg_marks=[], kicker="作り方が珍しい", headline="ファンアートを商用OK",
         narration="CryptoNinjaは、ファンが描いた絵を許しなく売ってよい、と最初から決めました。そこからアニメやゲームが生まれています。",
         reading="クリプトニンジャは、ファンが描いた絵を、許しなく売ってよい、と最初から決めました。そこから、アニメやゲームが生まれています。",
         telops=["ファンアートを【商用OK】", "アニメと【ゲーム】へ"]),
    dict(bg=f"{A}/s_iibun.jpg", bg_marks=[], kicker="2024年5月", headline="NFTが消えた？",
         narration="NFTが消えた、という投稿に、イケハヤ氏は、移すときに連絡している、と返しました。連絡と了承は同じではありません。本では言い分を並べるだけにしました。",
         reading="エヌエフティーが消えた、という投稿に、イケハヤ氏は、移すときに連絡している、と返しました。連絡と了承は、同じではありません。本では、言い分を並べるだけにしました。",
         telops=["【連絡】と【了承】は別", "言い分を【並べるだけ】"]),
    dict(bg=f"{A}/s_ai.jpg", bg_marks=[], kicker="2025年から", headline="AIでゲームとスクール",
         narration="2026年は、AIを相棒に作ったRPG、月蝕綺譚を配信し、AIの学習サイト、明鏡も開いています。",
         reading="にせんにじゅうろくねんは、エーアイを相棒に作ったアールピージー、げっしょくきたんを配信し、エーアイの学習サイト、めいきょうも開いています。",
         telops=["AIで【月蝕綺譚】", "学習サイト【明鏡】"]),
    dict(bg=H3, bg_start=4, kicker="イケハヤと CryptoNinja", headline="歩みを1冊に",
         narration="ブログからNFT、アニメ、AIまで。1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="ブログから、エヌエフティー、アニメ、エーアイまで。いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【イケハヤと CryptoNinja】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】イケハヤのCryptoNinjaはファンアート商用OK｜イケハヤと CryptoNinja",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-ikehaya-cryptoninja-nani-wo-shitekita.html",
    "summary": "イケハヤ（イケダハヤト）氏は、2011年にプロブロガーとして独立し、2014年に高知へ拠点を移し、2021年に NFT の CryptoNinja を立ち上げた。CryptoNinja はファンアートの商用利用を許しなくOKとし、そこからアニメやゲームが生まれた。2024年5月の NFT の件は言い分を判定せずに並べ、2026年の AI の RPG『月蝕綺譚』と学習サイト「明鏡」まで、本人の発信と報道だけでたどった電子書籍『イケハヤと CryptoNinja』を1分で紹介するショート。",
    "keywords": ["イケハヤ", "イケダハヤト", "CryptoNinja", "NinjaDAO", "NFT", "月蝕綺譚", "明鏡", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
