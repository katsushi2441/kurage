#!/usr/bin/env python3
"""2026-12-12 電子書籍『AIシステム基盤の作り方』第13章「費用と体制」の紹介ショート（驚き系）。
1・4場面目は H3 の実写（担当者の目の前でバイブコーディング）、30時間の組み立ては assets/jikan.html から作った図。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261212_hiyou_taisei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-12-hiyou-taisei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hiyou-taisei-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="AIの時代の", headline="システム開発の費用",
         narration="AIなら1時間でできるシステムを、昔の工数のまま、10時間分で請求されたら、気づけますか。",
         reading="エーアイなら、いちじかんで、できるシステムを、昔の、こうすうのまま、じゅうじかんぶんで、請求されたら、気づけますか。",
         telops=["1時間の仕事に【10時間分の請求】？", "AIの【本当の速さ】を知る"]),
    dict(bg=f"{A}/kvgw.jpg", bg_marks=[], kicker="持ち方は3つ", headline="外注・月額・自社",
         narration="外注は、直すたびに見積と待ち時間。月額のサービスは、人数と年数で積み上がる。自社で持てば、ソースもノウハウも残ります。",
         reading="外注は、直すたびに、見積と、待ち時間。月額のサービスは、人数と、年数で、積み上がる。自社で持てば、ソースも、ノウハウも、残ります。",
         telops=["外注・月額・【自社で持つ】", "ソースも【ノウハウも残る】"]),
    dict(bg=f"{A}/jikan.png", bg_marks=[], kicker="なぜ", headline="1か月30時間",
         narration="1日3から4時間、月に8から10日。AIの最低限のプランの上限の中で、最大の効果が出る組み立てです。",
         reading="いちにち、さんから、よじかん、月に、はちから、とおか。エーアイの、最低限のプランの、上限の中で、最大の効果が出る、組み立てです。",
         telops=["最低限のプランで【最大の効果】", "お客様の準備と【釣り合う速さ】"]),
    dict(bg=H3, bg_start=4, kicker="AI-IT顧問", headline="目の前で作る",
         narration="お客様の担当者の目の前で、バイブコーディング。請求するのは、かかった時間だけです。",
         reading="お客様の、担当者の、目の前で、バイブコーディング。請求するのは、かかった時間だけです。",
         telops=["担当者の【目の前で】作る", "請求は【かかった時間だけ】"]),
    dict(bg=f"{A}/kplaybook.jpg", bg_marks=[[352, 337, 896, 125]], kicker="会社に残る", headline="誰でも引き継げる",
         narration="ソースコードも、AIへの頼み方も、お客様の会社に残ります。バイブコーディングができる人なら、誰でも引き継げます。",
         reading="ソースコードも、エーアイへの、頼み方も、お客様の会社に、残ります。バイブコーディングが、できる人なら、誰でも、引き継げます。",
         telops=["ノウハウが【会社に残る】", "【誰でも】引き継げる"]),
    dict(bg=f"{A}/cover.jpg", bg_marks=[], kicker="電子書籍 準備中", headline="費用と体制",
         narration="4か月、120時間で、約40の業務システム。その費用と体制の考え方を、電子書籍、AIシステム基盤の作り方に書きました。",
         reading="よんかげつ、ひゃくにじゅうじかんで、やく、よんじゅうの、業務システム。その費用と、体制の、考え方を、電子書籍、エーアイシステムきばんの作り方に、書きました。",
         telops=["【120時間】で【約40】のシステム", "電子書籍【準備中】"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【衝撃】AIで1時間の仕事に10時間分の請求？｜システム開発の費用と、月30時間で約40作れた理由",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-11-ai-system-kiban-ebook.html",
    "summary": "AIなら1時間でできるシステムに、昔の工数のままの見積が出ていませんか。外注・月額のサービス・自社で持つ、の違い。1日3〜4時間・月8〜10日の「1か月30時間」で、AIの最低限のプランから最大の効果を出す組み立て。担当者の目の前でバイブコーディングをして、かかった時間だけを請求する AI-IT顧問。電子書籍『AIシステム基盤の作り方』第13章「費用と体制」を1分で紹介するショート。",
    "keywords": ["システム開発 費用", "バイブコーディング", "AI-IT顧問", "内製化", "Claude Code", "AIシステム基盤", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
