"""Prépare un plan muet animé ici (anime.py) pour le doublage : couleurs ramenées à celles du dessin de départ, puis ouverture de la bouche mesurée image par image.
usage : /root/venvs/img/bin/python bouche.py <dossier d'images> <sortie.mp4> [nez_x nez_y] [côté=gauche|droite|deux]      nez_x nez_y : place du nez sur la première image (le plan reste muet sans eux)"""
import cv2, glob, sys, json, subprocess, numpy as np
def couleurs(V):
    """la même pièce, la même lumière du début à la fin : gain par couleur mesuré sur ce qui ne bouge pas"""
    r = cv2.GaussianBlur(V[0], (0, 0), 3).astype(np.float32); G = []
    for a in V:
        b = cv2.GaussianBlur(a, (0, 0), 3).astype(np.float32); d = np.abs(b - r).max(2); m = (d < 22) & (r.max(2) > 25)
        G.append([np.sum(r[m][:, c] * b[m][:, c]) / np.sum(b[m][:, c] ** 2) for c in range(3)])
    G = np.array(G); k = np.ones(9) / 9; G = np.stack([np.convolve(np.pad(G[:, c], 4, "edge"), k, "valid") for c in range(3)], 1); print("couleurs, correction la plus forte", f"{np.abs(G - 1).max():.1%}")
    return [np.clip(a * g, 0, 255).round().astype(np.uint8) for a, g in zip(V, G)]
def bouche(V, x, y, cote, fen=None):
    """taille de l'intérieur de la bouche (rose ou rouge sombre) sous le nez suivi d'image en image ; mesures faites à 704 de large ; fen : [dx0, dy0, dx1, dy1] fenêtre autour du nez, pour une bouche qui remonte plus haut que lui"""
    k = 704 / V[0].shape[1]; pos = np.array([x, y], float) * k; g, d = {"gauche": (190, 70), "droite": (70, 190), "deux": (130, 130)}[cote]; R = []
    for a in V:
        a = cv2.resize(a, None, fx=k, fy=k); n = cv2.morphologyEx((cv2.erode(a.max(2), np.ones((3, 3))) < 70).astype(np.uint8), cv2.MORPH_OPEN, np.ones((17, 17))); c, _, st, ce = cv2.connectedComponentsWithStats(n)
        K = [i for i in range(1, c) if 500 < st[i, 4] < 6000 and abs(ce[i] - pos).max() < 70]
        if K: pos = ce[min(K, key=lambda i: abs(ce[i] - pos).sum())]
        X, Y = map(int, pos); z = (a[Y + fen[1]:Y + fen[3], X + fen[0]:X + fen[2]] if fen else a[Y + 15:Y + 165, max(0, X - g):X + d]).astype(int); B, G, r = z[..., 0], z[..., 1], z[..., 2]
        m = cv2.morphologyEx(((r - G > 22) & (B >= G - 6) & (r < 230)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))); c, _, s, _ = cv2.connectedComponentsWithStats(m)
        R.append(int(m.sum()) if fen else max([s[i, 4] for i in range(1, c) if s[i, 0] > 0 and s[i, 1] > 0 and s[i, 0] + s[i, 2] < m.shape[1] and s[i, 1] + s[i, 3] < m.shape[0]] or [0]))
    R = np.convolve(np.pad(np.array(R, float), 1, "edge"), [.25, .5, .25], "valid"); return np.clip(R / np.percentile(R[R > R.max() * .1], 80), 0, 1) ** .7
if __name__ == "__main__":
    A = [a for a in sys.argv[1:] if "=" not in a]; o = dict(a.split("=") for a in sys.argv[1:] if "=" in a); V = couleurs([cv2.imread(f) for f in sorted(glob.glob(A[0] + "/*.png"))]); h, l = V[0].shape[:2]
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{l}x{h}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", A[1]], stdin=subprocess.PIPE); [q.stdin.write(a.tobytes()) for a in V]; q.stdin.close(); q.wait()
    if len(A) > 3: b = bouche(V, float(A[2]), float(A[3]), o.get("côté", "gauche")); json.dump([round(float(x), 3) for x in b], open(A[1].replace(".mp4", ".bouche.json"), "w")); print("bouche ouverte sur", f"{(b > .3).mean():.0%}", "des images")
