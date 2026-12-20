#!/usr/bin/env python3
"""2026-12-20 電子書籍『GMOと国民民主党の情報漏えいから学ぶ情報セキュリティ』の驚きショート
（記事: vibeblog の 2026-12-10-kokumin-minshuto-kojin-joho-roei-keii）。
1・6場面目は H3（夜のサーバールーム、開いたラックと外れた南京錠・人も文字も無し）、2・3場面目は記事の「先にまとめ」
（11月8日に伝えた／12月に漏えい・総合受付フォームは当社は調べていない）、4場面目は Kurage Security Check のデモ、
5場面目は GitHub の kseccheck のページ。本のページは価格の欄が入るので使わない。
事実は本の原稿（第1章・第2章）と記事にあるものだけ。「当社の診断で防げた」とは言わない。本の価格は書かない。
画像は kbook-joho-roei-security/kosatsu/caps.py → crop.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261220_johoroei.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-20-joho-roei-security"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-johoroei-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-10-kokumin-minshuto-kojin-joho-roei-keii.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="穴は指摘されていた",
         narration="GMOのデスクトップクラウドの穴は、2024年4月に、グループのセキュリティ会社から指摘されていました。それが生かされず、2026年8月20日に侵入され、10月20日まで気づきませんでした。",
         reading="ジーエムオーの、デスクトップクラウドの穴は、にせんにじゅうよねん、しがつに、グループのセキュリティ会社から指摘されていました。それが生かされず、にせんにじゅうろくねん、はちがつはつかに侵入され、じゅうがつはつかまで、気づきませんでした。",
         telops=["2024年4月に【指摘】", "10月20日まで【気づかず】"]),
    dict(bg=f"{A}/s_tsutaeta.jpg", bg_marks=[[15, 78, 1070, 108]], kicker="1 国民民主党にも伝えた", headline="11月8日に伝えた",
         narration="国民民主党では、当社が11月8日に、党サポマイページの本人確認の弱さを、玉木代表と伊藤たかえ議員にお伝えしました。玉木代表からは、党の担当者と共有します、と返事がありました。",
         reading="国民民主党では、当社が、じゅういちがつようかに、とうサポ、マイページの本人確認の弱さを、たまき代表と、いとうたかえ議員にお伝えしました。たまき代表からは、党の担当者と共有します、と返事がありました。",
         telops=["玉木代表と【伊藤たかえ議員】に", "「担当者と【共有します】」"]),
    dict(bg=f"{A}/s_roei.jpg", bg_marks=[[15, 125, 1070, 185]], kicker="2 変わらないまま", headline="約1か月後に漏えい",
         narration="その後、4回確かめ直しても変わらず、約1か月後の12月3日から5日に攻撃があり、12月9日に漏えいが公表されました。漏えいしたのは、当社が調べていない総合受付フォームです。",
         reading="その後、よんかい確かめ直しても変わらず、やく、いっかげつ後の、じゅうにがつみっかから、いつかに攻撃があり、じゅうにがつここのかに、漏えいが公表されました。漏えいしたのは、当社が調べていない、総合受付フォームです。",
         telops=["12月9日に【漏えいを公表】", "総合受付フォームは【調べていない】"]),
    dict(bg=f"{A}/s_kseccheck.jpg", bg_marks=[[20, 205, 960, 55]], kicker="3 外から見える守り", headline="URLで守りを診断",
         narration="Kurage Security Checkは、URLを入れるだけで、ホームページの外から見える守りを診断します。httpsや、ブラウザへの守りの指示、古い部品を調べます。",
         reading="クラゲ、セキュリティチェックは、ユーアールエルを入れるだけで、ホームページの外から見える守りを診断します。エイチティーティーピーエスや、ブラウザへの守りの指示、古い部品を調べます。",
         telops=["URLを入れて【診断】", "【外から見える】守り"]),
    dict(bg=f"{A}/s_github.jpg", bg_marks=[[0, 15, 210, 45], [950, 80, 290, 240]], kicker="4 GitHub で公開", headline="自社に入れられる",
         narration="診断のKurage Security Checkと、書き換えを見張るKurage Security Watchは、GitHubで公開しています。本の付録の手順で、自社のサイトに入れられます。",
         reading="診断の、クラゲ、セキュリティチェックと、書き換えを見張る、クラゲ、セキュリティウォッチは、ギットハブで公開しています。本の付録の手順で、自社のサイトに入れられます。",
         telops=["【GitHub】で公開", "診断と【見張り】"]),
    dict(bg=H3, bg_start=4, kicker="情報漏えいから学ぶ情報セキュリティ", headline="直す仕組みを作る",
         narration="社内から指摘されても、外から代表に伝わっても、直す仕組みが無ければ防げません。続きは、エクスブリッジのブログで。",
         reading="社内から指摘されても、外から代表に伝わっても、直す仕組みが無ければ、防げません。続きは、エクスブリッジのブログで。",
         telops=["指摘を【直す仕組み】", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】GMOも国民民主党も、穴は事前に指摘されていた｜情報漏えいから学ぶ情報セキュリティ",
    "blog_url": BLOG,
    "summary": "GMOのお名前.com デスクトップクラウドの穴は、2024年4月にグループのセキュリティ会社から指摘されていたが生かされず、2026年8月20日に侵入され10月20日まで気づかなかった。国民民主党には当社が11月8日に党サポマイページの本人確認の弱さを玉木代表と伊藤たかえ議員に伝え、「党の担当者と共有します」と返事があったが、4回確かめ直しても変わらず、12月3日〜5日の攻撃で漏えいが起き12月9日に公表された（漏えいした総合受付フォームは当社は調べていない）。診断の Kurage Security Check と見張りの Kurage Security Watch は GitHub で公開している。電子書籍『GMOと国民民主党の情報漏えいから学ぶ情報セキュリティ』を1分で紹介するショート。",
    "keywords": ["情報漏えい", "情報漏洩", "GMO", "国民民主党", "情報セキュリティ", "脆弱性診断", "改ざん検知", "Kurage Security Check", "Kurage Security Watch", "GitHub", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
