#!/usr/bin/env python3
"""2026-12-25 電子書籍『コールセンターが始める通話のAI分析サービス』（シリーズ「AI時代に挑戦すべき新規事業」28冊目）の驚きショート。
切り口は「断られた理由は、切れた電話の中に残っている」。1・6場面目は H3（明るい電話の受付）、
2〜4場面目は公開デモ（架空の会社の見本）、5場面目は Mind の本のページ（価格の欄は外した）。
成約率が上がると言わない・担当者の評価を勧めない・全部の通話が自動で届くと言わない。価格と実在の社名は出さない。
画像は kbook-…/kosatsu/caps.py → crop.py。プロンプトは kcallai-sales/kosatsu/h3_callcenter_prompt.txt。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-callcenter-tsuuwa-ai-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-callcenter-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-25-callcenter-tsuuwa-ai-shinjigyou-mojiokoshi-bunseki-sekkei.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="断られた理由は電話の中",
         narration="注文が取れた電話は、記録に残ります。では、断られた電話の理由は、どこに残っているでしょうか。それを読み解く仕事を、コールセンターが始められます。",
         reading="注文が取れた電話は、記録に残ります。では、断られた電話の理由は、どこに残っているでしょうか。それを読み解く仕事を、コールセンターが始められます。",
         telops=["断られた理由は【どこに残る？】", "【電話の会社】の新しい仕事"]),
    dict(bg=f"{A}/s_reason.jpg", bg_marks=[[25, 88, 985, 58]], kicker="1 失注の理由を分ける", headline="文字起こしを読み解く",
         narration="通話の文字起こしを預かり、結果と、断られた理由を、決まった言葉で分けます。この見本では、金額が分からない、がいちばん多い理由でした。",
         reading="通話の、もじおこしを預かり、結果と、断られた理由を、決まった言葉で分けます。この見本では、金額が分からない、が、いちばん多い理由でした。",
         telops=["【決まった言葉】で分ける", "画面は【架空の会社の見本】"]),
    dict(bg=f"{A}/s_callback.jpg", bg_marks=[[25, 28, 560, 45]], kicker="2 折り返し漏れを見つける", headline="かけ直しの残りが見える",
         narration="留守番電話や不在着信のあと、同じ番号と話した記録が無い相手を並べます。毎朝見れば、かけ直しの忘れに気づけます。",
         reading="留守番電話や、ふざいちゃくしんのあと、同じ番号と、話した記録が無い相手を並べます。毎朝見れば、かけ直しの忘れに、気づけます。",
         telops=["話した【記録が無い相手】", "毎朝【残り】を見る"]),
    dict(bg=f"{A}/s_read.jpg", bg_marks=[[605, 45, 440, 450]], kicker="3 人を責めない", headline="点数でなく言葉を直す",
         narration="電話に出る人の、監視や評価には使いません。成約率が上がる約束もしません。人が読み、言いにくい場面を見つけて、言葉のほうを直します。",
         reading="電話に出る人の、監視や評価には使いません。せいやくりつが上がる約束もしません。人が読み、言いにくい場面を見つけて、言葉のほうを直します。",
         telops=["【監視や評価】に使わない", "直すのは【言葉】のほう"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[25, 80, 290, 180]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="商品の形、収支の見本、録音の約束を書く確認書の見本、導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の、28冊目です。",
         reading="商品の形、収支の見本、録音の約束を書く、確認書の見本、導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、にじゅうはっさつめです。",
         telops=["【確認書の見本】つき", "シリーズ【28冊目】"]),
    dict(bg=H3, bg_start=4, kicker="コールセンターの新規事業", headline="電話の現場はもうある",
         narration="電話の現場も、応対の型も、もうコールセンターにあります。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="電話のげんばも、おうたいの型も、もう、コールセンターにあります。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["応対の型が【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】断られた理由は電話の中に残っている｜コールセンターが始める通話のAI分析",
    "blog_url": BLOG,
    "summary": "電話の受付代行・コールセンターの会社が、電話で注文や問い合わせを受ける会社の通話の文字起こしを預かり、結果と失注の理由を決まった言葉で分け、折り返しの記録が無い相手を並べて報告するサービスを始められる。電話に出る人の監視や評価には使わず、成約率が上がることも約束しない。土台は Kurage 通話AI分析と Kurage テレアポCRM・SFA。電子書籍『コールセンターが始める通話のAI分析サービス』（シリーズ「AI時代に挑戦すべき新規事業」28冊目）は、事業計画と導入手順をまとめた。画面は架空の会社の見本。",
    "keywords": ["通話 AI 分析", "コールセンター 新規事業", "通話 文字起こし", "失注の理由", "折り返し漏れ", "電話代行", "コールセンター AI", "新規事業", "Kurage 通話AI分析", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
