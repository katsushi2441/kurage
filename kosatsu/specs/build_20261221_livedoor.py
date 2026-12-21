#!/usr/bin/env python3
"""2026-12-21 電子書籍『ライブドア事件とゼロイチ』の驚きショート。
実在の人を悪く言わない・「真似」と言わない・人物の写真を使わない（kbook-livedoor-zeroichi/STYLE.md）。
1・6場面目は H3（夜明けの小さな事務所の古いモニターとモデム。人は出さない）、2〜5場面目は vibeblog の記事の画面。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_livedoor.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-livedoor"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-livedoor-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="資料で確かめた", headline="ライブドアは誰が作った",
         narration="ライブドアは、堀江さんが0から作った会社ではありません。当時の記事と、公的な資料で、確かめ直しました。",
         reading="ライブドアは、ほりえさんが、ゼロから作った会社ではありません。当時の記事と、公的な資料で、確かめ直しました。",
         telops=["【0から作った会社】ではない", "【当時の記事と公的な資料】で"]),
    dict(bg=f"{A}/s_futatsu.jpg", bg_marks=[], kicker="1999年と2002年", headline="ライブドアは二つある",
         narration="1999年に、広告で接続を無料にするライブドアを始めたのは、別の会社でした。2002年に民事再生、オン・ザ・エッヂが、1億2000万円で営業を譲り受けています。",
         reading="せんきゅうひゃくきゅうじゅうきゅうねんに、広告で接続を無料にするライブドアを始めたのは、別の会社でした。にせんにねんに民事再生、オン・ザ・エッヂが、いちおくにせんまんえんで、営業を譲り受けています。",
         telops=["1999年は【別の会社】", "2002年に【1億2000万円】で譲受"]),
    dict(bg=f"{A}/s_hypernet.jpg", bg_marks=[], kicker="1996年", headline="先に始めた会社",
         narration="さらにさかのぼると、広告で接続を無料にする型は、1996年に、板倉雄一郎さんのハイパーネットが、先に始めていました。アメリカの同じ型より、早い挑戦です。",
         reading="さらにさかのぼると、広告で接続を無料にする型は、せんきゅうひゃくきゅうじゅうろくねんに、いたくらゆういちろうさんの、ハイパーネットが、先に始めていました。アメリカの同じ型より、早い挑戦です。",
         telops=["1996年に【ハイパーネット】", "アメリカより【早い挑戦】"]),
    dict(bg=f"{A}/s_jiken.jpg", bg_marks=[], kicker="ライブドア事件", headline="何が罪に問われたか",
         narration="事件で問われたのは、偽計と風説の流布、そして有価証券報告書の虚偽記載です。本では、監視委員会の資料の数字と、本人の主張を、並べています。",
         reading="事件で問われたのは、ぎけいと、ふうせつの流布、そして、ゆうかしょうけん報告書の、虚偽記載です。本では、監視委員会の資料の数字と、本人の主張を、並べています。",
         telops=["【偽計・風説の流布】", "【虚偽記載】と本人の主張"]),
    dict(bg=f"{A}/s_shirabekata.jpg", bg_marks=[], kicker="調べ方", headline="確かめられないことは書かない",
         narration="材料は、開いて読めた資料だけで作りました。確かめられなかったことは、一覧にして、本文には書いていません。",
         reading="材料は、開いて読めた資料だけで作りました。確かめられなかったことは、一覧にして、本文には書いていません。",
         telops=["【開いて読めた資料】だけ", "確かめられないことは【書かない】"]),
    dict(bg=H3, bg_start=4, kicker="ライブドア事件とゼロイチ", headline="0から1に挑む人へ",
         narration="日本のITベンチャーは、なぜ0から1で勝ちにくいのか。1冊の本にしました。ライブドア事件とゼロイチ。続きは、エクスブリッジのブログで。",
         reading="日本のアイティーベンチャーは、なぜ、ゼロからイチで、勝ちにくいのか。いっさつの本にしました。ライブドア事件と、ゼロイチ。続きは、エクスブリッジのブログで。",
         telops=["【ライブドア事件とゼロイチ】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】ライブドアは堀江さんが0から作った会社ではなかった｜ライブドア事件とゼロイチ",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-21-livedoor-dare-ga-tsukutta-hypernet-zeroichi.html",
    "summary": "ライブドアの名前とサービスは、1999年に別の会社が始めた無料接続で、2002年にオン・ザ・エッヂが営業を1億2,000万円で譲り受けた。広告で接続を無料にする型は、1996年にハイパーネットが先に始めていた。ライブドア事件で問われた罪と判決、本人の主張を、監視委の資料と報道で確かめた電子書籍『ライブドア事件とゼロイチ』を1分で紹介するショート。",
    "keywords": ["ライブドア", "ライブドア事件", "堀江貴文", "ハイパーネット", "社長失格", "ゼロイチ", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.12,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
