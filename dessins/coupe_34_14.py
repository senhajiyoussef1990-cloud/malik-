"""Plan 14 de l'épisode 34 : enlève le passage où le poing passe devant le visage de la dame. Il salue, la rassure de la main, puis salue de nouveau (raccord avec le plan 15). Personne ne parle à l'image."""
import cv2, numpy as np, subprocess, sys
V = "../Grok/episode_34/videos/plan_14.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(i)
r = lambda a, b: list(range(a, b + 1)) if b >= a else list(range(a, b - 1, -1))
L = r(66, 84) + r(0, 8) + r(8, 0) + r(80, 127) + r(126, 122) + r(123, 127) + r(126, 78) + [78] * 6; L = L[:len(I)]; H, W = I[0].shape[:2]; O = []
for q, n in enumerate(L):
    o = I[n].astype(np.float32)
    for j in range(max(1, q - 2), q + 1):                                                                     # raccord de pose fondu sur 3 images
        if abs(L[j] - L[j - 1]) > 1: a = (q - j + 1) / 4; o = o * a + I[L[j - 1]] * (1 - a)
    O.append(o.clip(0, 255).astype(np.uint8))
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/34_plan_14_corrige.mp4"], stdin=subprocess.PIPE)
for o in O: w.stdin.write(o.tobytes())
w.stdin.close(); w.wait(); print(len(O), "images"); z = lambda k: cv2.putText(cv2.resize(O[k][250:1100, 0:704], (300, 362)), f"{k / 24:.1f}", (5, 24), 0, .8, (0, 0, 255), 2)
cv2.imwrite(sys.argv[1], np.vstack([np.hstack([z(int(k)) for k in x]) for x in np.array_split(np.linspace(0, len(O) - 1, 24), 3)]))
