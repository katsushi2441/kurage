#!/usr/bin/env python3
"""2026-12-22 「X-Direct Kurage Mind ギフト券」の驚きショート（記事: X-Direct ブログ denshi-shoseki-present-gift-ken-kurage-mind と vibeblog の gift-ken-system-jisaku…）。
1・6場面目は H3（夜の居間で、リボンの封筒がひとりでに開き、光がタブレットの本へ流れる。文字は写さない）、2〜5場面目はギフト券のページと購入の画面。
切り出しは assets/2026-12-22-mind-giftcard/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_mind_giftcard.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-mind-giftcard"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-giftcard-8s.mp4"
BLOG = "https://www.exdirect.net/guide/denshi-shoseki-present-gift-ken-kurage-mind"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="電子書籍を贈れる",
         narration="電子書籍は、贈りにくいと思っていませんか。本を選ばずに贈れる、電子書籍のギフト券を作りました。",
         reading="電子書籍は、贈りにくいと、思っていませんか。本を選ばずに贈れる、電子書籍のギフト券を、作りました。",
         telops=["【電子書籍】は贈りにくい？", "【ギフト券】を作りました"]),
    dict(bg=f"{A}/s_page.jpg", bg_marks=[], kicker="1 金額を選ぶだけ", headline="本は相手が選ぶ",
         narration="贈る人が決めるのは、金額だけです。どの本を読むかは、受け取った相手が、好きに選べます。",
         reading="贈る人が決めるのは、金額だけです。どの本を読むかは、受け取った相手が、好きに選べます。",
         telops=["決めるのは【金額だけ】", "本は【相手が選ぶ】"]),
    dict(bg=f"{A}/s_code.jpg", bg_marks=[[65, 4, 690, 66]], kicker="2 コードが届く", headline="16字のコード",
         narration="支払いが済むと、16字のコードがメールで届きます。相手のメールアドレスを入れれば、メッセージと一緒に、相手にも届きます。",
         reading="支払いが済むと、じゅうろくじのコードが、メールで届きます。相手のメールアドレスを入れれば、メッセージと一緒に、相手にも届きます。",
         telops=["【16字のコード】がメールで届く", "【メッセージ】も添えられる"]),
    dict(bg=f"{A}/s_buy.jpg", bg_marks=[[18, 86, 652, 68]], kicker="3 使うとき", headline="コードを入れるだけ",
         narration="使うときは、本の購入の画面で、コードを入れるだけ。残高は使い切るまで残り、足りない分は、カードで払えます。",
         reading="使うときは、本の購入の画面で、コードを入れるだけ。残高は、使い切るまで残り、足りない分は、カードで払えます。",
         telops=["購入の画面で【コードを入れるだけ】", "足りない分は【カードで】"]),
    dict(bg=f"{A}/s_faq.jpg", bg_marks=[[0, 40, 728, 50]], kicker="4 有効期限", headline="期限は6か月",
         narration="有効期限は、発行の日から6か月です。期限の日は、メールと、残高のページで、いつでも確かめられます。",
         reading="有効期限は、発行の日から、ろっかげつです。期限の日は、メールと、残高のページで、いつでも確かめられます。",
         telops=["有効期限は【6か月】", "【残高のページ】で確かめられる"]),
    dict(bg=H3, bg_start=4, kicker="電子書籍のギフト券", headline="読む人が本を選ぶ",
         narration="贈る人は気持ちを、読む人は好きな本を。続きは、エクスブリッジのブログで。",
         reading="贈る人は気持ちを、読む人は好きな本を。続きは、エクスブリッジのブログで。",
         telops=["【読む人】が本を選ぶ", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】電子書籍も、ギフト券で贈れる？｜金額だけ決めて、本は相手が選ぶ X-Direct Kurage Mind ギフト券",
    "blog_url": BLOG,
    "summary": "電子書籍のストア X-Direct Kurage Mind に、ギフト券ができた。贈る人が決めるのは金額だけで、支払いが済むと16字のコードがメールで届く。受け取った相手は、好きな本の購入の画面でコードを入れて使う。残高は使い切るまで残り、足りない分はカードで払える。有効期限は発行の日から6か月、ということを1分で紹介するショート。",
    "keywords": ["電子書籍 プレゼント", "電子書籍 ギフト", "ギフト券", "本を贈る", "X-Direct Kurage Mind"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
