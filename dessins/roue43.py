"""Roue de la foire (épisode 43) : disque à huit cases dessiné par calcul, qui tourne derrière les personnages dans un clip déjà monté.
usage : /root/venvs/img/bin/python roue43.py <clip.mp4> <tours par seconde> [arrêt à la seconde x] [ecran]"""
import cv2, sys, os, subprocess, numpy as np
GEO = (391., 399., 180., 219., 28 / 219); ECR = (244., 651., 79., 80.5, 0.)               # dessin 768x1344 : centre, rayons, décalage du moyeu (la foire, puis l'écran de l'ordinateur)
def disque(s, geo, tours=0., f=3):                                                    # gris du disque et opacité (ellipse intérieure), sur une image de taille s
    cx, cy, rx, ry, v = geo; W, l1, l2, l3 = (200, 9, 7.4, 10) if rx > 100 else (80, 3.2, 2.4, 4.2); x0, x1, y0, y1 = int(cx - rx - 4), int(cx + rx + 5), int(cy - ry - 4), int(cy + ry + 5); Y, X = np.mgrid[y0 * f:y1 * f, x0 * f:x1 * f]; x = ((X + .5) / f - .5 - cx) / rx; y = ((Y + .5) / f - .5 - cy) / ry
    d = 1 - v * y; a, b = x * np.sqrt(1 - v * v) / d, (y - v) / d; r = np.hypot(a, b); A = (np.arctan2(b, a) / (2 * np.pi) - tours) * 8; k = np.round(A); e = r * np.abs(np.sin((A - k) * np.pi / 4)) * W   # e : distance au rayon le plus proche, en pixels
    i = np.where(np.floor(A).astype(int) % 2 == 0, 236., 128.); i = np.where((e < l1) & (np.cos((A - k) * np.pi / 4) > 0), 156., i); i = np.where((e >= l2) & (e < l3), 22., i); i = np.where(r > (.985 if W > 100 else .975), 22., i); m = (x * x + y * y <= 1).astype(np.float32)
    q = lambda z: cv2.resize(z.astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); I, M = np.zeros(s, np.float32), np.zeros(s, np.float32); I[y0:y1, x0:x1] = q(i); M[y0:y1, x0:x1] = q(m); return I, M
def visible(g, F, S, geo, seuil=42):                                                  # partie du disque qui n'est pas cachée par un personnage : ce qui ressemble au disque immobile (dessin de départ F ou disque calculé S), d'un seul tenant autour du moyeu
    cx, cy, rx, ry, v = geo; e = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(round(cx)), int(round(cy))), (int(rx) + 1, int(ry) + 1), 0, 0, 360, 1, -1); h = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(cx + 2 * rx / 180), int(cy + v * ry + 1)), (int(rx * .155), int(ry * .123)) if rx > 100 else (6, 6), 0, 0, 360, 1, -1)
    q = lambda z: cv2.GaussianBlur(np.abs(g.astype(np.float32) - z), (0, 0), 1.); D = np.minimum(np.where(cv2.GaussianBlur(np.abs(F - S), (0, 0), 1.) < 45, q(F), 255), q(S)); b = cv2.morphologyEx(((D < seuil) & (e > 0)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); o = cv2.erode(b, np.ones((5, 5), np.uint8))
    n, L = cv2.connectedComponents(o | h); keep = (L == L[int(cy + v * ry), int(cx)]).astype(np.uint8); k = cv2.dilate(keep, np.ones((5, 5), np.uint8)) & b; t = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); c = e & (1 - t) & (1 - h); K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); r = cv2.morphologyEx(c, cv2.MORPH_OPEN, K); return e & (1 - h) & (1 - (cv2.dilate(r, K) & c))      # les traits fins qui restent sont l'ancien rayon
def echelle(geo, s, d=(1344, 768)): k = max(s[1] / d[1], s[0] / d[0]); u, v = (round(d[1] * k) - s[1]) // 2, (round(d[0] * k) - s[0]) // 2; return ((geo[0] + .5) * k - .5 - u, (geo[1] + .5) * k - .5 - v, geo[2] * k, geo[3] * k, geo[4])      # même cadrage que anime.cadre : mise à l'échelle puis bords coupés
CH = np.float32([[431, 366], [437, 352], [446, 337], [454, 324], [461, 317.5], [475, 316], [500, 326], [520, 336], [524, 372]])      # chapeau du marchand dans le dessin 608x1088 : son bord gauche (5 premiers points) n'a pas de trait noir, la roue le confondrait avec une case grise
TOUR = np.float32([[389, 373], [405, 367], [430, 366], [440, 346], [454, 322], [470, 314], [500, 324], [526, 342], [526, 370], [556, 402], [556, 412], [530, 420], [500, 396], [480, 382], [440, 377], [420, 380]])
class Chapeau:                                                                        # suit le chapeau d'une image à l'autre (recalage affine sur le dessin)
    def __init__(k, F): k.F = cv2.GaussianBlur(F, (0, 0), 1.); k.A = np.float32([[1, 0, 0], [0, 1, 0]]); k.m = np.zeros(F.shape, np.uint8); cv2.fillPoly(k.m, [TOUR.astype(np.int32)], 255); k.o = (370, 300); k.b = (slice(300, 435), slice(370, 570))
    def suit(k, g):
        x, y = k.o; A = k.A.copy(); A[:, 2] += A[:, :2] @ np.float32([x, y]) - np.float32([x, y])
        try: k.r, A = cv2.findTransformECC(k.F[k.b], cv2.GaussianBlur(g.astype(np.float32), (0, 0), 1.)[k.b], A.astype(np.float32), cv2.MOTION_AFFINE, (3, 60, 1e-5), k.m[k.b], 3); A[:, 2] -= A[:, :2] @ np.float32([x, y]) - np.float32([x, y]); k.A = A
        except cv2.error: k.r = 0.
        return CH @ k.A[:, :2].T + k.A[:, 2]
def coin(g, q):                                                                      # quand il tourne la tête, le haut du chapeau part plus à gauche que le recalage : place du bout de son trait noir, avant le cercle de la roue
    w = g[311:327, 428:452] < 75; y, x = np.nonzero(w); e = [428 + x[y == k].min() + 1.2 - np.interp(311 + k, q[4::-1, 1], q[4::-1, 0]) for k in np.unique(y) if 311 + k > q[4, 1] + 1]; return min(0., float(np.median(e))) if e else 0.
def chemin(f, F, fin):
    c = cv2.VideoCapture(f); fps = c.get(5); H = Chapeau(F); Q, D, R = [], [], []
    while True:
        ok, i = c.read()
        if not ok or fin and len(Q) / fps >= fin: break
        g = cv2.cvtColor(i, 6); q = H.suit(g); Q.append(q); D.append(coin(g, q)); R.append(H.r)
    l = lambda z, e: cv2.GaussianBlur(np.float32(z).reshape(len(z), -1), (1, 6 * int(e + 1) + 1), .01, None, e, cv2.BORDER_REPLICATE) if len(z) > 1 else np.float32(z).reshape(len(z), -1)
    Q = l(Q, 1.5).reshape(-1, *CH.shape); D = l(D, 2.5)[:, 0]; Q[:, :, 0] += D[:, None] * np.float32([.05, .3, .75, 1, 1, .6, 0, 0, 0]); print("chapeau suivi", round(min(R), 3), "coin", round(float(D.min()), 1), "px"); return Q
def trait(i, q, e=2.6, f=8):                                                          # trait noir du bord gauche, comme sur le reste du chapeau
    x0, y0 = np.int32(q[:5].min(0)) - 6; x1, y1 = np.int32(q[:5].max(0)) + 7; m = np.zeros(((y1 - y0) * f, (x1 - x0) * f), np.uint8); t = np.linspace(0, 4, 40); c = np.stack([np.polyval(np.polyfit(np.arange(5), q[:5, a], 3), t) for a in (0, 1)], 1); cv2.polylines(m, [np.int32((c + .5 - (x0, y0)) * f)], False, 255, int(e * f), cv2.LINE_AA)
    a = cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255; i[y0:y1, x0:x1] = i[y0:y1, x0:x1] * (1 - a) + 14 * a
def main():
    sys.path.insert(0, "../outils_commun"); from anime import cadre
    f, w = sys.argv[1], float(sys.argv[2]); fin = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != "ecran" else 0.; ecran = "ecran" in sys.argv; c = cv2.VideoCapture(f); fps = c.get(5); s = (int(c.get(4)), int(c.get(3))); N = int(c.get(7)); geo = echelle(ECR if ecran else GEO, s); rng = np.random.default_rng(1)
    F = cv2.cvtColor(cadre("brut/g43_ecran_a.png" if ecran else "brut/g43_roue_b.png", s[1], s[0], True), 6).astype(np.float32); S = disque(s, geo)[0]; d = 1.3
    if fin: w = max(1, round(w * (fin - d / 2) * 4)) / 4 / (fin - d / 2)                # la roue ralentit et s'arrête à « fin », une case pile en haut comme sur le dessin
    angle = lambda t: w * t if not fin or t < fin - d else w * (fin - d) + w * (min(t, fin) - fin + d) - w * (min(t, fin) - fin + d) ** 2 / (2 * d)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{s[1]}x{s[0]}", "-r", str(fps), "-i", "-", "-i", f, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f + ".tmp.mp4"], stdin=subprocess.PIPE); n = 0; B = rng.normal(0, 2, s); H = None if ecran else chemin(f, F, fin)
    while True:
        ok, i = c.read()
        if not ok: break
        if not fin or n / fps < fin:
            g = cv2.cvtColor(i, 6); m = visible(g, F, S, geo)
            if ecran: h = np.ones(s, np.uint8); h[552:, 206:] = 0; m |= h; h = cv2.connectedComponentsWithStats(1 - m, connectivity=8); m = 1 - (h[1] == 1 + int(np.argmax(h[2][1:, 4]))).astype(np.uint8) if h[0] > 1 else m; cv2.ellipse(m, (int(geo[0]), int(geo[1] + geo[4] * geo[3] + 1)), (6, 6), 0, 0, 360, 0, -1)      # à l'écran, seule la main passe devant la roue
            if H is not None: q = H[min(n, len(H) - 1)]; z = np.zeros(s, np.uint8); cv2.fillPoly(z, [np.int32(q * 16)], 1, cv2.LINE_8, 4); m = cv2.dilate(m, np.ones((3, 3), np.uint8)) & (1 - z)      # un pixel de plus sous les contours noirs : pas de liseré clair
            m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7); T, A = disque(s, geo, angle(n / fps), 2); a = (m * A)[..., None]; i = (i * (1 - a) + np.clip(T + B, 0, 255)[..., None] * a).astype(np.float32); H is not None and trait(i, q); i = i.round().clip(0, 255).astype(np.uint8)
        p.stdin.write(i.tobytes()); n += 1
    p.stdin.close(); p.wait(); os.replace(f + ".tmp.mp4", f); print("roue", f, n, "images,", round(w, 3), "tour par seconde")
if __name__ == "__main__": main()
