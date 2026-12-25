"""Plan 23 de l'épisode 34 : enlève la queue ajoutée au renard. Caméra fixe : la boiserie vient de la première image (avant que la queue sorte), l'entre-jambes de l'image 60."""
import cv2, numpy as np, subprocess, sys
V = "../Grok/episode_34/videos/plan_23.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(i)
H, W = I[0].shape[:2]; Z = 1.35; pt = lambda x, y: (520 + x / Z, 690 + y / Z)
def poly(L): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([pt(*p) for p in L])], 1); return m > 0
P = I[0].copy(); P[738:757, 604:650] = I[0][757:776, 604:650][::-1]                                       # sous le pan de veste, le bois continue
R = poly([(125, 58), (122, 180), (121, 250), (124, 290), (131, 330), (138, 400), (140, 500), (260, 500), (260, 63), (125, 63)]); E = poly([(112, 78), (110, 180), (109, 250), (112, 290), (119, 330), (126, 400), (128, 470), (141, 470), (141, 400), (134, 330), (127, 290), (124, 250), (125, 180), (128, 78)]); J = poly([(36, 280), (8, 340), (6, 370), (52, 470), (64, 470), (56, 380), (44, 300)]); YY = np.arange(H)[:, None] * np.ones((1, W)); HAUT = YY < 800
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/34_plan_23_corrige.mp4"], stdin=subprocess.PIPE); O = []
for n, i in enumerate(I):
    b, g, r = [i[..., q].astype(int) for q in range(3)]; d = np.abs(i.astype(int) - P).max(2) > 11
    roux = ((r - g > 40) & (g < 55) & (r > 66) & (b < 40) & R).astype(np.uint8); roux = cv2.morphologyEx(roux, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); droite = cv2.dilate(roux, np.ones((1, 19), np.uint8), anchor=(18, 0)) > 0; pres = cv2.dilate(roux, np.ones((5, 5), np.uint8)) > 0
    tete = np.where(roux.any(0), roux.argmax(0), H)                                                       # dans chaque colonne, rien n'est touché au-dessus du roux : c'est la veste
    haut = (droite | (pres & (YY >= tete[None] - 1))) & HAUT & R & (d | (roux > 0)); bas = R & ~HAUT & d; m = (haut | bas).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); m = cv2.dilate(m, np.ones((3, 3), np.uint8)) & R
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None] * (cv2.GaussianBlur(R.astype(np.float32), (0, 0), .6)[..., None]); o = i * (1 - a) + P * a
    f = ((r - g > 34) & (r > 55) & J).astype(np.uint8); f = cv2.GaussianBlur(cv2.dilate(f, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; o = o * (1 - f) + I[60] * f
    if n < 9: e = np.zeros((H, W), np.uint8); e[840:1100, 370:572] = 1; f = cv2.GaussianBlur((e & (np.abs(i.astype(int) - I[60]).max(2) > 14)).astype(np.float32), (0, 0), .8)[..., None]; o = o * (1 - f) + I[60] * f                     # la queue passe entre les jambes
    f = ((r - g > 30) & (r > 58) & E).astype(np.uint8); f = cv2.GaussianBlur((cv2.dilate(f, np.ones((3, 5), np.uint8)) & E).astype(np.float32), (0, 0), .6)[..., None]; o = o * (1 - f) + I[0] * f                                                          # liseré du pantalon
    o = o.clip(0, 255).astype(np.uint8); w.stdin.write(o.tobytes()); O.append(o)
w.stdin.close(); w.wait(); T = [cv2.putText(cv2.resize(O[n][690:1060, 470:704], None, fx=Z, fy=Z)[:, :], str(n), (4, 22), 0, .7, (0, 255, 255), 2) for n in (3, 4, 5, 6, 7, 8, 11, 14, 20, 28, 60, 90, 96, 114, 121, 124, 128, 132, 136, 190)]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:10]), np.hstack(T[10:])]))
