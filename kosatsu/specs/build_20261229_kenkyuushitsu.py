#!/usr/bin/env python3
"""2026-12-29 シリーズ「AI時代に挑戦すべき新規事業」84冊目（理化学機器の商社・研究室の測定データ整理サービス）のショート。
1・6場面目は H3（プロンプトは kbunseki-sales/kosatsu/h3_kenkyuushitsu_prompt.txt）、画面は公開デモの Kurage 分析データ台帳（架空の研究室）、本のページは価格の欄を外した。
価格は出さない。新しい仕組みとは言わない。何割減るとは言わない。同定・判定をするとは言わない。画像は kbunseki-sales/kosatsu/caps84.py → crop84.py。"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
END_R = "システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"; END_N = "システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"
def scene(bg, kicker, headline, narration, reading, telops, marks=None, start=None):
    d = dict(bg=bg, kicker=kicker, headline=headline, narration=narration, reading=reading, telops=telops)
    if marks: d["bg_marks"] = marks
    if start is not None: d["bg_start"] = start
    return d
S = "2026-12-29-rikagaku-sokutei-data-shinjigyou"; A = f"kurage/kosatsu/assets/{S}"; H = "kpvgen/outputs/h3_queue/h3-kosatsu-kenkyuushitsu-8s.mp4"
d = dict(
    title="あの測定データ、どこにあるの？｜理化学機器の商社が始める研究室のデータ整理",
    blog_url="https://exbridge.jp/vibeblog/2026-12-29-kenkyuushitsu-sokutei-data-kanri-sekkei.html",
    summary="卒業した先輩が測ったデータを探す時間と、論文の図を描き直す時間を短くする。Kurage 分析データ台帳は、X線回折・赤外・NMR・GC-MS などの機器が書き出したファイルを研究室ごとに分けて残し、重ねた図をその場で出し、山の位置の数字でも昔の測定を探せる。預かる商社に見えるのは件数と日付だけ。電子書籍『理化学機器の商社が始める研究室の測定データ整理サービス』（シリーズ「AI時代に挑戦すべき新規事業」84冊目）は、事業計画と導入手順をまとめた。画面は架空の研究室の見本。",
    keywords=["研究データ管理", "測定データ", "論文 図", "XRD", "赤外", "NMR", "GC-MS", "研究室", "理化学機器", "分析機器", "新規事業", "Kurage 分析データ台帳", "Kurage"],
    scenes=[
        scene(H, "理化学機器の商社の新規事業", "先輩のデータが、無い", "論文の締め切り前の夜。探しているのは、卒業した先輩が、2年前に測ったデータです。USBメモリを開けても、開けても、出てきません。",
              "論文の、締め切り前の夜。探しているのは、卒業した先輩が、にねん前に測った、データです。ユーエスビーメモリを、開けても、開けても、出てきません。", ["2年前の【測定データ】", "開けても【出てこない】"], start=0),
        scene(f"{A}/s_fig.jpg", "1 論文の図", "入れたら、図になる", "機器が書き出したファイルを入れると、グラフになります。何本か重ねて、論文の幅に合わせて保存する。図を描き直す夜が、短くなるといいですよね。",
              "機器が、書き出したファイルを入れると、グラフになります。なんぼんか重ねて、論文の幅に合わせて、保存する。図を、描きなおす夜が、短くなると、いいですよね。", ["重ねて【違いを見る】", "論文の幅で【保存】"], [[850, 100, 170, 370]]),
        scene(f"{A}/s_find.jpg", "2 昔の測定", "数字で、見つかる", "名前を忘れていても大丈夫。山の位置の数字を入れると、近くに山がある測定が並びます。それが何の物質かを決めるのは、研究する人です。",
              "名前を、忘れていても、大丈夫。山の位置の、数字を入れると、近くに山がある測定が、並びます。それが、なんの物質かを決めるのは、研究する人です。", ["【28.4】と入れるだけ", "決めるのは【研究する人】"], [[34, 564, 1396, 152]]),
        scene(f"{A}/s_watch.jpg", "3 預かる商社", "中身は、見えない", "預かるのは、機器を納めた商社。でも、発表前のデータです。商社の人に見えるのは、件数と日付だけ。読めなかったファイルも、種類と数しか出ません。",
              "預かるのは、機器を納めた、商社。でも、発表前の、データです。商社の人に見えるのは、件数と、日付だけ。読めなかったファイルも、種類と、数しか、出ません。", ["見えるのは【件数と日付】", "名前は【出さない】"], [[34, 360, 1396, 110]]),
        scene(f"{A}/s_book.jpg", "4 本にまとめた", "商社の、新しい仕事", "点検の日に研究室へ入れて、機器のクセも知っている。商社だから、できる仕事です。事業計画と、システムの入れ方をまとめました。AI時代に挑戦すべき新規事業の、84冊目です。",
              "点検の日に、研究室へ入れて、機器のクセも、知っている。商社だから、できる仕事です。事業計画と、システムの入れかたを、まとめました。エーアイ時代に挑戦すべき新規事業の、はちじゅうよんさつめです。", ["機器の【クセを知っている】", "シリーズ【84冊目】"], [[304, 2, 432, 162]]),
        scene(H, "理化学機器の商社の新規事業", "去年のデータ、出ますか", "次の点検の日に、聞いてみませんか。去年のデータ、すぐ出ますか、と。" + END_N, "次の、点検の日に、聞いてみませんか。去年のデータ、すぐ出ますか、と。" + END_R, ["次の点検で【聞いてみる】", "続きは【エクスブリッジのブログ】で"], start=4),
    ])
p = HERE / f"{S}.json"; old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": S, **{k: d[k] for k in ("title", "blog_url", "summary", "keywords")}, "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": d["scenes"]}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
