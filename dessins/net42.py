"""Épisode 42, corrections image par image avant retouche.py : queue du mouton effacée (s42_ouv), bouche de l'aubergiste nette (ard_a).
usage, une seule fois après decode : /root/venvs/img/bin/python net42.py s42_ouv|ard_a|filc …"""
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
def yeux(F):
    """client de la file (filc) : les pupilles s'effacent ou bavent ; hors des clignements, l'intérieur des yeux vient de l'image 3, posé sur la monture suivie image par image"""
    V = [cv2.imread(p) for p in F[:72]]; g = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(np.float32); R = V[3]; O = []
    for cx, cy, rx, ry, ex, ey, ax, ay in ((440, 378, 25, 28, 440, 378, 20, 23), (385, 378, 23, 27, 389.5, 377, 8.5, 13)):
        m = 6; x0, y0, x1, y1 = int(cx - rx - m), int(cy - ry - m), int(cx + rx + m), int(cy + ry + m); T = g(R)[y0:y1, x0:x1]; yy, xx = np.mgrid[y0:y1, x0:x1]; d = np.hypot((xx - cx) / rx, (yy - cy) / ry); M = ((d > .74) & (d < 1.16)).astype(np.float32); D = []; k = 16
        for i in V:
            c = cv2.matchTemplate(g(i)[y0 - k:y1 + k, x0 - k:x1 + k], T, cv2.TM_SQDIFF, mask=M); u, v = cv2.minMaxLoc(c)[2]; u, v = min(max(u, 1), 2 * k - 1), min(max(v, 1), 2 * k - 1); q = lambda a, b, e: (a - e) / (2 * (a - 2 * b + e) + 1e-9); D.append((u - k + q(c[v, u - 1], c[v, u], c[v, u + 1]), v - k + q(c[v - 1, u], c[v, u], c[v + 1, u])))
        D = np.array(D); D = np.stack([np.convolve(np.pad(D[:, z], 2, "edge"), [.1, .2, .4, .2, .1], "valid") for z in (0, 1)], 1); print("monture", D[::10].round(1).tolist())
        Y, X = np.mgrid[:R.shape[0], :R.shape[1]]; Z = np.clip((1 - np.hypot((X - ex) / ax, (Y - ey) / ay)) * min(ax, ay) + .5, 0, 1).astype(np.float32)
        for i in range(len(V)):
            if i in (0, 1, 2, 3, 21, 22, 23, 50, 51, 52, 72, 73, 74, 75): continue
            A = np.float32([[1, 0, D[i, 0]], [0, 1, D[i, 1]]]); z = cv2.warpAffine(Z, A, Z.shape[::-1])[..., None]; e = cv2.warpAffine(R, A, Z.shape[::-1], flags=cv2.INTER_CUBIC); V[i] = (V[i] * (1 - z) + e * z).round().astype(np.uint8)
    return V
if __name__ == "__main__":
    import sys
    for n in sys.argv[1:]:
        F = sorted(glob.glob(f"{D}{n}/*.png"))
        for p, i in zip(F, yeux(F)) if n == "filc" else [(p, {"s42_ouv": queue, "ard_a": bouche}[n](cv2.imread(p))) for p in F[6 if n == "s42_ouv" else 0:]]: cv2.imwrite(p, i)
        print("ok", n)
