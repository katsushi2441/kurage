#!/usr/bin/env python3
"""2026-12-22 電子書籍『サトシ・ナカモトとビットコイン』の驚きショート。
正体を判定しない・判決は判決の判断として言う・名指しされた人の私生活を言わない・投資を勧めない・価格を言わない・
人物の写真やロゴを使わない（kbook-satoshi-bitcoin/STYLE.md）。
1・6場面目は H3（夜の書斎と空いた椅子・人は出さない）、2〜5場面目は vibeblog の記事の画面（4・5場面目は判決の節の同じ画面で、黄色いマーカーの場所を変える）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_satoshi_bitcoin.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-satoshi-bitcoin"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-satoshi-bitcoin-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="ビットコインを作った人", headline="サトシ・ナカモト",
         narration="ビットコインを作ったサトシ・ナカモト。本人の記録と、英国の判決文を、原文で確かめました。",
         reading="ビットコインを作った、サトシ・ナカモト。本人の記録と、英国の判決文を、原文で確かめました。",
         telops=["【サトシ・ナカモト】", "【本人の記録と判決文】を原文で"]),
    dict(bg=f"{A}/s_kiroku.jpg", bg_marks=[], kicker="2008年〜2011年", headline="論文から姿を消すまで",
         narration="2008年10月31日に論文を告知し、2009年1月3日に最初のブロック。2011年に開発をほかの人に渡して、表に出てこなくなりました。",
         reading="にせんはちねん、じゅうがつさんじゅういちにちに論文を告知し、にせんきゅうねん、いちがつみっかに最初のブロック。にせんじゅういちねんに、開発をほかの人に渡して、表に出てこなくなりました。",
         telops=["2008年に【論文】", "2011年に【開発を渡す】"]),
    dict(bg=f"{A}/s_nazashi.jpg", bg_marks=[], kicker="名指しと否定", headline="名乗ったのは1人",
         narration="その後、何人もがサトシだと名指しされ、本人たちは否定しました。自分からサトシだと名乗ったのは、1人だけでした。",
         reading="その後、何人もがサトシだと名指しされ、本人たちは否定しました。自分からサトシだと名乗ったのは、ひとりだけでした。",
         telops=["名指しされた人は【否定】", "名乗ったのは【1人】"]),
    dict(bg=f"{A}/s_hanketsu.jpg", bg_marks=[[20, 232, 1040, 72]], kicker="英国の高等法院", headline="サトシではない",
         narration="2024年、英国の高等法院は、名乗った人について、ビットコインの論文の著者ではなく、サトシではない、と判断しました。",
         reading="にせんにじゅうよねん、英国の高等法院は、名乗った人について、ビットコインの論文の著者ではなく、サトシではない、と判断しました。",
         telops=["判決は【サトシではない】", "【論文の著者】ではない"]),
    dict(bg=f"{A}/s_hanketsu.jpg", bg_marks=[[20, 762, 1040, 72]], kicker="判決文を読むと", headline="正体は決めていない",
         narration="ただし判決は、だれがサトシかを決めていません。サトシ・ナカモトは、いまも筆名のままだと書いています。",
         reading="ただし判決は、だれがサトシかを、決めていません。サトシ・ナカモトは、いまも筆名のままだと書いています。",
         telops=["【だれがサトシか】は決めていない", "いまも【筆名】のまま"]),
    dict(bg=H3, bg_start=4, kicker="サトシ・ナカモトとビットコイン", headline="記録を1冊に",
         narration="論文から姿を消すまでと、正体をめぐる裁判を、本人の言葉と記録で1冊にしました。続きは、エクスブリッジのブログで。",
         reading="論文から姿を消すまでと、正体をめぐる裁判を、本人の言葉と記録で、いっさつにしました。続きは、エクスブリッジのブログで。",
         telops=["【サトシ・ナカモトとビットコイン】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】サトシ・ナカモトの正体は、裁判でも決まっていない｜サトシ・ナカモトとビットコイン",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-22-satoshi-nakamoto-shotai-saiban-nani-ga-atta.html",
    "summary": "ビットコインを作ったサトシ・ナカモトは、2008年10月31日に論文を告知し、2009年1月3日に最初のブロックを作り、2011年に開発を渡して表に出てこなくなった。その後、何人もが名指しされて否定し、名乗ったのは1人だけ。英国の高等法院は2024年、その人はサトシではないと判断したが、だれがサトシかは決めておらず、判決文は「Satoshi Nakamoto was and remains a pseudonym.」と書く。本人の記録と判決文を原文で確かめた電子書籍『サトシ・ナカモトとビットコイン』を1分で紹介するショート。",
    "keywords": ["サトシ・ナカモト", "ビットコイン", "ホワイトペーパー", "COPA v Wright", "判決", "ブロックチェーン", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
