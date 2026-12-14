#!/usr/bin/env python3
"""2026-12-14 Kurage Mind-Store（電子書籍の制作をファンに応援してもらうシステム）の驚きショート。
1・6場面目は H3 の実写風（暗い劇場で観客の光が書きかけの本に注ぐ）、2〜5場面目は公開デモと X-Direct Kurage Mind の画面。
中身はブログ「電子書籍の販売システム Kurage Mind-Store を開発しました」とデモで確かめたこと（価格は入れない）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261214_kmind.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-14-kmind"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kmind-shien-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの電子書籍", headline="書く途中から売れる本",
         narration="本は、書き上げてから売るもの。そう思っていませんか。書いている途中から、ファンが応援して買える電子書籍があります。",
         reading="本は、書き上げてから売るもの。そう思っていませんか。かいている途中から、ファンが応援して、買える、電子書籍があります。",
         telops=["本は【書き上げてから】売る？", "途中から【ファンが応援】"]),
    dict(bg=f"{A}/help.jpg", bg_marks=[], kicker="制作の途中が価値", headline="下書きの版から公開",
         narration="何十年も前のアニメの制作秘話が、いまも読まれるように、作品ができていく途中には、それだけで価値があります。その途中を、下書きの版から公開します。",
         reading="何十年も前の、アニメの、制作秘話が、いまも読まれるように、作品ができていく途中には、それだけで、価値があります。その途中を、したがきの版から、公開します。",
         telops=["制作の途中は【それだけで価値】", "【下書きの版】から公開"]),
    dict(bg=f"{A}/benefits.jpg", bg_marks=[], kicker="応援した人だけ", headline="完全版までずっと読める",
         narration="応援は、本の購入です。応援した人は、完全版が出たあとも、そのあとの改訂版も、同じリンクでずっと読めます。",
         reading="応援は、本の購入です。応援した人は、完全版が出たあとも、そのあとの、改訂版も、同じリンクで、ずっと読めます。",
         telops=["応援は【本の購入】", "完全版まで【ずっと読める】"]),
    dict(bg=f"{A}/epub_mcp.jpg", bg_marks=[], kicker="AIと一緒に読む", headline="AIに本を読ませる",
         narration="EPUBでKindleでも読めて、専用のURLをChatGPTやClaudeに足すと、AIが本を読んで、対話しながら解説してくれます。",
         reading="イーパブで、キンドルでも読めて、専用のユーアールエルを、チャットジーピーティーや、クロードに足すと、エーアイが本を読んで、対話しながら、解説してくれます。",
         telops=["【EPUB】でKindleでも", "【ChatGPT・Claude】が解説"]),
    dict(bg=f"{A}/cert.jpg", bg_marks=[], kicker="応援のあかし", headline="応援証明書",
         narration="いつ、どの版のときに応援したかを記した、応援証明書も出ます。早くから支えたファンのあかしです。",
         reading="いつ、どの版のときに、応援したかを、しるした、応援証明書も出ます。早くから支えた、ファンの、あかしです。",
         telops=["【どの版で】応援したか", "早くから支えた【あかし】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage Mind-Store", headline="制作をファンと一緒に",
         narration="電子書籍の制作を、ファンと一緒に進める。Kurage Mind-Store。続きは、エクスブリッジのブログで。",
         reading="電子書籍の制作を、ファンと一緒に進める。クラゲ、マインドストア。続きは、エクスブリッジのブログで。",
         telops=["制作を【ファンと一緒に】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】書き上げる前から売れる電子書籍｜ファンが制作を応援、購入者はAIと一緒に読める Kurage Mind-Store",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-14-kurage-mind-store.html",
    "summary": "本は書き上げてから売るもの、という当たり前を変える電子書籍の販売システム Kurage Mind-Store。書いている途中の本を下書きの版から公開し、ファンに応援（購入）してもらう。応援した人は完全版が出たあともずっと読め、EPUB で Kindle でも、専用の URL を ChatGPT や Claude に足して AI と対話しながらも読める。いつ・どの版で応援したかを記した応援証明書も出る。驚きの電子書籍のしくみを1分で紹介するショート。",
    "keywords": ["電子書籍", "販売システム", "ファン", "応援", "EPUB", "MCP", "Kurage Mind-Store"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
