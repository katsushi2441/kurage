#!/usr/bin/env python3
"""2026-12-17 本3冊（Dify・n8n・ONLYOFFICE 入門）の驚きショートを AIxSNS で告知する（author=kurage）。
  /usr/bin/python3 kurage/kosatsu/announce_20261217_books.py <difybook|n8nbook|onlyofficebook|groupware> または spec の slug"""
import json, sys, urllib.request
from pathlib import Path
slug = sys.argv[1] if sys.argv[1].startswith("20") else "2026-12-17-" + sys.argv[1]
j = json.loads((Path(__file__).resolve().parent / "specs" / f"{slug}.json").read_text())
vid = j["kurage_job_id"]
body = (f"{j['title']}\n{j['summary']}\n"
        f"動画: https://kurage.exbridge.jp/kuragev.php?id={vid}#ref=aixsns\n"
        f"記事: {j['blog_url']}")
r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts",
    data=json.dumps({"author": "kurage", "content": body}).encode(), headers={"Content-Type": "application/json"}), timeout=60)
print(r.status, json.loads(r.read())["item"]["id"])
