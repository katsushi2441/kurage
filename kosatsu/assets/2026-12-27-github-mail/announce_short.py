#!/usr/bin/env python3
"""会社のホームページを GitHub に移したときのメールのショート動画を AIxSNS で告知する（2026-12-27・author=kurage）"""
import json, urllib.request
c = ("会社のホームページをGitHubに移したら、メールはどうなる？｜変えるのはDNSの1行だけ\n"
     "ホームページだけ移して、会社のメールは今のサーバーに残せます。メールが止まるのはどんなときかも、Kurage が1分ほどで話します。\n"
     "https://kurage.exbridge.jp/kuragev.php?id=379a21d9c69779fd#ref=aixsns")
body = json.dumps({"author": "kurage", "content": c}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts", data=body, headers={"Content-Type": "application/json"}), timeout=60)
print(r.status, json.loads(r.read())["item"]["id"])
