#!/usr/bin/env python3
"""2026-12-30 電子書籍『みんなで作る電子書籍、みんなで稼ぐ電子書籍』のショート（Kurage 考察ショート）。
中身は本の紹介ページと原稿だけ。金額は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_mindondemandbook.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-mind-on-demand-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mindondemandbook-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="作って欲しい本を依頼するしくみ", headline="1冊の本にしました",
         narration="作って欲しい本を依頼すると、本になる。そのしくみを、1冊の電子書籍にまとめました。",
         reading="作って欲しい本を依頼すると、本になる。そのしくみを、一冊の電子書籍にまとめました。",
         telops=["作って欲しい本を【依頼する】", "しくみを【1冊の本】に"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="Kurage Mind On Demand のしくみ", headline="みんなで作る電子書籍",
         narration="題名は、みんなで作る電子書籍、みんなで稼ぐ電子書籍。依頼のしかたから、お礼の受け取り方までを書いています。",
         reading="題名は、みんなで作る電子書籍、みんなで稼ぐ電子書籍。依頼のしかたから、お礼の受け取り方までを書いています。",
         telops=["【依頼のしかた】から", "【お礼の受け取り方】まで"]),
    dict(bg=f"{A}/s_pillars.jpg", bg_marks=[], kicker="4つの流れ", headline="依頼して、分け合う",
         narration="作って欲しい本を依頼する。Kurage出版が本にする。読んだ人が広める。売れた分を分け合う。この4つの流れです。",
         reading="作って欲しい本を依頼する。クラゲ出版が本にする。読んだ人が広める。売れた分を分け合う。この、よっつの流れです。",
         telops=["【Kurage 出版】が本にする", "売れた分を【分け合う】"]),
    dict(bg=f"{A}/s_hero.jpg", bg_marks=[], kicker="約束しないこと", headline="収入は約束しません",
         narration="依頼に費用はかかりません。ただし、本になるとは限らず、売れるとも限りません。収入を約束するものではない、と本にも書きました。",
         reading="依頼に、費用はかかりません。ただし、本になるとは限らず、売れるとも限りません。収入を約束するものではない、と本にも書きました。",
         telops=["依頼に【費用はかからない】", "収入は【約束しない】"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="AIが読める本", headline="自社でも動かせる",
         narration="システムはGitHubで公開しています。この本をAIに読ませると、自社のサイトで同じしくみを動かすところまで、一緒に進められます。",
         reading="システムは、ギットハブで公開しています。この本をエーアイに読ませると、自社のサイトで同じしくみを動かすところまで、一緒に進められます。",
         telops=["システムは【GitHub】で公開", "【AI と一緒に】自社で動かす"]),
    dict(bg=H3, bg_start=4, kicker="みんなで作る電子書籍", headline="作って欲しい本は？",
         narration="あなたが作って欲しい本は、何ですか。続きは、エクスブリッジのブログで。",
         reading="あなたが作って欲しい本は、何ですか。続きは、エクスブリッジのブログで。",
         telops=["あなたの【作って欲しい本】は？", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "作って欲しい本を依頼するしくみを1冊の本に｜依頼からお礼の受け取りまで",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-denshi-shoseki-orei-1en-keisan-shoukai-wakeau.html",
     "summary": "作って欲しい電子書籍を依頼すると Kurage 出版が本にし、売れた分を依頼した方と分け合う Kurage Mind On Demand のしくみを、1冊の電子書籍にまとめた話。依頼のしかた、お礼の計算と受け取り方、本の広め方、自社のサイトで同じしくみを動かす方法まで。依頼に費用はかからないが、収入を約束するものではない。依頼から出した本は、まだ無い。",
     "keywords": ["電子書籍", "作って欲しい本", "依頼", "オンデマンド出版", "Claude Code", "MCP", "Kurage Mind", "Kurage 出版", "Kurage Mind On Demand", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
