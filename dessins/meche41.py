"""Épisode 41, jeune femme : le bout de la mèche faisait un paquet au-dessus du téléphone quand il descend. La mèche devient une pointe nette qui passe derrière le téléphone.
usage : /root/venvs/img/bin/python meche41.py <dossier d'origine> <dossier de sortie>"""
import sys, glob, os, cv2, numpy as np
from scipy.interpolate import PchipInterpolator
A, B = sys.argv[1:3]; N = sorted(glob.glob(A + "/*.png")); R = np.random.default_rng(1); X = np.arange(608, dtype=np.float32)
# image : étranglement de la mèche à gauche (x, y), à droite (x, y), haut du téléphone (mesurés à la grille)
K = {0: (333, 450, 361.5, 445, 452.5), 12: (333.5, 451, 361.5, 446, 453.5), 18: (334.5, 452, 363, 447, 454.5), 22: (337, 454, 365, 449, 457), 26: (339, 455, 366, 450, 460.5), 30: (341.5, 457, 367.5, 452, 468), 34: (343, 461, 370, 456.5, 478),
     38: (345, 468, 371, 464, 487), 42: (348.5, 474, 375, 470, 492), 48: (354, 483, 382, 479, 499.5), 54: (358.5, 485, 385.5, 481, 505.5), 60: (355.5, 485, 382, 480.5, 504.5)}
P = PchipInterpolator(list(K), np.array(list(K.values()), float))
for k, n in enumerate(N):
    f = cv2.imread(n); g = f.mean(2); o = f.astype(np.float32); Lg, yl, Rd, yr, yt = P(k); ga, dr = int(Lg) - 8, int(Rd) + 13; c = (Lg + Rd) / 2
    for y in range(int(min(yl, yr)), int(np.ceil(yt))):
        l, r = Lg + .28 * max(0, y - yl), Rd - .28 * max(0, y - yr); w = g[max(0, y - 1):y + 2]; cg, cd = w[:, ga - 4:ga].mean(), w[:, dr:dr + 3].mean(); fond = np.interp(X, [ga, dr], [cg, cd])
        noir = g[int(min(yl, yr)) - 4:int(min(yl, yr)), int(c) - 7:int(c) + 8].mean(); m = np.clip(X - l + .5, 0, 1) * np.clip(r - X + .5, 0, 1); v = fond * (1 - m) + noir * m + R.normal(0, 1.2, 608)
        e = np.where(X < c, np.clip((y - yl) / 2, 0, 1), np.clip((y - yr) / 2, 0, 1)) * ((X >= ga) & (X < dr)) * np.clip(yt - y, 0, 1); o[y] = o[y] * (1 - e[:, None]) + v[:, None] * e[:, None]
    x0, x1, y0, y1 = 296, 336, 340, 392; z = np.clip(o[y0:y1, x0:x1], 0, 255).astype(np.uint8); n_, lb, st, _ = cv2.connectedComponentsWithStats((z.mean(2) > 42).astype(np.uint8)); t = np.zeros(z.shape[:2], np.uint8)          # petits points clairs entre le col et les cheveux
    for q in range(1, n_):
        if st[q, 4] < 170 and st[q, 0] > 0 and st[q, 1] > 0 and st[q, 0] + st[q, 2] < x1 - x0 and st[q, 1] + st[q, 3] < y1 - y0: t[lb == q] = 1
    if k >= 34 and t.any(): t = cv2.dilate(t, np.ones((5, 5), np.uint8)); f2 = cv2.GaussianBlur(t.astype(np.float32), (0, 0), .8)[..., None]; o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - f2) + 14 * f2
    cv2.imwrite(f"{B}/{os.path.basename(n)}", np.clip(o, 0, 255).astype(np.uint8))
