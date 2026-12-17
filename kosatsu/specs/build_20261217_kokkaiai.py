#!/usr/bin/env python3
"""2026-12-17 電子書籍『AIで国会を読む ― 会議録で答弁・法案・財源を確かめる』の驚きショート（記事: vibeblog 2026-12-17-kokkai-kaigiroku-api-touben-kakunin）。
1・6場面目は H3（図書館で会議録の束の頁が光になってノートパソコンへ流れ込む）、2〜5場面目は国会トラッカー・記事の分類規則・国会ファクトの決まり・Mind の本のページ。
価格の欄・実在の議員名・顔・党名は映さない。事実は本の原稿（STYLE.md の確かめ済みの事実）と xb4g/giin・xb4g/fact のコードのものだけ。
画像は kurage/kosatsu/shot_20261217_kokkaiai.py → crop_20261217_kokkaiai.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_kokkaiai.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-kokkaiai"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kokkaiai-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-kokkai-kaigiroku-api-touben-kakunin.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの確かめ方", headline="答弁は原文で",
         narration="Xで見かけた国会の答弁は、本当にあったのか。国会の会議録なら、原文で確かめられます。",
         reading="エックスで見かけた国会の答弁は、本当にあったのか。国会の会議録なら、原文で確かめられます。",
         telops=["その答弁、【本当にあった？】", "会議録の【原文】で確かめる"]),
    dict(bg=f"{A}/s_tracker.jpg", bg_marks=[], kicker="1 会議録にはAPI", headline="発言を全部引ける",
         narration="本会議と委員会の発言は、国立国会図書館の会議録検索システムで公開され、APIでプログラムからも引けます。国会トラッカーは、これでテーマごとに質疑と答弁を集めます。",
         reading="本会議と委員会の発言は、国立国会図書館の会議録検索システムで公開され、エーピーアイでプログラムからも引けます。国会トラッカーは、これでテーマごとに質疑と答弁を集めます。",
         telops=["会議録は【APIで引ける】", "テーマごとに【質疑と答弁】"]),
    dict(bg=f"{A}/s_rules.jpg", bg_marks=[[91, 137, 296, 23]], kicker="2 だれの発言か", headline="601件中、質疑5件",
         narration="ある議員の全発言601件のうち、質疑は5件、残りは委員長としての進行でした。話者の書き方で分けないと、まったく違う人物像になります。",
         reading="ある議員の全発言、ろっぴゃくいっけんのうち、質疑はごけん、残りは委員長としての進行でした。話者の書き方で分けないと、まったく違う人物像になります。",
         telops=["全発言【601件】", "質疑は【5件】だけ"]),
    dict(bg=f"{A}/s_fact.jpg", bg_marks=[[40, 115, 660, 24], [40, 222, 770, 24]], kicker="3 AIは下書き", headline="判定ラベルなし",
         narration="AIに会議録から下書きを作らせ、引用は人が原文と一字一句照らします。デマや誤りのラベルは付けず、どの党も同じ決まりで扱います。",
         reading="エーアイに会議録から下書きを作らせ、引用は人が原文と一字一句照らします。デマや誤りのラベルは付けず、どの党も同じ決まりで扱います。",
         telops=["引用は【一字一句】照らす", "判定の【ラベルなし】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 AIが読める本", headline="AIで国会を読む",
         narration="会議録とAPIの読み方、3つのシステムの作り、AIに確かめさせる決まりを、1冊の本にまとめました。",
         reading="会議録とエーピーアイの読み方、3つのシステムの作り、エーアイに確かめさせる決まりを、いっさつの本にまとめました。",
         telops=["【Claude Code】が読める本", "【AIで国会を読む】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 国会トラッカー", headline="記録で確かめる",
         narration="うわさではなく、国会の記録で。AIと一緒に、原文までたどれます。続きは、エクスブリッジのブログで。",
         reading="うわさではなく、国会の記録で。エーアイと一緒に、原文までたどれます。続きは、エクスブリッジのブログで。",
         telops=["国会の【記録】で確かめる", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】国会の答弁は会議録の原文で確かめられる｜AIで国会を読む",
    "blog_url": BLOG,
    "summary": "X や報道で見かけた国会の答弁は、国立国会図書館の国会会議録検索システムの API で原文から確かめられる。発言を質疑・答弁・議事整理に分けないと件数が大きくずれ、ある議員は全発言601件のうち質疑が5件だった。AI に会議録から下書きを作らせ、引用は人が原文と一字一句照らし、判定のラベルは付けず、どの党も同じ決まりで扱う。電子書籍『AIで国会を読む』と Kurage 国会トラッカー・国会ファクトを1分で紹介するショート。",
    "keywords": ["国会会議録 検索", "国会 答弁 確認", "国会会議録 API", "ファクトチェック", "Kurage 国会トラッカー", "Kurage 国会ファクト", "AIで国会を読む", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
