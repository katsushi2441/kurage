#!/bin/bash
# 2026-12-25 電子書籍『映像制作会社が始める切り抜き動画の運用代行』の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-25-eizou-kirinuki-shinjigyou
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-eizoukirinuki-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 240 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
