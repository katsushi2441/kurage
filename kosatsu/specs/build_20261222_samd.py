#!/usr/bin/env python3
"""2026-12-22 電子書籍『プログラム医療機器（SaMD）か、と問われたら』の驚きショート
（記事: vibeblog の samd-gaitousei-yakumuka-shoukai-pmda-soudan）。
1・6場面目は H3（夕方の事務所の机に書類の束と、CT の断面が光るノートPC）、2〜3場面目は vibeblog の画面（判断事例の線・注12）、
4場面目はキットで立てたビューアの「研究用」の案内（直したあと）、5場面目は Mind の本のページ（価格の欄は外す）。
自治体の名前・担当者の名前・本の価格は書かない。「非該当と決まった」とは言わない（回答待ち）。
画像は kbook-samd-gaitousei/kosatsu/caps.py で撮って切ったもの。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_samd.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-samd"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-samd-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-samd-gaitousei-yakumuka-shoukai-pmda-soudan.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="薬務課から照会が来た",
         narration="当社が売っているDICOMビューアの導入キットに、ある日、市の薬務課から照会が届きました。医療機器にあたるのか、その根拠は何か、という問いです。",
         reading="当社が売っている、ダイコムビューアの、導入キットに、ある日、市の薬務課から、照会が届きました。医療機器にあたるのか、その根拠は何か、という問いです。",
         telops=["ある日【薬務課】から照会", "医療機器に【あたるのか】"]),
    dict(bg=f"{A}/s_sen.jpg", bg_marks=[[10, 45, 1080, 60], [10, 160, 1080, 65]], kicker="1 画像を表示するソフト", headline="線は使用目的で引く",
         narration="厚生労働省の判断事例は、同じ画像を表示するプログラムでも、診断に用いるためか、診療記録のためかで、医療機器にあたるかの線を引いています。",
         reading="こうせいろうどうしょうの、判断事例は、同じ、画像を表示するプログラムでも、診断に用いるためか、診療記録のためかで、医療機器にあたるかの、線を引いています。",
         telops=["【診断】に用いるためか", "【診療記録】のためか"]),
    dict(bg=f"{A}/s_chu12.jpg", bg_marks=[[10, 125, 1080, 88]], kicker="2 注意書きの落とし穴", headline="書くだけでは足りない",
         narration="医療機器ではない、と書いておけば大丈夫、ではありません。ガイドラインの注12は、その記載だけでは、医療機器ではないことの根拠にならない、と書いています。",
         reading="医療機器ではない、と書いておけば大丈夫、ではありません。ガイドラインの、ちゅう、じゅうに、は、その記載だけでは、医療機器ではないことの、根拠にならない、と書いています。",
         telops=["「医療機器ではない」と【書くだけ】", "それだけでは【根拠にならない】"]),
    dict(bg=f"{A}/s_kenkyu.jpg", bg_marks=[], kicker="3 資料を作る途中で", headline="研究用の案内を日本語に",
         narration="相談の資料に写真を載せようと、自分のキットで画面を開くと、研究用の案内だけが英語のままでした。その日のうちに日本語で出るように直し、配布物を差し替えました。",
         reading="相談の資料に、写真を載せようと、自分のキットで、画面を開くと、研究用の案内だけが、英語のままでした。その日のうちに、日本語で出るように直し、配布物を、差し替えました。",
         telops=["研究用の案内が【英語のまま】", "その日に【日本語へ直した】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 PMDAに相談", headline="書類の中身ごと本に",
         narration="翌日、PMDAのSaMD一元的相談窓口に、機能ごとに2枚の様式2をつけて、該当性の相談を申し込みました。その書類の中身まで、AIが読める本にまとめています。",
         reading="翌日、ピーエムディーエーの、サムディー、一元的相談窓口に、機能ごとに、にまいの、様式に、をつけて、該当性の相談を、申し込みました。その書類の中身まで、エーアイが読める本に、まとめています。",
         telops=["【PMDA】に該当性相談", "様式2は【機能ごとに2枚】"]),
    dict(bg=H3, bg_start=4, kicker="プログラム医療機器か、と問われたら", headline="いまは回答待ち",
         narration="結論はまだ出ていません。回答が来たら、本に章を足して版を上げます。医療のソフトを売る前に、使用目的と広告の言葉を見直してみてください。続きは、エクスブリッジのブログで。",
         reading="結論は、まだ出ていません。回答が来たら、本に章を足して、版を上げます。医療のソフトを売る前に、使用目的と、広告の言葉を、見直してみてください。続きは、エクスブリッジのブログで。",
         telops=["いまは【回答待ち】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】「医療機器ではない」と書くだけでは足りない｜プログラム医療機器（SaMD）か、と問われたら",
    "blog_url": BLOG,
    "summary": "DICOM ビューアの導入キットに、市の薬務課から医療機器該当性の照会が届いた。厚生労働省の判断事例は、同じ画像の表示でも「診断に用いるため」か「診療記録のため」かで線を引き、ガイドラインの注12は「医療機器ではない」と書くだけでは根拠にならないとする。資料を作る途中で英語のままだった「研究用」の案内を日本語に直し、PMDA の SaMD 一元的相談窓口に機能ごとに2枚の様式2で相談を申し込んだ。いまは回答待ち。電子書籍『プログラム医療機器（SaMD）か、と問われたら』を1分で紹介するショート。",
    "keywords": ["プログラム医療機器", "SaMD", "PMDA 相談", "薬機法 広告", "医療機器該当性", "DICOMビューア", "OHIF Viewer", "電子書籍", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
