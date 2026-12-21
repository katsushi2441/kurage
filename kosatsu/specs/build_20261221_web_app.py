#!/usr/bin/env python3
"""2026-12-21 「業務のスマホアプリはブラウザでも作れる」の驚きショート（記事: vibeblog の sumaho-app-web-browser-native-chigai）。
1・6場面目は H3（スマホで設備の QRコードを撮るとブラウザの入力画面が開く。文字は写さない）、2〜5場面目は当社のシステムの見本データの画面。
切り出しは assets/2026-12-21-web-app/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_web_app.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-web-app"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-web-app-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-sumaho-app-web-browser-native-chigai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="アプリは作らなくていい",
         narration="業務で使うスマホのシステムは、ストアに出すアプリを作らなくても、ブラウザで作れることが多いんです。",
         reading="業務で使う、スマホのシステムは、ストアに出すアプリを作らなくても、ブラウザで作れることが、多いんです。",
         telops=["ストアの【アプリは要らない】", "【ブラウザ】で動く"]),
    dict(bg=f"{A}/s_barcode.jpg", bg_marks=[], kicker="1 カメラも使える", headline="バーコードを撮る",
         narration="スマホのブラウザでバーコードを撮ると、サーバーが読み取って、棚に何をしまったかが残ります。",
         reading="スマホのブラウザで、バーコードを撮ると、サーバーが読み取って、棚に何をしまったかが、残ります。",
         telops=["ブラウザで【バーコードを撮る】", "読み取りは【サーバー】"]),
    dict(bg=f"{A}/s_tenken.jpg", bg_marks=[], kicker="2 QRで開く", headline="点検表がすぐ出る",
         narration="設備のQRコードを標準のカメラで読むと、その設備の点検表がブラウザで開きます。",
         reading="設備の、キューアールコードを、標準のカメラで読むと、その設備の点検表が、ブラウザで開きます。",
         telops=["【標準のカメラ】で読む", "【点検表】が開く"]),
    dict(bg=f"{A}/s_monshin.jpg", bg_marks=[], kicker="3 入れてもらえない人にも", headline="自分のスマホで問診",
         narration="患者さんにアプリを入れてもらうのは無理でも、QRコードを読めば、自分のスマホで問診票に答えられます。",
         reading="患者さんに、アプリを入れてもらうのは無理でも、キューアールコードを読めば、自分のスマホで、問診票に答えられます。",
         telops=["アプリを【入れなくていい】", "【自分のスマホ】で答える"]),
    dict(bg=f"{A}/s_label.jpg", bg_marks=[], kicker="4 配るのも直すのも", headline="URLを渡すだけ",
         narration="配るのはURLかQRコードだけ。直すときはサーバーの1か所で、全員が新しい版になります。",
         reading="配るのは、ユーアールエルか、キューアールコードだけ。直すときは、サーバーの一か所で、全員が、新しい版になります。",
         telops=["配るのは【URLかQR】", "直すのは【サーバー1か所】"]),
    dict(bg=H3, bg_start=4, kicker="Webアプリ", headline="まずブラウザで",
         narration="アプリが要るのは、裏で動き続ける処理などだけ。まずはブラウザで。続きは、エクスブリッジのブログで。",
         reading="アプリが要るのは、裏で動き続ける処理などだけ。まずは、ブラウザで。続きは、エクスブリッジのブログで。",
         telops=["アプリが要るのは【一部だけ】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】業務のスマホアプリ、実はアプリを作らなくていい？ブラウザでカメラもQRも使える",
    "blog_url": BLOG,
    "summary": "業務で使うスマホのシステムは、App Store や Google Play に出すネイティブアプリを作らなくても、スマホのブラウザで動く Webアプリで作れることが多い。バーコードを撮って置き場所を残す、設備の QRコードで点検表を開く、患者さんが自分のスマホで問診票に答える、といった当社のシステムはどれもアプリを入れずに動く。配るのは URL か QRコードだけで、直すのはサーバーの1か所。ネイティブアプリが要るのは、裏で動き続ける処理や iPhone の NFC など一部だけ、ということを1分で紹介するショート。",
    "keywords": ["Webアプリ ネイティブアプリ 違い", "スマホアプリ ブラウザ", "業務アプリ", "PWA", "QRコード", "バーコード"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
