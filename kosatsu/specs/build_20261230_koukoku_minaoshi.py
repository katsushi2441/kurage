#!/usr/bin/env python3
"""2026-12-30 電子書籍『AI駆動 Google広告を自社で見直す方法』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。価格は書かない。画面の会社・数は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_koukoku_minaoshi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-koukoku-minaoshi"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-koukoku-minaoshi-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="Google広告を自社で見直す", headline="広告費の使い道を読む",
         narration="広告費は、毎月払っている。でも、どんな検索に使われたかは、見たことがない。お客様の打った言葉を、1つずつ読みます。",
         reading="広告費は、毎月払っている。でも、どんな検索に使われたかは、見たことがない。お客様の打った言葉を、ひとつずつ読みます。",
         telops=["広告費は【毎月払っている】", "【打たれた言葉】を読む"]),
    dict(bg=f"{A}/s_kensakugo.png", bg_marks=[], kicker="1 書き出す", headline="成果ゼロの検索",
         narration="30日分の言葉を書き出し、成果が無かったものを、費用の多い順に並べます。ここで全部を止めたくなりますが、少し待ってください。",
         reading="さんじゅうにちぶんの言葉を書き出し、成果が無かったものを、費用の多い順に並べます。ここで全部を止めたくなりますが、少し待ってください。",
         telops=["【30日分】を並べる", "すぐには【止めない】"]),
    dict(bg=f"{A}/s_wakeru.png", bg_marks=[], kicker="2 分ける", headline="残す言葉もある",
         narration="働く先を探す人の検索は、除外します。でも、部屋を貸す大家さんの検索なら、一番来てほしい人かもしれません。直すのは、広告から開くページです。",
         reading="働く先を探す人の検索は、除外します。でも、部屋を貸す、おおやさんの検索なら、一番来てほしい人かもしれません。直すのは、広告から開くページです。",
         telops=["成果ゼロでも【お客様】はいる", "直すのは【開くページ】"]),
    dict(bg=f"{A}/s_tashikame.png", bg_marks=[], kicker="3 確かめる", headline="止めすぎを防ぐ",
         narration="除外する言葉が短すぎると、成果の出ている検索まで止まります。管理画面に入れる前に、ほかに何が止まるかを、一覧で確かめます。",
         reading="除外する言葉が短すぎると、成果の出ている検索まで止まります。管理画面に入れる前に、ほかに何が止まるかを、一覧で確かめます。",
         telops=["短い言葉は【止めすぎる】", "入れる前に【一覧で確かめる】"]),
    dict(bg=f"{A}/s_hito.png", bg_marks=[], kicker="4 決める", headline="変えるのは人",
         narration="AIは、表を読んで、1つずつ聞く係です。その仕事を受けているかは、会社の人しか知りません。広告の設定を変えるのは、人です。",
         reading="エーアイは、表を読んで、ひとつずつ聞く係です。その仕事を受けているかは、会社の人しか知りません。広告の設定を変えるのは、人です。",
         telops=["AIは【読んで聞く】", "変えるのは【人】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 Google広告を自社で見直す方法", headline="下書きを公開中",
         narration="広告の会社に任せたままでも、使えます。続きは、エクスブリッジのブログで。",
         reading="広告の会社に任せたままでも、使えます。続きは、エクスブリッジのブログで。",
         telops=["【任せたまま】でも使える", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "Google広告はどんな検索に使われたか｜電子書籍『AI駆動 Google広告を自社で見直す方法』",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-koukoku-minaoshi.html",
     "summary": "電子書籍『AI駆動 Google広告を自社で見直す方法』の紹介。30日分の検索された言葉を書き出し、成果の無いものを、残す、除外する、様子を見るに分ける。除外する言葉が、成果の出た検索まで止めないかを、管理画面に入れる前に確かめる。AIは表を読んで聞く係で、設定を変えるのは人。画面の会社と数はすべて架空。",
     "keywords": ["Google広告", "除外キーワード", "検索語句", "広告費", "リスティング広告", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
