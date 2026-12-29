#!/usr/bin/env python3
"""2026-12-29 電子書籍『AI駆動 会社のホームページの作り直し方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の「見本工務店」は架空の会社。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_homepage_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-homepage-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-homepage-book-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のホームページ", headline="作り直して困るのは前のURL",
         narration="ホームページを作り直すと、前のURLが、見つかりませんになることがあります。いまのページを引き継いで作り直す方法を、1冊の本にしました。",
         reading="ホームページを作り直すと、前のユーアールエルが、見つかりません、になることがあります。いまのページを引き継いで作り直す方法を、いっさつの本にしました。",
         telops=["前のURLが【見つかりません】に", "【引き継いで】作り直す"]),
    dict(bg=f"{A}/s_tanaoroshi.png", bg_marks=[], kicker="1 数える", headline="いまのページを全部出す",
         narration="まず、いまのページを全部数えます。どこからもリンクされていない古いページも、サイトマップから見つけます。残すものは、人が決めます。",
         reading="まず、いまのページを全部数えます。どこからもリンクされていない古いページも、サイトマップから見つけます。残すものは、人が決めます。",
         telops=["【リンクの無いページ】も見つける", "残すものは【人が決める】"]),
    dict(bg=f"{A}/s_site.png", bg_marks=[], kicker="2 作る", headline="いまの文から始める",
         narration="白い紙からは書きません。いまのページの文から始めます。工務店や美容室など、5つの業種のひな形も付けました。",
         reading="白い紙からは書きません。いまのページの文から始めます。工務店や美容室など、いつつの業種の、ひながたも付けました。",
         telops=["【いまの文】から始める", "【5業種】のひな形つき"]),
    dict(bg=f"{A}/s_form.png", bg_marks=[], kicker="3 問い合わせ", headline="フォームは送って確かめる",
         narration="問い合わせのフォームは、見た目だけでは分かりません。本当に送って、会社にメールが届くところまで確かめます。",
         reading="問い合わせのフォームは、見た目だけでは分かりません。本当に送って、会社にメールが届くところまで確かめます。",
         telops=["見た目だけでは【分からない】", "【届くところ】まで確かめる"]),
    dict(bg=f"{A}/s_kakunin.png", bg_marks=[], kicker="4 引っ越す", headline="前のURLを1つずつ開く",
         narration="前のURLと新しいページの表から、転送の設定を作ります。そして前のURLを全部開いて、決めたページに着くかを確かめます。",
         reading="前のユーアールエルと、新しいページの表から、転送の設定を作ります。そして、前のユーアールエルを全部開いて、決めたページに着くかを確かめます。",
         telops=["転送の設定は【表から作る】", "前のURLを【全部開く】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 会社のホームページの作り直し方", headline="下書きを公開中",
         narration="公開したあと、自分たちで直す方法も書きました。システムはGitHubで公開しています。続きは、エクスブリッジのブログで。",
         reading="公開したあと、自分たちで直す方法も書きました。システムは、ギットハブで公開しています。続きは、エクスブリッジのブログで。",
         telops=["公開後は【自分たちで直す】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のホームページを、前のURLを引き継いで作り直す｜電子書籍『AI駆動 会社のホームページの作り直し方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-homepage-renewal-url-hikitsugi-redirect.html",
     "summary": "電子書籍『AI駆動 会社のホームページの作り直し方』の紹介。いまのページを全部数え、残すものを決め、いまの文から作り直し、前のURLを1つずつ開いて確かめるまでを書いた本。5業種のページの文のひな形、問い合わせフォームの確かめ方、公開後に自分たちで直す方法も入れた。Claude Code に読ませると、AI が質問しながら一緒に進める。画面の見本工務店は架空の会社。",
     "keywords": ["ホームページ", "リニューアル", "リダイレクト", "問い合わせフォーム", "棚卸し", "電子書籍", "オープンソース", "Kurage ホームページ", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
