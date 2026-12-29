#!/bin/bash
# 2026-12-29 困りごとのページ20本のショートを、H3 の背景ができた順に作って Kurage に登録する
# 台本を直したあとの作り直しは --no-tts-cache が要る（無いと前の読み上げの mp3 を使い回す・2026-12-29）
# spec は build_20261229_q_batch1〜4.py、背景のプロンプトは kpayload/kosatsu/komarigoto/
cd /home/kojima/work
for k in $(grep -o '^[a-z0-9-]*' kpayload/kosatsu/komarigoto/h3_enqueue.log); do
  bg=kpvgen/outputs/h3_queue/h3-kosatsu-q-$k-8s.mp4; slug=2026-12-29-q-$k
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 1500 ] && { echo "TIMEOUT $bg"; continue 2; }; done
  sleep 20; echo "== $slug $(date +%H:%M)"
  flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register --no-tts-cache 2>&1 | tail -3
done
echo ALLDONE
