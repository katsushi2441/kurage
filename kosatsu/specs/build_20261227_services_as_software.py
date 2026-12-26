#!/usr/bin/env python3
"""2026-12-27 vibeblog「Services as Software とは ― AI時代に中小企業が挑戦すべき新規事業」のショートの spec を書く。
中身は記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_services_as_software.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-services-as-software"
A = lambda n: f"kurage/kosatsu/assets/{SLUG}/{n}.jpg"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-services-as-software-8s.mp4"
j = {
 "slug": SLUG,
 "title": "Services as Software とは｜AI時代の新規事業は、昔からの中小企業がやるべき",
 "blog_url": "https://exbridge.jp/vibeblog/2026-12-27-services-as-software-chusho-shinjigyou.html",
 "summary": "Services as Software は、ソフトを貸す SaaS とは逆で、人が手でこなしてきた仕事を AI でこなし、済んだ結果を売る事業。米国ではスタートアップが入っていくが、日本は資金を集めにくく、取引口座を作るのも大変。だから、お客様と取引口座をもう持っている昔からの中小企業が、AI エンジニアと組んでやるべき、というエクスブリッジ 小嶋の考えを1分ほどで話すショート。",
 "keywords": ["Services as Software", "SaaS", "AI時代", "新規事業", "中小企業", "BPO", "AIネイティブ"],
 "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12,
 "scenes": [
  dict(bg=H3, bg_start=0, kicker="Services as Software", headline="SaaSとは逆",
       narration="Services as Software という言葉を、聞いたことはありますか。SaaS と似ていますが、向きが逆です。",
       reading="サービシズ アズ ソフトウェア という言葉を、聞いたことはありますか。サースと似ていますが、向きが逆です。",
       telops=["【Services as Software】", "SaaS とは【向きが逆】"]),
  dict(bg=A("s_saas"), bg_marks=[], kicker="1 何が違う", headline="仕事を売る",
       narration="SaaS はソフトを貸して、仕事をするのはお客様の社員です。Services as Software は、仕事を AI でこなして、済んだ結果を売ります。",
       reading="サースはソフトを貸して、仕事をするのはお客様の社員です。サービシズ アズ ソフトウェアは、仕事をエーアイでこなして、済んだ結果を売ります。",
       telops=["SaaS は【ソフトを貸す】", "こちらは【済んだ結果を売る】"]),
  dict(bg=A("s_kabe"), bg_marks=[], kicker="2 日本の壁", headline="取引口座が大変",
       narration="米国ではスタートアップがお金を集めて始めます。でも日本は資金を集めにくく、新しい会社は取引口座を作るのも大変です。",
       reading="米国では、スタートアップがお金を集めて始めます。でも日本は、資金を集めにくく、新しい会社は、取引口座を作るのも大変です。",
       telops=["日本は【資金】が集めにくい", "【取引口座】を作るのも大変"]),
  dict(bg=A("s_motteru"), bg_marks=[], kicker="3 もう持っている", headline="昔からの中小企業",
       narration="その壁を、もう越えている会社があります。お客様と取引口座を持ち、業界の仕事を知っている、昔からの中小企業です。",
       reading="その壁を、もう越えている会社があります。お客様と取引口座を持ち、業界の仕事を知っている、昔からの中小企業です。",
       telops=["【お客様】と【取引口座】がある", "足りないのは【エンジニア】だけ"]),
  dict(bg=A("s_shigoto"), bg_marks=[], kicker="4 狙う仕事", headline="オペレーターの仕事",
       narration="狙うのは、注文の入力やメールの一次対応のような、パソコンのオペレーターが多い仕事です。AI が得意な仕事です。",
       reading="狙うのは、注文の入力や、メールの一次対応のような、パソコンのオペレーターが多い仕事です。エーアイが得意な仕事です。",
       telops=["【注文の入力】や【メールの一次対応】", "AI が【得意】な仕事"]),
  dict(bg=H3, bg_start=4, kicker="まとめ", headline="エクスブリッジに相談",
       narration="AI時代に挑戦したい会社は、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       reading="エーアイ時代に挑戦したい会社は、エクスブリッジに相談してください。続きは、エクスブリッジのブログで。",
       telops=["システムは【エクスブリッジ】が作る", "続きは【エクスブリッジのブログ】で"]),
 ]}
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(j["scenes"]))
