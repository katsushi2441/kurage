#!/usr/bin/env python3
"""2027-01-02 電子書籍『AI駆動 会社のキャラクターの作り方とLINEスタンプの出し方』のショート（Kurage 考察ショート）。
中身は本と記事にあるものだけ。本と製品の価格は書かない。会社とキャラクターは架空。審査に通る・売れるとは言わない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20270102_character_line_stamp.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2027-01-02-character-line-stamp-book"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-character-line-stamp-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="会社のキャラクターの作り方", headline="名刺と貼り紙で色が違う",
         narration="会社のキャラクター、名刺では青っぽくて、貼り紙では緑。使ううちに、少しずつ別人になっていませんか。",
         reading="会社のキャラクター、めいしでは青っぽくて、はりがみでは緑。使ううちに、少しずつ、別人になっていませんか。",
         telops=["名刺は【青っぽい】", "少しずつ【別人】に"]),
    dict(bg=f"{A}/s_rokumai.png", bg_marks=[], kicker="1 AIに6枚頼んだ", headline="緑が6枚とも違う",
         narration="画像のAIに、色の番号を書いて6枚頼みました。並べると、体の緑が6枚とも違います。手を振る絵には、手がありません。",
         reading="画像のエーアイに、色の番号を書いて、ろくまい頼みました。並べると、からだの緑が、ろくまいとも違います。手を振る絵には、手がありません。",
         telops=["体の緑が【6枚とも違う】", "手を振る絵に【手が無い】"]),
    dict(bg=f"{A}/s_iro.png", bg_marks=[], kicker="2 決まりを1枚に", headline="色は番号で決める",
         narration="先に決まりを1枚書きます。色は番号で、形は数で。言わない言葉も決めておくと、だれが書いても同じ声になります。",
         reading="先に、決まりをいちまい書きます。色は番号で、形は数で。言わない言葉も決めておくと、だれが書いても、同じ声になります。",
         telops=["色は【番号】で", "【言わない言葉】も決める"]),
    dict(bg=f"{A}/s_hakaru.png", bg_marks=[], kicker="3 絵を測る", headline="ずれを数で見る",
         narration="次に、絵を測ります。決めた色から何パーセント離れたか。大きさはそろっているか。表情と字は、人が見ます。",
         reading="次に、絵を測ります。決めた色から、何パーセント離れたか。大きさは、そろっているか。表情と字は、人が見ます。",
         telops=["色の【離れ】を測る", "表情と字は【人】が見る"]),
    dict(bg=f"{A}/s_line.png", bg_marks=[], kicker="4 LINEスタンプ", headline="目的を先に決める",
         narration="LINEスタンプは、8枚から出せます。ただし、会社が宣伝で配るためのものは、別の商品です。かく前に、目的を決めます。",
         reading="ラインスタンプは、はちまいから出せます。ただし、会社が宣伝で配るためのものは、別の商品です。かく前に、目的を決めます。",
         telops=["【8枚】から出せる", "配るなら【別の商品】"]),
    dict(bg=H3, bg_start=4, kicker="『会社のキャラクターの作り方』の本", headline="まず3枚並べる",
         narration="いま使っている絵を3枚並べて、体の色の番号を読んでみてください。続きは、エクスブリッジのブログで。",
         reading="いま使っている絵を、さんまい並べて、からだの色の番号を、読んでみてください。続きは、エクスブリッジのブログで。",
         telops=["絵を【3枚】並べる", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "会社のキャラクター、同じ緑のはずが6枚とも違った｜電子書籍『AI駆動 会社のキャラクターの作り方とLINEスタンプの出し方』",
     "blog_url": "https://exbridge.jp/vibeblog/2027-01-02-character-line-stamp-iro-zure-tenken.html",
     "summary": "電子書籍『AI駆動 会社のキャラクターの作り方とLINEスタンプの出し方 ― 形・色・言葉を1枚に決め、絵のずれを測り、使う許しを残す』の紹介。画像のAIに同じ頼み方で6枚かかせると、体の色が6枚とも違った。形と色の番号と言わない言葉を1枚に決め、絵のずれを測り、使う許しの期限を残し、LINEスタンプの入稿の形にそろえる。例の園芸店とキャラクターは架空。審査に通ることを約束する本ではない。",
     "keywords": ["会社のキャラクター", "LINEスタンプ", "画像生成AI", "販促", "広報", "Claude Code", "電子書籍", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
