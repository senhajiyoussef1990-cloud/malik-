"""Lecture fluide d'un plan animé : position continue dans le plan (jamais d'arrêt sec ni d'aller-retour nerveux) et images intermédiaires calculées entre deux dessins voisins. Utilisé par double.py et narre.py."""
import cv2, os, subprocess, numpy as np
FS = 60; SEUIL = 260                                                                          # images par seconde du résultat
def images(P):
    c = cv2.VideoCapture(P); V = []
    while True:
        o, a = c.read()
        if not o: return V
        V.append(a)
def dessins(V):
    """numéros des vrais dessins : Grok montre souvent le même dessin deux ou trois images de suite, ces répétitions sont sautées"""
    p = [cv2.resize(a, None, fx=.35, fy=.35, interpolation=cv2.INTER_AREA).astype(np.int16) for a in V]; D = np.array([0.] + [np.abs(p[i] - p[i - 1]).mean() for i in range(1, len(V))]); K = [0]
    for i in range(1, len(V)):
        if D[i] >= .34 * D[max(1, i - 2):i + 3].max() or i == len(V) - 1: K.append(i)
    return np.array(K)
class Plan:
    """V : images du plan ; self(x) : l'image à la position x (x = 12,4 : entre la 12e et la 13e)"""
    def __init__(s, V):
        s.K = dessins(V); s.V = V = [V[k] for k in s.K]; s.h, s.l = V[0].shape[:2]; s.F = {}; s.D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); s.D.setFinestScale(1); s.X, s.Y = np.meshgrid(np.arange(s.l, dtype=np.float32), np.arange(s.h, dtype=np.float32))
    def flot(s, i):
        if i not in s.F:
            if len(s.F) > 6: s.F.pop(next(iter(s.F)))
            a, b = (cv2.cvtColor(s.V[k], cv2.COLOR_BGR2GRAY) for k in (i, i + 1)); d = cv2.absdiff(s.V[i], s.V[i + 1]).max(2) > 5; y, x = np.where(d)
            if len(y) < 50: s.F[i] = None
            else:
                m = 24; z = max(0, y.min() - m), min(s.h, y.max() + m), max(0, x.min() - m), min(s.l, x.max() + m); a, b = (np.ascontiguousarray(q[z[0]:z[1], z[2]:z[3]]) for q in (a, b))                                # seule la partie qui bouge est calculée
                s.F[i] = (z, s.D.calc(a, b, None), s.D.calc(b, a, None)) if min(a.shape) >= 48 else None
                if s.F[i]: s.F[i] += (s.rapide(i, *s.F[i]),)
        return s.F[i]
    def deux(s, i, u, z, A, B):
        (y0, y1, x0, x1) = z; X, Y = s.X[:y1 - y0, :x1 - x0], s.Y[:y1 - y0, :x1 - x0]; G0 = -(1 - u) * u * A + u * u * B; G1 = (1 - u) ** 2 * A - u * (1 - u) * B
        return (cv2.remap(s.V[k][y0:y1, x0:x1], X + G[..., 0], Y + G[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) for k, G in ((i, G0), (i + 1, G1)))
    def rapide(s, i, z, A, B):
        """endroits où le geste est trop grand pour être deviné (jambe, bras lancé) : on y garde les dessins d'origine"""
        a, b = s.deux(i, .5, z, A, B); m = cv2.morphologyEx((np.abs(a - b).max(2) > 48).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); g = cv2.dilate(m, np.ones((19, 19), np.uint8)); n, L, st, _ = cv2.connectedComponentsWithStats(g); r = np.zeros(m.shape, np.uint8)
        for q in range(1, n):
            if m[L == q].sum() > SEUIL: r[L == q] = 1
        return cv2.GaussianBlur(cv2.dilate(r, np.ones((21, 21), np.uint8)).astype(np.float32), (0, 0), 7)[..., None] if r.any() else None
    def __call__(s, x):
        x = float(np.interp(x, s.K, np.arange(len(s.K)))); i = min(int(x), len(s.V) - 2); u = x - i
        if u < .04: return s.V[i]
        if u > .96: return s.V[i + 1]
        f = s.flot(i)
        if f is None: return s.V[i if u < .5 else i + 1]
        z, A, B, R = f; y0, y1, x0, x1 = z; a, b = s.deux(i, u, z, A, B)
        e = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 2); p = np.clip((e - 22) / 30, 0, 1)[..., None]; w = u * (1 - p) + (u > .5) * p; r = s.V[i if u < .5 else i + 1].copy(); c = a * (1 - w) + b * w
        if R is not None: c = c * (1 - R) + r[y0:y1, x0:x1] * R
        r[y0:y1, x0:x1] = np.clip(c, 0, 255).round().astype(np.uint8); return r          # là où les deux dessins ne s'accordent pas (bouche qui s'ouvre) : le plus proche, jamais un mélange
Q = 8; VIT = np.arange(-9, 10)                                                                # huitièmes d'image ; vitesses par 1/24 s
ALLURE = {0: .5, 1: .5, 2: .45, 3: .35, 4: .16, 5: .03, 6: 0., 7: 0., 8: 0., 9: .04}; CHANGE = (0, .12, .3)       # le geste garde sa vitesse naturelle (0,6 à 1,1) ; changer d'allure coûte cher : jamais de ralenti puis d'accéléré pour courir après la bouche
def suivre(src, but, permis, cap, force=1.):
    """position (en images) à chaque 1/24 s : allure régulière d'abord, bouche accordée à la voix ensuite ; les demi-tours sont rares et amortis"""
    N = (len(src) - 1) * Q + 1; g = np.arange(N) / Q; S = np.interp(g, np.arange(len(src)), src); T = len(but); nv = len(VIT); INF = 1e9; pv = np.array([ALLURE[abs(v)] + (.02 if v < 0 else 0) for v in VIT])
    ok = lambda t: np.interp(g, np.arange(len(src)), permis[t].astype(float)) > .5
    def emi(t): return force * (np.abs(S - but[t]) * .8 if but[t] > .12 else np.maximum(0, S - .16) * 1.6) + np.where(ok(t), 0, 4) + (0 if np.isnan(cap[t]) else .1 * np.abs(g - cap[t]) / max(4, permis[t].sum()))
    C = np.full((nv, N), INF); C[:] = emi(0) * 2 + pv[:, None]; O = np.zeros((T, nv, N), np.int8)
    for t in range(1, T):
        E = emi(t) * (4 if t >= T - 5 else 1); D = np.full((nv, N), INF)
        for k, v in enumerate(VIT):
            best = np.full(N, INF); qui = np.zeros(N, np.int8)
            for dk in (-2, -1, 0, 1, 2):
                j = k + dk
                if 0 <= j < nv: c = C[j] + CHANGE[abs(dk)]; m = c < best; best[m] = c[m]; qui[m] = j
            z = np.full(N, INF); w = np.zeros(N, np.int8)
            if v >= 0: z[v:] = best[:N - v]; w[v:] = qui[:N - v]
            else: z[:v] = best[-v:]; w[:v] = qui[-v:]
            D[k] = z + E + pv[k]; O[t, k] = w
        C = D
    k, i = np.unravel_index(C.argmin(), C.shape); f = [i]
    for t in range(T - 1, 0, -1): j = O[t, k, i]; i -= VIT[k]; k = j; f.append(i)
    x = np.array(f[::-1]) / Q; n = np.pad(x, 3, "edge"); return np.convolve(n, [.06, .12, .2, .24, .2, .12, .06], "valid")
def balade(n, T, vite=.82):
    """plan sans parole étalé sur T instants de 1/24 s : vitesse régulière, demi-tours amortis"""
    if (n - 1) / T > 1.05: return np.minimum(np.arange(T, dtype=float), n - 1)                                                          # plan plus long que la réplique : vitesse d'origine, la fin n'est pas montrée
    k = 1 if (n - 1) / T >= .7 else T * vite / (n - 1); u = np.linspace(0, k, T); x = np.abs((u + 1) % 2 - 1)      # plan trop court pour la réplique : vitesse naturelle et retour en douceur, jamais de ralenti
    if k == 1: return x * (n - 1)
    r = .12; x = np.where(x < r, x * x / (2 * r) + r / 2, x); x = np.where(x > 1 - r, 1 - ((1 - x) ** 2 / (2 * r) + r / 2), x); x[u < r] = np.interp(u[u < r], [0, r], [0, r]); return x * (n - 1)
def a60(x): T = len(x); t = np.arange(int(round(T * FS / 24))) * 24 / FS; return np.interp(t, np.arange(T), x)
def ecris(vue, X, l, h, son, sr, O):
    """vue(k) : l'image numéro k du résultat"""
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{l}x{h}", "-r", str(FS), "-i", "-", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", son, "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", O + ".tmp.mp4"], stdin=subprocess.PIPE)
    [q.stdin.write(vue(k).tobytes()) for k in range(X)]; q.stdin.close(); assert q.wait() == 0, O; os.replace(O + ".tmp.mp4", O)  # un calcul interrompu ne laisse jamais un plan coupé
def bilan(x): v = np.diff(x); s = np.sign(v[np.abs(v) > .1]); return f"demi-tours {int((np.diff(s) != 0).sum())}, vitesse de {v.min():.2f} à {v.max():.2f}, à-coup le plus fort {np.abs(np.diff(v)).max():.2f}, immobile {np.mean(np.abs(v) < .08):.0%}"
