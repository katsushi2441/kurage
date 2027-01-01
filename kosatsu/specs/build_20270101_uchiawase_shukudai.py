#!/usr/bin/env python3
"""2027-01-01 電子書籍『AI駆動 打ち合わせの決定と宿題の残し方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。画面の会社と中身は架空。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270101_uchiawase_shukudai.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-01-uchiawase-shukudai-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-uchiawase_shukudai-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="打ち合わせの残し方", headline="覚えが違う",
         narration="前回お願いしたはずです。いえ、聞いていません。どちらも、同じ話を聞いて、違うことを覚えて帰っただけです。",
         reading="前回お願いしたはずです。いえ、聞いていません。どちらも、同じ話を聞いて、違うことを覚えて帰っただけです。",
         telops=["「言った・言わない」は【覚えの違い】", "早く見つければ【電話1本】"]),
    dict(bg=f"{A}/s_koe.png", bg_marks=[], kicker="1 決まったとき", headline="声に出す",
         narration="では、それで、で終わらせず、何をやめて、何にするのかを、文にして言います。違いは、その場で出てきます。",
         reading="では、それで、で終わらせず、何をやめて、何にするのかを、ぶんにして言います。ちがいは、その場で出てきます。",
         telops=["【何をやめて、何にする】", "10秒で【言い直す】"]),
    dict(bg=f"{A}/s_kigen.png", bg_marks=[], kicker="2 宿題の書き方", headline="来週中は書かない",
         narration="宿題は、何を、だれが、いつまでに。来週中と言われたら、15日の金曜でよろしいですか、と聞き返します。例は架空です。",
         reading="宿題は、何を、だれが、いつまでに。来週中と言われたら、じゅうごにちの金曜でよろしいですか、と聞き返します。例は架空です。",
         telops=["何を・だれが・【いつまでに】", "「来週中」は【日付で聞く】"]),
    dict(bg=f"{A}/s_kakunin.png", bg_marks=[], kicker="3 終わった直後", headline="その日に送る",
         narration="決まったことと、双方の宿題を、その日のうちに相手へ送ります。下書きはAIに頼めますが、確かめて送るのは人です。",
         reading="決まったことと、そうほうの宿題を、その日のうちに、相手へ送ります。下書きはエーアイに頼めますが、確かめて送るのは、人です。",
         telops=["決定と【双方の宿題】", "送るのは【人】"]),
    dict(bg=f"{A}/s_nokori.png", bg_marks=[], kicker="4 次の回の前", headline="残りを1枚に",
         narration="会議をまたいで、済んでいない宿題だけを並べます。期限が日付で書かれていないものほど、忘れられています。",
         reading="会議をまたいで、済んでいない宿題だけを並べます。期限が、日付で書かれていないものほど、忘れられています。",
         telops=["【済んでいないもの】だけ", "まず【自分の宿題】から"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動 打ち合わせの決定と宿題の残し方", headline="下書きを公開中",
         narration="録音が無くても、手帳のメモから始められます。続きは、エクスブリッジのブログで。",
         reading="録音が無くても、手帳のメモから始められます。続きは、エクスブリッジのブログで。",
         telops=["手帳の【メモ】から", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "打ち合わせの「言った・言わない」はその日の確認の文で見つける｜電子書籍『AI駆動 打ち合わせの決定と宿題の残し方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-01-uchiawase-kettei-shukudai-ai-kigen.html",
     "summary": "電子書籍『AI駆動 打ち合わせの決定と宿題の残し方』の紹介。決まったら「何をやめて、何にする」を声に出し、宿題は何を・だれが・いつまでにの3つで書く。その日のうちに決定と双方の宿題を相手へ送り、次の回の前に、会議をまたいで済んでいないものだけを見る。録音が無くても手書きのメモから始められる。確かめて送るのは人。画面の会社と中身はすべて架空。",
     "keywords": ["打ち合わせ", "議事録", "決定事項", "宿題", "ToDo", "確認メール", "AI", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
