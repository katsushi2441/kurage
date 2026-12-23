#!/bin/bash
# 2026-12-23 電子書籍『運送会社が始める荷主向けの輸送CO2・荷待ち時間の報告サービス』の驚きショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-23-unsou-co2-report-shinjigyou
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-unsoushinjigyou-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 240 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
