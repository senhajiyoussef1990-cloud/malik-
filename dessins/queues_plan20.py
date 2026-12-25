"""Plan 20 de l'épisode 39 : enlève les queues ajoutées au renard et au mouton ; le décor vient de la première image, la caméra étant fixe"""
import cv2, numpy as np, subprocess, sys
V = "../Grok/episode_39/videos/plan_20.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(i)
H, W = I[0].shape[:2]; P = I[0]; Z = 1.875
def poly(L, x0): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(x0 + x / Z, 420 + y / Z) for x, y in L])], 1); return m
R = poly([(198, 226), (152, 300), (116, 338), (112, 352), (205, 418), (220, 440), (222, 480), (205, 570), (180, 625), (160, 706), (345, 676), (345, 150), (262, 150)], 520); G = poly([(0, 640), (150, 640), (150, 900), (0, 900)], 30); k5, k9 = np.ones((5, 5), np.uint8), np.ones((9, 9), np.uint8)
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/39_plan_20_corrige.mp4"], stdin=subprocess.PIPE); O = []
for n, i in enumerate(I):
    b, g, r = [i[..., q].astype(int) for q in range(3)]; clair = (i.min(2) > 92) & (r - b < 75); roux = (r > 88) & (g > r * .26) & (b < g * .8); m = np.zeros((H, W), np.uint8)
    if n >= 74: q = ((clair | roux) & (R > 0)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, k9); q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m |= cv2.dilate(q, k9) & R
    if n >= 4:
        N, l, s, ce = cv2.connectedComponentsWithStats((clair & (G > 0)).astype(np.uint8))
        for j in range(1, N):
            if s[j, 4] > 12 and ce[j][1] > 420 + 690 / Z and ce[j][0] < 30 + 128 / Z: m |= cv2.dilate((l == j).astype(np.uint8), k9)
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.)[..., None]; o = (i * (1 - a) + P * a).clip(0, 255).astype(np.uint8); w.stdin.write(o.tobytes()); O.append(o)
w.stdin.close(); w.wait(); f = lambda n, x0, x1: cv2.putText(cv2.resize(O[n][420:900, x0:x1], None, fx=1.5, fy=1.5), str(n), (5, 25), 0, .8, (0, 255, 255), 2)
cv2.imwrite(sys.argv[1], np.hstack([f(n, 520, 704) for n in (84, 100, 112, 118, 124, 140, 185)])); cv2.imwrite(sys.argv[2], np.hstack([f(n, 30, 190) for n in (8, 12, 16, 40, 100, 180)]))
