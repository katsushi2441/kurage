#!/bin/bash
# 2026-12-12 第1章「人をむしばむ働き方」の紹介ショートを、H3 の背景2本ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-12-hito-mushibamu
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-hito-mushibamu-office-8s.mp4 kpvgen/outputs/h3_queue/h3-kosatsu-hito-mushibamu-byoin-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 240 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
/usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
