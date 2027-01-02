#!/usr/bin/env python3
"""2027-01-02 AI の語の解説5本のショートを AIxSNS で告知する（author=kurage・finish_short.sh と同じ形）。"""
import json, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
ONE = {
    "qwen4": "名前の35BとA3Bは何の数字か、256個の専門家のうち動く数、GGUF で手元に落とすときの大きさを、公式の記事とモデルカードから話します。",
    "gptada": "OpenAI が協力企業だけに出した GPT-Ada を、誰がどこから使えるのか、安全性の書き方、昔の ada との違いまで、公式の発表から話します。",
    "airllm": "小さな GPU で大きなモデルを動かせるのは、1層ずつ読み込むから。その代わりに払う速さとディスクの話を、公式の説明から話します。",
    "museai": "Meta の AI エージェント Muse と、Muse 同士で予定を決める Muse Network。どこで本人に確かめるのかを、Meta の発表から話します。",
    "claudeads": "Claude Code で広告アカウントを監査するスキル claude-ads。既定は読むだけで、変更は承認のあと、という作りを話します。",
}
for t, one in ONE.items():
    j = json.loads((HERE / f"2027-01-02-{t}.json").read_text())
    c = f"【ショート動画】{j['title']}\n{one}\nhttps://kurage.exbridge.jp/kuragev.php?id={j['kurage_job_id']}#ref=aixsns"
    r = urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts",
        json.dumps({"author": "kurage", "content": c}).encode(), {"Content-Type": "application/json"}), timeout=60)
    print(t, "AIxSNS", json.load(r)["item"]["id"])
