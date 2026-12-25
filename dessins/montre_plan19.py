"""Plan 19 de l'épisode 39 : efface la montre dorée ajoutée au poignet du renard ; le poignet est repeint couleur fourrure, avec son contour.
usage : /root/venvs/img/bin/python montre_plan19.py planche.jpg"""
import cv2, numpy as np, subprocess, sys
V = "../Grok/episode_39/videos/plan_19.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(i)
H, W = I[0].shape[:2]; K = 4; CLE = [(13, 499, 727), (16, 499, 723), (18, 501, 715), (20, 506, 707), (22, 523, 721), (24, 556, 755), (26, 556, 755), (28, 566, 764), (30, 572, 770), (34, 574, 778), (162, 574, 778), (164, 568, 766), (166, 557, 756), (168, 536, 734), (170, 517, 721), (174, 506, 710), (179, 500, 716)]
ell = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
def corrige(i, x, y):
    x0, y0 = int(x) - 44, int(y) - 44; z = cv2.resize(i[y0:y0 + 88, x0:x0 + 88], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); b, g, r = [z[..., q].astype(np.float32) for q in range(3)]
    four = (r > 120) & (g < r * .50) & (b < g * .75); blanc = (z.min(2) > 118) & (r - b < 60); dore = (r > 95) & (g > r * .53) & (r - b > 45) & ~blanc; B = np.zeros(r.shape, np.uint8); cv2.ellipse(B, (44 * K, 44 * K), (27 * K, 31 * K), 0, 0, 360, 1, -1)
    m = cv2.morphologyEx((dore & (B > 0)).astype(np.uint8), cv2.MORPH_OPEN, ell(5)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, ell(21)); N, l, s, ce = cv2.connectedComponentsWithStats(m); L = [j for j in range(1, N) if s[j, 4] > 35 * K * K / 2]
    if not L: return i, 0
    m = np.isin(l, L).astype(np.uint8); C = cv2.morphologyEx((blanc & (cv2.dilate(m, ell(61)) > 0)).astype(np.uint8), cv2.MORPH_OPEN, ell(9)); Nc, lc, sc, _ = cv2.connectedComponentsWithStats(C); C = (lc == 1 + int(np.argmax(sc[1:, 4]))).astype(np.uint8) if Nc > 1 else C      # manchette
    FO = cv2.morphologyEx(four.astype(np.uint8), cv2.MORPH_OPEN, ell(13)); Nf, lf, sf_, cf = cv2.connectedComponentsWithStats(FO); pres = cv2.dilate(m, ell(33)) > 0; mx = np.nonzero(m)[1].mean(); k = max(range(1, Nf), key=lambda j: int(((lf == j) & pres).sum()) * (cf[j][0] < mx), default=0)
    main = (lf == k).astype(np.uint8) if k else FO * 0; pt = cv2.findNonZero(m | (main & (cv2.dilate(m, ell(95)) > 0))); hu = np.zeros_like(m); cv2.fillConvexPoly(hu, cv2.convexHull(pt), 1); hu = cv2.dilate(hu, ell(11)); C2 = cv2.dilate(C, ell(5)); hu = hu & (1 - C2)
    if C.any():                                                                                                # rien au-delà de la manchette
        cx, cy = [q.mean() for q in np.nonzero(C)[::-1]]; ax = cv2.fitLine(cv2.findNonZero(C), cv2.DIST_L2, 0, .01, .01).ravel(); YY, XX = np.mgrid[:C.shape[0], :C.shape[1]]; no = np.float32([-ax[1], ax[0]]); no = no if no[0] > 0 else -no; hu = hu * (((XX - cx) * no[0] + (YY - cy) * no[1]) < 14).astype(np.uint8)
        Nh, lh, sh, _ = cv2.connectedComponentsWithStats(hu); hu = (lh == 1 + int(np.argmax(sh[1:, 4]))).astype(np.uint8)
    P = hu; tout = hu | cv2.dilate(main, ell(7))
    v = z[(FO > 0) & (cv2.dilate(m, ell(81)) > 0)]; coul = np.median(v, axis=0) if len(v) > 50 else np.float32([22, 80, 186]); o = z.astype(np.float32); a = cv2.GaussianBlur(P.astype(np.float32), (0, 0), 1.6)[..., None]; o = o * (1 - a) + coul * a
    bord = P & cv2.dilate(1 - tout, ell(15)); a = cv2.GaussianBlur(bord.astype(np.float32), (0, 0), 1.8)[..., None]; o = o * (1 - a) + np.float32([14, 16, 26]) * a; i = i.copy(); u = cv2.resize(o.clip(0, 255), (88, 88), interpolation=cv2.INTER_AREA); bas = i[y0:y0 + 88, x0:x0 + 88].astype(np.float32); w = cv2.resize(cv2.GaussianBlur(cv2.dilate(P, ell(9)).astype(np.float32), (0, 0), 2), (88, 88), interpolation=cv2.INTER_AREA)[..., None]
    i[y0:y0 + 88, x0:x0 + 88] = (bas * (1 - w) + u * w).clip(0, 255).astype(np.uint8); return i, int(m.sum() / K / K)
T, X, Y = zip(*CLE); O, A = [], {}
for n, i in enumerate(I):
    x, y = float(np.interp(n, T, X)), float(np.interp(n, T, Y))
    if 16 <= n <= 177: i, A[n] = corrige(i, x, y)
    O.append((i, x, y))
# de l'image 65 à 161, Grok lève aussi l'auriculaire (signe des cornes) : on garde le bras des images 56 à 66, index seul, avec deux petits battements
def zone(x): m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32([(280, 530), (x, 530), (x, 576), (431, 592), (433, 650), (443, 690), (457, 712), (457, 772), (405, 802), (350, 795), (280, 720)])], 1); return cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]
BA, BB = zone(409), zone(420); BAT = [62, 63, 64, 65, 66, 66, 66, 65, 64, 63, 62]; src = [o.copy() for o, _, _ in O]
PIL_ = np.stack([o[526:580, 405:426] for o in src]).astype(np.float32); OKP = (PIL_.max(3) > 52) & (PIL_[..., 2] < PIL_[..., 0] + 45); PIL_[~OKP] = np.nan; FD = np.nanmedian(PIL_, axis=0)                 # mur derrière le museau
for q in range(56, 67): s_ = src[q][526:580, 405:426]; sale = cv2.dilate((np.abs(s_ - FD).max(2) > 14).astype(np.uint8), np.ones((3, 3), np.uint8))[..., None]; src.append(None); src[-1] = src[q].copy(); src[-1][526:580, 405:426] = np.where((sale > 0) & np.isfinite(FD), np.nan_to_num(FD), s_).astype(np.uint8)
PR = {q: src[len(I) + k] for k, q in enumerate(range(56, 67))}
for n in range(65, 162):
    BR = BB if n < 80 or 108 <= n < 124 else BA; q = next((BAT[n - d] for d in (86, 126) if 0 <= n - d < len(BAT)), 60); O[n] = ((src[n] * (1 - BR) + PR[q] * BR).clip(0, 255).astype(np.uint8), O[n][1], O[n][2])
print("surface effacée", {n: A[n] for n in (16, 18, 20, 22, 24, 32, 60, 100, 160, 163, 165, 167, 169, 171, 173, 175, 177)}, "| images sans montre trouvée", [n for n in A if not A[n]])
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/39_plan_19_corrige.mp4"], stdin=subprocess.PIPE); [w.stdin.write(o.tobytes()) for o, _, _ in O]; w.stdin.close(); w.wait()
v = [cv2.putText(cv2.resize(O[n][0][int(O[n][2]) - 34:int(O[n][2]) + 34, int(O[n][1]) - 38:int(O[n][1]) + 38], (304, 272), interpolation=cv2.INTER_CUBIC), str(n), (5, 25), 0, .8, (0, 255, 255), 2) for n in (12, 14, 16, 18, 20, 22, 24, 26, 30, 34, 50, 90, 130, 160, 163, 165, 167, 169, 171, 174, 176, 179, 181, 185)]
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(v[q:q + 6]) for q in range(0, 24, 6)]))
if len(sys.argv) > 2: v = [cv2.putText(cv2.resize(O[n][0][500:860, 280:600], (320, 360)), str(n), (5, 25), 0, .8, (0, 255, 255), 2) for n in (66, 67, 68, 69, 70, 71, 72, 73, 74, 76, 78, 79, 110, 112, 114, 116, 118, 121)]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(v[q:q + 6]) for q in range(0, 18, 6)]))
