#!/usr/bin/env python3
"""『AI時代に、なぜFAXで注文を受けているのか』の驚きショートを AIxSNS で告知する（2026-12-25・author=kurage）"""
import json, urllib.request
c = ("【驚き】FAXの注文を打ち直すと年120万円？｜AI時代に、なぜFAXで注文を受けているのか\n"
     "1枚10分、1時間3,000円と仮に置くと、1日10枚で年400時間、120万円分です。まず3日だけ自社で測り、決まった品番の注文はWeb受注へ、相談の注文はメールへ分けていく。Kurage が1分ほどで話します。\n"
     "https://kurage.exbridge.jp/kuragev.php?id=daee97ab97f45a22#ref=aixsns")
body = json.dumps({"author": "kurage", "content": c}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts", data=body, headers={"Content-Type": "application/json"}), timeout=60)
print(r.status, json.loads(r.read())["item"]["id"])
