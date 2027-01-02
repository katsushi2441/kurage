#!/bin/bash
# 2027-01-02 AI の語の解説5本のショートを、H3 の背景ができた順に作って Kurage に登録する
cd /home/kojima/work
for t in qwen4 gptada airllm museai claudeads; do
  slug=2027-01-02-$t; bg=kpvgen/outputs/h3_queue/h3-kosatsu-$t-8s.mp4
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 480 ] && { echo "TIMEOUT $bg"; exit 2; }; done
  sleep 20
  echo "== $slug $(date +%H:%M)"
  flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -6
done
echo ALLDONE
