#!/usr/bin/env python3
"""驚きショートの場面の画像を、Kurage 政治資金台帳の公開デモの画面（vwork/blog/assets/2026-12-26-kseijishikin・架空の後援会の見本）から切り出す（2026-12-26）"""
from PIL import Image
K = '/home/kojima/work/vwork/blog/assets/2026-12-26-kseijishikin/'
A = '/home/kojima/work/kurage/kosatsu/assets/2026-12-26-kseijishikin/'
for src, name, box in [
    ('check.png', 's_check.jpg', (85, 180, 1195, 530)),       # 点検の結果：直す・確かめる・繰越額の食い違い
    ('check.png', 's_kifu.jpg', (85, 690, 1195, 945)),        # 領収書等の未確認・年間5万円を超える寄附の職業
    ('receipts.png', 's_ryoshu.jpg', (85, 450, 1195, 790)),   # 領収書 35,800円と帳簿 38,500円
    ('bank.png', 's_koza.jpg', (85, 715, 1195, 1000)),        # 口座から出ているのに帳簿に無い
]:
    im = Image.open(K + src).convert('RGB').crop(box); im.save(A + name, quality=90); print(name, box, im.size)
