#!/usr/bin/env python3
"""2026-12-22 X-Direct Kurage Mind の紹介の仕組み（お礼は現金でなく本）の驚きショート。
記事: vibeblog「紹介プログラムのお礼を、現金でなく本で渡す仕組み」と X-Direct ブログ「本を紹介すると、本が1冊届きます」。
価格は画面にも読み上げにも出さない（本を選ぶページの上限の価格の欄は切って外した）。画面は試験の環境・試験のデータ（本番の購入者のページは使わない）。
1・6場面目は H3（カフェでタブレットの本を読み、スマホで友だちに薦める女性と、リボンの箱に入った本）、2〜5場面目は画面。
画像は kvcart-sales/guide_mindref_20261222/kosatsu/caps_test.py・caps_prod.py・caps_vibe.py。H3 のプロンプトは同じフォルダの h3_mindref_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_mindref.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-mindref"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-mindref-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-shoukai-program-hon-de-orei-php-stripe.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="紹介のお礼は、本",
         narration="X-Direct Kurage Mindの紹介のお礼は、お金ではありません。紹介で1冊売れたら、本を1冊お贈りします。",
         reading="エックスダイレクト、クラゲマインドの、紹介のお礼は、お金ではありません。紹介で、いっさつ売れたら、本を、いっさつ、お贈りします。",
         telops=["お礼は【お金でなく本】", "1冊売れたら【1冊】"]),
    dict(bg=f"{A}/s_panel.jpg", bg_marks=[[22, 150, 450, 26]], kicker="1 専用の紹介リンク", headline="読んだ本を薦める",
         narration="本を買った方の読むページに、その方専用の紹介リンクと、Xにそのまま貼れる文が出ます。",
         reading="本を買った方の、読むページに、その方専用の紹介リンクと、エックスに、そのまま貼れる文が出ます。",
         telops=["あなた【専用の紹介リンク】", "Xに【そのまま貼れる】"]),
    dict(bg=f"{A}/s_gift.jpg", bg_marks=[[14, 214, 168, 48]], kicker="2 お礼の本を選ぶ", headline="好きな1冊を選ぶ",
         narration="そのリンクから誰かが買うと、売れた本の価格以下で、まだ持っていない本から、好きな1冊を選べます。ずっと読めます。",
         reading="そのリンクから、誰かが買うと、売れた本の価格以下で、まだ持っていない本から、好きないっさつを選べます。ずっと読めます。",
         telops=["売れた本の【価格以下】から", "まだ持っていない【好きな1冊】"]),
    dict(bg=f"{A}/s_code2.jpg", kicker="3 しくみ", headline="30日覚えておく",
         narration="紹介リンクで来たことは、ブラウザに30日覚えておき、支払いの記録に紹介番号を入れて、購入とつなぎます。",
         reading="紹介リンクで来たことは、ブラウザに、さんじゅうにち覚えておき、支払いの記録に、紹介番号を入れて、購入とつなぎます。",
         telops=["ブラウザに【30日】", "支払いと【紹介をつなぐ】"]),
    dict(bg=f"{A}/help_faq.png", bg_marks=[[14, 114, 230, 28]], kicker="4 ステマ規制", headline="文の頭に#PR",
         narration="お礼を贈る紹介は、広告と分かるようにする決まりがあります。だから、Xに貼る文の一番頭に、ピーアールを入れました。",
         reading="お礼を贈る紹介は、広告と分かるようにする決まりがあります。だから、エックスに貼る文の、一番頭に、ピーアールを入れました。",
         telops=["広告と【分かるように】", "文の頭に【#PR】"]),
    dict(bg=H3, bg_start=4, kicker="なぜ本なのか", headline="次に読む本を、お礼に",
         narration="読んだ本を薦めてくださる方には、次に読む本が一番のお礼だと考えました。続きは、エクスブリッジのブログで。",
         reading="読んだ本を、薦めてくださる方には、次に読む本が、一番のお礼だと考えました。続きは、エクスブリッジのブログで。",
         telops=["次に読む本を【お礼に】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】紹介のお礼はお金でなく本｜X-Direct Kurage Mindの紹介の仕組み",
    "blog_url": BLOG,
    "summary": "X-Direct Kurage Mind に紹介の仕組みを入れた。本を購入した方の読むページに専用の紹介リンクと X に貼る文（頭に #PR）が出て、そのリンクから誰かが30日以内に購入すると、売れた本の価格以下でまだ持っていない本から好きな1冊を選んで受け取れる。1冊売れたら1冊で、お金は渡さない。自分で買った分は数えない。紹介番号はブラウザ側の script でクッキーに30日覚え、Stripe Checkout の metadata に入れて購入とつなぐ。ステマ規制（景品表示法の告示・2023年10月施行）に合わせ、文の頭に #PR を入れた。",
    "keywords": ["紹介プログラム", "紹介のお礼", "アフィリエイト", "ステマ規制", "#PR", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
