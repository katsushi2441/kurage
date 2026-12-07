#!/usr/bin/env python3
"""2026-12-07 の Kurage AI Mail の「AI に頼む」（スマホ・声）の記事の紹介ショートの指定を作る。
場面の画像は、本番の画面を架空の例で撮ったもの（kaimail-sales/blog_20261207_chat/make_caps.py）。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261207_kaimail_chat.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
slug = "2026-12-07-kaimail-chat"
# 主題は「スマホから、声で、Claude Code にメールの仕事を頼む」。メーラーの中の画面・声で話す・はい/いいえ・自社のマシン
scenes = [
 ("h3", "スマホから声で", "AIに頼む", "AIに仕事を頼むのに、パソコンの前へ戻っていませんか。Kurage AI Mailは、スマホから、声で頼めます。",
  "エーアイに、仕事を頼むのに、パソコンの前へ、戻っていませんか。クラゲ、エーアイメールは、スマホから、声で、頼めます。", ["【パソコンの前】に戻っていませんか", "【スマホから声で】頼めます"]),
 ("p1", "メールと同じ画面", "メールが付いている", "メールを開いたまま、AIに頼む、を押すだけ。そのメールが付いた状態で、頼む画面が開きます。",
  "メールを、開いたまま、エーアイに頼む、を、押すだけ。そのメールが、付いた状態で、頼む画面が、開きます。", ["メールを開いて【AIに頼む】", "【そのメールが付いて】開く"], [[24, 576, 1012, 112]]),
 ("p2", "声で話す", "聞いています", "声で話す、を押すと、聞き始めます。言い終わると、そのままAIに送ります。キーボードは要りません。",
  "声で話す、を、押すと、聞き始めます。言い終わると、そのまま、エーアイに、送ります。キーボードは、要りません。", ["【声で話す】を押すだけ", "【言い終わると送る】"], [[24, 622, 1012, 66]]),
 ("p3", "会社のマシンで動く", "Claude Code", "動くのは、会社のマシンのClaude Codeです。いつもと同じ手順書を引いて、仕事を進めます。",
  "動くのは、会社のマシンの、クロードコードです。いつもと同じ、手順書を引いて、仕事を、進めます。", ["会社の【Claude Code】が動く", "いつもと同じ【手順書】で"], [[20, 378, 560, 150]]),
 ("p4", "勝手に送らない", "下書きで止まる", "返事は、声で読み上げます。お客様へのメールは、下書きを見せて、止まります。",
  "返事は、声で、読み上げます。お客様への、メールは、下書きを見せて、止まります。", ["返事は【声で読み上げ】", "【下書きを見せて止まる】"], [[20, 590, 1000, 64]]),
 ("p5", "確認も声で", "はい・いいえ", "道具を使う前には、使ってよいですか、と聞きます。声で、はい、いいえ、と答えるだけです。",
  "道具を、使う前には、使ってよいですか、と、聞きます。声で、はい、いいえ、と、答えるだけです。", ["【使ってよいですか】と聞く", "声で【はい・いいえ】"], [[48, 404, 840, 96]]),
 ("p5", "Kurageの考察", "手が離せなくても", "手が離せなくても、メールの仕事が進みます。続きはエクスブリッジのブログで。",
  "手が、離せなくても、メールの仕事が、進みます。続きは、エクスブリッジのブログで。", ["【手が離せなくても】仕事が進む", "続きは【エクスブリッジのブログ】で"], [[24, 618, 1012, 72]]),
]
out = []
for s in scenes:
    d = {"bg": "kpvgen/outputs/h3_queue/h3-kosatsu-kaimail-chat-8s.mp4", "bg_start": 0} if s[0] == "h3" else {"bg": f"kurage/kosatsu/assets/{slug}/{s[0]}.png", "bg_marks": s[6]}
    d.update({"kicker": s[1], "headline": s[2], "narration": s[3], "reading": s[4], "telops": s[5]}); out.append(d)
p = HERE / f"{slug}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": slug, "title": "【驚き】Claude Code をスマホから音声入力で｜メールの仕事を声で頼める Kurage AI Mail",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-07-claude-code-smartphone-onsei-kurage-ai-mail.html",
     "summary": "Kurage AI Mail に「AI に頼む」の画面を足しました。メールを開いたまま、そのメールを付けて Claude Code に頼めます。スマホでも使え、声で頼んで、返事を声で聞けます。道具を使う前の確認にも、声で「はい」「いいえ」と答えられます。1分で紹介します。",
     "keywords": ["Claude Code スマホ", "Claude Code 音声入力", "音声入力 AI", "Claude Code リモート", "AIエージェント メール", "Roundcube", "Kurage AI Mail"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": out}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(out))
