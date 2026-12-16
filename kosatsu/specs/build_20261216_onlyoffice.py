#!/usr/bin/env python3
"""2026-12-16 ONLYOFFICE 日本語導入キットの記事（vibeblog）の驚きショート。
1・6場面目は H3（夕方の事務所で文書の画面を見る人）、2〜5場面目は記事の画面。価格は入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_onlyoffice.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-onlyoffice"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-onlyoffice-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの文書", headline="明朝が韓国語の字に",
         narration="WordやExcelを、自社のサーバーでブラウザ編集できるONLYOFFICE。ところが、游明朝の文書を開くと、韓国語や中国語のフォントで描かれます。",
         reading="ワードやエクセルを、自社のサーバーで、ブラウザ編集できる、オンリーオフィス。ところが、ゆうみんちょうの文書を開くと、韓国語や、中国語のフォントで、描かれます。",
         telops=["游明朝が【韓国語のフォント】に", "自社サーバーの【ONLYOFFICE】"]),
    dict(bg=f"{A}/zikei.jpg", bg_marks=[], kicker="字の形が違う", headline="真と帰が中国の字形",
         narration="ＭＳ明朝の表は、中国語の楷書体になりました。真や帰の字の形が違い、3ページの文書が4ページに増えます。",
         reading="エムエスみんちょうの表は、中国語の、かいしょたいに、なりました。しんや、きの、字の形が違い、3ページの文書が、4ページに増えます。",
         telops=["ＭＳ明朝が【中国語の楷書体】", "3ページが【4ページ】に"]),
    dict(bg=f"{A}/naoranai.jpg", bg_marks=[], kicker="フォントを入れても", headline="名前で探すから直らない",
         narration="日本語のフォントを入れても直りません。ONLYOFFICEは、文書に書かれたフォントの名前で探すからです。",
         reading="日本語のフォントを入れても、直りません。オンリーオフィスは、文書に書かれた、フォントの名前で、探すからです。",
         telops=["フォントを入れても【直らない】", "【名前で探す】しくみ"]),
    dict(bg=f"{A}/editor.jpg", bg_marks=[], kicker="直し方", headline="BIZ UDに置き換える",
         narration="文書のフォント名を、BIZ UDに置き換えると、日本の字形に戻りました。編集画面を自社のシステムに組み込み、保存も受け取れます。",
         reading="文書のフォント名を、ビズユーディーに、置き換えると、日本の字形に、戻りました。編集画面を、自社のシステムに組み込み、保存も、受け取れます。",
         telops=["【BIZ UD】に置き換え", "【日本の字形】に戻った"]),
    dict(bg=f"{A}/ai.jpg", bg_marks=[], kicker="社内のAIで", headline="就業規則に答える",
         narration="変換したテキストを社内の生成AIに渡すと、就業規則の表を根拠に、正しく答えました。2回目からは2秒かかりません。",
         reading="変換したテキストを、社内の生成エーアイに渡すと、就業規則の表を根拠に、正しく答えました。2回目からは、2秒かかりません。",
         telops=["社内の【生成AI】が読む", "【2秒かからない】"]),
    dict(bg=H3, bg_start=4, kicker="ONLYOFFICE 日本語導入キット", headline="日本の字で編集を",
         narration="日本語の文書を、日本の字形で。ONLYOFFICE日本語導入キット。続きは、エクスブリッジのブログで。",
         reading="日本語の文書を、日本の字形で。オンリーオフィス、日本語導入キット。続きは、エクスブリッジのブログで。",
         telops=["日本語の文書を【日本の字形】で", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】游明朝の文書が韓国語のフォントで描かれる｜ONLYOFFICE を日本語で使う",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-16-onlyoffice-nihongo-font-dounyu-kit.html",
    "summary": "自社のサーバーで Word・Excel をブラウザ編集できる ONLYOFFICE Docs。日本の会社の文書を開くと、游明朝やメイリオが韓国語・中国語のフォントで描かれ、日本語のフォントを入れても直らない。フォント名で探すしくみと、BIZ UD への置き換えで直した結果、社内の生成AIで就業規則を読ませた結果を1分で紹介するショート。",
    "keywords": ["ONLYOFFICE", "ONLYOFFICE 日本語", "日本語フォント", "BIZ UD", "游明朝", "オンプレミス", "社内AI"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
