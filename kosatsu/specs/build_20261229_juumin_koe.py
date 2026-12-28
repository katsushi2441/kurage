#!/usr/bin/env python3
"""2026-12-29 『建設コンサルタントが始める住民の声のAI分析』のショート（Kurage 考察ショート）。
数字は東京都と宇多津町の資料（本の第1章・出典つき）と、架空の町の見本での実測（kronten/docs/measure.md）だけ。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_juumin_koe.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kensetsu-consul-juumin-koe-shinjigyou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-koe-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="アンケートの最後の枠", headline="だれが、全部読む？",
         narration="住民アンケートの最後にある、ご意見の枠。何百枚も集まって、報告書に載るのは10件ほど。残りは箱に戻ります。",
         reading="住民アンケートの最後にある、ご意見の枠。何百枚も集まって、報告書に載るのは、じゅっけんほど。残りは、箱に戻ります。",
         telops=["ご意見の枠が【何百枚】", "載るのは【一部だけ】"]),
    dict(bg=f"{A}/s_topics.jpg", bg_marks=[[20, 12, 460, 46]], kicker="1 AIが分ける", headline="何についての声か",
         narration="氏名や電話番号を伏せてから、AIが、何についての意見かで分けます。東京都は2万7915件、香川県の宇多津町は396件を、AIで整理しました。",
         reading="氏名や電話番号を伏せてから、エーアイが、何についての意見かで分けます。東京都は、にまんななせんきゅうひゃくじゅうごけん。香川県のうたづちょうは、さんびゃくきゅうじゅうろっけんを、エーアイで整理しました。",
         telops=["【氏名を伏せて】から分ける", "都も、町も【始めている】"]),
    dict(bg=f"{A}/s_log.jpg", bg_marks=[], kicker="2 人が確かめる", headline="直した記録を残す",
         narration="AIは分け間違えます。架空の町の見本では、狙いどおりに入ったのは8割台。だから人が読んで直し、だれが直したかを残します。",
         reading="エーアイは分け間違えます。架空の町の見本では、狙いどおりに入ったのは、はちわりだい。だから、人が読んで直し、だれが直したかを残します。",
         telops=["狙いどおりは【8割台】（見本）", "【人が直した記録】を残す"]),
    dict(bg=f"{A}/s_years.jpg", bg_marks=[[760, 62, 430, 76]], kicker="3 前回と比べる", headline="5年で何が増えた？",
         narration="5年前の意見を、今年の話題に当てはめて比べます。ただし、届いた意見の数です。住民全体の割合ではありません。",
         reading="五年前の意見を、今年の話題に当てはめて比べます。ただし、届いた意見の数です。住民全体の割合ではありません。",
         telops=["【今年の話題】に当てはめる", "住民全体の割合【ではない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 本にまとめた", headline="計画の会社の新規事業",
         narration="設問をつくれて、声を計画に結べる、建設コンサルタントだからできる仕事です。事業計画とシステムの入れ方をまとめました。AI時代に挑戦すべき新規事業の、77冊目です。",
         reading="設問をつくれて、声を計画に結べる、建設コンサルタントだからできる仕事です。事業計画と、システムの入れかたを、まとめました。エーアイ時代に挑戦すべき新規事業の、ななじゅうななさつめです。",
         telops=["設問を【つくれる】会社へ", "シリーズ【77冊目】"]),
    dict(bg=H3, bg_start=4, kicker="建設コンサルタントの新規事業", headline="最後の1枚まで読む",
         narration="AIが並べて、人が読む。システムの設置と手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         reading="エーアイが並べて、人が読む。システムの設置と、手直しは、エクスブリッジに。続きは、エクスブリッジのブログで。",
         telops=["AIが並べて、【人が読む】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "住民アンケートの自由記述を、最後の1枚まで読む｜建設コンサルタントが始める住民の声のAI分析",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-29-juumin-enquete-jiyuu-kijutsu-ai-bunseki-sekkei.html",
     "summary": "住民アンケートの自由記述やパブリックコメントを、氏名や電話番号を伏せて AI が話題に分け、人が読んで直し、直した記録を残し、前回の調査と比べて計画に返す仕事を、建設コンサルタントが商品にする話。架空の町の見本では、狙いどおりの話題に入ったのは8割台で、本物の住民の回答では測っていない。件数は届いた意見の数で、住民全体の割合ではない。電子書籍『建設コンサルタントが始める住民の声のAI分析』（シリーズ「AI時代に挑戦すべき新規事業」77冊目）は、事業計画と Kurage 論点AIマップの導入手順をまとめた。",
     "keywords": ["住民アンケート", "自由記述", "住民の声", "パブリックコメント", "総合計画", "建設コンサルタント", "自治体", "新規事業", "Kurage 論点AIマップ", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
