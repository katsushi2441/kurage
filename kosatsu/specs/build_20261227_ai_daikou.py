#!/usr/bin/env python3
"""2026-12-27 外注に出しているパソコンの仕事をAIで引き受ける（記事: vibeblog の kami-zumen-cad-ai-trace・guide の gaichu-jimu-shigoto-ai-tanomikata）。
中身は記事とページに書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_ai_daikou.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-27-ai-daikou"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-ai-daikou-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="外注の事務仕事", headline="AIで引き受ける",
         narration="商品の登録、伝票の入力、図面の清書。外注に出しているパソコンの仕事を、エクスブリッジがAIで引き受けます。",
         reading="商品の登録、伝票の入力、図面のせいしょ。がいちゅうに出しているパソコンの仕事を、エクスブリッジがエーアイで引き受けます。",
         telops=["【外注】の仕事を", "【AI】で引き受けます"]),
    dict(bg=f"{A}/s_scan.jpg", bg_marks=[], kicker="CADはできるのか", headline="6枚で試した",
         narration="では、CADの仕事はできるのか。答えの分かっている部品の図面を6枚、傾けて汚した画像にして、AIに渡しました。",
         reading="では、キャドの仕事はできるのか。答えの分かっている部品の図面をろくまい、傾けて汚した画像にして、エーアイに渡しました。",
         telops=["部品の図面を【6枚】", "【画像だけ】を渡す"]),
    dict(bg=f"{A}/s_overlay.jpg", bg_marks=[], kicker="試験の結果", headline="6枚とも一致",
         narration="線はなぞらず、寸法の数字から作図します。赤い線がAIの図面です。寸法も穴の位置も、6枚とも正解と一致しました。",
         reading="線はなぞらず、寸法の数字から作図します。赤い線がエーアイの図面です。寸法も穴の位置も、ろくまいとも正解と一致しました。",
         telops=["【寸法の数字】から作図", "6枚とも【正解と一致】"]),
    dict(bg=f"{A}/s_ec.jpg", bg_marks=[[1560, 370, 740, 220]], kicker="引き受けないこと", headline="推測で埋めない",
         narration="商品の登録なら、資料にない性能は書きません。分からないところは空けたまま、一覧にしてお知らせします。",
         reading="商品の登録なら、資料にない性能は書きません。分からないところは空けたまま、一覧にしてお知らせします。",
         telops=["資料にないことは【書かない】", "【空欄】のまま知らせる"]),
    dict(bg=f"{A}/s_gyoushu.jpg", bg_marks=[], kicker="業種から探せる", headline="14の業種",
         narration="建設、製造、卸売、ネット通販など、14の業種と63の業務に分けました。電話をかける仕事や、資格の要る仕事は引き受けません。",
         reading="建設、製造、おろしうり、ネット通販など、じゅうよんの業種と、ろくじゅうさんの業務に分けました。電話をかける仕事や、資格のいる仕事は引き受けません。",
         telops=["【63】の業務に分けた", "電話と【資格の要る仕事】は対象外"]),
    dict(bg=H3, bg_start=4, kicker="まとめ", headline="見本を1つから",
         narration="建築の図面や手書きの図面は、まだ試していません。まずは見本を1つ見せてください。続きは、エクスブリッジのブログで。",
         reading="建築の図面や手書きの図面は、まだ試していません。まずは見本をひとつ見せてください。続きは、エクスブリッジのブログで。",
         telops=["まず【見本を1つ】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "外注の事務仕事をAIで引き受けます｜図面のCAD化は6枚とも正解と一致",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-27-kami-zumen-cad-ai-trace.html",
     "summary": "外注やフリーランスに出しているパソコンの仕事を、エクスブリッジがAIで引き受けるサービスの紹介。紙の図面をCADデータに起こす試験の結果、商品登録で推測で埋めないこと、業種と業務の分け方、まだ試していない図面を1分ほどで話すショート。",
     "keywords": ["事務代行", "AI", "CADトレース", "商品登録代行", "データ入力代行", "図面", "外注", "Services as Software"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.12, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
