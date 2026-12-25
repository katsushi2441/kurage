#!/bin/bash
# 2026-12-25 電子書籍『害虫駆除会社が始める食品工場の防虫記録サービス』の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-25-gaichuu-bouchuu-kiroku-shinjigyou
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-gaichuubouchuu-8s-noname.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 480 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 1
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
