#!/bin/bash
# 2026-12-26 Kurage 政治資金台帳（vibeblog と X-Direct ブログ）の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-26-kseijishikin
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-kseijishikin-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 240 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
ffmpeg -v error -y -ss 2 -i kpvgen/outputs/h3_queue/h3-kosatsu-kseijishikin-8s.mp4 -frames:v 1 kseijishikin-sales/kosatsu/h3_frame2.jpg; ffmpeg -v error -y -ss 6 -i kpvgen/outputs/h3_queue/h3-kosatsu-kseijishikin-8s.mp4 -frames:v 1 kseijishikin-sales/kosatsu/h3_frame6.jpg
echo H3READY
