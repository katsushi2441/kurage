#!/usr/bin/env python3
"""2026-12-17 「Brain より Mind」経営者に電子書籍を勧める驚きショート（記事: vibeblog 2026-12-17-keieisha-denshi-shoseki-mind-ai-jidai）。
1・6場面目は H3（社長の手帳の考えが本になっていく）、2〜5場面目は X-Direct Kurage Mind の一覧・本のページ（AI で読める帯）・Kurage Mind-Store の商品ページ。
Brain は一般の英単語（知識・頭脳）として使う。他社のサービスの名前は出さない。画像は kurage/kosatsu/crop_20261217_keieishamind.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_keieishamind.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-keieishamind"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-keieishamind-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-17-keieisha-denshi-shoseki-mind-ai-jidai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの提案", headline="BrainよりMind",
         narration="知識はAIに聞けば手に入る時代。いま経営者が売るべきなのは、知識より、考え方と判断です。",
         reading="知識はエーアイに聞けば手に入る時代。いま経営者が売るべきなのは、知識より、考え方と判断です。",
         telops=["知識は【AIで手に入る】", "売るのは【考え方と判断】"]),
    dict(bg=f"{A}/s_concept.jpg", bg_marks=[], kicker="1 AIが持たないもの", headline="なぜそう決めたか",
         narration="何を見て、どう迷い、なぜそう決めたか。何十年の現場で身につけた判断は、どこにも書かれていないので、AIも知りません。",
         reading="何を見て、どう迷い、なぜそう決めたか。何十年の現場で身につけた判断は、どこにも書かれていないので、エーアイも知りません。",
         telops=["判断は【どこにも書かれていない】", "だから【本にする値打ち】"]),
    dict(bg=f"{A}/s_books.jpg", bg_marks=[], kicker="2 下書きから売る", headline="途中から応援",
         narration="書き上げてから売るのではなく、下書きの版から公開して、読者に応援してもらいながら版を重ねます。",
         reading="書き上げてから売るのではなく、下書きの版から公開して、読者に応援してもらいながら版を重ねます。",
         telops=["【下書き0.1版】から公開", "版を【重ねて育てる】"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="3 AIが本を読む", headline="社長の考えで相談",
         narration="買った人は、自分のAIに本をつないで読ませられます。AIが、その社長の考え方に沿って相談に乗ります。",
         reading="買った人は、自分のエーアイに本をつないで読ませられます。エーアイが、その社長の考え方に沿って相談に乗ります。",
         telops=["本を【自分のAIにつなぐ】", "社長の【考え方で答える】"]),
    dict(bg=f"{A}/s_store.jpg", bg_marks=[], kicker="4 始め方は3つ", headline="自社でも当社でも",
         narration="自社のサイトで自社の名前で売る。当社のマインドに並べる。本づくりから当社がAIで手伝う。始め方は3つです。",
         reading="自社のサイトで自社の名前で売る。当社のマインドに並べる。本づくりから当社がエーアイで手伝う。始め方は3つです。",
         telops=["【自社のサイト】で売る", "本づくりも【AIで手伝う】"]),
    dict(bg=H3, bg_start=4, kicker="X-Direct Kurage Mind", headline="Mindを本にする",
         narration="知識より、考え方を本に。経営者の電子書籍を、書いている途中から。続きは、エクスブリッジのブログで。",
         reading="知識より、考え方を本に。経営者の電子書籍を、書いている途中から。続きは、エクスブリッジのブログで。",
         telops=["知識より【考え方】を本に", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】BrainよりMind｜AI時代に経営者が電子書籍を出して売る理由",
    "blog_url": BLOG,
    "summary": "AI に聞けば知識（Brain）はすぐ手に入る。残るのは、経営者が何を見て、どう迷い、なぜそう決めたかという Mind。それを電子書籍にして、下書きの版から読者に応援してもらい、購入した人の AI がその考え方で相談に乗る本にする。自社のサイトで売る・X-Direct Kurage Mind に並べる・本づくりを手伝ってもらう、の3つの始め方を1分で紹介するショート。",
    "keywords": ["経営者 電子書籍", "経営者 本を出す", "電子書籍 出版", "Brain より Mind", "AI時代", "X-Direct Kurage Mind", "Kurage Mind-Store"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
