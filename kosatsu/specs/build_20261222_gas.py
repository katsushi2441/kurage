#!/usr/bin/env python3
"""2026-12-22 電子書籍『GASで社内システムはどこまで作れるのか』と vibeblog『GASは社内の基幹システムに届かない』の驚きショート。
価格は出さない。きっかけの X の投稿者の名前は出さない（本の決まり）。
1・6場面目は H3（夕方の事務所・光の雲から伸びる光がガラスの向こうのサーバーに届かず、サーバーの側から出した光でつながる）、2〜5場面目は記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_gas.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-gas"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-gas-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="GASは最強か", headline="基幹には届かない",
         narration="AIで社内ツールを作るなら、GASが最強。そんな話が広く読まれました。半分は当たっています。でも、社内の基幹システムには、そのままでは届きません。",
         reading="エーアイで、社内ツールを作るなら、ガスが最強。そんな話が、広く読まれました。半分は、当たっています。でも、社内の基幹システムには、そのままでは、届きません。",
         telops=["【GASは最強】か", "社内の【基幹システム】には届かない"]),
    dict(bg=f"{A}/s1.png", bg_marks=[], kicker="動いている場所", headline="Googleのサーバー",
         narration="GASが動いているのは、会社の中ではなく、Googleのサーバーです。インターネット越しに通信するので、社内のLANの中にある機械には、外から電話をかけても内線につながらないのと同じで、届きません。",
         reading="ガスが動いているのは、会社の中ではなく、グーグルのサーバーです。インターネット越しに通信するので、社内のランの中にある機械には、外から電話をかけても、内線につながらないのと同じで、届きません。",
         telops=["【Googleのサーバー】で動く", "社内の【LAN】は内線のようなもの"]),
    dict(bg=f"{A}/s2.png", bg_marks=[], kicker="DBに直接つなぐなら", headline="基幹を外に出す",
         narration="JDBCで基幹のデータベースにつなぐには、GoogleのIPアドレスの範囲を許可して、データベースをインターネットに出すことになります。その範囲はよく変わり、世界中のGASが同じ範囲から来ます。",
         reading="ジェーディービーシーで、基幹のデータベースにつなぐには、グーグルの、アイピーアドレスの範囲を許可して、データベースを、インターネットに出すことになります。その範囲は、よく変わり、世界中のガスが、同じ範囲から来ます。",
         telops=["【IPの範囲】を許可する", "範囲は【よく変わる】"]),
    dict(bg=f"{A}/s3.png", bg_marks=[], kicker="もう一つの道", headline="向きを逆にする",
         narration="社内に小さなプログラムを置いて、社内からGoogleへ送れば、基幹を外に出さずに済みます。ただ、そのプログラムを動かし続ける仕事が、会社に戻ってきます。",
         reading="社内に、小さなプログラムを置いて、社内から、グーグルへ送れば、基幹を外に出さずに済みます。ただ、そのプログラムを、動かし続ける仕事が、会社に戻ってきます。",
         telops=["【社内からGoogleへ】送る", "サーバー管理は【ゼロではない】"]),
    dict(bg=f"{A}/s4.png", bg_marks=[], kicker="知っておきたい上限", headline="1回6分まで",
         narration="1回の実行は、個人のアカウントでも、ワークスペースでも6分まで。時刻で動くトリガーは、作った人のアカウントで動きます。作った人が辞めたときのことも、先に決めておく必要があります。",
         reading="いっかいの実行は、個人のアカウントでも、ワークスペースでも、ろっぷんまで。時刻で動くトリガーは、作った人のアカウントで動きます。作った人が辞めたときのことも、先に決めておく必要があります。",
         telops=["1回の実行は【6分】まで", "トリガーは【作った人】のアカウント"]),
    dict(bg=H3, bg_start=4, kicker="システムにする合図", headline="基幹とつなぐなら",
         narration="止まると困る、データがたまる、社外の人が触る、基幹とつなぐ。このどれかに当たったら、GASではなくシステムとして作る合図です。続きは、エクスブリッジのブログで。",
         reading="止まると困る、データがたまる、社外の人が触る、基幹とつなぐ。このどれかに当たったら、ガスではなく、システムとして作る合図です。続きは、エクスブリッジのブログで。",
         telops=["【4つの合図】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】GASは社内の基幹システムに届かない｜AIで作る業務効率化の壁",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-gas-kikan-system-renkei-lan.html",
    "summary": "AIで社内ツールを作るならGASが最強、という話は半分当たっている。ただGAS（Google Apps Script）はGoogleのサーバーで動き、インターネット越しに通信するので、社内のLANにある基幹システムには届かない。JDBCでつなぐならDBをインターネットに出してGoogleのIPの範囲を許可することになり、向きを逆にすれば社内にプログラムが要る。1回6分の上限、作った人のアカウントで動くトリガー、システムにする4つの合図までを1分で紹介するショート。",
    "keywords": ["GAS", "Google Apps Script", "基幹システム 連携", "社内システム", "業務効率化", "生成AI"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
