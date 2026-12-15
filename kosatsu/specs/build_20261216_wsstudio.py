#!/usr/bin/env python3
"""2026-12-16 vibeblog「Google Workspace Studio のメール自動処理と AI駆動メールを比べる」の驚きショート。
1・6場面目は H3（光の封筒がガラスのドームの中で仕分けられる左と、光のクラゲが封筒を業務の棚へ運び、人の手の前で待つ右）、
2〜5場面目は記事の「MCP ではない」の節・Kurage AI Mail のデモの看板・合言葉の記事の節・Mind の『AI駆動メールの始め方』。
中身は記事（Google の公式の案内で確かめた範囲）と README で確かめたこと（価格は入れない）。画面は kaimail-sales/kosatsu/caps_wsstudio.py・crop_wsstudio.py。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261216_wsstudio.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-16-wsstudio"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-wsstudio-8s.mp4"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きのメール自動化", headline="Gmail自動処理は最強？",
         narration="グーグルのワークスペース・スタジオなら、届いたメールをジェミニが読んで、仕分けも下書きも自動。最強という声もあります。でも、業務システムとのつなぎ方を調べると、違いが見えてきました。",
         reading="グーグルの、ワークスペース・スタジオなら、届いたメールを、ジェミニが読んで、仕分けも、下書きも自動。最強という声もあります。でも、業務システムとのつなぎ方を調べると、違いが見えてきました。",
         telops=["メールを【Geminiが読む】", "業務システムとの【つなぎ方】は？"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[], kicker="1 つなぎ方の違い", headline="MCPではつながない",
         narration="スタジオが外のシステムとつながるのは、用意された8つの連携と、ウェブフックと、アップス・スクリプトで作る処理です。公式の案内に、MCPの言葉は出てきません。",
         reading="スタジオが、外のシステムとつながるのは、用意された、やっつの連携と、ウェブフックと、アップス・スクリプトで作る処理です。公式の案内に、エムシーピーの言葉は、出てきません。",
         telops=["連携は【8つ】と【Webhook】", "【MCP】は出てこない"]),
    dict(bg=f"{A}/s_board.jpg", bg_marks=[], kicker="2 自社のメールのまま", headline="メールは看板で回す",
         narration="当社のクラゲ・エーアイ・メールは、自社のメールサーバーのまま。届いたメールを、要対応、相手待ち、完了の看板に並べ、AIがMCPで、受信箱と業務システムの両方を触ります。",
         reading="当社の、クラゲ・エーアイ・メールは、自社のメールサーバーのまま。届いたメールを、要対応、相手待ち、完了の看板に並べ、エーアイが、エムシーピーで、受信箱と業務システムの両方を触ります。",
         telops=["自社の【メールサーバー】のまま", "AIが【MCP】で業務システムも"]),
    dict(bg=f"{A}/s_aikotoba.jpg", bg_marks=[], kicker="3 送る前に人が読む", headline="1字違えば送らない",
         narration="AIがメールを送るときは、下書きの全文と、確認の合言葉が出ます。人が読んで送ってと言い、同じ内容に合言葉を付けたときだけ送られます。1字でも変わると送られません。",
         reading="エーアイがメールを送るときは、下書きの全文と、確認の合言葉が出ます。人が読んで、送ってと言い、同じ内容に合言葉を付けたときだけ送られます。いちじでも変わると、送られません。",
         telops=["下書きと【確認の合言葉】", "1字でも違えば【送らない】"]),
    dict(bg=f"{A}/s_book.jpg", bg_marks=[], kicker="4 1冊にまとめました", headline="AI駆動メールの始め方",
         narration="メールで来た仕事を、会社の手順書どおりにAIと進める考え方と入れ方を、1冊の本にしました。",
         reading="メールで来た仕事を、会社の手順書どおりに、エーアイと進める考え方と、入れ方を、いっさつの本にしました。",
         telops=["メールの仕事を【手順書どおり】に", "AIに読ませて【一緒に導入】"]),
    dict(bg=H3, bg_start=4, kicker="どちらが最強？", headline="メールの置き場所で選ぶ",
         narration="どちらが最強かより、メールと業務システムがどこにあるかで選ぶもの。続きは、エクスブリッジのブログで。",
         reading="どちらが最強かより、メールと、業務システムが、どこにあるかで選ぶもの。続きは、エクスブリッジのブログで。",
         telops=["【メールと業務システム】がどこにあるか", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】Gmailの自動処理はMCPでつながない｜Workspace StudioとAI駆動メール",
    "blog_url": "https://exbridge.jp/vibeblog/2026-12-16-google-workspace-studio-mail-jidou-shori-hikaku.html",
    "summary": "Google Workspace Studio（旧 Flows）は、届いたメールを Gemini が読んで仕分けや下書きまで自動で進める。ただし外の業務システムとは、用意された8つの連携・Webhook・Apps Script でつなぎ、MCP ではつながない。自社のメールサーバーのまま AI が MCP で受信箱と業務システムを触り、送る前に必ず人が全文を読む Kurage AI Mail と比べる1分のショート。",
    "keywords": ["Workspace Studio", "Workspace Flows", "Gmail 自動化", "MCP", "AI駆動メール", "Kurage AI Mail", "電子書籍"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
