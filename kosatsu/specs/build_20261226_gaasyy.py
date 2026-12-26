#!/usr/bin/env python3
"""2026-12-26 電子書籍『ガーシー参議院議員と28万7714票』の驚きショート（記事: vibeblog の gaasyy-sangiin-senkyo-287714）。
1・6場面目は H3（朝の広間で白い紙が投票箱に降り積もる。人・文字は写さない）、2は都道府県の票、3は海外からできた仕事、4は除名の日の会議録、5は Mind の本のページ（価格の欄は外す）。
本人の写真・党のロゴ・暴露の中身・相手の名前は使わない。価格は書かない。画像は kbook-gaasyy/kosatsu/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261226_gaasyy.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-26-gaasyy"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-gaasyy-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-26-gaasyy-sangiin-senkyo-287714.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="28万票は10位",
         narration="2022年の参議院選挙。ガーシーさんの28万7714票は、比例代表の候補者178人のうち10位でした。",
         reading="にせんにじゅうにねんの、参議院選挙。ガーシーさんの、にじゅうはちまん、ななせん、ななひゃくじゅうよんひょうは、比例代表の候補者、ひゃくななじゅうはちにんのうち、じゅういでした。",
         telops=["個人の票【28万7,714】", "候補者178人中【10位】"]),
    dict(bg=f"{A}/s_hyou.jpg", bg_marks=[], kicker="1 どこの票か", headline="47都道府県すべて",
         narration="東京だけではありません。いちばん少ない島根県でも1011票。すべての都道府県で、1000票を超えました。",
         reading="東京だけではありません。いちばん少ない、しまねけんでも、せんじゅういっぴょう。すべての都道府県で、せんぴょうを超えました。",
         telops=["東京の票は全体の【約16%】", "すべての県で【1,000票超え】"]),
    dict(bg=f"{A}/s_shigoto.jpg", bg_marks=[], kicker="2 海外からの仕事", headline="質問は16本",
         narration="海外にいたので、採決には出られません。それでも文書の質問は16本提出され、すべてに政府の答弁が返りました。",
         reading="海外にいたので、採決には、出られません。それでも、文書の質問は、じゅうろっぽん提出され、すべてに、政府のとうべんが返りました。",
         telops=["採決は【できなかった】", "質問主意書は【16本】"]),
    dict(bg=f"{A}/s_kokkai.jpg", bg_marks=[], kicker="3 除名の日", headline="民意か、規則か",
         narration="除名は賛成235、反対1。民意を優先するのか、規則を優先するのか。国会では両方の言い分が話されていました。",
         reading="除名は、賛成にひゃくさんじゅうご、反対いち。民意を優先するのか、規則を優先するのか。国会では、両方の言いぶんが、話されていました。",
         telops=["賛成【235】・反対【1】", "両方の【言い分】を並べる"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめた", headline="期待の記録を本に",
         narration="批判を覚悟で選挙に出た人に、なぜ期待が集まったのか。公開された記録で読む、AIが読める電子書籍です。",
         reading="批判を覚悟で選挙に出た人に、なぜ期待が集まったのか。公開された記録で読む、エーアイが読める電子書籍です。",
         telops=["総務省と国会の【記録】で読む", "本人や党の【公認ではない】本"]),
    dict(bg=H3, bg_start=4, kicker="ガーシー参議院議員と28万7714票", headline="期待を消さずに読む",
         narration="28万人の期待は、どこへ行ったのか。続きは、エクスブリッジのブログで。",
         reading="にじゅうはちまんにんの期待は、どこへ行ったのか。続きは、エクスブリッジのブログで。",
         telops=["議員だったのは【232日】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】28万7714票は178人中10位｜ガーシー氏が参議院議員だった232日を記録で読む",
    "blog_url": BLOG,
    "summary": "2022年の参議院選挙でガーシー氏が得た28万7,714票は、総務省の開票結果で比例代表の候補者178人中10位、47都道府県のすべてで1,000票を超えていた。海外から提出された16本の質問主意書、賛成235・反対1の除名の日の議論を、公開された記録で読む電子書籍『ガーシー参議院議員と28万7714票』を1分で紹介するショート。ガーシー氏本人や当時の所属政党が作ったもの・認めたものではない。",
    "keywords": ["ガーシー", "参議院選挙", "比例代表", "質問主意書", "国会", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
