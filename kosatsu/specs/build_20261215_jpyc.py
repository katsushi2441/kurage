#!/usr/bin/env python3
"""2026-12-15 Kurage JPYC Pay（AIエージェントが JPYC で払って買えるお店にするシステム）の驚きショート。
1・6場面目は H3（夜の小さな店にクラゲの客が光の硬貨で買い物をする）、2〜5場面目は公開デモと vibeblog の記事の画面。
中身は vibeblog「x402 で JPYC 決済を実装する」とデモで確かめたこと（価格は入れない）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261215_jpyc.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-15-jpyc"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-jpyc-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの買い物", headline="AIが自分で払う",
         narration="AIエージェントは、カードで払えません。ところが、日本円のステーブルコインJPYCなら、AIが自分で払って、その場で買い物ができます。",
         reading="エーアイエージェントは、カードで払えません。ところが、日本円の、ステーブルコイン、ジェイピーワイシーなら、エーアイが自分で払って、その場で、買い物ができます。",
         telops=["AIは【カードで払えない】", "【JPYC】なら自分で払える"]),
    dict(bg=f"{A}/demo_402.jpg", bg_marks=[], kicker="眠っていた番号", headline="402で条件を返す",
         narration="ウェブには、長いあいだ使われなかった402という答えがあります。AIが注文すると、お店は402で、何JPYCを、どの財布へ、という条件を返します。",
         reading="ウェブには、長いあいだ、使われなかった、よんまるに、という答えがあります。エーアイが注文すると、お店は、よんまるにで、何ジェイピーワイシーを、どの財布へ、という条件を返します。",
         telops=["使われなかった【402】", "【何JPYCを・どこへ】を返す"]),
    dict(bg=f"{A}/demo_sign.jpg", bg_marks=[], kicker="画面はいらない", headline="署名して送り直す",
         narration="AIは自分の財布で支払いに署名して、同じ注文を送り直すだけ。カード番号を入れる画面はいりません。",
         reading="エーアイは、自分の財布で、支払いに署名して、同じ注文を、送り直すだけ。カード番号を入れる画面は、いりません。",
         telops=["財布で【署名するだけ】", "カードの【画面はいらない】"]),
    dict(bg=f"{A}/blog_himitsu.jpg", bg_marks=[], kicker="ガス代はお店が", headline="1回 約0.27円",
         narration="ガス代はお店が持つので、AIはJPYCだけ持っていれば払えます。本番で払ったときのガス代は、1回、約0.27円でした。",
         reading="ガス代は、お店が持つので、エーアイは、ジェイピーワイシーだけ持っていれば、払えます。本番で払ったときの、ガス代は、1回、やく、れいてんにななえん、でした。",
         telops=["ガス代は【お店が持つ】", "1回【約0.27円】"]),
    dict(bg=f"{A}/blog_order.jpg", bg_marks=[], kicker="失敗したら", headline="代金を取らない",
         narration="AIは入力をよく間違えます。だから、確かめて、中身を作って、成功したときだけ送金する。失敗した呼び出しから、代金は取りません。",
         reading="エーアイは、入力を、よく間違えます。だから、確かめて、中身を作って、成功したときだけ、送金する。失敗した呼び出しから、代金は、取りません。",
         telops=["AIは【入力を間違える】", "【成功したときだけ】送金"]),
    dict(bg=H3, bg_start=4, kicker="Kurage JPYC Pay", headline="AIが買えるお店に",
         narration="AIエージェントが、JPYCで払って買えるお店に。Kurage JPYC Pay。続きは、エクスブリッジのブログで。",
         reading="エーアイエージェントが、ジェイピーワイシーで払って、買えるお店に。クラゲ、ジェイピーワイシー、ペイ。続きは、エクスブリッジのブログで。",
         telops=["AIが【買えるお店】に", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】AIが自分でお金を払って買い物する｜JPYCで払える x402 のしくみ Kurage JPYC Pay",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-15-x402-jpyc-jissou.html",
    "summary": "AIエージェントはカードで払えない。けれども日本円のステーブルコイン JPYC と、HTTP の 402 を使う x402 なら、AI が自分で署名して払い、その場で商品を受け取れる。ガス代はお店が持ち、本番では1回約0.27円。API が失敗したら代金を取らない順番で作った Kurage JPYC Pay のしくみを1分で紹介するショート。",
    "keywords": ["JPYC", "x402", "AIエージェント", "JPYC決済", "ステーブルコイン", "Polygon", "Kurage JPYC Pay"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
