#!/usr/bin/env python3
"""2026-12-25 電子書籍『Replica Skillとは』の驚きショート（記事: vibeblog の replica-skill-claude-tsukaikata）。
決まりは kbook-replica-skill/STYLE.md。「何でも複製できる」とは言わない。価格は言わない。手本は当社の予約のデモと言う。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_replica.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-replica"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-replica-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="Replica Skill とは", headline="アプリを手本に作る",
         narration="いま使っているアプリを手本に、自分の会社のシステムを作る。Claudeに読ませる、11個の手順書が公開されています。",
         reading="いま使っているアプリを手本に、自分の会社のシステムを作る。クロードに読ませる、じゅういっこの手順書が、公開されています。",
         telops=["Claudeの【11個】の手順書", "名前は【Replica Skill】"]),
    dict(bg=f"{A}/s_cmp.jpg", bg_marks=[], kicker="1 動かしてみた", headline="23分でここまで",
         narration="当社の予約システムのデモを手本に、最後まで動かしました。画面を調べて、作って、試験が通るまで、23分です。",
         reading="当社の、予約システムのデモを手本に、最後まで動かしました。画面を調べて、作って、試験が通るまで、にじゅうさんぷんです。",
         telops=["手本は【自社のデモ】", "調べる→作る→【試す】"]),
    dict(bg=f"{A}/s_kekka.jpg", bg_marks=[], kicker="2 結果", headline="不具合は11件",
         narration="70件の試験は、最後に全部通りました。途中で見つかった不具合は11件。名前の漢字が、黙って消えるものもありました。",
         reading="ななじゅっけんの試験は、最後に全部通りました。途中で見つかった不具合は、じゅういっけん。名前の漢字が、だまって消えるものも、ありました。",
         telops=["試験【70件】は全部通過", "【名前の漢字】が消えていた"]),
    dict(bg=f"{A}/s_nihongo.jpg", bg_marks=[], kicker="3 日本語の注意", headline="合格でも残っている",
         narration="手本の名前が残っていないかを調べるプログラムは、日本語の読点で区切ると、残っていても、合格と答えます。",
         reading="手本の名前が、残っていないかを調べるプログラムは、日本語の、とうてんで区切ると、残っていても、合格と答えます。",
         telops=["「、」で区切ると【見落とす】", "区切りは【半角のコンマ】"]),
    dict(bg=f"{A}/s_senbiki.jpg", bg_marks=[], kicker="4 まねてよいもの", headline="手本は流れまで",
         narration="手本にするのは、機能と、操作の流れまで。文章や画像、名前、ロゴは、自分で作り直します。",
         reading="手本にするのは、機能と、操作の流れまで。文章や画像、名前、ロゴは、自分で作り直します。",
         telops=["【機能と流れ】は手本に", "【文章・画像・名前】は自分で"]),
    dict(bg=H3, bg_start=4, kicker="Replica Skill とは", headline="まず機能の表から",
         narration="作る前に、自社に要る機能を表に書き出す。そこから始める方法を、1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="作る前に、自社に要る機能を、表に書き出す。そこから始める方法を、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["日本語の【指示文】つき", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】予約システムを23分で作ったら名前の漢字が消えた｜Replica Skillとは",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-25-replica-skill-claude-tsukaikata.html",
    "summary": "Replica Skill は、いま使っているアプリを手本に自分のシステムを作る、Claude 用の11個の手順書（スキル）。当社の予約システムのデモを手本に最後まで動かすと、23分で70件の試験が通るところまで進み、不具合は11件見つかって直した。手本の名前が残っていないかを調べるプログラムは、日本語の読点で区切ると見落とす。手本にするのは機能と操作の流れまでで、文章・画像・名前・ロゴは自分で作り直す。電子書籍『Replica Skillとは』を1分ほどで紹介するショート。",
    "keywords": ["Replica Skill", "Claude", "Claude Code", "スキル", "業務システム", "内製", "電子書籍", "MCP"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
