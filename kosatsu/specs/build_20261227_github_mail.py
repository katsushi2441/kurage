#!/usr/bin/env python3
"""2026-12-27 会社のホームページを GitHub で公開するときのメール（記事: vibeblog の homepage-github-pages-dokuji-domain-mail）。
中身は記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_github_mail.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-github-mail"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-github-mail-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のホームページ", headline="メールはどうなる？",
         narration="会社のホームページは、GitHubに置いて、会社のドメインで公開できます。では、会社のメールは、どうなるのでしょう。",
         reading="会社のホームページは、ギットハブに置いて、会社のドメインで公開できます。では、会社のメールは、どうなるのでしょう。",
         telops=["【会社のドメイン】で公開", "では【メール】は？"]),
    dict(bg=f"{A}/s_table.jpg", bg_marks=[], kicker="1 分けて置く", headline="メールは残せる",
         narration="ホームページの行き先と、メールの行き先は、別々の設定です。ホームページだけ移して、メールは今のサーバーに残せます。",
         reading="ホームページのいきさきと、メールのいきさきは、べつべつの設定です。ホームページだけ移して、メールは今のサーバーに残せます。",
         telops=["変えるのは【wwwの行】だけ", "メールの設定は【触らない】"]),
    dict(bg=f"{A}/s_dns.jpg", bg_marks=[], kicker="2 ドメインの設定", headline="順番が大事",
         narration="ドメインは、先にGitHubへ登録して、そのあとでDNSを変えます。逆にすると、他人に使われるおそれがあります。",
         reading="ドメインは、さきにギットハブへ登録して、そのあとで、ディーエヌエスを変えます。逆にすると、他人に使われるおそれがあります。",
         telops=["先に【GitHub】に登録", "【DNS】はそのあと"]),
    dict(bg=f"{A}/s_mx.jpg", bg_marks=[], kicker="3 止まるとき", headline="先にMXを見る",
         narration="メールの行き先が、会社のドメインそのものになっている会社は、注意です。wwwなしまでGitHubに向けると、メールが届かなくなります。",
         reading="メールのいきさきが、会社のドメインそのものになっている会社は、注意です。ダブリューダブリューダブリューなしまで、ギットハブに向けると、メールが届かなくなります。",
         telops=["【MX】を確かめてから", "【wwwなし】は向けない"]),
    dict(bg=f"{A}/s_move.jpg", bg_marks=[], kicker="4 解約したいなら", headline="先にメールを移す",
         narration="サーバーを解約したいなら、先にメールの引っ越しです。全員のアドレスを作り、過去のメールを写してから、行き先を切り替えます。",
         reading="サーバーを解約したいなら、さきにメールのひっこしです。全員のアドレスを作り、過去のメールを写してから、いきさきを切り替えます。",
         telops=["【アドレス】を作ってから", "【解約】は最後"]),
    dict(bg=H3, bg_start=4, kicker="まとめ", headline="変えるのは1行",
         narration="手間がかからないのは、ホームページだけ移して、メールは残すやり方です。続きは、エクスブリッジのブログで。",
         reading="手間がかからないのは、ホームページだけ移して、メールは残すやりかたです。続きは、エクスブリッジのブログで。",
         telops=["メールは【そのまま】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "会社のホームページをGitHubに移したら、メールはどうなる？｜変えるのはDNSの1行だけ",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-27-homepage-github-pages-dokuji-domain-mail.html",
     "summary": "会社のホームページをGitHub Pagesに置き、独自ドメインで公開するときに、会社のメールをどうするかを1分ほどで話すショート。wwwの行だけを変えてメールを今のレンタルサーバーに残すやり方、メールが止まるDNSの落とし穴、サーバーを解約したいときにメールを先に移す順番。",
     "keywords": ["GitHub Pages", "独自ドメイン", "ホームページ", "メール", "MXレコード", "DNS", "Google Workspace", "Microsoft 365"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
