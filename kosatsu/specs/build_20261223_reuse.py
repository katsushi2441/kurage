#!/usr/bin/env python3
"""2026-12-23 電子書籍『リユース店が始める持ち主の記録つき中古販売』（シリーズ「AI時代に挑戦すべき新規事業」15冊目・最終巻）の驚きショート
（記事: vibeblog の「ブランド品の真贋の見極めと持ち主の記録をつなぐシステム設計」と X-Direct ブログの本の紹介）。
切り口は「お店の見極めを、次の買い手に記録で渡す」。1冊目（印刷会社）・12/20 の前の本とは重ねない。
1・6場面目は H3（中古の時計をルーペで見てタグを付け、光る鎖が上る）、2・3場面目は公開デモ（架空の「くらげ工房」の見本・12/20 に撮った画面）、
4場面目は X-Direct ブログの記事の看板、5場面目は Mind の本のページ（価格の欄は外した）。
事実は本の原稿と notes/sources.md（環境省 令和6年度リユース市場規模調査）・kpassport のコードのものだけ。価格・手数料は書かない。「本物と保証」と言わない。
画像は kbook-reuse-mochinushi-shinjigyou/kosatsu/caps.py → crop.py。H3 のプロンプトは kbook-reuse-mochinushi-shinjigyou/kosatsu/h3_reuse_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261223_reuse.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-23-reuse-mochinushi-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-reuse-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-23-reuse-mochinushi-shinjigyou-brand-shingan-kiroku.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="見極めが店に残るだけ",
         narration="中古のブランド品や時計を買う人が知りたいのは、本物か、どう使われてきたか。お店の見極めは、これまで店の中に残るだけでした。",
         reading="中古のブランド品や時計を買う人が知りたいのは、本物か、どう使われてきたか。お店の見極めは、これまで店の中に残るだけでした。",
         telops=["本物か・【どう使われてきたか】", "見極めは【店の中】に残るだけ"]),
    dict(bg=f"{A}/s_verify.jpg", bg_marks=[[0, 0, 832, 104]], kicker="1 品ごとの証明書", headline="品ごとにNFTを付ける",
         narration="買い取って売る品ごとに、ブロックチェーン上の証明書を付けます。タグのQRを読めば、お店がその品を登録した記録を、次の買い手が見られます。",
         reading="買い取って売る品ごとに、ブロックチェーン上の証明書を付けます。タグのキューアールを読めば、お店がその品を登録した記録を、次の買い手が見られます。",
         telops=["品ごとに【証明書】", "QRで【登録の記録】を見る"]),
    dict(bg=f"{A}/s_history.jpg", bg_marks=[[10, 50, 560, 240]], kicker="2 記録が続く", headline="持ち主の移り変わり",
         narration="持ち主の登録と譲渡が、記録として続きます。自店で売った品を買い戻すときも、前の記録の続きから始められます。",
         reading="持ち主の登録と譲渡が、記録として続きます。自店で売った品を買い戻すときも、前の記録の続きから始められます。",
         telops=["持ち主の【移り変わり】", "買い戻しも【記録の続き】から"]),
    dict(bg=f"{A}/s_guide.jpg", bg_marks=[[30, 70, 560, 130]], kicker="3 市場がある", headline="ブランド品は2208億円",
         narration="環境省の調査では、2024年のリユース市場は3兆4986億円、そのうちブランド品は2208億円です。買い手と売り手は、もうお店のお客様です。",
         reading="環境省の調査では、にせんにじゅうよねんのリユース市場は、さんちょうよんせんきゅうひゃくはちじゅうろくおくえん、そのうちブランド品は、にせんにひゃくはちおくえんです。買い手と売り手は、もうお店のお客様です。",
         telops=["リユース市場は【3兆4986億円】", "ブランド品は【2208億円】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[[300, 10, 430, 160]], kicker="4 本にまとめた", headline="計画と導入を1冊に",
         narration="売る相手、商品の作り方、収支の見本、法律の確認先、そして導入の手順まで。シリーズ、AI時代に挑戦すべき新規事業の最後の1冊です。",
         reading="売る相手、商品の作り方、収支の見本、法律の確認先、そして導入の手順まで。シリーズ、エーアイ時代に挑戦すべき新規事業の、最後のいっさつです。",
         telops=["事業計画と【導入手順書】", "シリーズ【15冊目】"]),
    dict(bg=H3, bg_start=4, kicker="リユース店が始める持ち主の記録つき中古販売", headline="土台はもうある",
         narration="土台のシステムは、もうあります。カスタマイズと保守はエクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="土台のシステムは、もうあります。カスタマイズと保守は、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["土台のシステムは【もうある】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】お店の真贋の見極めを次の買い手へ｜リユース店の新規事業",
    "blog_url": BLOG,
    "summary": "中古のブランド品や時計の買い手が知りたいのは、本物か、どう使われてきたか。お店の見極めはこれまで店の中に残るだけだった。買い取って売る品ごとに NFT の証明書を付け、持ち主の移り変わりの記録を次の買い手に渡す。環境省の調査では2024年のリユース市場は3兆4986億円、うちブランド品は2208億円。土台は Kurage 製品パスポート。電子書籍『リユース店が始める持ち主の記録つき中古販売』（シリーズ「AI時代に挑戦すべき新規事業」15冊目）は、事業計画と導入手順をまとめた。",
    "keywords": ["ブランド品 真贋", "ブランド 鑑定", "リユース 事業", "中古販売", "持ち主の記録", "Kurage 製品パスポート", "リユース店が始める持ち主の記録つき中古販売", "Kurage"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
