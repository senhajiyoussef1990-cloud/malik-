"""Épisode 42, corrections image par image avant retouche.py : queue du mouton effacée (s42_ouv), bouche de l'aubergiste nette (ard_a).
usage : /root/venvs/img/bin/python net42.py"""
import glob, cv2, numpy as np
D = "film/ici/"; HAUT = 4
def queue(i):
    """la touffe claire à gauche du pantalon : remplacée par les planches du mur prises 56 px plus bas (elles sont verticales)"""
    x0, y0, x1, y1 = 66, 686, 134, 776; w = i[y0:y1, x0:x1].astype(int); m = ((w[..., 2] - w[..., 0] < 42) & (w[..., 1] - w[..., 0] < 14) & (w.min(2) > 84)).astype(np.uint8); n, L, st, ce = cv2.connectedComponentsWithStats(m, connectivity=4)
    k = [q for q in range(1, n) if st[q, 4] > 25 and st[q, 1] > 3 and 706 < y0 + ce[q][1] < 752]                    # la manchette, elle, sort de la fenêtre par le haut
    if not k: return i
    m = np.isin(L, k).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); r = np.flatnonzero(m.any(1)); d = np.array([np.flatnonzero(m[y]).max() if m[y].any() else -1 for y in range(m.shape[0])]); d[:r[0]] = d[r[0]]; d[r[-1] + 1:] = d[r[-1]]
    g = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); g[:max(0, r[0] - HAUT)] = 0; g = g * (np.arange(m.shape[1])[None] <= d[:, None] + 1); g = cv2.GaussianBlur(g.astype(np.float32), (0, 0), .7)[..., None]
    t = i[y0 + 58:y1 + 58, x0:x1].astype(np.float32); b = np.median(i[y0:y1, x0:x0 + 10].reshape(-1, 3), 0); rouge = cv2.erode((t[..., 2] - t[..., 0] > 74).astype(np.uint8), np.ones((3, 3), np.uint8))
    for y in range(len(t)):                                                                                       # plus bas, le pantalon commence parfois plus à gauche : là, couleur du mur
        if rouge[y].any(): t[y, max(0, np.flatnonzero(rouge[y]).min() - 8):] = b
    o = i.copy(); o[y0:y1, x0:x1] = (i[y0:y1, x0:x1] * (1 - g) + t * g).round().astype(np.uint8); return o
def bouche(i):
    """bouche ouverte : l'intérieur (dents mal dessinées) devient un noir uni, dans le contour d'origine"""
    x0, y0, x1, y1 = 384, 388, 462, 440; w = i[y0:y1, x0:x1]; k = 6; G = cv2.resize(cv2.cvtColor(w, cv2.COLOR_BGR2GRAY), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); s = (G < 185).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
    n, L, st, _ = cv2.connectedComponentsWithStats(1 - s, connectivity=4); H, W = s.shape; f = np.zeros_like(s)
    for q in range(1, n):
        x, y, l, h, a = st[q]
        if x > 0 and y > 0 and x + l < W and y + h < H and a < 700 * k * k and L[(398 - y0) * k, (432 - x0) * k] != q: f[L == q] = 1       # le point (432, 398) est la joue, au-dessus de la lèvre
    if not f.any(): return i
    E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r * k + 1, r * k + 1)); f = cv2.morphologyEx(f | cv2.dilate(f, E(6)) & (G < 130).astype(np.uint8), cv2.MORPH_CLOSE, E(5)); f = cv2.morphologyEx(f, cv2.MORPH_OPEN, E(3)).astype(np.float32)
    f = cv2.resize(cv2.GaussianBlur(f, (0, 0), k * .5), (W // k, H // k), interpolation=cv2.INTER_AREA)[..., None]; o = i.copy(); o[y0:y1, x0:x1] = np.minimum(w, w * (1 - f) + 12 * f).round().astype(np.uint8); return o
for n, fait in (("s42_ouv", queue), ("ard_a", bouche)):
    for p in sorted(glob.glob(f"{D}{n}/*.png"))[6 if n == "s42_ouv" else 0:]: cv2.imwrite(p, fait(cv2.imread(p)))
    print("ok", n)
