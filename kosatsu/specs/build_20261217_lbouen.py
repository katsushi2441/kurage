#!/usr/bin/env python3
"""2026-12-17 L・防炎くん 10個セット（GoodAgency・/product/314977）の驚きショート（記事: X-Direct ブログ guide/lithium-ion-denchi-hakka-taisaku-l-bouenkun）。
1・6場面目は H3（夜の回収場所で使用済みの電池が発火する）、2〜5場面目は記事と商品ページ「商品の情報」の画面（価格の欄は外す）。
事実はメーカーの資料（kvcart-sales/kyuenkun_20261216/dl/lbouen.pdf）と記事のものだけ。画像は kurage/kosatsu/crop_20261217_lbouen.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261217_lbouen.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-17-lbouen"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-lbouen-8s.mp4"
BLOG = "https://www.exdirect.net/guide/lithium-ion-denchi-hakka-taisaku-l-bouenkun"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの火災対策", headline="電池は集まると危ない",
         narration="使い終わったリチウムイオン電池は、回収ボックスやごみステーションに集まります。その場所で1つが発火すると、まわりに燃え移るおそれがあります。",
         reading="使い終わったリチウムイオンでんちは、回収ボックスや、ごみステーションに集まります。その場所でひとつが発火すると、まわりに燃え移るおそれがあります。",
         telops=["使い終わった【リチウムイオン電池】", "集まる場所で【発火】"]),
    dict(bg=f"{A}/s_runaway.jpg", bg_marks=[], kicker="1 熱暴走", headline="となりの電池へ連鎖",
         narration="電池の中が熱を持つと、約150度から200度で反応が速くなり、燃えやすいガスが出て発火します。となりの電池へ次々に燃え移ることもあります。",
         reading="でんちの中が熱を持つと、やく、ひゃくごじゅう度から、にひゃく度で反応が速くなり、燃えやすいガスが出て発火します。となりのでんちへ、次々に燃え移ることもあります。",
         telops=["約150〜200℃で【反応が加速】", "となりの電池へ【連鎖】"]),
    dict(bg=f"{A}/s_spec.jpg", bg_marks=[], kicker="2 1,000℃の生地", headline="燃えない袋に入れる",
         narration="L・防炎くんは、常用耐熱1,000度のハイシリカの生地で作った袋です。縫い糸まで、すべて不燃・難燃の素材でできています。",
         reading="エル防炎くんは、じょうよう耐熱、せん度の、ハイシリカの生地で作った袋です。縫い糸まで、すべて、ふねん、なんねんの素材でできています。",
         telops=["常用耐熱【1,000℃】", "縫い糸まで【不燃・難燃】"]),
    dict(bg=f"{A}/s_agent.jpg", bg_marks=[], kicker="3 消火剤が入っている", headline="170℃で消火剤が作動",
         narration="袋の中には、リチウムイオン電池専用の消火剤が入っています。170度以上になると起動して、約6秒間噴射します。",
         reading="袋の中には、リチウムイオンでんち専用の消火剤が入っています。ひゃくななじゅう度以上になると起動して、やく、ろくびょうかん、ふんしゃします。",
         telops=["【170℃】で起動", "約【6秒】噴射"]),
    dict(bg=f"{A}/s_place.jpg", bg_marks=[], kicker="4 10個セット", headline="集まる場所ごとに",
         narration="ごみステーション、回収ボックス、整備工場、倉庫、データセンター。10個セットなので、電池が集まる場所ごとに1つずつ置けます。",
         reading="ごみステーション、回収ボックス、せいび工場、倉庫、データセンター。じゅっこセットなので、でんちが集まる場所ごとに、ひとつずつ置けます。",
         telops=["【10個セット】", "集まる場所ごとに【1つずつ】"]),
    dict(bg=H3, bg_start=4, kicker="L・防炎くん", headline="防ぐと消すを1つに",
         narration="燃え広がりを防ぐ袋と、火を消す消火剤を1つに。リチウムイオン電池の火災対策袋、L・防炎くん。続きは、エクスブリッジのブログで。",
         reading="燃え広がりを防ぐ袋と、火を消す消火剤をひとつに。リチウムイオンでんちの火災対策袋、エル防炎くん。続きは、エクスブリッジのブログで。",
         telops=["【防ぐ】と【消す】を1つに", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】電池の火を袋の中で消す｜リチウムイオン電池の発火対策袋 L・防炎くん",
    "blog_url": BLOG,
    "summary": "使用済みのリチウムイオン電池が集まる回収ボックスやごみステーションで1つが発火すると、熱暴走でまわりに燃え移るおそれがある。GoodAgency の L・防炎くんは、常用耐熱1,000℃のハイシリカ生地の袋に、170℃以上で起動して約6秒噴射する専用の消火剤を内蔵した火災対策袋。10個セットで、電池が集まる場所ごとに置ける。X-Direct ブログの記事を1分で紹介するショート。",
    "keywords": ["リチウムイオン電池 発火 対策", "モバイルバッテリー 発火", "リチウムイオン電池 回収ボックス", "耐火袋", "L・防炎くん", "GoodAgency", "X-Direct"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
