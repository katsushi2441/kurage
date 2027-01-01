#!/usr/bin/env python3
"""2027-01-02 電子書籍『浜田聡と地方議員の調べ方 ― 会議録・政務活動費・事務事業評価から一般質問をつくる』と
Kurage 地方議会アシスト（kgikai）のショート（Kurage 考察ショート）。
中身は本・記事・デモにあるものだけ。本と製品の価格は書かない。評価の言葉を使わない。党の宣伝にしない。
デモの町の議員・職員の名前は画面にも字幕にも出さない（crop.py で名前の出るところを外した）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_hamada_chihou_giin.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-hamada-chihou-giin-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hamada-chihou-giin-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="地方議会の一般質問", headline="過去の答弁から調べる",
         narration="一般質問を準備するとき、最初に調べるのは、同じ論点で過去に誰が何を聞き、執行部が何と答えたかです。",
         reading="一般質問を準備するとき、最初に調べるのは、同じ論点で、過去に誰が何を聞き、執行部が何と答えたかです。",
         telops=["同じ論点の【過去の質問】", "執行部の【答弁】を調べる"]),
    dict(bg=f"{A}/s_assist.png", bg_marks=[[10, 267, 980, 88]], kicker="1 論点の語を入れる", headline="1画面に並べる",
         narration="Kurage 地方議会アシストに論点の語を入れると、過去の質問と答弁の組と、関係する事務事業評価が、1画面に並びます。",
         reading="クラゲ地方議会アシストに、論点の語を入れると、過去の質問と答弁の組と、関係する事務事業評価が、いち画面に並びます。",
         telops=["質問と答弁を【組】にする", "【事務事業評価】も並べる"]),
    dict(bg=f"{A}/s_draft.png", bg_marks=[], kicker="2 AIで下書き", headline="答弁は原文のまま引く",
         narration="AIの設定をすると、一般質問の下書きも作ります。これまでの答弁は、会議録の原文から、そのまま引用します。",
         reading="エーアイの設定をすると、一般質問の下書きも作ります。これまでの答弁は、会議録の原文から、そのまま引用します。",
         telops=["一般質問の【下書き】", "答弁は【原文のまま】"]),
    dict(bg=f"{A}/s_blog.png", bg_marks=[[10, 56, 1080, 100]], kicker="3 サーバーで照らす", headline="外れたら出さない",
         narration="引用が原文に一字一句あるか、出典の番号と数字が合っているかを確かめ、外れた下書きは出さずに捨てます。",
         reading="引用が、原文に、いちじいっくあるか、出典の番号と数字が合っているかを確かめ、外れた下書きは、出さずに捨てます。",
         telops=["引用は【一字一句】照らす", "外れたら【捨てる】"]),
    dict(bg=f"{A}/s_mind.png", bg_marks=[], kicker="4 調べ方の本", headline="会議録から評価まで",
         narration="本では、会議録、予算書と決算書、事務事業評価、政務活動費の読み方を、順に書きました。下書きは、議員本人が原本で確かめます。",
         reading="本では、会議録、予算書と決算書、事務事業評価、政務活動費の読み方を、順に書きました。下書きは、議員本人が、原本で確かめます。",
         telops=["公開資料の【読み方】", "下書きは【原本で確かめる】"]),
    dict(bg=H3, bg_start=4, kicker="『浜田聡と地方議員の調べ方』", headline="どの党の人にも",
         narration="どの党の議員にも、無所属の議員にも、議会を見る住民にも使える、調べ方の本です。続きは、エクスブリッジのブログで。",
         reading="どの党の議員にも、無所属の議員にも、議会を見る住民にも使える、調べ方の本です。続きは、エクスブリッジのブログで。",
         telops=["一般質問の【調べ方】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会議録と事務事業評価から、一般質問の準備をする｜電子書籍『浜田聡と地方議員の調べ方』と Kurage 地方議会アシスト",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-kgikai-kaigiroku-jimujigyou-hyouka-ippan-shitsumon.html",
     "summary": "電子書籍『浜田聡と地方議員の調べ方 ― 会議録・政務活動費・事務事業評価から一般質問をつくる』と、あわせて開発した Kurage 地方議会アシストの紹介。論点の語を入れると、過去の質問と答弁の組と関係する事務事業評価が1画面に並ぶ。AI の下書きは、引用が原文に一字一句あるか、出典番号と数字が合っているかをサーバーで確かめ、外れたら出さない。議員の順位づけや答弁の評価はしない。下書きは議員本人が原本で確かめる。どの党・無所属の人にも使える調べ方の本。デモは島根県隠岐の島町の公開資料。",
     "keywords": ["一般質問", "会議録", "事務事業評価", "地方議員", "政務活動費", "浜田聡", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
