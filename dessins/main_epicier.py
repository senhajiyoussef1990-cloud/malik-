"""Main droite de l'épicier vue de dos : dessin de main_dos_nb_1 (il avait deux pouces) → le pouce de gauche devient un petit doigt ; sortie : zones/main_epicier_dos.png (BGRA)"""
import cv2, sys, numpy as np
K = 4; b = cv2.imread(sys.argv[1]); im = cv2.resize(b, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
def courbe(P, n=24):
    P = np.array([P[0]] + P + [P[-1]], np.float64); r = []
    for a, p, q, d in zip(P, P[1:], P[2:], P[3:]):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; r.append(.5 * (2 * p + (q - a) * t + (2 * a - 5 * p + 4 * q - d) * t ** 2 + (3 * p - a - 3 * q + d) * t ** 3))
    return np.vstack(r + [P[-1:]])
i_ = lambda P: np.round((np.array(P) + .5) * K).astype(np.int32)
cv2.fillPoly(im, [i_([(60, 140), (180, 140), (180, 152), (176, 200), (172.5, 292), (172.5, 345), (60, 345)])], (255, 255, 255)); cv2.fillPoly(im, [i_([(160, 246), (182, 246), (182, 292), (160, 292)])], (255, 255, 255))   # pouce en trop
bord = courbe([(183, 148), (176, 172), (163, 200), (154, 232), (147, 270), (143, 310), (141, 350), (143, 378), (151, 393), (163, 394), (172, 384), (176.5, 366)])
cv2.fillPoly(im, [i_(np.vstack([bord, [(177, 300), (184, 200)]]))], (255, 255, 255)); cv2.polylines(im, [i_(bord)], False, (6, 6, 6), 6 * K, cv2.LINE_AA)
cv2.polylines(im, [i_(courbe([(176.5, 372), (175, 330), (176.5, 292), (178, 284)]))], False, (6, 6, 6), 5 * K, cv2.LINE_AA)
for P in ([(150, 334), (157, 331), (164, 333)], [(151, 340), (158, 339), (164, 340)], [(148, 383), (150, 377), (157, 375), (164, 378), (166, 383)]): cv2.polylines(im, [i_(courbe(P))], False, (20, 20, 20), int(2.2 * K), cv2.LINE_AA)
im = cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA)[96:]                                                              # poignet coupé à 96 : l'avant-bras est tracé à part
g = im.min(2); f = np.zeros((g.shape[0] + 2, g.shape[1] + 2), np.uint8); h = im.copy(); h[0] = 6                                # la ligne du haut ferme le contour pour le remplissage
for p in ((0, g.shape[0] - 1), (g.shape[1] - 1, g.shape[0] - 1), (3, 5), (g.shape[1] - 4, 5)): cv2.floodFill(h, f, p, (0, 0, 0), (60,) * 3, (60,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
m = (f[1:-1, 1:-1] == 0).astype(np.uint8); m = cv2.erode(m, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)
c = im.astype(np.float32); c = np.where(c > 200, 244, c); cv2.imwrite(sys.argv[2], np.dstack([c, a * 255]).round().clip(0, 255).astype(np.uint8))
