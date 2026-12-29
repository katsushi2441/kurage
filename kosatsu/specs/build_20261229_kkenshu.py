#!/usr/bin/env python3
"""2026-12-29 Kurage 社内研修のショート（Kurage 考察ショート）。数字は vibeblog の記事にある見本での実測だけ。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261229_kkenshu.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-29-kkenshu"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kkenshu-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="手順書を直した日", headline="全員に伝わった？",
         narration="手洗いは20秒から30秒に。手順書を1行直したあと、休みだった人や別の店の人にも伝わったと、どうやって確かめますか。",
         reading="手洗いは、にじゅうびょうから、さんじゅうびょうに。手順書を、いちぎょう直したあと、休みだった人や、別の店の人にも伝わったと、どうやって確かめますか。",
         telops=["手順書を【1行】直した", "【別の店の人】にも伝わった？"]),
    dict(bg=f"{A}/s_revise.jpg", bg_marks=[[42, 200, 1110, 146]], kicker="1 変わった行を見つける", headline="問題を止める",
         narration="新しい手順書を入れると、前の版と行ごとに比べます。変わった行から作った問題だけを、社員に出すのを止めます。",
         reading="新しい手順書を入れると、前の版と、ぎょうごとに比べます。変わったぎょうから作った問題だけを、社員に出すのを止めます。",
         telops=["前の版と【行ごとに】比べる", "止めるのは【変わった行】だけ"]),
    dict(bg=f"{A}/s_review.jpg", bg_marks=[], kicker="2 AIが作り、人が見る", headline="承認するまで出ない",
         narration="問題はAIが作り直します。見本の41問では、そのまま使えたのは29問でした。だから、人が元の文と見比べて承認します。",
         reading="問題は、エーアイが作り直します。見本の、よんじゅういちもんでは、そのまま使えたのは、にじゅうきゅうもんでした。だから、人が、元の文と見比べて、承認します。",
         telops=["41問中【29問】がそのまま使えた", "出す前に【人が承認】"]),
    dict(bg=f"{A}/s_phone.jpg", bg_marks=[], kicker="3 社員のスマホに届く", headline="受け直しは1問だけ",
         narration="前に終えた人のスマホには、前の決まりと今の決まりが並びます。答えるのは、変わった所の問題だけです。",
         reading="前に終えた人のスマホには、前の決まりと、今の決まりが並びます。答えるのは、変わった所の、問題だけです。",
         telops=["【前と今】が並ぶ", "答えるのは【変わった所】だけ"]),
    dict(bg=f"{A}/s_progress.jpg", bg_marks=[], kicker="4 まだの人が分かる", headline="店ごとに確かめる",
         narration="済んだ人と、受け直しの人が、店ごとに分かります。だれが間違えたかは出しません。見るのは、伝わったかどうかです。",
         reading="済んだ人と、受け直しの人が、店ごとに分かります。だれが間違えたかは、出しません。見るのは、伝わったかどうかです。",
         telops=["【受け直し】の人数が出る", "【間違えた人】の名前は出さない"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 社内研修", headline="変わった所だけ確認",
         narration="手順書が変わったら、変わった所だけを、社員に確認する。続きは、エクスブリッジのブログで。",
         reading="手順書が変わったら、変わった所だけを、社員に確認する。続きは、エクスブリッジのブログで。",
         telops=["【変わった所だけ】を確認", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG, "title": "手順書を直した日｜全員に伝わったと、どう確かめる？",
     "blog_url": "https://www.exdirect.net/guide/tejunsho-kaitei-shain-kakunin-test-kurage-shanai-kenshu",
     "summary": "会社の手順書から確認テストを作る Kurage 社内研修の話。手順書を直すと、前の版と行ごとに比べ、変わった行から作った問題だけを止める。AIが問題を作り直し、担当の人が元の文と見比べて承認すると、前に終えた社員には変わった所の問題だけが受け直しで出る。見本の手順書41行から作った41問のうち、そのまま使えたのは29問（判定はAIのClaude）。画面は架空の飲食店の見本で、法律で決められた教育の代わりにはならない。",
     "keywords": ["社内研修", "確認テスト", "手順書", "マニュアル", "eラーニング", "多店舗", "飲食店", "衛生管理", "AI", "Kurage 社内研修", "Kurage"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
