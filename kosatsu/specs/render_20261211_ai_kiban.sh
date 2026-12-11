#!/bin/bash
# 2026-12-11 の電子書籍『AIシステム基盤の作り方』の紹介ショートを、H3 の背景ができたら作って Kurage に登録する
cd /home/kojima/work
slug=2026-12-11-ai-system-kiban-ebook; bg=kpvgen/outputs/h3_queue/h3-kosatsu-ai-system-kiban-8s.mp4
n=0; until [ -s "$bg" ]; do sleep 30; n=$((n+1)); [ $n -gt 240 ] && { echo "TIMEOUT $slug"; exit 2; }; done
sleep 20
echo "== $slug $(date +%H:%M)"
/usr/bin/python3 kurage/backend/kosatsu_short.py kurage/kosatsu/specs/$slug.json --register 2>&1 | tail -8
echo ALLDONE
