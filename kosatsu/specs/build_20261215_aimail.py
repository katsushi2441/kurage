#!/usr/bin/env python3
"""2026-12-15 電子書籍『AI駆動メールの始め方』と Kurage AI Mail の驚きショート。
1・6場面目は H3（浅い海の底で、貝が降ってくる手紙を受け取って3つの山に分ける。そばにクラゲ）、
2〜5場面目は公開デモ（proto.exbridge.jp/kaimail/）と X-Direct ブログの記事の画面。
中身は記事と本で確かめたこと（価格は入れない）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261215_aimail.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-15-aimail"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aimail-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの受信箱", headline="メールをAIが進める",
         narration="注文も、問い合わせも、仕事はメールで来ます。そのメールの仕事を、会社の手順書どおりに、AIが進める。それが、AI駆動メールです。",
         reading="注文も、問い合わせも、仕事は、メールで来ます。そのメールの仕事を、会社の、手順書どおりに、エーアイが進める。それが、エーアイくどうメールです。",
         telops=["仕事は【メールで来る】", "【手順書どおり】にAIが進める"]),
    dict(bg=f"{A}/demo_2.jpg", bg_marks=[], kicker="受信箱が看板に", headline="次は誰の番か",
         narration="届いたメールは、そのまま看板のカードになります。要対応、相手待ち、完了。次に動くのが、自分なのか、相手なのかが、ひと目で分かります。",
         reading="届いたメールは、そのまま、看板のカードになります。ようたいおう、あいてまち、かんりょう。次に動くのが、自分なのか、相手なのかが、ひと目で分かります。",
         telops=["メールが【看板のカード】に", "【要対応・相手待ち・完了】"]),
    dict(bg=f"{A}/blog_towa.jpg", bg_marks=[], kicker="AIは手順書で動く", headline="短い指示で同じ手順",
         narration="何をして、何を確かめ、どこで止まるか。手順書に書いておけば、人が言うのは、出荷連絡して、のひとことだけ。AIは、やったことを、1行ずつ記録します。",
         reading="何をして、何を確かめ、どこで止まるか。手順書に、書いておけば、人が言うのは、出荷連絡して、のひとことだけ。エーアイは、やったことを、いちぎょうずつ、記録します。",
         telops=["【出荷連絡して】のひとこと", "やったことを【1行ずつ記録】"]),
    dict(bg=f"{A}/blog_okuru.jpg", bg_marks=[], kicker="勝手に送らない", headline="送る前に人が読む",
         narration="AIが勝手に送ることは、ありません。まず下書きの全文が出て、人が読んで、送って、と言ったときだけ送られます。1字でも変わると、送られません。",
         reading="エーアイが、勝手に送ることは、ありません。まず、下書きの全文が出て、人が読んで、送って、と言ったときだけ、送られます。いちじでも変わると、送られません。",
         telops=["まず【下書きの全文】", "【1字でも変わる】と送られない"]),
    dict(bg=f"{A}/blog_kai.jpg", bg_marks=[], kicker="略して 貝メール", headline="本をAIに読ませる",
         narration="この進め方を、1冊の本にしました。AI駆動メールの始め方。本をAIに読ませると、AIが説明しながら、あなたの会社の受信箱に、同じしくみを入れていきます。",
         reading="この進め方を、いっさつの本にしました。エーアイくどうメールの、はじめかた。本を、エーアイに読ませると、エーアイが、説明しながら、あなたの会社の受信箱に、同じしくみを、入れていきます。",
         telops=["【AI駆動メールの始め方】", "本を【AIに読ませて】導入"]),
    dict(bg=H3, bg_start=4, kicker="Kurage AI Mail", headline="メールとAIをひとつに",
         narration="メール、タスク管理、AIを、ひとつに。Kurage AI Mail、略して、貝メール。続きは、エクスブリッジのブログで。",
         reading="メール、タスク管理、エーアイを、ひとつに。クラゲ、エーアイ、メール、りゃくして、かいメール。続きは、エクスブリッジのブログで。",
         telops=["【メール・タスク管理・AI】をひとつに", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】メールの仕事をAIが手順書どおりに進める｜AI駆動メールの始め方 Kurage AI Mail",
    "blog_url": "https://www.exdirect.net/guide/ai-kudo-mail-hajimekata-kurage-ai-mail",
    "summary": "注文も問い合わせも、仕事はメールで来る。そのメールを看板のカードにして、会社の手順書どおりに AI が進めるのが AI駆動メール。人が言うのは「出荷連絡して」のひとことだけで、送る前には必ず人が全文を読む。考え方と導入の手順をまとめた電子書籍『AI駆動メールの始め方』と Kurage AI Mail（貝メール）を1分で紹介するショート。",
    "keywords": ["AI駆動メール", "メール業務", "手順書", "タスク管理", "Kurage AI Mail", "貝メール", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
