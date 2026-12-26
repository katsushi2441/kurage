#!/usr/bin/env python3
"""2026-12-27 Copilot の記事3本（研修・活用事例・Copilot Studio）のショート動画の spec を3つ書く。
中身は記事に書いたことだけ。価格は言わない。題名に「驚き」を入れない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261227_copilot.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = "https://exbridge.jp/vibeblog/2026-12-27-copilot-"
BGM = "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3"


def A(tag, name):
    return f"kurage/kosatsu/assets/2026-12-27-copilot-{tag}/{name}.jpg"


def H3(tag):
    return f"kpvgen/outputs/h3_queue/h3-kosatsu-copilot-{tag}-8s.mp4"


SHORTS = {
 "kenshu": dict(
  title="Copilot 研修で社員に何を教えるか｜配っただけでは使われない",
  blog_url=V + "kenshu-shain-ni-oshieru-koto.html",
  summary="Microsoft 365 Copilot の社員研修を任されたら、何から教えるか。配っただけでは使われない、新機能の紹介より部署ごとに1つの業務、苦手な作業を先に教える、研修の前に共有の権限を見直す。公開された日本の会社の事例と Microsoft の資料から、研修の組み立て方を1分ほどで話すショート。",
  keywords=["Copilot 研修", "Microsoft 365 Copilot", "社員研修", "生成AI 研修", "Copilot 定着", "情シス"],
  scenes=[
   dict(bg=H3("kenshu"), bg_start=0, kicker="Copilot 研修", headline="何から教える？",
        narration="Copilot を会社に入れたあと、社員の研修を任されたら、何から教えればよいのでしょう。",
        reading="コパイロットを会社に入れたあと、社員の研修を任されたら、何から教えればよいのでしょう。",
        telops=["【Copilot】の社員研修", "何から【教える】？"]),
   dict(bg=A("kenshu", "s_kubaru"), bg_marks=[], kicker="1 配るだけでは", headline="使われない",
        narration="ある会社は、7,000人に配り、動画も相談会も用意して、2か月の利用率は58%でした。配っただけでは、使われるようになりません。",
        reading="ある会社は、ななせんにんに配り、動画も相談会も用意して、にかげつの利用率は、ごじゅうはちパーセントでした。配っただけでは、使われるようになりません。",
        telops=["【配っただけ】では止まる", "利用率は【58%】"]),
   dict(bg=A("kenshu", "s_busho"), bg_marks=[], kicker="2 教える順番", headline="部署ごとに1つ",
        narration="全員に機能を順に見せるより、部署ごとに、まずこの業務、と1つ決めて、実際にやってみせるほうが残ります。",
        reading="全員に機能を順に見せるより、部署ごとに、まずこの業務、とひとつ決めて、実際にやってみせるほうが残ります。",
        telops=["機能の紹介より【1つの業務】", "【やってみせる】"]),
   dict(bg=A("kenshu", "s_nigate"), bg_marks=[], kicker="3 先に言っておく", headline="苦手を先に",
        narration="Excel の分析や資料の仕上がりは、期待どおりにならないことがあります。最初の1回が空振りすると、戻ってこないので、苦手は先に伝えます。",
        reading="エクセルの分析や、資料の仕上がりは、期待どおりにならないことがあります。最初のいっかいが空振りすると、戻ってこないので、苦手は先に伝えます。",
        telops=["最初の1回の【空振り】", "苦手は【先に伝える】"]),
   dict(bg=A("kenshu", "s_kengen"), bg_marks=[], kicker="4 研修の前に", headline="権限を見直す",
        narration="Copilot は、その人が見られる社内の資料を答えに使います。研修の前に、共有の権限を見直しておきます。",
        reading="コパイロットは、その人が見られる社内の資料を答えに使います。研修の前に、共有の権限を見直しておきます。",
        telops=["【過剰共有】に注意", "研修の前に【権限を見直す】"]),
   dict(bg=H3("kenshu"), bg_start=4, kicker="まとめ", headline="効く業務を広げる",
        narration="効果は1つの業務で測り、効いた業務を広げます。続きは、エクスブリッジのブログで。",
        reading="効果はひとつの業務で測り、効いた業務を広げます。続きは、エクスブリッジのブログで。",
        telops=["効果は【1つの業務】で測る", "続きは【エクスブリッジのブログ】で"]),
  ]),
 "katsuyou": dict(
  title="Copilot はどこで効くか｜Excel・Teams・Outlook・PowerPoint の活用事例",
  blog_url=V + "katsuyou-jirei-excel-teams-outlook.html",
  summary="Microsoft 365 Copilot の活用事例を、公的機関の試験と日本の声からアプリごとに1分ほどで話すショート。いちばん使われているのは Teams の会議の要約。会議の要約はマイクの音で変わる。Excel の分析は検算が要る。PowerPoint は章立てのたたき台に。",
  keywords=["Copilot 活用", "Copilot 活用事例", "Microsoft 365 Copilot", "Excel", "Teams", "Outlook", "PowerPoint"],
  scenes=[
   dict(bg=H3("katsuyou"), bg_start=0, kicker="Copilot 活用事例", headline="どこで効く？",
        narration="Copilot は、Excel、Teams、Outlook、PowerPoint の、どこでいちばん効いているのでしょう。",
        reading="コパイロットは、エクセル、チームズ、アウトルック、パワーポイントの、どこでいちばん効いているのでしょう。",
        telops=["【Copilot】の活用事例", "どのアプリで【効く】？"]),
   dict(bg=A("katsuyou", "s_teams_top"), bg_marks=[], kicker="1 全体の傾向", headline="一番はTeams",
        narration="イギリス政府の、約2万人の試験では、いちばん使われたのは Teams でした。Excel と PowerPoint は、最高でも2割台です。",
        reading="イギリス政府の、やくにまんにんの試験では、いちばん使われたのは、チームズでした。エクセルとパワーポイントは、最高でも、にわりだいです。",
        telops=["いちばんは【Teams】", "Excel・PowerPoint は【2割台】"]),
   dict(bg=A("katsuyou", "s_teams"), bg_marks=[], kicker="2 会議の要約", headline="マイクしだい",
        narration="会議の要約は、文字起こしから作られます。マイクの音が悪い、発言が重なる会議では、要約も悪くなります。",
        reading="会議の要約は、文字起こしから作られます。マイクの音が悪い、発言が重なる会議では、要約も悪くなります。",
        telops=["要約は【文字起こし】から", "【マイクの音】で変わる"]),
   dict(bg=A("katsuyou", "s_excel"), bg_marks=[], kicker="3 Excel", headline="分析は検算する",
        narration="Excel の分析は、結合したセルの多い実務のファイルでは、誤りが出ることがあります。確かめてから使います。",
        reading="エクセルの分析は、結合したセルの多い、実務のファイルでは、誤りが出ることがあります。確かめてから使います。",
        telops=["【結合セル】に弱い", "数式は【検算】してから"]),
   dict(bg=A("katsuyou", "s_ppt"), bg_marks=[], kicker="4 PowerPoint", headline="資料はたたき台",
        narration="PowerPoint の資料は、そのまま使える出来にはなりにくいので、章立てのたたき台として使います。",
        reading="パワーポイントの資料は、そのまま使える出来にはなりにくいので、章立てのたたき台として使います。",
        telops=["そのままは【使いにくい】", "【章立て】のたたき台に"]),
   dict(bg=H3("katsuyou"), bg_start=4, kicker="まとめ", headline="会議とメールから",
        narration="活用の入口は、会議、メール、社内の文書探しです。続きは、エクスブリッジのブログで。",
        reading="活用の入口は、会議、メール、社内の文書探しです。続きは、エクスブリッジのブログで。",
        telops=["入口は【会議・メール・文書探し】", "続きは【エクスブリッジのブログ】で"]),
  ]),
 "studio": dict(
  title="Copilot Studio で業務はどこまで自動化できるか｜エージェントはデータに届かないと動けない",
  blog_url=V + "studio-agent-doko-made-jidouka.html",
  summary="Copilot Studio と Copilot のエージェントで業務を自動化する前に確かめることを1分ほどで話すショート。エージェントは4種類。使用量の課金は広がっているので上限を先に決める。Microsoft 365 の外のデータには MCP の窓口が要る。止まりやすいのは、手順・データ・承認が決まっていないとき。",
  keywords=["Copilot Studio", "Copilot エージェント", "Microsoft 365 Copilot", "MCP", "AIエージェント", "業務自動化"],
  scenes=[
   dict(bg=H3("studio"), bg_start=0, kicker="Copilot Studio", headline="どこまで自動化？",
        narration="Copilot Studio でエージェントを作れば、業務はどこまで自動化できるのでしょう。",
        reading="コパイロット スタジオで、エージェントを作れば、業務はどこまで自動化できるのでしょう。",
        telops=["【Copilot Studio】で", "業務を【自動化】できる？"]),
   dict(bg=A("studio", "s_shurui"), bg_marks=[], kicker="1 エージェント", headline="4種類ある",
        narration="Copilot のエージェントは、出来合い、自分で作る、動き続ける、管理する、の4つに分けると分かりやすくなります。",
        reading="コパイロットのエージェントは、できあい、自分で作る、動き続ける、管理する、の、よっつに分けると分かりやすくなります。",
        telops=["エージェントは【4種類】", "作るのは【Copilot Studio】"]),
   dict(bg=A("studio", "s_jougen"), bg_marks=[], kicker="2 使った分の課金", headline="上限を先に",
        narration="高度な AI は、使った量で課金される範囲が広がっています。試す前に、支出の上限を決めておきます。",
        reading="高度なエーアイは、使った量で課金される範囲が広がっています。試す前に、支出の上限を決めておきます。",
        telops=["【使用量】の課金が広がる", "【支出の上限】を先に"]),
   dict(bg=A("studio", "s_mcp"), bg_marks=[], kicker="3 データに届くか", headline="窓口が要る",
        narration="基幹システムや Excel の台帳は、Microsoft 365 の外にあります。エージェントが届くには、MCP の窓口が要ります。",
        reading="基幹システムや、エクセルの台帳は、マイクロソフト さんろくごの外にあります。エージェントが届くには、エムシーピーの窓口が要ります。",
        telops=["データは【Microsoft 365 の外】", "【MCP の窓口】が要る"]),
   dict(bg=A("studio", "s_tomaru"), bg_marks=[], kicker="4 止まる理由", headline="手順・データ・承認",
        narration="手順が決まっていない、データがばらばら、誰が承認するか決まっていない。この3つで、エージェントは止まります。",
        reading="手順が決まっていない、データがばらばら、だれが承認するか決まっていない。このみっつで、エージェントは止まります。",
        telops=["【手順】と【データ】", "【承認】の形を決める"]),
   dict(bg=H3("studio"), bg_start=4, kicker="まとめ", headline="AIは下書きまで",
        narration="AI は下書きまで、送る、変えるは、人が承認してから。続きは、エクスブリッジのブログで。",
        reading="エーアイは下書きまで、送る、変えるは、人が承認してから。続きは、エクスブリッジのブログで。",
        telops=["AI は【下書き】まで", "続きは【エクスブリッジのブログ】で"]),
  ]),
}
for tag, s in SHORTS.items():
    slug = f"2026-12-27-copilot-{tag}"
    p = HERE / f"{slug}.json"
    old = json.loads(p.read_text()) if p.exists() else {}
    j = {"slug": slug, "title": s["title"], "blog_url": s["blog_url"], "summary": s["summary"], "keywords": s["keywords"],
         "bgm": BGM, "bgm_volume": 0.12, "scenes": s["scenes"]}
    if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(s["scenes"]))
