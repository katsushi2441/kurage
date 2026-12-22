#!/usr/bin/env python3
"""2026-12-23 電子書籍『印刷会社が始めるNFT真贋証明』（シリーズ「AI時代に挑戦すべき新規事業」1冊目）の驚きショート
（記事: vibeblog の「印刷会社が NFT 真贋証明を受けるときのシステム設計」と X-Direct ブログの本の紹介）。
切り口は「NFT 真贋証明は大手の印刷会社だけのものではなくなった」。12/20 の前の本のショート（証明書1個の手数料）とは重ねない。
1・6場面目は H3（ラベル印刷機から QR のラベルが流れ、光る鎖が上る）、2・3場面目は公開デモ（架空の「くらげ工房」の見本・12/20 に撮った画面）、
4場面目は X-Direct ブログの記事の看板、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と notes/sources.md（財務省の差止めの数字）・kpassport の記録のものだけ。価格・手数料は書かない。
画像は kbook-insatsu-nft-shingan/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-insatsu-nft-shingan/kosatsu/h3_insatsunft_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_insatsunft.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-insatsu-nft-shingan"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-insatsunft-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-insatsu-nft-shingan-kahen-data-insatsu.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="大手だけの事業ではない",
         narration="製品1個ごとの証明書で、本物と持ち主を証明するNFT真贋証明。これまでは資金力のある大手の印刷会社の事業でした。いまは中小の印刷会社にも手が届きます。",
         reading="製品いっこごとの証明書で、本物と持ち主を証明する、エヌエフティー真贋証明。これまでは資金力のある大手の印刷会社の事業でした。いまは中小の印刷会社にも手が届きます。",
         telops=["NFT真贋証明は【大手だけ】ではない", "中小の印刷会社にも【手が届く】"]),
    dict(bg=f"{A}/s_verify.jpg", bg_marks=[[0, 0, 832, 104]], kicker="1 市場がある", headline="偽物の差止めは3万件超",
         narration="税関が差し止めた偽物などの輸入は、2025年に3万1760件で、3年続けて3万件を超えました。メーカーは本物の証明と持ち主の記録を求めています。",
         reading="税関が差し止めた偽物などの輸入は、にせんにじゅうごねんに、さんまんせんななひゃくろくじっけんで、さんねん続けて、さんまんけんを超えました。メーカーは本物の証明と、持ち主の記録を求めています。",
         telops=["差止めは【3万件超】が3年続く", "本物の証明と【持ち主の記録】"]),
    dict(bg=f"{A}/s_qr.jpg", bg_marks=[[10, 64, 1075, 192]], kicker="2 技術がある", headline="QRは印刷会社が刷る",
         narration="箱の外には照会のQR、箱の中には受け取りのQR。1枚ずつ違うQRを刷る可変データ印刷は、印刷会社がもう持っている技術です。",
         reading="箱の外には照会のキューアール、箱の中には受け取りのキューアール。いちまいずつ違うキューアールを刷る、かへんデータ印刷は、印刷会社がもう持っている技術です。",
         telops=["外は照会・中は【受け取り】", "【可変データ印刷】で刷る"]),
    dict(bg=f"{A}/s_guide.jpg", bg_marks=[[30, 70, 480, 90]], kicker="3 土台がある", headline="システムはもうある",
         narration="足りなかったのはシステムでした。エクスブリッジはAIと一緒に、製品パスポートを作り始めた日のうちに、ポリゴンの本番で動かしました。",
         reading="足りなかったのはシステムでした。エクスブリッジはエーアイと一緒に、製品パスポートを、作り始めた日のうちに、ポリゴンの本番で動かしました。",
         telops=["足りないのは【システム】だった", "作り始めた日に【本番で動いた】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、体制、法律の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の1冊目です。",
         reading="売る相手、商品の作り方、収支の見本、体制、法律の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、いっさつめです。",
         telops=["事業計画と【導入手順書】", "シリーズ【1冊目】"]),
    dict(bg=H3, bg_start=4, kicker="印刷会社が始めるNFT真贋証明", headline="顧客はもういる",
         narration="真贋証明を必要とするメーカーは、もう印刷会社のお客様です。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="真贋証明を必要とするメーカーは、もう印刷会社のお客様です。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["メーカーは【もうお客様】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】NFT真贋証明は大手だけのものではない｜印刷会社の新規事業",
    "blog_url": BLOG,
    "summary": "製品1個ごとの NFT で本物の登録と持ち主を証明する NFT 真贋証明は、これまで資金力のある大手の印刷会社の事業だった。税関の差止めは2025年に3万1760件で3年続けて3万件超（財務省）。印刷会社は真贋証明を必要とするメーカーを顧客に持ち、1枚ずつ違う QR を刷る可変データ印刷の技術もある。足りなかったシステムは、エクスブリッジが AI と一緒に作った Kurage 製品パスポートが土台になる。電子書籍『印刷会社が始めるNFT真贋証明』（シリーズ「AI時代に挑戦すべき新規事業」1冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["NFT 真贋証明", "印刷会社", "新規事業", "可変データ印刷", "偽物対策", "Kurage 製品パスポート", "印刷会社が始めるNFT真贋証明", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
