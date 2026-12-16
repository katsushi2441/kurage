#!/bin/bash
# 2026-12-16 日本語導入キット3本（ONLYOFFICE・Dify・n8n）の驚きショートを順に作って登録する（同時に作らない）
cd /home/kojima/work/kurage/kosatsu/specs
for t in onlyoffice dify n8n; do bash render_20261216_$t.sh > render_20261216_$t.log 2>&1; tail -3 render_20261216_$t.log; done
