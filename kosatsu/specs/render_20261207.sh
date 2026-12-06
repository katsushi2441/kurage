#!/bin/bash
# 2026-12-07 の4本を、H3 の背景ができた順に作って Kurage に登録する（背景は kpvgen/outputs/h3_queue/）
cd /home/kojima/work
for pair in "2026-12-07-kokumin-sokabunushi:h3-kosatsu-kokumin-kabunushi-8s.mp4" "2026-12-07-keieisha-to-ai:h3-kosatsu-keieisha-to-ai-8s.mp4" "2026-12-07-ai-consultant:h3-kosatsu-ai-consultant-8s.mp4" "2026-12-07-copilot-tsugi:h3-kosatsu-copilot-office-8s.mp4"; do
  slug=${pair%%:*}; bg=kpvgen/outputs/h3_queue/${pair##*:}
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 360 ] && { echo "TIMEOUT $slug"; exit 2; }; done
  sleep 20
  echo "== $slug $(date +%H:%M)"
  /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -6
done
echo ALLDONE
