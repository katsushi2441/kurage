#!/bin/bash
# 2026-12-27 シリーズ62・63冊目のショートを、H3 の背景ができた順に作って Kurage に登録する
cd /home/kojima/work
for x in butsugu:butsugu-omoide-page-shinjigyou pet:pet-maigofuda-shinjigyou; do
  bg=kpvgen/outputs/h3_queue/h3-kosatsu-${x%%:*}-8s.mp4; slug=2026-12-27-${x#*:}
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 400 ] && { echo "TIMEOUT $bg"; exit 2; }; done
  sleep 20; echo "== $slug $(date +%H:%M)"
  flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
done
echo ALLDONE
