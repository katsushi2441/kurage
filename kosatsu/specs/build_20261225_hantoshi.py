#!/usr/bin/env python3
"""2026-12-25 vibeblog「AIだけが働く会社になるまでの半年」の驚きショート。1・6場面目は H3（海辺のテラスのスマホ）、間は assets/2026-12-25-hantoshi/caps.py のカード。"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLUG = "2026-12-25-hantoshi"
A = f"kurage/kosatsu/assets/{SLUG}"
H3 = "kpvgen/outputs/h3_queue/h3-kosatsu-hantoshi-8s.mp4"
scenes = [
    dict(bg=H3, bg_start=0, kicker="驚きの事実", headline="20年分を半年で超えた",
         narration="20年以上続く会社で、これまで作ったものより、この半年に作ったものの方が多くなりました。働いたのは、経営者1人とAIだけです。",
         reading="にじゅうねん以上続く会社で、これまで作ったものより、この半年に作ったものの方が、多くなりました。働いたのは、経営者ひとりと、エーアイだけです。",
         telops=["2004年設立の【名古屋の会社】", "経営者1人と【AI】"]),
    dict(bg=f"{A}/s_keika.jpg", bg_marks=[], kicker="1 最初は失敗", headline="震えるほど感動した",
         narration="2025年は、AIに頼んでも満足なものが作れませんでした。2026年5月の連休、やっと思ったとおりに完成。しばらく震えるほど感動しました。",
         reading="にせんにじゅうごねんは、エーアイに頼んでも、満足なものが作れませんでした。にせんにじゅうろくねん、ごがつの連休、やっと、思ったとおりに完成。しばらく、ふるえるほど感動しました。",
         telops=["2025年は【うまくいかず】", "2026年5月【やっとできた】"]),
    dict(bg=f"{A}/s_gyoumu.jpg", bg_marks=[], kicker="2 自社を作り替えた", headline="会計も通販もAIで",
         narration="7月から、会計、販売管理、勤怠管理をAIで開発。11月には、15年ほど売上の中心だったネット通販のシステムも作り直しました。",
         reading="しちがつから、会計、販売管理、勤怠管理を、エーアイで開発。じゅういちがつには、じゅうごねんほど売上の中心だった、ネット通販のシステムも、作り直しました。",
         telops=["手を動かすのは【AI】", "決めるのは【人】"]),
    dict(bg=f"{A}/s_kazu.jpg", bg_marks=[], kicker="3 半年の成果", headline="システム200以上",
         narration="開発した業務システムは200以上。販売中の製品は150以上。電子書籍は120冊以上になりました。",
         reading="開発した業務システムは、にひゃく以上。販売中の製品は、ひゃくごじゅう以上。電子書籍は、ひゃくにじゅっさつ以上に、なりました。",
         telops=["10人以上の【エンジニア】がいた頃より", "多くのものを【1人とAI】で"]),
    dict(bg=f"{A}/s_fax.jpg", bg_marks=[], kicker="4 最後の壁", headline="残ったのはFAX",
         narration="最後に残ったのはFAXでした。メールに変えて送受信できる複合機を入れて、これもAIに頼めるようになりました。",
         reading="最後に残ったのは、ファックスでした。メールに変えて、送受信できる複合機を入れて、これも、エーアイに頼めるようになりました。",
         telops=["届いたFAXを【AIが読む】", "取引先は【今までどおり】"]),
    dict(bg=H3, bg_start=4, kicker="AIだけが働く会社", headline="仕事はスマホ1台で",
         narration="出張先でも、リゾートでも、スマホがあれば仕事ができます。続きは、エクスブリッジのブログで。",
         reading="出張先でも、リゾートでも、スマホがあれば、仕事ができます。続きは、エクスブリッジのブログで。",
         telops=["どこにいても【AIに頼む】", "続きは【エクスブリッジのブログ】で"]),
]
p = HERE / f"{SLUG}.json"
old = json.loads(p.read_text()) if p.exists() else {}
j = {"slug": SLUG,
     "title": "【驚き】20年分の仕事を半年で超えた｜経営者1人とAIだけが働く会社になるまで",
     "blog_url": "https://exbridge.jp/vibeblog/2026-12-25-ai-dake-ga-hataraku-kaisha-hantoshi.html",
     "summary": "2025年はうまくいかなかったバイブコーディングが、2026年5月の連休にやっと思ったとおりに動いた。そこから半年あまりで、会計、販売管理、勤怠管理、ネット通販、FAXまで、経営者1人とAIで業務を回すようになった名古屋の会社の記録を、1分ほどで紹介するショート。",
     "keywords": ["AI業務自動化", "バイブコーディング", "中小企業", "業務システム", "AI経営", "MCP"],
     "bgm": "kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3", "bgm_volume": 0.17, "scenes": scenes}
if old.get("kurage_job_id"): j["kurage_job_id"] = old["kurage_job_id"]
p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print(p.name, len(scenes))
