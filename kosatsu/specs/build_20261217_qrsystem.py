#!/usr/bin/env python3
"""2026-12-17 電子書籍『AI駆動 QRコード業務システムの始め方』の驚きショート（記事: vibeblog 2026-12-17-sumaho-browser-qr-shashin-soushin-app-fuyou）。
1・6場面目は H3（工場でスマホを設備のラベルにかざす）、2〜5場面目は Kurage 点検のデモの画面と Mind の本のページ（価格の欄は外す）。
事実は ktenken のコードと kbook-qr-system/manuscript のものだけ。画像は kurage/kosatsu/crop_20261217_qrsystem.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_qrsystem.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-qrsystem"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-qrsystem-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-sumaho-browser-qr-shashin-soushin-app-fuyou.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの作り方", headline="アプリなしでQR",
         narration="iPhoneとAndroidのアプリを作らずに、スマホのブラウザだけで、QRコードを撮って記録する業務システムが作れます。",
         reading="アイフォーンとアンドロイドのアプリを作らずに、スマホのブラウザだけで、キューアールコードを撮って記録する業務システムが作れます。",
         telops=["アプリを【作らない】", "スマホの【ブラウザだけ】で"]),
    dict(bg=f"{A}/s_label.jpg", bg_marks=[], kicker="1 QRの中身はURL", headline="標準カメラで開く",
         narration="QRコードの中身は、その設備の画面のURLです。スマホの標準のカメラで撮っても、そのまま点検表が開きます。",
         reading="キューアールコードの中身は、その設備の画面のユーアールエルです。スマホの標準のカメラで撮っても、そのまま点検表が開きます。",
         telops=["中身は【画面のURL】", "インストール【なし】"]),
    dict(bg=f"{A}/s_scan.jpg", bg_marks=[], kicker="2 ブラウザでカメラ", headline="サーバーで読む",
         narration="ブラウザの中でカメラを起動し、映像の1コマをサーバーへ送って、サーバーでQRコードを読みます。読めなければ白黒にして読み直します。",
         reading="ブラウザの中でカメラを起動し、映像のひとコマをサーバーへ送って、サーバーでキューアールコードを読みます。読めなければ白黒にして読み直します。",
         telops=["ブラウザで【カメラ起動】", "サーバーで【QRを読む】"]),
    dict(bg=f"{A}/s_check.jpg", bg_marks=[], kicker="3 写真も送れる", headline="良・不良と写真",
         narration="点検表が開いたら、良・不良を選んで写真を付けるだけ。写真はブラウザで縮めてから送るので、大きな写真でも残ります。",
         reading="点検表が開いたら、良、不良を選んで写真を付けるだけ。写真はブラウザで縮めてから送るので、大きな写真でも残ります。",
         telops=["良・不良を【タップ】", "写真は【縮めて送る】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 応用は4つで決まる", headline="貸出・棚卸しにも",
         narration="QRを何に貼るか、誰が撮るか、何を記録するか、写真が要るか。この4つを決めれば、備品の貸出や棚卸しにも作り変えられます。",
         reading="キューアールを何に貼るか、誰が撮るか、何を記録するか、写真が要るか。この4つを決めれば、備品の貸出や棚卸しにも作り変えられます。",
         telops=["【4つ】を決めるだけ", "【AI駆動 QRコード業務システムの始め方】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 点検", headline="記録をスマホで",
         narration="アプリなしで、現場の記録をスマホから。AIが読める本で、作り方を一緒に。続きは、エクスブリッジのブログで。",
         reading="アプリなしで、現場の記録をスマホから。エーアイが読める本で、作り方を一緒に。続きは、エクスブリッジのブログで。",
         telops=["【アプリなし】で現場の記録", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】アプリを作らずQRコードで業務システム｜AI駆動 QRコード業務システムの始め方",
    "blog_url": BLOG,
    "summary": "iPhone・Android のアプリを作らずに、スマホのブラウザでカメラを起動し、QRコードを読み、写真をサーバーへ送る業務システムが作れる。QR の中身を画面の URL にすれば標準のカメラでも開き、写真はブラウザで縮めてから送る。QR を何に貼るか・誰が撮るか・何を記録するか・写真が要るかの4つで、備品の貸出や棚卸しにも応用できる。電子書籍『AI駆動 QRコード業務システムの始め方』と見本の Kurage 点検を1分で紹介するショート。",
    "keywords": ["QRコード 業務システム", "スマホ カメラ ブラウザ", "アプリ不要", "getUserMedia", "Kurage 点検", "AI駆動 QRコード業務システムの始め方", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
