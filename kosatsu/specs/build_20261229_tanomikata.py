#!/usr/bin/env python3
"""2026-12-29 仕事の頼みごと19個で見つけたAIの間違い。数字は kbusiness の記録と記事に書いたものだけ。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_tanomikata.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-tanomikata"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tanomikata-8s.mp4"
def s(bg, k, h, n, r, t, st=None):
    d = dict(bg=bg, kicker=k, headline=h, narration=n, reading=r, telops=t)
    if st is None: d["bg_marks"] = []
    else: d["bg_start"] = st
    return d
scenes = [
    s(H3, "AIの間違い", "どこを見ればいい？", "AIは間違えるから確かめて、と言われます。では、どこを見ればいいのか。仕事の頼みごと19個で試しました。",
      "エーアイは間違えるから確かめて、と言われます。では、どこを見ればいいのか。仕事の頼みごと、じゅうきゅうこで試しました。", ["AIの間違い、【どこを見る】？", "仕事の頼みごと【19個】"], 0),
    s(f"{A}/s_shurui.jpg", "19個を全部読んだ", "11個に直す所", "19個のうち11個に、直す所がありました。間違いは5つに分かれます。いちばん多いのは、渡していないことを足す間違いです。",
      "じゅうきゅうこのうち、じゅういっこに、直すところがありました。間違いは、いつつに分かれます。いちばん多いのは、渡していないことを足す間違いです。", ["19個のうち【11個】", "多いのは【足す】間違い"]),
    s(f"{A}/s_tasu.jpg", "渡していないこと", "免許まで作った", "求人票では、実在しない名前の免許が、応募の条件に書かれました。文が自然なので、読み飛ばしてしまいます。",
      "求人票では、実在しない名前の免許が、応募の条件に書かれました。文が自然なので、読み飛ばしてしまいます。", ["【実在しない】名前の免許", "自然な文ほど【読み飛ばす】"]),
    s(f"{A}/s_jukkai.jpg", "見積書の合計", "10回で、合うのは3回", "見積もりの合計を、同じ文で10回頼みました。合ったのは3回だけ。式は正しいのに、答えが違います。",
      "見積もりの合計を、同じ文でじゅっかい頼みました。合ったのは、さんかいだけ。式は正しいのに、答えが違います。", ["合ったのは【3回】だけ", "式は正しいのに【答えが違う】"]),
    s(f"{A}/s_sangyo.jpg", "頼み方を変える", "3行に分ける", "そこで、小計、消費税、合計の3行に分けて書いて、と頼みました。すると10回とも合いました。それでも、最後は電卓で確かめます。",
      "そこで、しょうけい、しょうひぜい、ごうけいの、さんぎょうに分けて書いて、と頼みました。すると、じゅっかいとも合いました。それでも、最後は電卓で確かめます。", ["【小計・消費税・合計】に分ける", "【10回とも】合った"]),
    s(H3, "まとめ", "19個の頼み方を公開", "19個の頼み方は、AIの答えと、間違えた所まで載せています。続きは、エクスブリッジのブログで。",
      "じゅうきゅうこの頼み方は、エーアイの答えと、間違えたところまで載せています。続きは、エクスブリッジのブログで。", ["頼み方は【コピーして使える】", "続きは【エクスブリッジのブログ】で"], 4),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "AIの間違いはどこを見る？｜仕事の頼みごと19個で試したら、11個に直す所があった",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-seisei-ai-machigai-rei-19-tanomigoto.html",
     "summary": "議事録、見積書の比較、求人票など、仕事の頼みごと19個をAIに頼み、答えを全部読みました。渡していないことを足す、渡したことを消す、計算を間違えるなど、見る所と、見積もりの合計が合うようになった頼み方を紹介します。",
     "keywords": ["生成AI", "AIの間違い", "プロンプト", "事務作業", "見積書", "業務効率化"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12,
     "kurage_job_id": old.get("kurage_job_id", "44a5859cdd9d57e4"), "scenes": scenes}
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes), j["kurage_job_id"])
