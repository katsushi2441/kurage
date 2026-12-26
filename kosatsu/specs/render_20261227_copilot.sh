#!/bin/bash
# 2026-12-27 Copilot の記事3本のショート動画を、H3 の背景ができた順に作って Kurage に登録する
cd /home/kojima/work
for tag in kenshu katsuyou studio; do
  bg=kpvgen/outputs/h3_queue/h3-kosatsu-copilot-$tag-8s.mp4
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 360 ] && { echo "TIMEOUT $bg"; exit 2; }; done
  sleep 20
  echo "== $tag $(date +%H:%M)"
  /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/2026-12-27-copilot-$tag.json --register 2>&1 | tail -6
done
echo ALLDONE
