#!/usr/bin/env python3
"""2026-12-22 手書き文字のデータ化（OCR と AI の読み取りの違い）の驚きショート。
記事: vibeblog「手書き文字のデータ化｜手書きの書類をデータにする方法と、OCR と AI の読み取りの違い」。
数字は Kurage OCR Work の見本での実測（2026-10・kappstore の製品ページと kocrwork/README.md の表）。見本の手書きは手書き風フォントだと必ず言う。価格は出さない。
1・6場面目は H3（明るい事務所で手書きの書類を持ち上げ、ノートPCの表に文字が流れ込む）、2〜5場面目は記事と Kurage OCR Work のデモの画面。
画像は kocrwork-sales/kosatsu/caps_tegakiocr.py → crop_tegakiocr.py。H3 のプロンプトは同じフォルダの h3_tegakiocr_prompt.txt。
  /usr/bin/python3 kurage/kosatsu/specs/build_20261222_tegakiocr.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "2026-12-22-tegakiocr"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-tegakiocr-8s.mp4"
BLOG = "https://exbridge.jp/vibeblog/2026-12-22-tegaki-moji-data-ka-ocr-ai-chigai.html"

scenes = [
    dict(bg=H3, bg_start=0, kicker="見本での実測", headline="33%が9割超に",
         narration="手書きで記入したFAXの見本を、OCRと規則だけで読むと、項目の一致は33%でした。生成AIに画像をそのまま見せると、93から97%に上がりました。見本の手書きは、手書き風のフォントで作ったものです。",
         reading="手書きで記入したファックスの見本を、オーシーアールと規則だけで読むと、項目の一致は、さんじゅうさんパーセントでした。生成エーアイに画像をそのまま見せると、きゅうじゅうさんから、きゅうじゅうななパーセントに上がりました。見本の手書きは、手書き風のフォントで作ったものです。",
         telops=["OCRと規則だけで【33%】", "画像を見せると【93〜97%】"]),
    dict(bg=f"{A}/s_table.jpg", bg_marks=[[10, 133, 1080, 40], [10, 175, 1080, 40]],
         kicker="1 OCRとAIの違い", headline="字か、書類か",
         narration="OCRは、1字ずつの形を読みます。生成AIは、字の形に加えて、表の並びや前後のつながりも見て読むので、崩れた手書きに強くなります。",
         reading="オーシーアールは、いちじずつの形を読みます。生成エーアイは、字の形に加えて、表の並びや、前後のつながりも見て読むので、崩れた手書きに強くなります。",
         telops=["OCRは【1字ずつの形】", "AIは【書類の並び】も読む"]),
    dict(bg=f"{A}/s_umeru.jpg", bg_marks=[[10, 152, 560, 30]],
         kicker="2 AIの落とし穴", headline="読めない字を埋める",
         narration="その代わり、生成AIは、読めなかった字を、それらしい字で埋めることがあります。自然な答えが返ってくるので、間違いに気づきにくいのです。",
         reading="その代わり、生成エーアイは、読めなかった字を、それらしい字で埋めることがあります。自然な答えが返ってくるので、間違いに気づきにくいのです。",
         telops=["【それらしい字】で埋める", "間違いに【気づきにくい】"]),
    dict(bg=f"{A}/s_kakunin.jpg", bg_marks=[[28, 200, 730, 28], [28, 236, 1065, 28]],
         kicker="3 人が確かめる", headline="検算とマスタ照合",
         narration="だから、読み取ったものをそのまま登録せず、人が確かめてから登録します。合計の検算と、品番や取引先のマスタとの突き合わせで、読み違いを見つけます。",
         reading="だから、読み取ったものを、そのまま登録せず、人が確かめてから登録します。合計の検算と、品番や取引先の、マスタとの突き合わせで、読み違いを見つけます。",
         telops=["そのまま【登録しない】", "【合計の検算】と【マスタ照合】"]),
    dict(bg=f"{A}/s_demo.jpg", bg_marks=[[584, 270, 546, 60]],
         kicker="4 社外に出さない", headline="社内のサーバーで読む",
         narration="名前や住所が書かれた書類は、社内で読むこともできます。Kurage OCR Workは、OCRも生成AIも自社のサーバーで動かせて、読み方を画面で切り替えて比べられます。",
         reading="名前や住所が書かれた書類は、社内で読むこともできます。クラゲ・オーシーアール・ワークは、オーシーアールも生成エーアイも、自社のサーバーで動かせて、読み方を画面で切り替えて比べられます。",
         telops=["書類を【社外に出さない】", "読み方を【画面で切り替え】"]),
    dict(bg=H3, bg_start=4, kicker="手書き文字のデータ化", headline="自社の書類で試す",
         narration="精度は、書類の種類や字の癖で変わります。自社の書類を集めて、読み方を比べてから決めるのが近道です。続きは、エクスブリッジのブログで。",
         reading="精度は、書類の種類や、字の癖で変わります。自社の書類を集めて、読み方を比べてから決めるのが近道です。続きは、エクスブリッジのブログで。",
         telops=["精度は【自社の書類】で決まる", "続きは【エクスブリッジのブログ】で"]),
]

p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {
    "slug": SLUG,
    "title": "【驚き】手書きFAXの見本、AIに画像を見せたら一致9割超｜手書き文字のデータ化",
    "blog_url": BLOG,
    "summary": "手書きの文字をデータ化する方法には、手入力・入力代行・従来のOCR・AI-OCR・生成AIに画像を見せる読み方がある。OCRは1字ずつの形を読み、生成AIは書類の並びや前後のつながりも見て読む。Kurage OCR Work の見本（2026年10月・手書きは手書き風フォント）では、手書きで記入したFAXの項目の一致が OCR と規則だけで33%、生成AIに画像を見せると93〜97%だった。生成AIは読めない字をそれらしい字で埋めることがあるので、人が確かめてから登録し、合計の検算とマスタとの突き合わせで読み違いを見つける。個人情報が入る書類は、社内のサーバーで読むこともできる。",
    "keywords": ["手書き 文字 データ化", "手書きをデータ化", "手書き OCR", "AI-OCR", "生成AI", "Kurage OCR Work"],
    "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3",
    "bgm_volume": 0.17,
    "scenes": scenes,
}
if old.get("kurage_job_id"):
    j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print(p.name, len(scenes))
