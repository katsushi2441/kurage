#!/usr/bin/env python3
"""2026-12-26 電子書籍『研修会社が始める業務の手順書と引き継ぎの支援』（シリーズ「AI時代に挑戦すべき新規事業」38冊目）の驚きショート。
切り口は「AI に業務マニュアルを作らせると、だれもはっきり言っていない承認が決まった手順になる」（vibeblog の6回の試しの結果）。
1・6場面目は H3（ベテランが若い人に仕事を話す）、2〜4場面目は手元の写しに入れた架空の会社の手順書、5場面目は Mind の本のページ（価格の欄は外した）。
価格と実在の社名は出さない。助成金がもらえると言わない。画像は kbook-…/kosatsu/caps.py → crop.py。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-kenshu-tejunsho-hikitsugi-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kenshu38-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-kenshu-tejunsho-gyoumu-manual-ai-shitagaki.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="推測が決まりに化ける",
         narration="AIに業務マニュアルを作らせたら、だれもはっきり言っていない承認が、決まった手順になっていました。同じメモで試した3回とも、そうでした。",
         reading="エーアイに、業務マニュアルを作らせたら、だれも、はっきり言っていない承認が、決まった手順になっていました。同じメモで試した、さんかいとも、そうでした。",
         telops=["だれも【言い切っていない】", "【3回とも】手順に"]),
    dict(bg=f"{A}/s_tejun.jpg", bg_marks=[[10, 164, 420, 48]], kicker="1 聞いて書く", headline="確かめ方まで書く",
         narration="手順書に要るのは、やることと、何を見れば済みと言えるか。それを知っているのは、その席の人だけです。画面は、架空の会社の見本です。",
         reading="手順書に要るのは、やることと、何を見れば、済みと言えるか。それを知っているのは、その席の人だけです。画面は、架空の会社の見本です。",
         telops=["【何を見れば】済みか", "知るのは【その席の人】"]),
    dict(bg=f"{A}/s_kiroku.jpg", bg_marks=[[8, 230, 900, 44]], kicker="2 やってもらう", headline="初めての人で試す",
         narration="下書きは、その仕事をしたことのない人に、やってもらいます。止まった所が、足りない所です。大事な行では、止まって人の確認を待ちます。",
         reading="下書きは、その仕事をしたことのない人に、やってもらいます。止まった所が、足りない所です。大事な行では、止まって、人の確認を待ちます。",
         telops=["【止まった所】を直す", "大事な行は【人が確認】"]),
    dict(bg=f"{A}/s_han.jpg", bg_marks=[[26, 126, 876, 76]], kicker="3 理由を残す", headline="直した理由が残る",
         narration="直したら、理由も書きます。課長が休みで止まったから、代わりの人を足した。次の人は、それを読めば分かります。月に1回の見直しも、続けます。",
         reading="直したら、理由も書きます。課長が休みで止まったから、代わりの人を足した。次の人は、それを読めば、わかります。つきに、いっかいの見直しも、続けます。",
         telops=["【理由】が引き継がれる", "【月1回】の見直し"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[306, 2, 430, 172]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="聞き取りの質問、収支の見本、助成金との線の引き方、退職の引き継ぎの例まで。シリーズ、AI時代に挑戦すべき新規事業の、38冊目です。",
         reading="聞き取りの質問、収支の見本、助成金との、線の引き方、退職の引き継ぎの例まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、さんじゅうはっさつめです。",
         telops=["【引き継ぎ】を1件通す", "シリーズ【38冊目】"]),
    dict(bg=H3, bg_start=4, kicker="研修会社の新規事業", headline="聞ける人の仕事",
         narration="人から話を引き出すのは、研修会社の得意な仕事です。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="人から話を引き出すのは、研修会社の、得意な仕事です。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["【聞く力】が仕事に", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIに業務マニュアルを作らせると推測が決まりに化ける｜手順書と引き継ぎを支える新規事業",
    "blog_url": BLOG,
    "summary": "架空の聞き取りメモで AI に業務マニュアルの下書きを作らせると、ひと言で頼んだ3回とも、だれもはっきり言っていない承認が手順の本文に入った。だから、その仕事をしたことのない人に試してもらい、決める人が認め、直した理由を残し、月に1回見直す。研修会社が、研修先の手順書づくりと退職の引き継ぎを支援する事業にできる。手順書づくりは研修の助成金の対象とならない例に挙げられている。土台は Kurage AI 手順書と Kurage HR Post。電子書籍『研修会社が始める業務の手順書と引き継ぎの支援』（シリーズ「AI時代に挑戦すべき新規事業」38冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["業務マニュアル 作成", "手順書 作り方", "引き継ぎ書", "属人化 解消", "退職 引き継ぎ", "研修会社", "新規事業", "AI", "Kurage AI 手順書", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
