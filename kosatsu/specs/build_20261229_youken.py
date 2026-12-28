#!/usr/bin/env python3
"""2026-12-29 シリーズ「AI時代に挑戦すべき新規事業」81冊目（システム開発会社・AIの要件聞き取りと設計書づくり）のショート。
1・6場面目は H3（プロンプトは karchitect-sales/kosatsu/h3_youken_prompt.txt）、画面は手元で動かした Kurage Architect（架空の案件）、本のページは価格の欄を外した。
価格は出さない。何割減るとは言わない。AI が要件を決めるとは言わない。画像は karchitect-sales/kosatsu/caps81.py → crop81.py。"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
END_R = "システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"; END_N = "システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"
def scene(bg, kicker, headline, narration, reading, telops, marks=None, start=None):
    d = dict(bg=bg, kicker=kicker, headline=headline, narration=narration, reading=reading, telops=telops)
    if marks: d["bg_marks"] = marks
    if start is not None: d["bg_start"] = start
    return d
S = "2026-12-29-system-kaihatsu-youken-kikitori-shinjigyou"; A = f"kurage/kosatsu/assets/{S}"; H = "kpvgen/outputs/h3_queue/h3-kosatsu-youken-8s.mp4"
d = dict(
    title="要件定義に、値段を付ける｜システム開発会社が始めるAIの聞き取りと設計書づくり",
    blog_url="https://exbridge.jp/vibeblog/2026-12-29-youken-teigi-ai-gijiroku-sekkei.html",
    summary="見積りのために話を聞き、画面の絵まで描いて、お断りの電話が来る。その整理の仕事を、開発の前の有料の仕事にする。Kurage Architect は、打ち合わせの議事録から要望と決まっていないことを元の発言つきで拾い、業務の流れの図を下書きし、版ごとにお客様の確認を受けて、要件定義書を Word と PDF で出す。AI が書いたものは「提案」で、「確認済み」は人だけが付ける。電子書籍『システム開発会社が始めるAIの要件聞き取りと設計書づくり』（シリーズ「AI時代に挑戦すべき新規事業」81冊目）は、事業計画と導入手順をまとめた。画面は架空の案件の見本。",
    keywords=["要件定義", "要件定義書", "業務フロー図", "シーケンス図", "議事録", "ヒアリング", "システム開発会社", "受託開発", "設計書", "新規事業", "Kurage Architect", "Kurage"],
    scenes=[
        scene(H, "システム開発会社の新規事業", "描いた絵だけ、残った", "2回訪ねて話を聞き、画面の絵まで描きました。3週間後、今回は他社さんに決めました、と電話が来ます。残ったのは、うちが整理した資料だけです。",
              "にかい訪ねて、話を聞き、画面の絵まで、描きました。さんしゅうかんご、こんかいは、他社さんに決めました、と電話が来ます。残ったのは、うちが整理した、資料だけです。", ["2回訪ねて【絵まで描いた】", "届いたのは【お断り】"], start=0),
        scene(f"{A}/s_intake.jpg", "1 議事録から拾う", "だれの言葉か、残る", "その整理の仕事に、先に値段を付けませんか。議事録を入れると、AIが要望を並べます。1件ずつに、元の発言が付く。見つからないものは、捨てます。",
              "その、整理の仕事に、先に値段を、付けませんか。議事録を入れると、エーアイが、要望を並べます。いっけんずつに、もとの発言が付く。見つからないものは、捨てます。", ["要望に【元の発言】", "無いものは【捨てる】"], [[180, 200, 1210, 136]]),
        scene(f"{A}/s_items.jpg", "2 業務の流れ", "AIは、提案まで", "今の仕事の流れも、AIが下書きします。でも、付く札は、提案。確認済みに変えられるのは、人だけです。間違っていたら、一行直せば図も変わります。",
              "今の、仕事の流れも、エーアイが、下書きします。でも、付く札は、提案。確認済みに、変えられるのは、人だけです。間違っていたら、いちぎょう直せば、図も変わります。", ["AIが書いたら【提案】", "決めるのは【人】"], [[60, 40, 190, 110]]),
        scene(f"{A}/s_share.jpg", "3 お客様の確認", "違う、と言える", "お客様は、スマホで開いて、これでよいか、直してほしいかを押すだけ。言った、言わないになる前に、違うと言っていただけます。",
              "お客様は、スマホで開いて、これでよいか、直してほしいかを、押すだけ。いった、いわないになる前に、違うと、言っていただけます。", ["スマホで【押すだけ】", "早めに【違うと言える】"]),
        scene(f"{A}/s_book.jpg", "4 本にまとめた", "請ける前の、仕事", "できた一冊は、お客様のもの。開発は、よそに頼んでも構いません。値段の決め方から、システムの入れ方までをまとめました。AI時代に挑戦すべき新規事業の、81冊目です。",
              "できた、いっさつは、お客様のもの。開発は、よそに頼んでも、構いません。値段の決めかたから、システムの入れかたまでを、まとめました。エーアイ時代に挑戦すべき新規事業の、はちじゅういっさつめです。", ["よそに頼んでも【かまわない】", "シリーズ【81冊目】"], [[304, 2, 432, 162]]),
        scene(H, "システム開発会社の新規事業", "何時間、使いましたか", "お断りになった見積りを、3つ出してみてください。何時間、使っていましたか。" + END_N, "お断りになった、見積りを、みっつ、出してみてください。なんじかん、使っていましたか。" + END_R, ["お断りの【見積りを3つ】", "続きは【エクスブリッジのブログ】で"], start=4),
    ])
p = HERE / f"{S}.json"; old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": S, **{k: d[k] for k in ("title", "blog_url", "summary", "keywords")}, "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": d["scenes"]}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
