#!/usr/bin/env python3
"""驚きショートの場面の画像を、Kurage 勤怠管理の公開デモの画面（kattend/demo/img・kattend/outputs/flow）から切り出す（2026-12-23）"""
from PIL import Image
K = '/home/kojima/work/kattend/'
A = '/home/kojima/work/kurage/kosatsu/assets/2026-12-23-kattend/'
for src, name, box in [
    ('demo/img/dashboard.png', 's_punch.jpg', (340, 120, 1370, 440)),        # 今日の打刻とボタン・今月の数
    ('outputs/flow/04_chief_request.png', 's_reject.jpg', (340, 120, 1370, 500)),  # 差し戻しと理由
    ('demo/img/monthly.png', 's_close.jpg', (340, 120, 1370, 600)),          # 月の集計と締めるボタン
]:
    Image.open(K + src).convert('RGB').crop(box).save(A + name, quality=90); print(name, box)
