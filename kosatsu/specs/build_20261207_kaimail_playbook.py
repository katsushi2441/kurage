#!/usr/bin/env python3
"""2026-12-07 の Kurage AI Mail の手順書の記事の紹介ショートの指定を作る。場面の画像は公開デモから撮ったもの（shot_kaimail_playbook.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261207_kaimail_playbook.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
slug = "2026-12-07-kaimail-playbook"
# 主題は「AI への指示を手順書にする」。メールの URL や短い指示だけで、やること・確かめること・止まるところが決まる
scenes = [
 ("h3", "AIへの指示は", "手順書に", "AIに、毎回同じ説明をしていませんか。Kurage AI Mailに、AIのための手順書を作りました。",
  "エーアイに、毎回、同じ説明を、していませんか。クラゲ、エーアイメールに、エーアイのための、手順書を、作りました。", ["AIに【毎回同じ説明】を？", "【AIの手順書】を作りました"]),
 ("p1", "頼み方はひとこと", "出荷連絡して", "メールのURLを渡すだけ。または、出荷連絡して、と言うだけ。どの手順書を使うかが、決まります。",
  "メールの、ユーアールエルを、渡すだけ。または、出荷連絡して、と、言うだけ。どの手順書を、使うかが、決まります。", ["【メールのURL】を渡すだけ", "「【出荷連絡して】」と言うだけ"], [[20, 345, 500, 210]]),
 ("p2", "やることの横に", "確かめること", "手順書には、やることと、確かめることを、1行ずつ書きます。AIは、何を見て確かめたかを残します。",
  "手順書には、やることと、確かめることを、一行ずつ、書きます。エーアイは、何を見て、確かめたかを、残します。", ["やることと【確かめること】", "【何を見て確かめたか】を残す"], [[36, 84, 990, 195]]),
 ("p3", "止まるところ", "勝手に進まない", "お客様へのメールは、下書きを見せて止まる。止まるところも、手順書に書いておけます。",
  "お客様への、メールは、下書きを見せて、止まる。止まるところも、手順書に、書いておけます。", ["下書きを見せて【止まる】", "【止まるところ】も手順書に"], [[34, 180, 992, 196]]),
 ("p4", "AIが選んで示す", "この手順書で進めます", "頼むと、AIは手順書を選んで、この手順書で進めます、と示します。そして下書きで、止まります。",
  "頼むと、エーアイは、手順書を選んで、この手順書で、進めます、と、示します。そして、下書きで、止まります。", ["「【この手順書で進めます】」", "【下書きで止まる】"], [[56, 62, 940, 90]]),
 ("p5", "どこまで済んだか", "カードに出る", "どこまで済んだかは、メールのカードに出ます。まだ5行、のように、残りがひと目で分かります。",
  "どこまで、済んだかは、メールのカードに、出ます。まだ、五行、のように、残りが、ひとめで、分かります。", ["【どこまで済んだか】がカードに", "「【まだ5行】」と残りが出る"], [[80, 224, 908, 56]]),
 ("p6", "Kurageの考察", "AIの仕事が見える", "AIに任せた仕事が、1行ずつ見えるようになります。続きはエクスブリッジのブログで。",
  "エーアイに、任せた仕事が、一行ずつ、見えるように、なります。続きは、エクスブリッジのブログで。", ["任せた仕事が【1行ずつ見える】", "続きは【エクスブリッジのブログ】で"], [[30, 160, 1000, 116]]),
]
out = []
for s in scenes:
    d = {"bg": "kpvgen/outputs/h3_queue/h3-kosatsu-kaimail-playbook-8s.mp4", "bg_start": 0} if s[0] == "h3" else {"bg": f"kurage/kosatsu/assets/{slug}/{s[0]}.png", "bg_marks": s[6]}
    d.update({"kicker": s[1], "headline": s[2], "narration": s[3], "reading": s[4], "telops": s[5]}); out.append(d)
p = HERE / f"{slug}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": slug, "title": "【驚き】AIへの指示を手順書に｜メールのURLだけでAIの仕事が決まる Kurage AI Mail",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-07-ai-tejunsho-mail-kurage-ai-mail.html",
     "summary": "Kurage AI Mail に、AI のための手順書を足しました。メールの URL や「出荷連絡して」のひとことで、AI がやること・確かめること・止まるところが決まります。AI は手順書を選んで示してから進め、どこまで済んだかはメールのカードに出ます。1分で紹介します。",
     "keywords": ["AI 手順書", "業務マニュアル AI", "AIエージェント メール", "メール対応 AI", "MCPサーバー", "Claude Skills", "Kurage AI Mail"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": out}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(out))
