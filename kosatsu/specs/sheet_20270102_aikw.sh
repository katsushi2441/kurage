#!/bin/bash
# できたショートから6コマを抜いて1枚に並べる（見出し・テロップの切れの確認用）
t=$1; d=/home/kojima/work/kurage/outputs/kosatsu/2027-01-02-$t; o=/tmp/claude-1000/sheet_$t
mkdir -p $o; for s in 3 12 20 28 36 45; do ffmpeg -v error -y -ss $s -i $d/short.mp4 -frames:v 1 -vf scale=270:-1 $o/$s.jpg; done
python3 -c "
from PIL import Image
ims=[Image.open('$o/%d.jpg'%t) for t in [3,12,20,28,36,45]]
w,h=ims[0].size;W=Image.new('RGB',(w*6,h))
for i,im in enumerate(ims):W.paste(im,(i*w,0))
W.save('$o/sheet.jpg')"
echo $o/sheet.jpg
