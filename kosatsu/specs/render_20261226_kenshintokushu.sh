#!/bin/bash
# 2026-12-26 電子書籍『健診機関が始める特殊健康診断の期限管理サービス』の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-26-kenshin-tokushu-kigen-shinjigyou
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-kenshintokushu-8s-noname.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 400 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
