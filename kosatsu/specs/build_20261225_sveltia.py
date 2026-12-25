#!/usr/bin/env python3
"""2026-12-25 Sveltia CMS 日本語導入キットと『Sveltia CMS 入門』の驚きショート（記事: vibeblog の sveltia-cms-nihongo-dounyu-kit）。
数字は sveltia-kit の実測だけ。価格は言わない。間の画像は assets/2026-12-25-sveltia/caps.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261225_sveltia.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-sveltia"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-sveltia-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のホームページ", headline="お知らせは自分で",
         narration="年末年始の休みを、ホームページに載せたい。たった数行のために、制作会社に頼んで、待っていませんか。",
         reading="年末年始の休みを、ホームページに載せたい。たった数行のために、制作会社に頼んで、待っていませんか。",
         telops=["お知らせ【数行】のために", "頼んで【待つ】のをやめる"]),
    dict(bg=f"{A}/s_edit.jpg", bg_marks=[], kicker="1 書く画面", headline="書いて保存するだけ",
         narration="Sveltia CMSは、題名と本文を書いて、保存を押すだけ。画面は、初めから日本語です。",
         reading="スベルティア、シーエムエスは、題名と本文を書いて、保存を押すだけ。画面は、はじめから日本語です。",
         telops=["設定なしで【日本語】", "右に【見え方】が出る"]),
    dict(bg=f"{A}/s_phone.jpg", bg_marks=[], kicker="2 スマホの幅でも", headline="施工実績も足せる",
         narration="スマホの幅でも、はみ出しません。写真つきの施工実績のような欄も、足せました。",
         reading="スマホの幅でも、はみ出しません。写真つきの、施工実績のような欄も、足せました。",
         telops=["幅【390】ピクセルで確認", "写真は【自動で縮小】"]),
    dict(bg=f"{A}/s_table.jpg", bg_marks=[[4, 196, 1154, 132]], kicker="3 日本で困ること", headline="日付が1日ずれる",
         narration="ところが、朝8時半に書くと、ファイル名が前の日に。夜8時に書くと、サイトでは次の日に。エラーは出ません。",
         reading="ところが、朝、はちじはんに書くと、ファイル名が、前の日に。夜、はちじに書くと、サイトでは、次の日に。エラーは出ません。",
         telops=["朝は【前の日】・夜は【次の日】", "【エラーは出ない】"]),
    dict(bg=f"{A}/s_code.jpg", bg_marks=[], kicker="4 直し方", headline="設定で直る",
         narration="原因は、世界標準時との9時間の差でした。設定を足すと、朝の記事も夜の記事も、その日の日付になりました。",
         reading="原因は、世界標準時との、くじかんの差でした。設定を足すと、朝の記事も、夜の記事も、その日の日付になりました。",
         telops=["原因は【9時間】の時差", "ファイル名は【この2行】"]),
    dict(bg=H3, bg_start=4, kicker="Sveltia CMS 入門", headline="自分で更新できる",
         narration="設定済みのひな形をキットに、理由と手順を1冊の本にしました。続きは、エクスブリッジのブログで。",
         reading="設定済みのひながたをキットに、理由と手順を、いっさつの本にしました。続きは、エクスブリッジのブログで。",
         telops=["【キット】と【電子書籍】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "【驚き】朝書いたお知らせが前の日の日付に？｜会社のホームページを自分で更新する Sveltia CMS",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-25-sveltia-cms-nihongo-dounyu-kit.html",
     "summary": "会社のホームページのお知らせを、担当者がパソコンやスマホから更新できるようにするオープンソースの管理画面 Sveltia CMS を、日本語のサイトで動かして確かめた。画面は初めから日本語。ただし朝8時半の記事はファイル名が前の日に、夜8時の記事はサイトで次の日の日付になる。原因は世界標準時との9時間の差で、設定を足すと直る。日本語導入キットと電子書籍『Sveltia CMS 入門』を1分ほどで紹介するショート。",
     "keywords": ["Sveltia CMS", "ホームページ更新", "お知らせ", "GitHub Pages", "Decap CMS", "施工実績", "電子書籍", "MCP"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
