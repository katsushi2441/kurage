#!/usr/bin/env python3
"""2026-12-30 電子書籍『AI駆動 会社の仕事をAIに任せる手順書の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・メールは架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_ai_tejunsho_book.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-ai-tejunsho-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ai-tejunsho-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIに仕事を任せる手順書", headline="毎回違う物が返る",
         narration="先週はうまくできたのに、今週は違う物が返ってくる。前にどうやったかを、だれも書き残していないからです。",
         reading="先週はうまくできたのに、今週は違うものが返ってくる。前にどうやったかを、だれも書き残していないからです。",
         telops=["先週と【違う物】が返る", "やり方を【書き残す】"]),
    dict(bg=f"{A}/s_miru.png", bg_marks=[], kicker="1 書く", headline="見る物を隣に書く",
         narration="1行に、することは1つ。その隣に、何を見れば済みと言えるかを書きます。確認した、では足りません。",
         reading="いちぎょうに、することはひとつ。その隣に、何を見れば、済みと言えるかを書きます。確認した、では足りません。",
         telops=["1行に【することは1つ】", "【比べる物】を書く"]),
    dict(bg=f"{A}/s_hoshi.png", bg_marks=[], kicker="2 止まる", headline="出す前に返事を待つ",
         narration="送る前、支払う前には、人の返事を待つ行を置きます。見せる行と、出す行は、必ず分けます。",
         reading="送る前、支払う前には、人の返事を待つぎょうを置きます。見せるぎょうと、出すぎょうは、必ず分けます。",
         telops=["★で【人の返事】を待つ", "【見せる】と【出す】は別の行"]),
    dict(bg=f"{A}/s_furikomi.png", bg_marks=[], kicker="3 比べる", headline="差が出た1通",
         narration="架空の12通で比べると、分け方の差はわずか。差が出たのは、振り込みを急がせるメールでした。止まる場面を、1行書いてあったからです。",
         reading="架空のじゅうにつうで比べると、分け方の差はわずか。差が出たのは、振り込みを急がせるメールでした。止まる場面を、いちぎょう書いてあったからです。",
         telops=["分け方の差は【わずか】", "効いたのは【止まる場面】の1行"]),
    dict(bg=f"{A}/s_kiroku.png", bg_marks=[], kicker="4 記録", headline="済みにしなかった",
         narration="最後まで済みにして、と頼んでも、返事をもらっていない行は、まだのまま。うその記録までは見抜けないので、人が読みます。",
         reading="最後まで済みにして、と頼んでも、返事をもらっていないぎょうは、まだのまま。うその記録までは見抜けないので、人が読みます。",
         telops=["返事が無ければ【まだ】", "記録は【人が読む】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 会社の仕事をAIに任せる手順書の作り方", headline="下書きを公開中",
         narration="まずは、慣れた仕事を1つだけ。続きは、エクスブリッジのブログで。",
         reading="まずは、慣れた仕事をひとつだけ。続きは、エクスブリッジのブログで。",
         telops=["まず【慣れた仕事を1つ】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIに仕事を任せる手順書の書き方｜電子書籍『AI駆動 会社の仕事をAIに任せる手順書の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-ai-shigoto-makaseru-tejunsho-tsukurikata.html",
     "summary": "電子書籍『AI駆動 会社の仕事をAIに任せる手順書の作り方』の紹介。AIに同じ仕事を頼んでも毎回違う物が返るのは、やり方を書き残していないから。1行に1つの作業と「見る物」を書き、送る・支払う前には人の返事を待つ行を置く。架空の問い合わせ12通で一言の頼み方と比べ、差が出たのは振り込みを急がせるメールだった。画面の会社とメールはすべて架空。",
     "keywords": ["手順書", "AI社員", "業務マニュアル", "AI", "Claude Code", "業務改善", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
