#!/usr/bin/env python3
"""2026-12-08 の比較記事（DragApp と Kurage AI Mail の違い）の紹介ショートの指定を作る。記事を手順書中心に書き直したので、場面も手順書中心（12/8 夕）。場面の画像は shot_sections.py で撮ったもの。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261208.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
BGM = "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3"
M = [[14, 82, 1032, 270]]
def spec(slug, title, url, summary, kw, h3, scenes):
    out = []
    for i, s in enumerate(scenes):
        d = {"bg": f"kpvgen/outputs/h3_queue/{h3}", "bg_start": 0} if s[0] == "h3" else {"bg": f"kurage/kosatsu/assets/{slug}/{s[0]}.png", "bg_marks": s[6] if len(s) > 6 else M}
        d.update(kicker=s[1], headline=s[2], narration=s[3], reading=s[4], telops=s[5]); out.append(d)
    p = HERE / f"{slug}.json"
    old = json.loads(p.read_text()) if p.exists() else {}
    j = {"slug": slug, "title": title, "blog_url": url, "summary": summary, "keywords": kw, "bgm": BGM, "bgm_volume": 0.17, "scenes": out}
    if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(out))

spec("2026-12-08-dragapp-hikaku", "【解説】メール共有システム比較｜DragApp にない「手順書」",
 "https://exbridge.jp/vibeblog/2026-12-08-mail-kyoyu-system-hikaku-dragapp-kurage-ai-mail.html",
 "メールを看板で管理し、AI が操作できるメール共有システムを比べました。一番の違いは手順書です。Kurage AI Mail は、業務の流れと止まるところを手順書に書いておくと、AI が先にそれを引いて、1行ずつ記録しながら進めます。DragApp にはチェックリストや AI への指示はありますが、この形のものはありません。違いを1分で紹介します。",
 ["メール共有システム", "メール共有システム 比較", "DragApp", "Kurage AI Mail", "AI 手順書", "MCPサーバー", "Webメーラー"], "h3-kosatsu-mail-kanban-office-8s.mp4", [
 ("h3", "どこが違う？", "メール共有システム", "メールを看板で管理して、AIが操作する。よく似た2つのメール共有システムを比べたら、一番の違いは、手順書でした。",
  "メールを、看板で管理して、エーアイが、操作する。よく似た、ふたつの、メール共有システムを、比べたら、一番の違いは、手順書でした。", ["【メール共有システム】を比較", "一番の違いは【手順書】"]),
 ("s1", "比べた2つ", "同じところ", "海外のドラッグアップと、当社のクラゲ エーアイ メール。どちらも、メールを看板に並べて、AIが操作できます。",
  "海外の、ドラッグアップと、当社の、クラゲ、エーアイ、メール。どちらも、メールを、看板に並べて、エーアイが、操作できます。", ["【DragApp】と【Kurage AI Mail】", "どちらも【看板】と【AI】"]),
 ("s2", "一番の違い", "手順書", "クラゲ エーアイ メールには、手順書があります。注文が来たら何を確かめ、どこで止まるか。会社のやり方を書いておくと、AIが先にそれを読みます。",
  "クラゲ、エーアイ、メールには、手順書が、あります。注文が来たら、何を確かめ、どこで止まるか。会社のやり方を、書いておくと、エーアイが、先に、それを読みます。", ["Kurage には【手順書】", "AIが【先に読む】"]),
 ("s3", "DragApp では", "チェックリスト", "ドラッグアップにも、チェックリストはあります。ただ、チェックを付けるのは人で、AIが手順を読んで進める形ではありません。",
  "ドラッグアップにも、チェックリストは、あります。ただ、チェックを付けるのは、人で、エーアイが、手順を読んで、進める形では、ありません。", ["DragApp は【チェックリスト】", "チェックするのは【人】"]),
 ("s4", "なぜ大きいか", "順番と止まる場所", "受発注は、1通の返信では終わりません。大事なのは、順番と、止まる場所です。AIがやったことは、1行ずつ記録に残ります。",
  "受発注は、いっつうの返信では、終わりません。大事なのは、順番と、止まる場所です。エーアイが、やったことは、いちぎょうずつ、記録に残ります。", ["大事なのは【順番】と【止まる場所】", "やったことが【1行ずつ残る】"]),
 ("s5", "そのほかの違い", "メールと置き場所", "ドラッグアップは、Gメールの中で動くクラウド型。クラゲ エーアイ メールは、自社のサーバーに置き、レンタルサーバーのメールでも使えます。",
  "ドラッグアップは、ジーメールの中で動く、クラウド型。クラゲ、エーアイ、メールは、自社のサーバーに置き、レンタルサーバーのメールでも、使えます。", ["DragApp は【Gmail・クラウド】", "Kurage は【自社サーバー】"]),
 ("s6", "Kurageの解説", "どちらが合うか", "問い合わせにチームで答えるならドラッグアップ。会社のやり方どおりにAIに進めさせるなら、クラゲ エーアイ メール。続きはエクスブリッジのブログで。",
  "問い合わせに、チームで答えるなら、ドラッグアップ。会社の、やり方どおりに、エーアイに、進めさせるなら、クラゲ、エーアイ、メール。続きは、エクスブリッジのブログで。", ["チームで返信なら【DragApp】", "会社のやり方どおりなら【Kurage AI Mail】"]),
])
