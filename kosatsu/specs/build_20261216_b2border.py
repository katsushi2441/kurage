#!/usr/bin/env python3
"""2026-12-16 電子書籍『AI駆動BtoB受注の始め方』（Kurage Web Order）の驚きショート。
1・6場面目は H3（朝の商社の机で FAX が止まり、ノートPCに注文の列が流れる）、
2〜5場面目は Web Order のデモ（取引先の「品番で注文」・商社の受注一覧・AIの操作記録）と Mind の本のページ。
中身は README・コード・本で確かめたこと（価格・運送会社名は入れない）。画面の撮り方は kbook-b2b-order/kosatsu/caps.py・crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_b2border.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-b2border"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-b2border-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-16-btob-web-juchu-system-fax-chumon.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの受注", headline="FAXの注文をWEBに",
         narration="取引先の注文が、いまもFAXと電話で届き、人が打ち直している。その注文を、取引先が自分でWEBから入れる形に移し、AIと一緒に回す仕組みを作りました。",
         reading="取引先の注文が、いまも、ファックスと電話で届き、人が打ち直している。その注文を、取引先が自分で、ウェブから入れる形に移し、エーアイと一緒に回す仕組みを作りました。",
         telops=["FAXと電話の注文を【WEBに】", "【AIと一緒に】回す"]),
    dict(bg=f"{A}/s_order.jpg", bg_marks=[], kicker="1 取引先が自分で入れる", headline="品番と数量で注文",
         narration="取引先はメールアドレスで登録して、品番と数量を並べて注文します。品番は途中まで打つと候補が出て、単価は得意先ごとの価格から入ります。",
         reading="取引先は、メールアドレスで登録して、品番と数量を並べて注文します。品番は、途中まで打つと候補が出て、単価は、得意先ごとの価格から入ります。",
         telops=["【品番と数量】を並べるだけ", "単価は【得意先ごと】"]),
    dict(bg=f"{A}/s_orders.jpg", bg_marks=[], kicker="2 成立は人が決める", headline="受注済にするのは人",
         narration="届いた注文は、まず注文受付です。商社の人が在庫と単価を確かめて受注済にした時点で、注文が成立します。FAXで届いた注文も、代理入力で同じ一覧に並びます。",
         reading="届いた注文は、まず、注文受付です。商社の人が、在庫と単価を確かめて、受注済にした時点で、注文が成立します。ファックスで届いた注文も、代理入力で、同じ一覧に並びます。",
         telops=["注文の成立は【人が決める】", "FAXの注文も【同じ一覧】に"]),
    dict(bg=f"{A}/s_ailog.jpg", bg_marks=[], kicker="3 AIが操作できる口", headline="AIは注文を消せない",
         narration="AIには、受注を探す、状態を進める、送り状番号を入れる仕事を頼めます。注文を消す、金額を変える、取引先を承認する操作は、システムの側でできないようにして、AIの操作は記録に残ります。",
         reading="エーアイには、受注を探す、状態を進める、送り状番号を入れる仕事を頼めます。注文を消す、金額を変える、取引先を承認する操作は、システムの側でできないようにして、エーアイの操作は、記録に残ります。",
         telops=["消す・金額を変えるは【できない】", "AIの操作は【記録に残る】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 回し方を1冊に", headline="受注の回し方を1冊に",
         narration="FAXの読み取り、いま誰待ちかの追い方、得意先別の価格の点検まで。AIと一緒に回す受注のしかたを、1冊の本にしました。",
         reading="ファックスの読み取り、いま誰待ちかの追い方、得意先別の価格の点検まで。エーアイと一緒に回す、受注のしかたを、いっさつの本にしました。",
         telops=["【FAXの読み取り】から【価格の点検】まで", "AIに読ませて【一緒に導入】"]),
    dict(bg=H3, bg_start=4, kicker="AI駆動BtoB受注", headline="AIが進めて、人が決める",
         narration="AIが手を動かして、注文の成立は人が決める。AI駆動BtoB受注の始め方。続きは、エクスブリッジのブログで。",
         reading="エーアイが手を動かして、注文の成立は、人が決める。エーアイくどう、ビートゥービー受注の、はじめかた。続きは、エクスブリッジのブログで。",
         telops=["【AI駆動BtoB受注の始め方】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】FAXの注文を取引先がWEBで入れる受注システム｜AI駆動BtoB受注の始め方",
    "blog_url": BLOG,
    "summary": "取引先の注文がいまも FAX と電話で届き、人が打ち直している。取引先が自分で WEB から品番と数量で注文し、単価は得意先ごとの価格から入り、注文の成立（受注済）は人が決める。AI は受注を探す・状態を進める・送り状番号を入れることができ、注文を消す・金額を変えることはできない。Kurage Web Order と電子書籍『AI駆動BtoB受注の始め方』を1分で紹介するショート。",
    "keywords": ["AI駆動BtoB受注", "受発注システム", "WEB受注", "FAX 注文", "MCP", "Kurage Web Order", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
