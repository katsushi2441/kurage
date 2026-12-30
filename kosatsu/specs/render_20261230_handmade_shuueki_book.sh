#!/bin/bash
# 2026-12-30 電子書籍（handmade-shuueki）のショートを、H3 の背景ができたら作って登録する。記事（blog_url）を公開してから動かす
cd /home/kojima/work
slug=2026-12-30-handmade-shuueki-book
for bg in kpvgen/outputs/h3_queue/h3-kosatsu-handmade-shuueki-8s.mp4; do
  n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 2000 ] && { echo "TIMEOUT $bg"; exit 2; }; done
done
sleep 20
echo "== $slug $(date +%H:%M)"
flock /tmp/claude-1000/kosatsu_render.lock /usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
