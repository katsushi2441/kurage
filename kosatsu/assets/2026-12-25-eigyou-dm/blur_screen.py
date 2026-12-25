#!/usr/bin/env python3
"""H3 の背景（h3-kosatsu-eigyoudm-8s.mp4）のノートパソコンの画面に出た、読めない字のような模様をぼかす。
画面の四隅を 0・96・191 コマ目で目で測り、間は線形に補う。光る行と封筒の形は残す。出力 h3-…-8s-noname.mp4
  /usr/bin/python3 kurage/kosatsu/assets/2026-12-25-eigyou-dm/blur_screen.py"""
import cv2, numpy as np, subprocess
D = "/home/kojima/work/kpvgen/outputs/h3_queue/"
S, O = D + "h3-kosatsu-eigyoudm-8s.mp4", D + "h3-kosatsu-eigyoudm-8s-noname.mp4"
T = [0, 96, 191]
# 画面の内側（左上・右上・右下・左下）
Q = [np.array([[268, 535], [580, 542], [555, 802], [222, 782]]),
     np.array([[258, 512], [605, 522], [570, 842], [200, 805]]),
     np.array([[240, 485], [640, 495], [618, 852], [172, 840]])]
c = cv2.VideoCapture(S); i = 0
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "768x1344", "-r", "24", "-i", "-", "-i", S,
                      "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy", O], stdin=subprocess.PIPE)
while True:
    ok, f = c.read()
    if not ok: break
    q = np.stack([np.interp(i, T, [Q[k][j][a] for k in range(3)]) for j in range(4) for a in range(2)]).reshape(4, 2).astype(np.int32)
    m = np.zeros(f.shape[:2], np.uint8); cv2.fillConvexPoly(m, q, 255)
    m = cv2.GaussianBlur(m, (21, 21), 0).astype(np.float32)[..., None] / 255
    b = cv2.GaussianBlur(f, (0, 0), 7)
    f = (f * (1 - m) + b * m).astype(np.uint8)
    p.stdin.write(f.tobytes()); i += 1
p.stdin.close(); p.wait(); print(i)
