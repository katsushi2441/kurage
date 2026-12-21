#!/bin/bash
# 2026-12-22 X-Direct Kurage Mind の紹介の仕組みの驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-22-mindref
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-mindref-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 480 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock flock /tmp/claude-1000/s/762993518137/scratchpad/publish.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
