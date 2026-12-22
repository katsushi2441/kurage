#!/bin/bash
# 2026-12-22 板倉雄一郎と社長失格 の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-22-itakura-yuichiro
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-itakura-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 360 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "BGREADY $(date +%H:%M)"
