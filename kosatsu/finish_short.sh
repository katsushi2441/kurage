#!/bin/bash
# できたショートを、記事2本に入れて出し直し、AIxSNS で告知し、spec を commit する（コマを見て確かめたあとに動かす）。
#   finish_short.sh <spec名> <vibeblogのslug> <vibeのref> <guideのフォルダ名 か -> <guideのref か -> <背景の説明> <告知の1文>
set -euo pipefail
cd /home/kojima/work; N=$1 F=$2 R1=$3 D=$4 R2=$5 BG=$6 ONE=$7; SP=kurage/kosatsu/specs/$N.json
I=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["kurage_job_id"])' $SP)
curl -sf -o /dev/null "https://kurage.exbridge.jp/kuragev.php?id=$I"
git -C vwork pull -q --rebase --autostash
/usr/bin/python3 kurage/kosatsu/insert_short.py $SP $R1 "$BG" vwork/blog/$F.md || true
if [ "$D" != - ]; then
  S=$(basename "$(ls kvcart-sales/$D/*.md | head -1)" .md); /usr/bin/python3 kurage/kosatsu/insert_short.py $SP $R2 "$BG" kvcart-sales/$D/$S.md || true
  (cd kvcart-sales/$D; /usr/bin/python3 build.py $S.md; bash upload.sh $S | tail -1); echo "guide $(curl -s https://www.exdirect.net/guide/$S | grep -c thumbs/$I) https://www.exdirect.net/guide/$S"
fi
(cd vwork; timeout 500 /usr/bin/python3 scripts/publish.py blog/$F.md --no-sns 2>&1 | tail -1; git fetch -q; git log --oneline origin/main..HEAD)
echo "vibeblog $(curl -s https://exbridge.jp/vibeblog/$F.html | grep -c thumbs/$I)"
/usr/bin/python3 - "$SP" "$I" "$ONE" <<'P'
import json,sys,urllib.request
t=json.load(open(sys.argv[1]))["title"]; c=f"【ショート動画】{t}\n{sys.argv[3]}\nhttps://kurage.exbridge.jp/kuragev.php?id={sys.argv[2]}#ref=aixsns"
r=urllib.request.urlopen(urllib.request.Request("https://aixec.exbridge.jp/api.php?path=posts",json.dumps({"author":"kurage","content":c}).encode(),{"Content-Type":"application/json"}),timeout=60); print("AIxSNS",json.load(r)["item"]["id"])
P
cd kurage; git commit -qm "ショートの登録番号: $N

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" -- kosatsu/specs/$N.json || true; git pull -q --rebase --autostash; git push -q; git status -sb | head -1; echo "id $I"
