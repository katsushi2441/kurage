#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 自社のオンライン講座の作り方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。教室と講座は架空の見本。申し込みや上達を約束しない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_online_kouza.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-online-kouza-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-online-kouza-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="オンライン講座の作り方", headline="止まる人がいない",
         narration="教室の先生は、手元を見て、途中で止まってくれます。動画を並べただけでは、だれも止まってくれません。",
         reading="教室の先生は、手もとを見て、途中で止まってくれます。動画を並べただけでは、だれも止まってくれません。",
         telops=["先生は【途中で止まる】", "動画は【最後まで流れる】"]),
    dict(bg=f"{A}/s_kotoba.png", bg_marks=[], kicker="1 できるようになること", headline="見て分かる言葉",
         narration="まず、できるようになることを並べます。理解する、とは書かず、言い分けられる、のように、見て分かる言葉にします。",
         reading="まず、できるようになることを並べます。理解する、とは書かず、言い分けられる、のように、見てわかる言葉にします。",
         telops=["【理解する】と書かない", "【言い分けられる】と書く"]),
    dict(bg=f"{A}/s_hyou.png", bg_marks=[], kicker="2 横に並べる", headline="空欄が教え忘れ",
         narration="その横に、教える課、試す課題、確かめる問いを並べます。教えていないのに問うている所が、空いた欄で見つかります。",
         reading="その横に、教えるか、試す課題、確かめる問いを並べます。教えていないのに、問うているところが、空いた欄で見つかります。",
         telops=["【教える・試す・問う】", "空いた欄が【教え忘れ】"]),
    dict(bg=f"{A}/s_wakeru.png", bg_marks=[], kicker="3 詰め込みすぎ", headline="課を分ける",
         narration="1つの課で初めて教えるのは、2つまでが目安。超えたら、見出しの切れ目で分けます。",
         reading="ひとつの課で、初めて教えるのは、ふたつまでが目安。超えたら、見出しの切れ目で分けます。",
         telops=["初めて教えるのは【2つまで】", "【見出しの切れ目】で分ける"]),
    dict(bg=f"{A}/s_modoru.png", bg_marks=[], kicker="4 問いに違えたら", headline="戻る場所を出す",
         narration="問いに違えた人には、答えの代わりに、もう一度読む場所を出します。つまずいた課は、あとで人が直します。",
         reading="問いに違えた人には、答えの代わりに、もう一度読む場所を出します。つまずいた課は、あとで人が直します。",
         telops=["答えより【読み直す場所】", "つまずいた課を【人が直す】"]),
    dict(bg=H3, bg_start=4, kicker="『自社のオンライン講座の作り方』", headline="AIと作る本",
         narration="教えていることを、AIと短い課にしていく本です。続きは、エクスブリッジのブログで。",
         reading="教えていることを、エーアイと、短い課にしていく本です。続きは、エクスブリッジのブログで。",
         telops=["【AI】と短い課にする", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "オンライン講座は、教え忘れを表で見つける｜電子書籍『AI駆動 自社のオンライン講座の作り方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-online-kouza-oshie-wasure-tenken.html",
     "summary": "電子書籍『AI駆動 自社のオンライン講座の作り方 ― 教え忘れと詰め込みすぎを、公開の前に見つける』の紹介。できるようになることを見て分かる言葉で並べ、教える課・試す課題・確かめる問いの抜けを表で見つける。1つの課への詰め込みすぎを見出しの切れ目で分け、問いに違えた人には読み直す場所を出す。例の教室と講座は架空。",
     "keywords": ["オンライン講座", "教室", "使い方の講習", "動画", "課題", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
