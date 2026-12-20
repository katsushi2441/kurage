#!/usr/bin/env python3
"""2026-12-20 Kurage 化学物質管理台帳の驚きショート（記事: vibeblog の化学物質の法令の一覧を e-Gov の条文から作った記事と、X-Direct ブログの化学物質管理者とは）。
1・6場面目は H3（明るい事務所でバインダーを棚に揃える人）、2〜5場面目は公開デモ（架空の「くらげ金属加工」）の画面。
事実は kkagaku の README・docs/03_seido.md・デモのものだけ。価格は書かない。物質の有害性・分類・リスクの数値は書かない。
画像は kkagaku-sales/kosatsu/caps.py → crop.py。H3 のプロンプトは kkagaku-sales/kosatsu/h3_kagaku_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_kagaku.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-kagaku"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-kagaku-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-20-kagaku-busshitsu-ichiran-egov-shougou-php-sqlite.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="一覧は来年も増える",
         narration="SDSの交付が義務になる物質の一覧は、これからも増えます。安衛則の別表第2には、令和9年4月に151、令和10年4月に36の番号が加わります。",
         reading="エスディーエスの交付が義務になる物質の一覧は、これからも増えます。あんえいそくの、べっぴょうだいにには、れいわきゅうねん、しがつに、ひゃくごじゅういち、れいわじゅうねん、しがつに、さんじゅうろくの番号が加わります。",
         telops=["令和9年4月に【151】", "令和10年4月に【36】"]),
    dict(bg=f"{A}/s_future.jpg", bg_marks=[[5, 405, 1042, 72]], kicker="1 「いつから」を出す", headline="今は対象外でも",
         narration="見本の可塑剤の成分は、令和9年4月1日から一覧に入る、と出ます。e-Govで施行日ごとの版を比べて付けた日付です。",
         reading="見本の、かそざいの成分は、れいわきゅうねん、しがつついたちから一覧に入る、と出ます。イーガブで、施行日ごとの版を比べて付けた日付です。",
         telops=["【令和9年4月1日から】一覧に入る", "施行日ごとの【版を比べた】"]),
    dict(bg=f"{A}/s_lists.jpg", bg_marks=[[280, 38, 160, 30], [5, 295, 1042, 80]], kicker="2 CASは同梱しない", headline="番号と名称の2501件",
         narration="同梱したのは、法令の番号と名称の2,501件だけ。CAS番号は再配布に許可が要るので入れず、厚生労働省のExcelを使う会社が取り込みます。",
         reading="同梱したのは、法令の番号と名称の、にせんごひゃくいっけんだけ。キャス番号は、再配布に許可が要るので入れず、こうせいろうどうしょうの、エクセルを、使う会社が取り込みます。",
         telops=["同梱は【番号と名称だけ】", "CASは【厚労省のExcelを取り込む】"]),
    dict(bg=f"{A}/s_ra.jpg", bg_marks=[[172, 268, 870, 42]], kicker="3 記録として残す", headline="いつ・だれが・何に",
         narration="リスクアセスメントは、いつ、だれが、何に、どんな措置を決めたかの記録として残します。数値は計算せず、使った手法と結果をそのまま書きます。",
         reading="リスクアセスメントは、いつ、だれが、何に、どんな措置を決めたかの記録として残します。数値は計算せず、使った手法と結果を、そのまま書きます。",
         telops=["【いつ・だれが・何に】", "数値は【計算しない】"]),
    dict(bg=f"{A}/s_due.jpg", bg_marks=[[10, 118, 95, 30], [10, 364, 95, 30]], kicker="4 期限を一覧に", headline="過ぎた日を出す",
         narration="見直しの日が過ぎた記録、期限の過ぎた措置、改訂から5年以上たったSDSを、一覧にして印刷とCSVで出します。",
         reading="見直しの日が過ぎた記録、期限の過ぎた措置、改訂から、ごねん以上たった、エスディーエスを、一覧にして、印刷と、シーエスブイで出します。",
         telops=["見直し日が【過ぎた記録】", "【5年以上】前のSDS"]),
    dict(bg=H3, bg_start=4, kicker="Kurage 化学物質管理台帳", headline="判断は管理者",
         narration="照合は一覧に載っているかを見た目安で、最終判断は化学物質管理者が行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         reading="照合は、一覧に載っているかを見た目安で、最終判断は、かがくぶっしつかんりしゃが行います。その台帳を、自社のサーバーで。続きは、エクスブリッジのブログで。",
         telops=["最終判断は【化学物質管理者】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】SDSの義務対象は令和9年にも増える｜化学物質管理者の台帳",
    "blog_url": BLOG,
    "summary": "労働安全衛生法でラベル表示・SDS 交付等の義務の対象になる物（リスクアセスメント対象物）の一覧は、安衛則 別表第2 に令和9年4月1日から151、令和10年4月1日から36の番号が加わる。Kurage 化学物質管理台帳は、e-Gov の条文から作った法令の番号と名称（2,501）を同梱し、成分が一覧に載っているか・いつから載るかを照合する。CAS 番号は同梱せず、厚生労働省の一覧の Excel を利用者が取り込む。リスクアセスメントは「いつ・だれが・何に・どんな措置」の記録として残し、数値は計算しない。見直し日・措置の期限・古い SDS を一覧に出す。照合は目安で、最終判断は化学物質管理者。",
    "keywords": ["化学物質管理者", "化学物質 リスクアセスメント", "化学物質管理", "SDS 管理", "リスクアセスメント対象物", "安衛則 別表第2", "Kurage 化学物質管理台帳"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
