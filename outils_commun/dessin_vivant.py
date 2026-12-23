"""Donne vie aux poses dessinées SANS les déformer : chaque partie dessinée (corps, tête, oreilles, avant-bras) tourne, rigide, autour de son articulation.
Les expressions et les gestes restent des dessins différents (voir dessin_anime.py). Pas de montée ni de descente du corps, pas d'ombre au sol."""
import cv2, numpy as np, math, subprocess
from scipy import ndimage as ndi
from dessin_anime import detoure, accorde, change

def masque_diff(a, b, seuil=22, marge=2, mini=400, bouche=True):
    """zone où deux dessins diffèrent (la tête, une oreille…), nettoyée : bool"""
    d = cv2.GaussianBlur(np.abs(a.astype(np.float32) - accorde(a, b)).max(2), (0, 0), 1.) > seuil
    d = ndi.binary_closing(np.pad(d, 12), iterations=6)[12:-12, 12:-12]
    if bouche: d = ndi.binary_fill_holes(d)
    lab, n = ndi.label(d)
    if n: t = ndi.sum(d, lab, range(1, n + 1)); d = np.isin(lab, 1 + np.where(t > mini)[0])
    return ndi.binary_dilation(d, iterations=marge)
def polygone(forme, pts):
    m = np.zeros(forme[:2], np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1); return m.astype(bool)
def disque(forme, c, r):
    m = np.zeros(forme[:2], np.uint8); cv2.circle(m, c, r, 1, -1); return m.astype(bool)
def calque(rgba, m, flou=.7): return rgba * cv2.GaussianBlur(m.astype(np.float32), (0, 0), flou)[..., None]

def rot(pivot, deg):
    """rotation (degrés, sens horaire à l'écran) autour d'un point : matrice 3x3"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); x, y = pivot
    return np.array([[c, -s, x - c * x + s * y], [s, c, y - s * x - c * y], [0, 0, 1]])
def place(x, y, k, pied): return np.array([[k, 0, x - k * pied[0]], [0, k, y - k * pied[1]], [0, 0, 1.]])
def pose_calque(im, src, M):
    """colle un calque (BGRA prémultiplié) dans l'image, uniquement dans son cadre utile"""
    h, w = src.shape[:2]; H, W = im.shape[:2]; bb = getattr(pose_calque, "bb", None)
    if bb is None: bb = pose_calque.bb = {}
    if id(src) not in bb:
        ys, xs = np.where(src[..., 3] > 1); bb[id(src)] = (max(0, xs.min() - 2), max(0, ys.min() - 2), min(w, xs.max() + 3), min(h, ys.max() + 3), src)
    x0, y0, x1, y1, _ = bb[id(src)]; p = M @ np.array([[x0, x1, x0, x1], [y0, y0, y1, y1], [1, 1, 1, 1.]])
    X0, Y0, X1, Y1 = max(0, int(p[0].min()) - 2), max(0, int(p[1].min()) - 2), min(W, int(p[0].max()) + 3), min(H, int(p[1].max()) + 3)
    if X1 <= X0 or Y1 <= Y0: return
    A = M @ np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1.]]); A[0, 2] -= X0; A[1, 2] -= Y0
    r = np.clip(cv2.warpAffine(src[y0:y1, x0:x1], A[:2], (X1 - X0, Y1 - Y0), flags=cv2.INTER_CUBIC), 0, 255)
    z = im[Y0:Y1, X0:X1]; z *= 1 - r[..., 3:] / 255.; z += r[..., :3]

# ------------------------------------------------------------------ mouvements
def cles(t, *k):
    """valeurs clés (instant, valeur) reliées en douceur (départ et arrivée ralentis)"""
    if t <= k[0][0]: return k[0][1]
    for (a, u), (b, v) in zip(k, k[1:]):
        if t < b: q = (t - a) / (b - a); q = q * q * (3 - 2 * q); return u + (v - u) * q
    return k[-1][1]
def voix(f, fps=30, lisse=1.6):
    """énergie de la voix image par image, entre 0 et 1 (la tête marque les mots appuyés)"""
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True).stdout; a = np.frombuffer(b, np.float32); n = 24000 // fps
    e = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); e = ndi.gaussian_filter1d(e, lisse); return np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1.15)
def lire_env(e, t, fps=30):
    i = t * fps; j = int(math.floor(i)); g = lambda k: float(e[k]) if 0 <= k < len(e) else 0.
    return g(j) + (g(j + 1) - g(j)) * (i - j)
