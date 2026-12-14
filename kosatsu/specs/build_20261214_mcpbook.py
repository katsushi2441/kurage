#!/usr/bin/env python3
"""2026-12-14 『AIシステム基盤の作り方』を Claude Code に読ませて業務システムを導入する（MCP 対応の電子書籍）の驚きショート。
1・6場面目は H3 の実写風（光る本から光が流れ、暗いサーバー室のラックに灯がともる）、2〜5場面目はブログ記事の画面。
中身はブログ「Claude Code 活用事例｜MCP対応の電子書籍を読ませて…」で確かめたこと（価格は入れない）。
「AIと回す」「手を動かす」「パソコン」は使わない（2026-12-14 紹介文で指摘）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261214_mcpbook.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-14-mcpbook"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mcpbook-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの電子書籍", headline="読ませると構築が始まる",
         narration="この本は、Claude Code に読ませると、AI が内容を説明しながら、業務システムを御社のサーバーに構築していきます。",
         reading="この本は、クロード コードに読ませると、エーアイが、内容を説明しながら、業務システムを、御社のサーバーに、構築していきます。",
         telops=["Claude Codeに【読ませる】だけ", "AIが【サーバーに構築】"]),
    dict(bg=f"{A}/tanomu.jpg", bg_marks=[], kicker="1行で足すだけ", headline="専用のURLを足す",
         narration="購入すると、専用の URL が届きます。Claude Code に1行で足すと、AI が目次から必要な章を探して読みます。",
         reading="購入すると、専用の、ユーアールエルが届きます。クロード コードに、いちぎょうで足すと、エーアイが、目次から、必要な章を探して読みます。",
         telops=["専用URLを【1行で足す】", "AIが【必要な章を読む】"]),
    dict(bg=f"{A}/systems.jpg", bg_marks=[], kicker="付録E", headline="15の業務システム",
         narration="付録Eには、経費精算から受発注まで、GitHub で公開している15の業務システムと、入れ方をまとめています。",
         reading="ふろくイーには、経費精算から、受発注まで、ギットハブで公開している、じゅうごの業務システムと、入れ方を、まとめています。",
         telops=["【15の業務システム】", "GitHubで【公開】"]),
    dict(bg=f"{A}/hayai.jpg", bg_marks=[], kicker="作るところから始めない", headline="動いているものを入れる",
         narration="どれも当社が毎日使っているシステムなので、作るところから始めずに済みます。設定などの作業は AI が進め、人は中身を確かめて決めます。",
         reading="どれも、当社が、毎日使っているシステムなので、作るところから、始めずに済みます。設定などの作業は、エーアイが進め、人は、中身を確かめて、決めます。",
         telops=["もう【動いているもの】を入れる", "人は【確かめて決める】"]),
    dict(bg=f"{A}/uri.jpg", bg_marks=[], kicker="売る側が入口を用意", headline="書き足すと同じ日に",
         narration="買った人ごとに AI の入口を用意している電子書籍は、調べた範囲では見当たりません。本が書き足されると、AI が読む中身も同じ日に新しくなります。",
         reading="買った人ごとに、エーアイの入口を、用意している電子書籍は、調べた範囲では、見当たりません。本が書き足されると、エーアイが読む中身も、同じ日に、新しくなります。",
         telops=["買った人ごとに【AIの入口】", "AIが読む中身も【同じ日に新しく】"]),
    dict(bg=H3, bg_start=4, kicker="AIシステム基盤の作り方", headline="本とAIで導入する",
         narration="本と AI で、業務システムを導入する。AIシステム基盤の作り方。続きは、エクスブリッジのブログで。",
         reading="本とエーアイで、業務システムを導入する。エーアイ、システム基盤の、作り方。続きは、エクスブリッジのブログで。",
         telops=["本とAIで【業務システムを導入】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIに読ませると業務システムが入る本｜Claude Codeが説明しながらサーバーに構築『AIシステム基盤の作り方』",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-14-claude-code-mcp-ebook.html",
    "summary": "電子書籍『AIシステム基盤の作り方』は MCP に対応していて、購入すると専用の URL が届く。Claude Code に1行で足すと、AI が本の目次から必要な章を探して読み、内容を説明しながら、付録Eにまとめた GitHub 公開の15の業務システムを御社のサーバーに構築していく。作るところから始めず、当社が毎日使っている動いているシステムを入れるところから始められる。本を売る側が買った人ごとに AI の入口を用意し、本が書き足されると AI が読む中身も同じ日に新しくなる。驚きの電子書籍を1分で紹介するショート。",
    "keywords": ["Claude Code", "MCP", "電子書籍", "AIシステム基盤", "業務システム", "導入", "GitHub"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
