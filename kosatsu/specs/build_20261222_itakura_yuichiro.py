#!/usr/bin/env python3
"""2026-12-22 電子書籍『板倉雄一郎と社長失格』の驚きショート。
当時の記事と本人の言葉で確かめたことだけ。推測しない・家族/住まい/健康を言わない・人物の写真や著書の表紙やロゴを使わない
（kbook-itakura-yuichiro/STYLE.md）。板倉氏を評する言葉を使わない（「社長失格」は本の題名としてだけ）。価格は言わない。
1・6場面目は H3（1990年代の事務所の机。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_itakura_yuichiro.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-itakura-yuichiro"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-itakura-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="当時の記事で読み直す", headline="広告で接続料を",
         narration="1996年、インターネットの接続料を、広告でまかなう仕組みが日本で始まりました。作ったのは、板倉雄一郎氏のハイパーネットです。",
         reading="せんきゅうひゃくきゅうじゅうろくねん、インターネットの接続料を、広告でまかなう仕組みが、日本で始まりました。作ったのは、いたくらゆういちろう氏の、ハイパーネットです。",
         telops=["【1996年】に始まった仕組み", "接続料を【広告】でまかなう"]),
    dict(bg=f"{A}/s_shikumi.jpg", bg_marks=[], kicker="ハイパーシステム", headline="相手を選ぶ広告",
         narration="使い始めるときのアンケートをもとに、関心のありそうな人にだけ広告を出す。当時のコラムは、パーソナライズド広告と呼びました。",
         reading="使い始めるときのアンケートをもとに、関心のありそうな人にだけ、広告を出す。当時のコラムは、パーソナライズド広告、と呼びました。",
         telops=["【アンケート】で相手を選ぶ", "【パーソナライズド広告】"]),
    dict(bg=f"{A}/s_nanaen.jpg", bg_marks=[], kicker="1996年11月の記事", headline="広告1つが7円",
         narration="ある接続会社は、広告を1つ見るごとに7円を、接続料から引きました。広告を見ることに、値段が付いていたのです。",
         reading="ある接続会社は、広告を、ひとつ見るごとに、ななえんを、接続料から引きました。広告を見ることに、値段が付いていたのです。",
         telops=["広告1つで【7円】", "【接続料】から引く"]),
    dict(bg=f"{A}/s_kiji.jpg", bg_marks=[], kicker="1996年から1997年", headline="1万人から15万人",
         narration="先着1万人で始まった利用者は、15万人を超えました。そして翌年の12月、会社は終わりを迎えます。",
         reading="先着、いちまんにんで始まった利用者は、じゅうごまんにんを超えました。そして翌年の、じゅうにがつ、会社は終わりを迎えます。",
         telops=["【1万人】から【15万人超】へ", "【1997年12月】会社の終わり"]),
    dict(bg=f"{A}/s_kuichigai.jpg", bg_marks=[], kicker="調べてわかったこと", headline="数字が食い違う",
         narration="負債の額は、当時の報道と、あとの本人の文章とで違っています。どれが正しいかを決めずに、表にして並べました。",
         reading="負債の額は、当時の報道と、あとの本人の文章とで、違っています。どれが正しいかを決めずに、表にして並べました。",
         telops=["出どころで【数字が違う】", "【決めずに】並べる"]),
    dict(bg=H3, bg_start=4, kicker="板倉雄一郎と社長失格", headline="記録を残す",
         narration="板倉氏は1年後、その経過を自分で本に書きました。当時の記事と本人の言葉でたどった1冊です。続きは、エクスブリッジのブログで。",
         reading="いたくら氏は、いちねんご、その経過を、自分で本に書きました。当時の記事と、本人の言葉でたどった、いっさつです。続きは、エクスブリッジのブログで。",
         telops=["本人が書いた【記録】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】1996年、広告1つが7円｜板倉雄一郎と社長失格",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-itakura-yuichiro-shacho-shikkaku-hypernet-nani-ga-atta.html",
    "summary": "板倉雄一郎氏のハイパーネットは、1996年に、広告で接続料をまかなう仕組み「ハイパーシステム」を始めた。使う人のアンケートで相手を選んで広告を出し、ある接続会社は広告1つを7円に数えて接続料から引いた。利用者は1万人から15万人超に増え、翌1997年12月に会社は終わる。当時の記事と本人の言葉でたどった電子書籍『板倉雄一郎と社長失格』を1分で紹介するショート。",
    "keywords": ["板倉雄一郎", "社長失格", "ハイパーネット", "ハイパーシステム", "インターネット広告", "起業", "資金繰り", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
