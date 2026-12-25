"""Plan 10 de l'épisode 39 : enlève la queue ajoutée au renard (sa fiche n'en montre pas) ; le décor vient de la première image, la caméra étant fixe"""
import cv2, numpy as np, subprocess, sys
V = "../Grok/episode_39/videos/plan_10.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(i)
H, W = I[0].shape[:2]; P0, P1 = I[0], I[34]; pt = lambda L: np.int32([(520 + x / 1.6, 620 + y / 1.6) for x, y in L])
def zone(L, f): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [pt(L)], 255); return cv2.GaussianBlur(m, (0, 0), f).astype(np.float32) / 255
droite = zone([(147, 222), (146, 420), (152, 520), (163, 600), (165, 700), (163, 752), (330, 752), (330, 160), (205, 160), (196, 212)], .7)[..., None]      # à droite de la jambe, sous la veste
jambes = zone([(24, 452), (44, 470), (62, 560), (80, 694), (72, 706), (40, 610), (4, 520)], .8)[..., None]                                                   # entre les deux jambes
bord = cv2.dilate((zone([(120, 205), (180, 205), (180, 760), (130, 760), (128, 500)], .1) > .5).astype(np.uint8), np.ones((3, 3), np.uint8))
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/39_plan_10_corrige.mp4"], stdin=subprocess.PIPE); R = []
for k, i in enumerate(I):
    b, g, r = [i[..., q].astype(int) for q in range(3)]; roux = ((r > 62) & (g < r * .48) & (b < r * .42)) | ((i.min(2) > 95) & (r - b < 60)); rx = cv2.dilate((roux & (bord > 0)).astype(np.uint8), np.ones((3, 3), np.uint8)); rx[:int(620 + 215 / 1.6)] = 0
    a = np.maximum(droite, cv2.GaussianBlur(rx.astype(np.float32), (0, 0), .6)[..., None]); o = i * (1 - a) + P0 * a
    if k < 34: o = o * (1 - jambes) + P1 * jambes
    o = o.clip(0, 255).astype(np.uint8); w.stdin.write(o.tobytes()); R.append(o)
w.stdin.close(); w.wait()
cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(R[k][620:1130, 500:704], None, fx=1.45, fy=1.45) for k in (0, 6, 12, 24, 70, 120, 186)]))
