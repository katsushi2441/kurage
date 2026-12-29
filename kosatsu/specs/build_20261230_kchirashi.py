#!/usr/bin/env python3
"""2026-12-30 Kurage チラシ・POPのショート（Kurage 考察ショート）。中身は vibeblog の記事と、デモの見本だけ。製品の価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261230_kchirashi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-30-kchirashi"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kchirashi-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="AIにチラシの一言を頼む", headline="数字は合っていた",
         narration="AIにチラシの一言を頼むと、17時からコロッケを揚げています、と書きました。本当は、15時からです。",
         reading="エーアイに、チラシのひとことを頼むと、じゅうしちじからコロッケを揚げています、と書きました。本当は、じゅうごじからです。",
         telops=["AI「【17時】から揚げています」", "本当は【15時】から"]),
    dict(bg=f"{A}/s_hikaku.jpg", bg_marks=[], kicker="1 数えてみる", headline="決まりでは減らない",
         narration="決まりを足しても、60件中8件に出ました。先に、使う事実を1行選ばせると、0件になりました。",
         reading="決まりを足しても、ろくじゅっけんちゅう、はちけんに出ました。先に、使う事実を、いちぎょう選ばせると、ゼロけんになりました。",
         telops=["決まりを足しても【8件】", "事実を選ばせると【0件】"]),
    dict(bg=f"{A}/s_an.jpg", bg_marks=[], kicker="2 見比べる", headline="元の1行と並べる",
         narration="17時は、夜の開店の時刻でした。本当にある数字なので、機械の点検は通ります。だから、元の事実と並べて、人が見ます。",
         reading="じゅうしちじは、夜の開店の時刻でした。本当にある数字なので、機械の点検は、とおります。だから、元の事実と並べて、ひとが見ます。",
         telops=["【本当にある数字】は通る", "【元の事実】と並べて見る"]),
    dict(bg=f"{A}/s_stop.jpg", bg_marks=[], kicker="3 刷る前に", headline="機械が止める",
         narration="違う曜日、終わった日付、必ずという言い切り。こちらは機械が見つけます。直すまで、刷ってよいにできません。",
         reading="違う曜日。終わった日付。かならず、という言い切り。こちらは、機械が見つけます。直すまで、すってよい、にできません。",
         telops=["【違う曜日】【言い切り】", "【直すまで】進めない"]),
    dict(bg=f"{A}/s_suri.jpg", bg_marks=[], kicker="4 刷ったあと", headline="古い紙が分かる",
         narration="紙は、刷ったあとに古くなります。値段を1か所直すと、前の値段のままの紙が、一覧に出ます。",
         reading="紙は、すったあとに、古くなります。値段を、いっかしょ直すと、前の値段のままの紙が、一覧に出ます。",
         telops=["値段を直すのは【1か所】", "【刷り直す紙】が出る"]),
    dict(bg=H3, bg_start=4, kicker="Kurage チラシ・POP", headline="どの行から書いた？",
         narration="AIの文を確かめるときは、どの行から書いたの、と聞いてみてください。続きは、エクスブリッジのブログで。",
         reading="エーアイの文を確かめるときは、どのぎょうから書いたの、と聞いてみてください。続きは、エクスブリッジのブログで。",
         telops=["【どの行から】書いたの？", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIのチラシ、数字は合っているのにうそ｜どの行から書いたの",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-30-ai-suuji-atteru-noni-uso-hallucination.html",
     "summary": "AIにチラシの一言を頼んだら、15時から揚げるコロッケを「17時から」と書いた話。17時は夜の開店の時刻なので、知らない数字を止める点検は通ってしまう。決まりを足しても減らず、使う事実を1行選ばせてから書かせると、60件中0件になった。Kurage チラシ・POPは、チラシ・メニュー・POPを同じ税込の値段で作り、値段を変えると刷り直す紙が分かる。画面は架空の食堂の見本で、実際のお店では、まだ試していない。事実を選ばせる作りは、公開した版にはまだ入れていない。",
     "keywords": ["ハルシネーション", "AI", "チラシ作成", "メニュー", "POP", "値上げ", "飲食店", "プロンプト", "MCP", "Claude Code", "Kurage チラシ・POP", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
