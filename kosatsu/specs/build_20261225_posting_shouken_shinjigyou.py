#!/usr/bin/env python3
"""2026-12-25 電子書籍『ポスティング会社が始める商圏分析つき配布報告サービス』（シリーズ「AI時代に挑戦すべき新規事業」25冊目）の驚きショート。
切り口は「チラシを配る会社が、配る町を数字で提案し、配った結果を報告する役目まで引き受けられる」。1・6場面目は H3（住宅街の配布）、
2場面目は商圏分析の公開ページ、3場面目は公開中のポスティング記録に第12章の町のデータを入れて手元で動かした画面（見本の記録）、
4場面目は本の報告書の見本（架空の塾）、5場面目は Mind の本のページ（価格の欄は外した）。
反響・来店の数を約束しない。価格と実在の社名は出さない。画像は kbook-…/kosatsu/caps.py・cap_posting.py → crop.py。
H3 のプロンプトは kposting-sales/kosatsu/h3_postingshouken_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-posting-shouken-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-postingshouken-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-posting-shouken-shinjigyou-haifu-houkoku-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="配る町を数字で選ぶ",
         narration="チラシを配る会社に、どの町に配ればいいですかと聞いてみてください。その答えを、国の公開データの数字で出せる時代になりました。",
         reading="チラシを配る会社に、どの町に配ればいいですか、と聞いてみてください。その答えを、国の公開データの数字で、出せる時代になりました。",
         telops=["チラシは【どの町】に配る？", "【国の公開データ】で選ぶ"]),
    dict(bg=f"{A}/s_shoken.jpg", bg_marks=[[212, 85, 200, 82]], kicker="1 配る前に調べる", headline="徒歩10分に何世帯？",
         narration="店の住所を入れると、歩いて10分で来られる範囲を、道に沿って計算します。この町なら、4373世帯。配る部数を、ここから決められます。",
         reading="店の住所を入れると、歩いてじゅっぷんで来られる範囲を、道に沿って計算します。この町なら、よんせん、さんびゃく、ななじゅうさん世帯。配る部数を、ここから決められます。",
         telops=["【徒歩10分】の範囲", "この町は【4,373世帯】"]),
    dict(bg=f"{A}/s_posting.jpg", bg_marks=[[578, 72, 352, 62]], kicker="2 配って記録する", headline="配った町を地図に残す",
         narration="配った人が、スマホで日付と部数を入れると、地図の町に色が付きます。もとは選挙のチラシの記録システム。町のデータを入れた、見本の画面です。",
         reading="配った人が、スマホで、日付と部数を入れると、地図の町に、色が付きます。もとは、選挙のチラシの、記録システム。町のデータを入れた、見本の画面です。",
         telops=["【日付と部数】をスマホで", "配った町に【色が付く】"]),
    dict(bg=f"{A}/s_report.jpg", bg_marks=[[42, 136, 610, 62]], kicker="3 報告書で渡す", headline="どこに何部を1枚に",
         narration="どの町に、いつ、何部配ったか。配れなかった所まで、報告書で渡します。約束するのは、反響の数ではありません。配った事実です。",
         reading="どの町に、いつ、なんぶ配ったか。配れなかった所まで、報告書で渡します。約束するのは、反響の数ではありません。配った事実です。",
         telops=["町ごとの【配った部数】", "【反響の数】は約束しない"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 28, 436, 172]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、収支の見本、報告書の見本、投函お断りの確認先、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、25冊目です。",
         reading="売る相手、収支の見本、報告書の見本、とうかんお断りの確認先、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうごさつめです。",
         telops=["【報告書の見本】つき", "シリーズ【25冊目】"]),
    dict(bg=H3, bg_start=4, kicker="ポスティング会社の新規事業", headline="土地勘はもうある",
         narration="配る人も、町の土地勘も、もうポスティング会社にあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="配る人も、町の土地勘も、もう、ポスティング会社にあります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["配る人と土地勘が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】チラシを配る町を国のデータで選ぶ時代｜ポスティング会社の新規事業",
    "blog_url": BLOG,
    "summary": "チラシを配っているポスティング会社が、店や塾から歩いて来られる範囲の人口・世帯を国の公開データで見て配る町を提案し、いつ・どこに・何部配ったかを報告書で渡すサービスを始められる。名古屋市中村区稲上町から徒歩10分の範囲は4,373世帯（2020年国勢調査）。反響や来店の数を約束するものではない。土台は Kurage 商圏分析・Kurage 出店・商圏AIチャット・Kurage ポスティング記録（もとは選挙の掲示場と投票区ごとのチラシ配布の記録システム）。電子書籍『ポスティング会社が始める商圏分析つき配布報告サービス』（シリーズ「AI時代に挑戦すべき新規事業」25冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["ポスティング", "ポスティング 報告書", "ポスティング 配布エリア", "商圏分析", "チラシ 配布", "学習塾 チラシ", "ポスティング会社", "新規事業", "Kurage ポスティング記録", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
