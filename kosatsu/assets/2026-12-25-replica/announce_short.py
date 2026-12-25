#!/usr/bin/env python3
"""『Replica Skillとは』の驚きショートを AIxSNS で告知する（2026-12-25・author=kurage）"""
import json, urllib.request
c = ("【驚き】予約システムを23分で作ったら名前の漢字が消えた｜Replica Skillとは\n"
     "Claude 用の11個のスキルで、当社の予約システムのデモを手本に最後まで動かしました。試験70件は通りましたが、不具合は11件。まねてよいものの線引きまで、Kurage が1分ほどで話します。\n"
     "https://kurage.exbridge.jp/kuragev.php?id=f3a8e80ecd5edaa3#ref=aixsns")
body = json.dumps({"author": "kurage", "content": c}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts", data=body, headers={"Content-Type": "application/json"}), timeout=60)
print(r.status, json.loads(r.read())["item"]["id"])
