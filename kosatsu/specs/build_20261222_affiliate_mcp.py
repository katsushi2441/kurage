#!/usr/bin/env python3
"""2026-12-22 「アフィリエイトをAIで自動化する」の驚きショート（記事: vibeblog の affiliate-jidouka-ai-mcp-kappstore-toritsugi）。
1・6場面目は H3（夜の仕事場で、だれも座っていない机のノートパソコンが動き続ける。文字は写さない）、2〜5場面目は記事と MCP の案内ページの画面。
切り出しは assets/2026-12-22-affiliate-mcp/README.txt のとおり。価格は書かない。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_affiliate_mcp.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-affiliate-mcp"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-affiliate-mcp-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-affiliate-jidouka-ai-mcp-kappstore-toritsugi.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="紹介をAIに任せる",
         narration="商品の紹介も、成約の確認も、AIに任せられるようになりました。業務システムの店に、AIがつなぐ窓口を作ったんです。",
         reading="商品の紹介も、成約の確認も、エーアイに任せられるようになりました。業務システムの店に、エーアイがつなぐ窓口を、作ったんです。",
         telops=["紹介を【AIに任せる】", "【AIがつなぐ窓口】を作った"]),
    dict(bg=f"{A}/s_link.jpg", bg_marks=[[10, 172, 1080, 50]], kicker="1 リンク1本から", headline="紹介元を30日覚える",
         narration="取次の基本は、リンク1本です。踏んだブラウザに紹介元を30日覚えて、その間のご注文を、ご紹介として記録します。",
         reading="取次の基本は、リンク一本です。踏んだブラウザに、紹介元を三十日覚えて、その間のご注文を、ご紹介として記録します。",
         telops=["基本は【リンク1本】", "紹介元を【30日】覚える"]),
    dict(bg=f"{A}/s_mcp.jpg", bg_marks=[[38, 325, 280, 30]], kicker="2 AIがつなぐ", headline="窓口はURL1つ",
         narration="そこへ、AIがつなぐ窓口を足しました。つなぐ先はURL1つ。売れるたびに変わる価格も、AIが自分で読み直します。",
         reading="そこへ、エーアイがつなぐ窓口を、足しました。つなぐ先は、ユーアールエルひとつ。売れるたびに変わる価格も、エーアイが自分で、読み直します。",
         telops=["つなぐ先は【URL1つ】", "価格は【AIが読み直す】"]),
    dict(bg=f"{A}/s_tools.jpg", bg_marks=[[10, 318, 1080, 44]], kicker="3 道具は6つ", headline="成約もAIが読む",
         narration="AIに渡した道具は6つ。商品を読み、紹介リンクを作り、自分の紹介で入った注文と販売手数料まで確かめられます。",
         reading="エーアイに渡した道具は、むっつ。商品を読み、紹介リンクを作り、自分の紹介で入った注文と、販売手数料まで、確かめられます。",
         telops=["【紹介リンク】を作る", "【成約と手数料】を読む"]),
    dict(bg=f"{A}/s_free.jpg", bg_marks=[], kicker="お知らせ", headline="フリーランス募集",
         narration="あわせて、店のシステムのカスタマイズを、一緒に受けてくださるフリーランスの方も募集しています。",
         reading="あわせて、店のシステムのカスタマイズを、一緒に受けてくださる、フリーランスの方も、募集しています。",
         telops=["【カスタマイズ案件】を一緒に", "【フリーランス】の方を募集"]),
    dict(bg=H3, bg_start=4, kicker="アフィリエイト自動化", headline="人にもAIにも入口を",
         narration="売る人にも、直す人にも、入口を開けておきたい。続きは、エクスブリッジのブログで。",
         reading="売る人にも、直す人にも、入口を開けておきたい。続きは、エクスブリッジのブログで。",
         telops=["【人にもAIにも】入口を", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】アフィリエイトの紹介リンクも成約の確認も、AIに任せられる？｜取次の窓口をMCPで作った",
    "blog_url": BLOG,
    "summary": "業務システムを売る Kurage App Store に、取次店の AI がつなぐ窓口（MCP）を作った。取次の基本は agent= を付けたリンク1本で、踏んだブラウザに紹介元を30日覚える。そこへ AI がつなぐ窓口を足し、AI が商品と今の価格を読み、紹介リンクを作り、自分の紹介で入った注文と販売手数料まで確かめられるようにした。あわせて、店のシステムのカスタマイズ案件を一緒に受けてくださるフリーランスの方も募集している、ということを1分で紹介するショート。",
    "keywords": ["アフィリエイト 自動化", "アフィリエイト AI", "MCP", "紹介リンク", "販売代理店 募集", "フリーランス 募集"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
