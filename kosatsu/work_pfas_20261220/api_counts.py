#!/usr/bin/env python3
"""2026-12-20 PFAS の記事のため、国会会議録 API で検索語ごとの件数を実測する（読むだけ）。
xb4g の ndl.py をそのまま読み込んで使う（直列・3秒待ち・同じロック）。xb4g のファイルは書き換えない。
  /usr/bin/python3 api_counts.py  → api_counts.json"""
import json, sys, os
sys.path.insert(0, "/home/kojima/work/xb4g/giin/scripts")
sys.dont_write_bytecode = True
import ndl
HERE = os.path.dirname(os.path.abspath(__file__))
W = ["ＰＦＡＳ", "PFAS", "ＰＦＯＳ", "PFOS", "ＰＦＯＡ", "PFOA", "有機フッ素化合物", "有機弗素化合物", "ＰＦＨｘＳ", "PFHxS", "ピーファス"]
out = {"counts_from_2016": {}, "counts_all": {}}
for w in W:
    out["counts_from_2016"][w] = ndl.call("speech", any=w, maximumRecords=1, **{"from": "2016-01-01"}).get("numberOfRecords", 0)
    out["counts_all"][w] = ndl.call("speech", any=w, maximumRecords=1).get("numberOfRecords", 0)
    print(w, out["counts_from_2016"][w], out["counts_all"][w], flush=True)
# トラッカーの6語を全部引いて、speechID で重ね、見出しレコード・本文に語が無いものを数える
words = ["ＰＦＡＳ", "有機フッ素化合物", "ＰＦＯＳ", "ＰＦＯＡ", "有機弗素化合物", "ＰＦＨｘＳ"]
seen, per = {}, {}
for w in words:
    start, n = 1, 0
    while True:
        d = ndl.call("speech", any=w, maximumRecords=100, startRecord=start, **{"from": "2016-01-01"})
        recs = d.get("speechRecord") or []
        for r in recs:
            seen.setdefault(r["speechID"], r); n += 1
        nxt = d.get("nextRecordPosition")
        if not recs or not nxt: break
        start = nxt
    per[w] = n; print("fetch", w, n, flush=True)
head = [r for r in seen.values() if (r.get("speaker") or "") == "会議録情報" or int(r.get("speechOrder") or 0) == 0]
rest = [r for r in seen.values() if r not in head]
nohit = [r for r in rest if not any(w in (r.get("speech") or "") for w in words)]
# 旧表記だけ・PFHxS だけで当たる発言
only = {w: sum(1 for r in rest if w in (r.get("speech") or "") and not any(x in (r.get("speech") or "") for x in words if x != w)) for w in words}
old = sorted({(r["date"], r["nameOfHouse"], r["nameOfMeeting"]) for r in rest if "有機弗素化合物" in (r.get("speech") or "")})
out.update({"per_word_fetched": per, "union": len(seen), "heading_records": len(head), "no_word_in_body": len(nohit),
            "kept": len(rest) - len(nohit), "only_this_word": only, "old_notation_meetings": old,
            "nohit_samples": [(r["date"], r["speaker"], (r.get("speech") or "")[:80]) for r in nohit[:5]]})
json.dump(out, open(os.path.join(HERE, "api_counts.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ("counts_from_2016", "counts_all")}, ensure_ascii=False, indent=1))
