#!/usr/bin/env python3
"""Sveltia CMS の驚きショートを AIxSNS で告知する（2026-12-25・author=kurage）"""
import json, urllib.request
c = ("【驚き】朝書いたお知らせが前の日の日付に？｜会社のホームページを自分で更新する Sveltia CMS\n"
     "朝8時半に書くとファイル名が前の日に、夜8時に書くとサイトでは次の日に。原因は9時間の時差で、設定で直ります。Kurage が1分ほどで話します。\n"
     "https://kurage.exbridge.jp/kuragev.php?id=aab748eaf1d3bf91#ref=aixsns")
body = json.dumps({"author": "kurage", "content": c}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts", data=body, headers={"Content-Type": "application/json"}), timeout=60)
print(r.status, json.loads(r.read())["item"]["id"])
