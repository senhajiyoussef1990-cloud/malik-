# retouche_ronds.py dossier_du_plan : efface les ronds blancs (taches de lumière trop nettes) du décor et des vignettes de l'animal, sans toucher à l'animal
import cv2, glob, os, sys, numpy as np
D = sys.argv[1]; F = glob.glob(D + '/decor/*.png')[0]; bg = cv2.imread(F).astype(np.float32); h, w = bg.shape[:2]; assert not os.path.exists(D + '/retouche'), 'déjà retouché'
g = bg.min(2); n, l, s, c = cv2.connectedComponentsWithStats((g > 165).astype(np.uint8)); m = np.zeros((h, w), np.uint8)
for j, (x, y, a, b, t) in enumerate(s[1:], 1):
    if t > 250 and .6 < a / b < 1.6 and t > .6 * a * b: m |= cv2.dilate((l == j).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (35, 35))); print('rond', x, y, a, b)
p = bg.copy(); k = (m == 0).astype(np.float32)[..., None]; f = lambda s_: cv2.GaussianBlur(bg * k, (0, 0), s_) / np.maximum(cv2.GaussianBlur(k, (0, 0), s_), 1e-4)[..., None]
net = cv2.inpaint(bg.astype(np.uint8), m, 9, cv2.INPAINT_TELEA).astype(np.float32); net = .5 * cv2.GaussianBlur(net, (0, 0), 5) + .5 * f(14); q = np.random.default_rng(1).normal(0, 1.2, (h, w, 1)); e = cv2.GaussianBlur(cv2.erode(m, np.ones((9, 9), np.uint8)), (0, 0), 3).astype(np.float32)[..., None] / 255
C = bg * (1 - e) + (net + q) * e; cv2.imwrite(F, C.clip(0, 255).round().astype(np.uint8)); d = C - bg; W = bg.min(2)
for t in sorted(glob.glob(D + '/animal/*.txt')):
    z = [float(v) for v in open(t).read().split()]; f_ = [x for x in glob.glob(t[:-3] + '*') if x[-3:] != 'txt'][0]; a = cv2.imread(f_).astype(np.float32); X = max(0, round(z[0] * w)); Y = max(0, round((1 - z[3]) * h)); H, L = min(a.shape[0], h - Y), min(a.shape[1], w - X); v = a[:H, :L]; dd = d[Y:Y + H, X:X + L]; w_ = W[Y:Y + H, X:X + L]
    u = (np.abs(v - bg[Y:Y + H, X:X + L]).max(2) > 16).astype(np.uint8); u = cv2.morphologyEx(u, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); co = cv2.findContours(np.pad(u, 1), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; pl = np.zeros((H + 2, L + 2), np.uint8); cv2.drawContours(pl, [k_ for k_ in co if cv2.contourArea(k_) > 300], -1, 255, -1); trou = cv2.connectedComponentsWithStats(((pl[1:-1, 1:-1] > 0) & (u == 0)).astype(np.uint8)); plein = u.copy()   # l'animal, ses reflets compris ; les jours entre ses pattes restent du décor
    for j in range(1, trou[0]):
        if trou[2][j][4] < 900: plein[trou[1] == j] = 1
    r = np.clip((v.min(2) - 45) / np.maximum(w_ - 45, 1), 0, 1); r[cv2.erode(plein, np.ones((5, 5), np.uint8)) > 0] = 0; r = r[..., None]; v[:] = v + dd * r; o = a.clip(0, 255).round().astype(np.uint8); cv2.imwrite(f_, o, [cv2.IMWRITE_WEBP_QUALITY, 97] if f_.endswith('webp') else [])
open(D + '/retouche', 'w').write('ok')
