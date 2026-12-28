#!/bin/bash
# 2026-12-29 シリーズ81冊目のショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
bg=kpvgen/outputs/h3_queue/h3-kosatsu-youken-8s.mp4; slug=2026-12-29-system-kaihatsu-youken-kikitori-shinjigyou
n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 700 ] && { echo "TIMEOUT $bg"; exit 2; }; done
sleep 20; echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
