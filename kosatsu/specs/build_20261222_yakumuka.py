#!/usr/bin/env python3
"""2026-12-22 コラム「薬務課から照会が来た日」（vibeblog）の驚きショート。
1・6場面目は H3（朝の事務所の机にノートPCと書類、クラゲのぬいぐるみ）、2・4・5場面目はコラムの画面、
3場面目はキットのビューアの「研究用」の案内（直したあと・samd の素材）。
自治体の名前・担当者の名前・個人の名前は出さない。照会のきっかけを誰とも結び付けない。「非該当と決まった」とは言わない（回答待ち）。
画像は kbook-samd-gaitousei/kosatsu/caps_column.py で撮って切ったもの。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_yakumuka.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-yakumuka"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-yakumuka-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-yakumuka-shoukai-kita-pmda-soudan-ai-stress-nashi.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="売れていないキットに照会",
         narration="ほとんど売れていない、話題にもなっていないDICOMビューアの導入キットに、ある日、市の薬務担当から、医療機器にあたるのか、という照会が届きました。",
         reading="ほとんど売れていない、話題にもなっていない、ダイコムビューアの、導入キットに、ある日、市の、薬務担当から、医療機器にあたるのか、という照会が届きました。",
         telops=["売れていないキットに【照会】", "医療機器に【あたるのか】"]),
    dict(bg=f"{A}/s_odoroki.jpg", bg_marks=[[10, 135, 1070, 80]], kicker="1 正直、驚いた", headline="きっかけは分からない",
         narration="どうして目に留まったのかは分かりません。でも、使用目的は販売ページや広告から読み取る、とガイドラインにあります。広告を確かめるのは、薬務担当の方の仕事です。",
         reading="どうして目に留まったのかは、分かりません。でも、使用目的は、販売ページや広告から読み取る、とガイドラインにあります。広告を確かめるのは、薬務担当の方の、仕事です。",
         telops=["きっかけは【分からない】", "広告を確かめるのは【仕事】"]),
    dict(bg="kurage/kosatsu/assets/2026-12-22-samd/s_kenkyu.jpg", bg_marks=[], kicker="2 調べて、相談した", headline="PMDAに該当性相談",
         narration="制度を調べて、翌日、PMDAのSaMD一元的相談窓口に相談を申し込みました。途中で、英語のままだった研究用の案内を見つけ、日本語に直しています。",
         reading="制度を調べて、翌日、ピーエムディーエーの、サムディー、一元的相談窓口に、相談を申し込みました。途中で、英語のままだった、研究用の案内を見つけ、日本語に直しています。",
         telops=["翌日【PMDA】に相談", "研究用の案内を【日本語に】"]),
    dict(bg=f"{A}/s_ai.jpg", bg_marks=[[40, 0, 1040, 170]], kicker="3 作業はAIが", headline="調べものと書類はAI",
         narration="ガイドラインと判断事例を読み、申込書と様式2を機能ごとに2枚埋め、製品概要を作り、画面を確かめて直す。ここまでを、AIのクロードコードがやりました。",
         reading="ガイドラインと、判断事例を読み、申込書と、様式にを、機能ごとに、にまい埋め、製品概要を作り、画面を確かめて直す。ここまでを、エーアイの、クロードコードが、やりました。",
         telops=["様式2は【機能ごとに2枚】", "作業は【Claude Code】"]),
    dict(bg=f"{A}/s_stress.jpg", bg_marks=[[10, 250, 1070, 95]], kicker="4 判断と送信は人", headline="ストレスはゼロ",
         narration="私は中身を読んで確かめ、送ってと言うだけ。判断と送信は人がしました。AIが法律の判断を保証するわけではありませんが、まったくストレスになりませんでした。",
         reading="わたしは、中身を読んで確かめ、送ってと、言うだけ。判断と送信は、人がしました。エーアイが、法律の判断を、保証するわけではありませんが、まったく、ストレスになりませんでした。",
         telops=["判断と送信は【人】", "まったく【ストレスなし】"]),
    dict(bg=H3, bg_start=4, kicker="薬務課から照会が来た日", headline="いまは回答待ち",
         narration="結論はまだ出ていません。でも結果として、ブログと電子書籍の、いい題材になりました。続きは、エクスブリッジのブログで。",
         reading="結論は、まだ出ていません。でも結果として、ブログと、電子書籍の、いい題材になりました。続きは、エクスブリッジのブログで。",
         telops=["いまは【回答待ち】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】売れていないキットに薬務課から照会、それでもストレスはゼロ｜PMDA 相談と AI（Claude Code）",
    "blog_url": BLOG,
    "summary": "ほとんど売れていない DICOM ビューアの導入キットに、市の薬務担当から医療機器該当性の照会が届いた。きっかけは分からない。制度を調べて PMDA の SaMD 一元的相談窓口に相談を申し込み、英語のままだった「研究用」の案内も日本語に直した。ガイドラインと判断事例を読む、様式2を機能ごとに2枚埋める、画面を確かめて直す作業は AI（Claude Code）がやり、判断と送信は人がした。いまは回答待ち。コラムを1分で紹介するショート。",
    "keywords": ["薬務課 照会", "プログラム医療機器", "SaMD", "PMDA 相談", "薬機法", "Claude Code", "DICOMビューア", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
