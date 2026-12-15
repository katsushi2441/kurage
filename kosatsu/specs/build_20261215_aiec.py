#!/usr/bin/env python3
"""2026-12-15 電子書籍『AI駆動ネット通販の始め方』（Kurage Vibe-Cart）の驚きショート。
1・6場面目は H3（夜の工具の店で、光のクラゲが小包と値札を並べ、人の手が注文の札を決める）、
2〜5場面目は X-Direct のトップ・vibeblog の記事（仮売上・AI に渡した8つの操作）・Mind の本のページ。
中身は記事と本で確かめたこと（価格は入れない）。画面の撮り方は kbook-ai-ec/kosatsu/caps.py（切り出しは同じフォルダの s_*.jpg）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261215_aiec.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-15-aiec"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-aiec-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのカード払い", headline="注文しても引き落とさない",
         narration="ネットショップで、カードで注文しても、その場では引き落とさない。在庫と納期と送料を確かめてから、人が確定する。そういうお店を、自分たちで作りました。",
         reading="ネットショップで、カードで注文しても、その場では引き落とさない。在庫と、納期と、送料を確かめてから、人が確定する。そういうお店を、自分たちで作りました。",
         telops=["その場では【引き落とさない】", "確定するのは【人】"]),
    dict(bg=f"{A}/s_shop.jpg", bg_marks=[], kicker="1 自分のサーバーに持つ", headline="URLは1文字も変えない",
         narration="工具と機械のネット通販、エックスダイレクト。11月に、借りていたカートのサービスから、自社で作ったお店に移りました。商品ページのURLは、1文字も変えていません。",
         reading="工具と機械のネット通販、エックスダイレクト。じゅういちがつに、借りていたカートのサービスから、自社で作ったお店に移りました。商品ページの、ユーアールエルは、いちもじも変えていません。",
         telops=["カートのサービスから【自前の店】へ", "URLは【1文字も変えない】"]),
    dict(bg=f"{A}/s_kari.jpg", bg_marks=[], kicker="2 お金は人が決める", headline="カードは仮売上で受ける",
         narration="カード払いは、ストライプの仮売上。注文のときは、カードの枠を押さえるだけです。金額が変わっても、返金の手間がなく、取り消しても手数料はかかりません。",
         reading="カード払いは、ストライプの、仮売上。注文のときは、カードの枠を押さえるだけです。金額が変わっても、返金の手間がなく、取り消しても、手数料はかかりません。",
         telops=["注文のときは【枠を押さえるだけ】", "確かめてから【売上を確定】"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="3 AIが操作できる口", headline="AIに渡した8つの操作",
         narration="お店には、AIが操作できる口がついています。商品を探す、登録する、受注を読む。渡したのは8つ。決済の確定や、受注の金額を直す操作は、渡していません。",
         reading="お店には、エーアイが操作できる口がついています。商品を探す、登録する、受注を読む。渡したのは、やっつ。決済の確定や、受注の金額を直す操作は、渡していません。",
         telops=["AIに渡したのは【8つの操作】", "決済の確定は【渡さない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 決まりと記録で回す", headline="運営のしかたを1冊に",
         narration="商品登録、価格表からの値付けの点検、受注のメール、検索への知らせ。AIと一緒に、決まりと記録に沿って回す運営のしかたを、1冊の本にしました。",
         reading="商品登録、価格表からの、値付けの点検、受注のメール、検索への知らせ。エーアイと一緒に、決まりと記録に沿って回す、運営のしかたを、いっさつの本にしました。",
         telops=["【決まりと記録】で回す", "AIに読ませて【一緒に導入】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動ネット通販", headline="AIが進めて、人が決める",
         narration="AIが手を動かして、お金と送ることは、人が決める。AI駆動ネット通販の始め方。続きは、エクスブリッジのブログで。",
         reading="エーアイが手を動かして、お金と送ることは、人が決める。エーアイくどう、ネットつうはんの、はじめかた。続きは、エクスブリッジのブログで。",
         telops=["【AI駆動ネット通販の始め方】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】カードで注文しても引き落とさないネットショップ｜AI駆動ネット通販の始め方",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-15-stripe-karibaiage-ai-kudo-netsuhan.html",
    "summary": "カードで注文しても、その場では引き落とさない。Stripe の仮売上で枠を押さえ、在庫・納期・送料を確かめてから人が「売上を確定」する。工具と機械のネット通販 X-Direct が、カートのサービスから URL を変えずに移った自前の店 Kurage Vibe-Cart と、AI に渡した8つの操作、電子書籍『AI駆動ネット通販の始め方』を1分で紹介するショート。",
    "keywords": ["AI駆動ネット通販", "Stripe 仮売上", "ネットショップ", "MCP", "Kurage Vibe-Cart", "X-Direct", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
