#!/usr/bin/env python3
"""2026-12-27 シリーズ「AI時代に挑戦すべき新規事業」72冊目（結婚式場・QR受付とふたりの記念ページ）のショート。
1・6場面目は H3（プロンプトは kqrpage-sales/kosatsu/h3_kekkon_prompt.txt）、画面は公開デモの Kurage QRページ（架空の式）、本のページは価格の欄を外した。
価格は出さない。新しい仕組みとは言わない。アレルギーが安心とは言わない。受付の人が減るとは言わない。画像は kqrpage-sales/kosatsu/caps72.py → crop72.py。"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
END_R = "システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"; END_N = "システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。"
def scene(bg, kicker, headline, narration, reading, telops, marks=None, start=None):
    d = dict(bg=bg, kicker=kicker, headline=headline, narration=narration, reading=reading, telops=telops)
    if marks: d["bg_marks"] = marks
    if start is not None: d["bg_start"] = start
    return d
S = "2026-12-27-kekkonshikijou-qr-uketsuke-shinjigyou"; A = f"kurage/kosatsu/assets/{S}"; H = "kpvgen/outputs/h3_queue/h3-kosatsu-kekkon-8s.mp4"
d = dict(
    title="結婚式の受付、電波が切れたらどうする｜結婚式場が始めるQR受付とふたりの記念ページ",
    blog_url="https://exbridge.jp/vibeblog/2026-12-27-kekkonshiki-qr-uketsuke-offline-sekkei.html",
    summary="結婚式の受付で、五十音の名簿を指でたどる時間を短くする。Kurage QRページの結婚式の使い方は、招待状の返事を1つの名簿にまとめ、当日はQRコードか、よみがなで名前と席を出す。食べられないものを書いた方の一覧は会場へ。同じ人を2回受け付けると知らせ、電波が切れても、開いたままの画面なら続けられる。電子書籍『結婚式場が始めるQR受付とふたりの記念ページ』（シリーズ「AI時代に挑戦すべき新規事業」72冊目）は、事業計画と導入手順をまとめた。画面は架空の見本。",
    keywords=["結婚式 受付", "QRコード", "QR受付", "Web招待状", "結婚式場", "アレルギー", "披露宴", "ブライダル", "新規事業", "Kurage QRページ", "Kurage"],
    scenes=[
        scene(H, "結婚式場の新規事業", "受付で、指が止まる", "結婚式の受付。名簿を指でたどっているうちに、後ろに列ができていきます。せっかくのお祝いの日に、受付のかたが、顔を上げられないんです。",
              "結婚式の、受付。名簿を、指でたどっているうちに、後ろに、列ができていきます。せっかくの、お祝いの日に、受付のかたが、顔を、上げられないんです。", ["名簿を【指でたどる】", "後ろに【列ができる】"], start=0),
        scene(f"{A}/s_desk.jpg", "1 当日の受付", "よみがな2文字で出る", "招待状の返事を、1つの名簿にまとめておきます。当日は、QRコードを読むか、よみがなを2文字打つだけ。お名前と人数と、お席が出ます。",
              "招待状の返事を、ひとつの名簿に、まとめておきます。当日は、キューアールコードを読むか、よみがなを、にもじ打つだけ。お名前と、人数と、お席が出ます。", ["QRコードか【よみがな】", "名前と人数と【お席】"], [[36, 448, 640, 136]]),
        scene(f"{A}/s_food.jpg", "2 食べられないもの", "会場の人が、聞き直す", "食べられないものは、招待客が自分で書いて、会場に届きます。でも、それで終わりではありません。どこまで避けるのか、会場の人が、ご本人に聞き直します。",
              "食べられないものは、招待客が、自分で書いて、会場に届きます。でも、それで終わりでは、ありません。どこまで避けるのか、会場の人が、ご本人に、聞きなおします。", ["招待客が【自分で書く】", "会場の人が【聞き直す】"], [[70, 212, 1320, 400]]),
        scene(f"{A}/s_dup.jpg", "3 うまくいかないとき", "電波が切れても、続ける", "同じ人を2回受け付けたら、先に付けた時刻と係を知らせます。電波が切れても、開いたままの画面なら続けられる。引き出しには、紙の名簿も入れておきます。",
              "同じ人を、にかい受け付けたら、先に付けた時刻と、かかりを知らせます。電波が切れても、開いたままの画面なら、続けられる。引き出しには、紙の名簿も、入れておきます。", ["2回目は【赤く知らせる】", "最後は【紙の名簿】"], [[66, 226, 1320, 236]]),
        scene(f"{A}/s_book.jpg", "4 本にまとめた", "結婚式場の新規事業", "前の日に一緒に試して、当日は横に立てる。式場だから、できる仕事です。事業計画と、システムの入れ方をまとめました。AI時代に挑戦すべき新規事業の、72冊目です。",
              "前の日に、一緒に試して、当日は、横に立てる。式場だから、できる仕事です。事業計画と、システムの入れかたを、まとめました。エーアイ時代に挑戦すべき新規事業の、ななじゅうにさつめです。", ["当日は【横に立てる】", "シリーズ【72冊目】"], [[304, 2, 432, 162]]),
        scene(H, "結婚式場の新規事業", "顔を上げて、お迎え", "次の式の受付は、顔を上げて、お迎えできそうですか。" + END_N, "次の式の受付は、顔を上げて、お迎え、できそうですか。" + END_R, ["顔を上げて【お迎え】", "続きは【エクスブリッジのブログ】で"], start=4),
    ])
p = HERE / f"{S}.json"; old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": S, **{k: d[k] for k in ("title", "blog_url", "summary", "keywords")}, "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": d["scenes"]}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
