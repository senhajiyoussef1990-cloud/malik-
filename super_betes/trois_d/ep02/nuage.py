"""nuage.py film.mp4 sortie.mp4 [début fin] : petit nuage vert qui pue (Gilbert). Bouffées molles + bruit fractal qui dérive ; un réglage par plan pour respecter les coupes."""
import sys, subprocess, numpy as np, cv2
W, H, F = 480, 270, 24; r = np.random.default_rng(6); Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
def lis(a, b, x): k = min(1, max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k)
def bruit():   # texture fractale périodique
    o = 0
    for k, s in enumerate((64, 32, 16, 8, 4)): b = cv2.resize(np.tile(r.random((512 // s, 512 // s)).astype(np.float32), (3, 3)), (1536, 1536), interpolation=cv2.INTER_CUBIC)[512:1024, 512:1024]; o = o + b * .50 ** k
    o -= o.mean(); return np.pad(o / o.std(), ((0, 1), (0, 1)), 'wrap')
A, B, C = bruit(), bruit(), bruit()
def lire(T, x, y): return cv2.remap(T, (x % 512).astype(np.float32), (y % 512).astype(np.float32), cv2.INTER_LINEAR)
# (début du plan, fin, 1re bouffée, dernière, origine, dérive par s, rayon départ, croissance, force) en pixels 1920x1080
PLANS = [(78.2, 85.8, 82.25, 84.6, (1075, 560), (74, -62), 34, 50, 1.9), (85.8, 88.7, 83.6, 87.4, (-60, 800), (150, -62), 84, 50, .48)]
P = [[(a + (b - a) * (i / 21) ** 1.15, r.normal(size=2) * .30, r.random() * 6.28, .75 + .5 * r.random()) for i in range(22)] for _, _, a, b, *_ in PLANS]
def densite(k, t):
    _, _, a, b, O, V, r0, g, f = PLANS[k]; D = np.zeros((H, W), np.float32)
    for n, v, ph, m in P[k]:
        u = t - n
        if u <= 0: continue
        s = (r0 + g * u ** .75) / 4; q = 1.0 * (1 - np.exp(-1.1 * u)) / 1.1 + .45 * u   # part vite puis flotte
        x = (O[0] + (V[0] * (1 + v[0]) * q * 1.5 + 14 * np.sin(1.3 * u + ph))) / 4; y = (O[1] + V[1] * (1 + v[1]) * q * 1.5 + 10 * np.cos(1.1 * u + ph)) / 4
        D += m * f * lis(0, .5, u) * (1 - lis(3.2, 5.5, u)) * (r0 / 4 / s) ** .75 * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * s * s))
    if D.max() < .004: return None
    wx, wy = 16 * lire(B, X * .8 + 9 * t, Y * .8 + 6 * t), 16 * lire(C, X * .8 - 7 * t, Y * .8 + 8 * t); n = lire(A, X * 1.15 + wx - 9 * t, Y * 1.15 + wy + 11 * t)
    return D * (.10 + 1.0 / (1 + np.exp(-2.0 * (n - .05))))
def pose(im, t):
    for k, p in enumerate(PLANS):
        if p[0] <= t < p[1]:
            D = densite(k, t)
            if D is None: return im
            a = 1 - np.exp(-1.5 * D); h = np.clip(.45 + 1.1 * (cv2.GaussianBlur(D, (0, 0), 1.5) - cv2.GaussianBlur(np.roll(D, (6, 4), (0, 1)), (0, 0), 5)), 0, 1)   # bords éclairés d'en haut
            c = np.stack([108 + 66 * h, 146 + 66 * h, 34 + 36 * h], -1).astype(np.float32); g = lambda z: cv2.resize(cv2.GaussianBlur(z, (0, 0), 1.6), (1920, 1080), interpolation=cv2.INTER_CUBIC)
            a = np.clip(g(a.astype(np.float32)) * .84, 0, .84)[..., None]; L = im.mean(-1, keepdims=True) / 128; c = g(c) * (.62 + .38 * np.clip(L, .3, 1.5)); return im * (1 - a) + c * a
    return im
if __name__ == '__main__':
    film, out = sys.argv[1:3]; deb, c = 0, []
    if len(sys.argv) > 3: deb = float(sys.argv[3]); c = ['-ss', sys.argv[3], '-t', str(float(sys.argv[4]) - deb)]
    E = subprocess.Popen(['ffmpeg', '-v', 'error', *c, '-i', film, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); S = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '24', '-i', '-', *c, '-i', film, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'copy' if not c else 'aac', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE); i = 0
    while len(b := E.stdout.read(1920 * 1080 * 3)) == 1920 * 1080 * 3:
        t = deb + (i + .5) / F; i += 1
        if any(p[0] <= t < p[1] and t > p[2] for p in PLANS): b = pose(np.frombuffer(b, np.uint8).reshape(1080, 1920, 3).astype(np.float32), t).clip(0, 255).astype(np.uint8).tobytes()
        S.stdin.write(b)
    S.stdin.close(); S.wait(); print('NUAGE', out, i)
