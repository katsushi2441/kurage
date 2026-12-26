#!/bin/bash
# 2026-12-27 Services as Software の記事のショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
bg=kpvgen/outputs/h3_queue/h3-kosatsu-services-as-software-8s.mp4
n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 480 ] && { echo "TIMEOUT $bg"; exit 2; }; done
sleep 20
echo "== $(date +%H:%M)"
/usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/2026-12-27-services-as-software.json --register 2>&1 | tail -6
echo ALLDONE
