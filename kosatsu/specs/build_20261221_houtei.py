#!/usr/bin/env python3
"""2026-12-21 Kurage 法定点検台帳（建物・設備）の驚きショート（記事: vibeblog の「特定建築物の定期調査の時期は、条文に書いていない」と、X-Direct ブログの「建築設備定期検査・特定建築物の定期調査…法定点検の周期と報告」）。
1・6場面目は H3（ビルの機械室で受水槽を見上げる設備担当）、2〜5場面目は公開デモ（架空の「くらげビル管理」）の画面。
事実は khoutei の README・data/NOTICE.md・khoutei_seido.php・デモのものだけ。価格は書かない。
画像は khoutei-sales/kosatsu/caps.py → crop.py。H3 のプロンプトは khoutei-sales/kosatsu/h3_houtei_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261221_houtei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-21-houtei"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-houtei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-21-houtei-tenken-shuki-egov-tokutei-kenchikubutsu-teiki-chousa.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="何年ごとか条文に無い",
         narration="ビルの特定建築物の定期調査は、何年ごとに行うかが条文に書いてありません。おおむね6か月から3年の間で、特定行政庁が時期を決めます。",
         reading="ビルの、とくていけんちくぶつの、ていきちょうさは、何年ごとに行うかが、条文に書いてありません。おおむね、ろっかげつから、さんねんの間で、とくていぎょうせいちょうが、時期を決めます。",
         telops=["周期は【条文に無い】", "【特定行政庁】が決める"]),
    dict(bg=f"{A}/s_rules.jpg", bg_marks=[[178, 78, 96, 30], [178, 124, 330, 28]], kicker="1 会社が入れる周期", headline="地域の定めを入れる",
         narration="エレベーターや建築設備の定期検査も同じです。台帳では、こうした点検の周期を会社が入れ、条文の範囲から外れると注意を出します。",
         reading="エレベーターや、けんちくせつびの、ていきけんさも、同じです。台帳では、こうした点検の周期を会社が入れ、条文の範囲から外れると、注意を出します。",
         telops=["周期は【会社が入れる】", "範囲を外れたら【注意】"]),
    dict(bg=f"{A}/s_jusui.jpg", bg_marks=[[14, 39, 92, 30], [562, 71, 388, 28]], kicker="2 条文にある周期", headline="受水槽は毎年1回以上",
         narration="一方、受水槽の掃除は毎年1回以上、空気環境の測定は2か月以内ごと。条文に周期があるものは、e-Govで確かめた値を最初から入れます。",
         reading="一方、じゅすいそうの掃除は、毎年いっかい以上、空気環境の測定は、にかげつ以内ごと。条文に周期があるものは、イーガブで確かめた値を、最初から入れます。",
         telops=["受水槽の掃除は【毎年1回以上】", "【e-Govで確かめた】周期"]),
    dict(bg=f"{A}/s_due.jpg", bg_marks=[[838, 118, 115, 26], [838, 256, 175, 28]], kicker="3 法令か会社の定めか", headline="出どころを並べる",
         narration="期限の一覧には、1年ごと法令、6か月ごと会社の定め、と周期の出どころを並べ、過ぎた点検から順に出します。",
         reading="期限の一覧には、いちねんごと、法令。ろっかげつごと、会社の定め。と、周期の出どころを並べ、過ぎた点検から順に出します。",
         telops=["【法令】か【会社の定め】か", "過ぎた点検から【順に】"]),
    dict(bg=f"{A}/s_reports.jpg", bg_marks=[[462, 81, 192, 26], [462, 144, 82, 26]], kicker="4 報告は別に数える", headline="1年か3年か",
         narration="消防用設備等の点検結果の報告は、特定防火対象物なら1年に1回、その他は3年に1回。報告書は作らず、報告した日を記録します。",
         reading="しょうぼうようせつびとうの、点検結果の報告は、とくていぼうかたいしょうぶつなら、いちねんにいっかい、その他は、さんねんにいっかい。報告書は作らず、報告した日を記録します。",
         telops=["特定防火対象物は【1年に1回】", "報告書は【作らない】"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 法定点検台帳", headline="最終判断は人",
         narration="23の法令と規則を、条文と104か所突き合わせました。それでも表示は目安で、最終判断は管理者と点検業者、所管の行政です。続きは、エクスブリッジのブログで。",
         reading="にじゅうさんの法令と規則を、条文と、ひゃくよんかしょ、突き合わせました。それでも表示は目安で、最終判断は、管理者と点検業者、しょかんの行政です。続きは、エクスブリッジのブログで。",
         telops=["【23の法令】を条文で確認", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】特定建築物の定期調査は何年ごと？条文に無い｜法定点検の台帳",
    "blog_url": BLOG,
    "summary": "建築基準法 第12条の特定建築物の定期調査は、条文に周期が無く、おおむね6月から3年までの間隔で特定行政庁が時期を定める（建基則 第5条第1項）。昇降機・建築設備・防火設備の定期検査も特定行政庁が定める。受水槽の掃除（毎年1回以上）や空気環境の測定（2月以内ごと）のように条文に周期がある点検もある。Kurage 法定点検台帳は、条文の周期は e-Gov で確かめた値を入れ、特定行政庁・保安規程・告示で決まる周期は会社が入れて、条文の範囲を外れると注意を出す。期限の一覧に周期の出どころ（法令・会社の定め）を出し、消防用設備等の報告は防火対象物の区分で1年に1回か3年に1回を数える。報告書は作らない。23の法令と規則を条文と104か所突き合わせた。表示は目安で、最終判断は管理者・点検業者・所管の行政。",
    "keywords": ["特定建築物 定期調査", "建築設備定期検査", "自家用電気工作物", "受水槽 清掃", "エレベーター 点検", "法定点検", "Kurage 法定点検台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
