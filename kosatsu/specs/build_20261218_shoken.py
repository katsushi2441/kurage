#!/usr/bin/env python3
"""2026-12-18 電子書籍『AI駆動 出店・商圏分析の始め方』の驚きショート（記事: vibeblog 2026-12-18-shoken-bunseki-ai-suuji-wo-tsukurasenai）。
1・6場面目は H3（駅前の空き店舗の前で、道に沿って光の線が広がる）、2〜5場面目は Kurage 商圏分析の公開版・Kurage 出店・商圏AIチャットのデモ・Mind の本のページ（価格の欄は外す）。
事実は kshoken・kshoken-ai のコードと kshoken-ai/outputs/MEASURE.md・kbook-shoken/notes/MEASURE_BOOK.md のものだけ。画像は kbook-shoken/kosatsu/caps.py・crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261218_shoken.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-18-shoken"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-shoken-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-18-shoken-bunseki-ai-suuji-wo-tsukurasenai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの作り方", headline="数字はAIに作らせない",
         narration="出店の候補地を、AIに相談できるシステムを作りました。ただし、数字はAIに作らせません。",
         reading="出店の候補地を、エーアイに相談できるシステムを作りました。ただし、数字はエーアイに作らせません。",
         telops=["出店の候補地を【AIに相談】", "数字は【作らせない】"]),
    dict(bg=f"{A}/s_map.jpg", bg_marks=[], kicker="1 道路に沿った到達圏", headline="円ではなく道で",
         narration="住所から、道路を歩いて10分で届く範囲を出し、国勢調査の500m四方の区画を重なった面積で割り振って、人口と事業所の数を出します。",
         reading="住所から、道路を歩いて十分で届く範囲を出し、国勢調査の五百メートル四方の区画を、重なった面積で割り振って、人口と事業所の数を出します。",
         telops=["道路で【徒歩10分】", "国勢調査の【500mメッシュ】"]),
    dict(bg=f"{A}/s_cafe.jpg", bg_marks=[], kicker="2 AIは言い換えるだけ", headline="数字は公開データ",
         narration="数字は国の公開データの値だけ。そこから決まりで文を作り、AIはその文を言い換えるだけです。材料に無い数字が答えにあれば、機械が見つけて出しません。",
         reading="数字は国の公開データの値だけ。そこから決まりで文を作り、エーアイはその文を言い換えるだけです。材料に無い数字が答えにあれば、機械が見つけて出しません。",
         telops=["数字は【公開データ】だけ", "材料に無い数字は【出さない】"]),
    dict(bg=f"{A}/s_uriage.jpg", bg_marks=[[80, 100, 900, 34]], kicker="3 売上は答えない", headline="判断するのは人",
         narration="ラーメン屋の売上はいくら、出店すべき、と聞くと、売上の予測や出店の判断はできません、と最初に答えます。",
         reading="ラーメン屋の売上はいくら、出店すべき、と聞くと、売上の予測や出店の判断はできません、と最初に答えます。",
         telops=["売上の予測は【しない】", "判断するのは【人】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 作り方を本に", headline="AIが読める本",
         narration="都心の駅前から山あいまで、7つの場面で確かめた結果と作り方を、AIが読める電子書籍にまとめました。",
         reading="都心の駅前から山あいまで、ななつの場面で確かめた結果と作り方を、エーアイが読める電子書籍にまとめました。",
         telops=["【7つの場面】で確かめた", "【AI駆動 出店・商圏分析の始め方】"]),
    dict(bg=H3, bg_start=4, kicker="出店・商圏AIチャット", headline="出店の材料をそろえる",
         narration="出店の材料は国の公開データで、判断は人が。続きは、エクスブリッジのブログで。",
         reading="出店の材料は国の公開データで、判断は人が。続きは、エクスブリッジのブログで。",
         telops=["材料は【公開データ】で", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】出店の候補地をAIに相談、でも数字はAIに作らせない｜AI駆動 出店・商圏分析の始め方",
    "blog_url": BLOG,
    "summary": "出店の候補地の住所から、道路に沿った徒歩・車の到達圏に住む人・働く人・事業所の数、近くの地価、用途地域を国の公開データで集め、AI に説明させる。数字は公開データの値だけで、決まりで作った文を AI は言い換えるだけ。材料に無い数字や「出店すべき」は機械で点検し、売上の予測や出店の判断はしない。電子書籍『AI駆動 出店・商圏分析の始め方』と見本の Kurage 出店・商圏AIチャットを1分で紹介するショート。",
    "keywords": ["商圏分析 AI", "出店 候補地", "国勢調査 500mメッシュ", "到達圏", "用途地域", "Kurage 出店・商圏AIチャット", "AI駆動 出店・商圏分析の始め方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
