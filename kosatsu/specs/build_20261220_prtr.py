#!/usr/bin/env python3
"""2026-12-20 Kurage PRTR・WDS 台帳の驚きショート（記事: vibeblog の PRTR の年間取扱量の記事と、X-Direct ブログの PRTR 届出とは）。
1・6場面目は H3（SDS の束を前に、光の糸が工場の容器へつながる）、2〜5場面目は公開デモ（架空の「くらげ精密塗装」）の画面。
事実は kprtr の README・docs/03_seido.md・デモのものだけ。価格は書かない。有害性は書かない。
画像は kprtr-sales/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_prtr.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-prtr"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-prtr-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-prtr-nenkan-toriatsukairyou-keisan-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="1-300は別の物質",
         narration="古いSDSに書かれた政令番号1-300は、トルエンのこと。ところが今の1-300は、別の物質です。2023年の政令改正で、番号が振り直されたからです。",
         reading="ふるい、エスディーエスに書かれた、せいれいばんごう、いちのさんびゃくは、トルエンのこと。ところが今の、いちのさんびゃくは、別の物質です。にせんにじゅうさんねんの政令改正で、番号が振り直されたからです。",
         telops=["旧い【1-300】はトルエン", "今の1-300は【別の物質】"]),
    dict(bg=f"{A}/s_match.jpg", bg_marks=[[10, 80, 1040, 55]], kicker="1 名前とCASで照合", headline="名前が違っても",
         narration="SDSの物質名がメチルベンゼンでも、CAS番号の対応表からトルエンに照合します。旧い番号が名前と食い違うときは、直すか空にして知らせます。",
         reading="エスディーエスの物質名が、メチルベンゼンでも、キャス番号の対応表から、トルエンに照合します。旧い番号が名前と食い違うときは、直すか空にして知らせます。",
         telops=["メチルベンゼンも【トルエン】に", "食い違いは【注で知らせる】"]),
    dict(bg=f"{A}/s_totals.jpg", bg_marks=[[5, 245, 1040, 80]], kicker="2 使用量×含有率", headline="特定は0.5トン",
         narration="年間取扱量は、使用量かける含有率を物質ごとに足します。目安は1トン。特定第一種のニッケル化合物は0.5トンなので、540キロでも目安以上です。",
         reading="ねんかん、とりあつかいりょうは、しようりょう、かける、がんゆうりつを、物質ごとに足します。目安は、いちトン。とくてい、だいいっしゅの、ニッケルかごうぶつは、れいてんごトンなので、ごひゃくよんじゅっキロでも、目安以上です。",
         telops=["目安は【1トン】", "特定第一種は【0.5トン】"]),
    dict(bg=f"{A}/s_judge.jpg", bg_marks=[[5, 52, 1040, 32]], kicker="3 届出の要件は3つ", headline="業種・21人・量",
         narration="対象業種、従業員21人以上、取扱量1トン以上。3つがそろうと、届出の対象になりそう、と目安を出します。",
         reading="たいしょう業種、じゅうぎょういん、にじゅういちにん以上、とりあつかいりょう、いちトン以上。みっつがそろうと、とどけでの対象になりそう、と目安を出します。",
         telops=["従業員は【事業者全体で21人】", "3つそろうと【届出の目安】"]),
    dict(bg=f"{A}/s_wds.jpg", bg_marks=[[5, 300, 1040, 148]], kicker="4 WDSは上書きしない", headline="版で残す",
         narration="廃棄物データシートは、保存するたびに版が増え、誰が何を変えたかが残ります。2026年1月から、委託契約に物質の名称と量を含めることになりました。",
         reading="はいきぶつデータシートは、保存するたびに版が増え、誰が何を変えたかが残ります。にせんにじゅうろくねん、いちがつから、委託契約に、物質の名称と量を含めることになりました。",
         telops=["保存のたびに【版が増える】", "委託契約に【名称と量】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage PRTR・WDS 台帳", headline="判定は目安",
         narration="判定は入れた記録から出した目安で、届出の要否は手引きと届出先で確かめます。その下書きを、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="判定は、入れた記録から出した目安で、とどけでの要否は、てびきと、とどけでさきで確かめます。その下書きを、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["要否は【手引きと届出先で】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】SDSの政令番号1-300は別の物質｜PRTRの番号の新旧",
    "blog_url": BLOG,
    "summary": "令和5年3月以前の SDS に書かれた政令番号は旧い番号のことがあり、旧い 1-300 はトルエン（今は政令番号 1-347・管理番号 300）、今の 1-300 は別の物質（1,1,2,2-テトラクロロエタン）。PRTR の年間取扱量は使用量×含有率の和で、目安は1t（特定第一種0.5t）。届出の要件は対象業種・従業員21人以上・取扱量の3つ。WDS（廃棄物データシート）は版で残す。Kurage PRTR・WDS 台帳を1分で紹介するショート。判定は目安で、届出の要否は手引きと届出先で確認。",
    "keywords": ["PRTR", "PRTR 届出", "WDS", "廃棄物データシート", "年間取扱量", "政令番号", "管理番号", "Kurage PRTR・WDS 台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
