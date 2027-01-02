#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 バナーとサムネイルの作り方・直し方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。店は架空。本と製品の価格は書かない。クリックや売上が増えると言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_banner_thumbnail.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-banner-thumbnail-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-banner-thumbnail-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="バナーとサムネイルの作り方", headline="離れて見る",
         narration="近くではきれいに見えた画像も、スマホの一覧では幅3センチ。そこで字が読めるかは、出す前に計算できます。",
         reading="近くでは、きれいに見えた画像も、スマホの一覧では、はば、さんセンチ。そこで字が読めるかは、出す前に計算できます。",
         telops=["一覧では【幅3センチ】", "読めるかは【計算】できる"]),
    dict(bg=f"{A}/s_chijimu.png", bg_marks=[], kicker="1 縮めた大きさ", headline="字は何ピクセル",
         narration="見本の画像を測ると、見出しは約10ピクセル、説明は4ピクセル台でした。目安の12より小さく、読みにくい大きさです。",
         reading="見本の画像を測ると、見出しは、やくじゅっピクセル、説明は、よんピクセル台でした。目安の、じゅうによりも小さく、読みにくい大きさです。",
         telops=["見出しは【約10px】", "目安は【12px以上】"]),
    dict(bg=f"{A}/s_kosa.png", bg_marks=[], kicker="2 写真の上の字", headline="平均で測らない",
         narration="写真の上の字は、背景の明るさを平均すると、読みにくい所が隠れます。悪い所で測って、重ねる色の濃さを決めます。",
         reading="写真の上の字は、背景の明るさを平均すると、読みにくいところが隠れます。悪いところで測って、重ねる色の、こさを決めます。",
         telops=["【平均】だと隠れる", "【悪い所】で測る"]),
    dict(bg=f"{A}/s_naosu.png", bg_marks=[], kicker="3 直す順番", headline="まず字を減らす",
         narration="直す順番は、字を減らす、大きくする、色を変える。99字の画像が、22字になりました。",
         reading="直す順番は、字を減らす、大きくする、色を変える。きゅうじゅうきゅう文字の画像が、にじゅうに文字になりました。",
         telops=["【字を減らす】のが先", "【99字】から【22字】へ"]),
    dict(bg=f"{A}/s_hito.png", bg_marks=[], kicker="4 最後は人の目", headline="3秒だけ見せる",
         narration="案を出して測るのはAI。最後は、作っていない人に3秒見せて、何の画像だったかを聞きます。",
         reading="案を出して測るのは、エーアイ。最後は、作っていない人に、さんびょう見せて、何の画像だったかを聞きます。",
         telops=["案と測定は【AI】", "作っていない人に【3秒】"]),
    dict(bg=H3, bg_start=4, kicker="『AI駆動 バナーとサムネイルの作り方・直し方』", headline="読める画像に",
         narration="デザイナーのいない会社が、画像を測って直すための本です。続きは、エクスブリッジのブログで。",
         reading="デザイナーのいない会社が、画像を測って直すための本です。続きは、エクスブリッジのブログで。",
         telops=["【測るプログラム】つき", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "そのバナー、スマホの一覧で読めますか｜電子書籍『AI駆動 バナーとサムネイルの作り方・直し方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-banner-thumbnail-contrast-sumaho-tenken.html",
     "summary": "電子書籍『AI駆動 バナーとサムネイルの作り方・直し方 ― 伝える1行を決めて、スマホの一覧で読めるかを測ってから出す』の紹介。スマホの一覧に縮めたときの字の大きさ、字と背景の明るさの比（コントラスト比）、写真の上の字は平均でなく読みにくい所で測ること、字を減らすことから始める直す順番、作っていない人に3秒見せる確かめ方まで。画像と数は架空の店の見本で、クリックや売上が増えると約束する本ではない。",
     "keywords": ["バナー", "サムネイル", "OGP画像", "コントラスト比", "見出し画像", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
