# Montage générique : python montage.py plan_xxx dossier_images sortie.mp4 [numéros de plans]   (PAS=n : une image sur n, pour contrôler)
import cv2, numpy as np, subprocess, sys, os, importlib, glob
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); D_ = importlib.import_module(sys.argv[1]); S, T, H, FIN = D_.S, D_.T, D_.H, D_.FIN; TITRES = getattr(D_, 'TITRE_EPISODE', ('SUPER-BÊTES', 'ÉPISODE 2  ·  LES ARNAQUEURS'))
cv2.setNumThreads(1); REP, SORTIE = sys.argv[2:4]; SEULS = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(S)); W, H_, FPS = 1920, 1080, 24
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; PAS = int(os.environ.get('PAS', 1))
def police(poids, t): f = ImageFont.truetype(SB + 'anim/fonts/Montserrat.ttf', t); f.set_variation_by_axes([dict(Black=900, SemiBold=600)[poids]]); return f
def lis(a, b, x): k = min(1, max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k)
def doux(n, s, g): r = np.random.default_rng(g); t = np.arange(n) / FPS; return s * sum(a * np.sin(2 * np.pi * f * t + p) for a, f, p in zip((1, .55, .28, .10), (.23, .61, 1.27, 2.9), r.random(4) * 6.28))
rng = np.random.default_rng(2); YY, XX = np.mgrid[0:H_, 0:W].astype(np.float32)
nuage = cv2.resize(cv2.GaussianBlur(rng.random((40, 120)).astype(np.float32), (0, 0), 3), (W * 3, H_), interpolation=cv2.INTER_CUBIC); nuage = (nuage - nuage.min()) / np.ptp(nuage); bande = np.clip(1.15 - np.abs(YY / H_ - .52) * 2.1, 0, 1)[..., None]
NB = 46; PX, PY, PZ, PV = rng.random(NB) * W, rng.random(NB) * H_, .4 + rng.random(NB) ** 2 * 2.2, rng.random((NB, 2)) * 6.28
vign = 1 - .34 * np.clip(np.hypot((XX - W / 2) / (W * .62), (YY - H_ / 2) / (H_ * .72)) - .35, 0, 1)[..., None] ** 1.5; grains = [cv2.resize(rng.normal(size=(H_ // 2, W // 2)).astype(np.float32), (W, H_))[..., None] for _ in range(6)]
RAYS = np.zeros((H_, W * 2), np.float32); rr = np.random.default_rng(12); y2, x2 = np.mgrid[0:H_, 0:W * 2].astype(np.float32)
for k in range(18): c0 = W * 2 * (k + .5) / 18 + rr.normal() * 60; la = 26 + rr.random() * 70; RAYS += (.35 + .65 * rr.random()) * np.exp(-((x2 + y2 * .42 - c0 - 200) / la) ** 2)
RAYS = cv2.GaussianBlur(RAYS, (0, 0), 14) * np.clip(1.05 - y2 / H_ * 1.05, 0, 1) ** .8
# lumière selon l'heure : gain (B, V, R), brume (B, V, R) et force, rayons (B, V, R)
JOUR = dict(matin=((1.13, 1.05, .97), (196, 198, 184), 1.5, (20, 26, 27)), midi=((1.12, 1.15, 1.17), (176, 192, 180), 1.0, (18, 27, 30)), aprem=((1.08, 1.13, 1.18), (150, 190, 205), 1.1, (17, 32, 40)), soir=((.80, .98, 1.24), (96, 150, 215), 1.35, (10, 27, 46)), nuit=((.74, .50, .36), (92, 62, 44), 1.0, (8, 6, 4)))
def lumiere(a, b, k):
    ordre = ['matin', 'midi', 'aprem', 'soir', 'nuit']; i, j = ordre.index(a), ordre.index(b); x = i + (j - i) * k; p = min(int(x), 3); f = x - p; A, B = JOUR[ordre[p]], JOUR[ordre[p + 1]]; return [np.array(u, np.float32) * (1 - f) + np.array(v, np.float32) * f for u, v in zip(A, B)]
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def file_mouvement(im, suiv, v=1):   # obturateur à 180°
    g0, g1 = [cv2.resize(cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (640, 360), interpolation=cv2.INTER_AREA) for x in (im, suiv)]; h_, w_ = im.shape[:2]; fl = np.clip(cv2.resize(cv2.GaussianBlur(dis.calc(g0, g1, None), (0, 0), 3), (w_, h_)) * (w_ / 640), -34, 34); yy_, xx_ = np.mgrid[0:h_, 0:w_].astype(np.float32); ac = np.zeros_like(im)
    for q_ in (-.25, -.125, 0, .125, .25): ac += cv2.remap(im, xx_ + fl[..., 0] * q_, yy_ + fl[..., 1] * q_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return ac / 5
MEM = {}
def calque(cle, f):
    if cle not in MEM: im = Image.new('RGBA', (W, H_)); f(ImageDraw.Draw(im)); z = np.array(im).astype(np.float32); MEM[cle] = z[..., 2::-1], z[..., 3:] / 255
    return MEM[cle]
def ombre(d, xy, t, f, **k): d.text((xy[0] + 2, xy[1] + 3), t, font=f, fill=(0, 0, 0, 90), **k); d.text(xy, t, font=f, fill=(255, 255, 255, 255), **k)
LO = calque('logo', lambda d: d.text((W - 90, 62), 'SUPER-BÊTES', font=police('Black', 30), fill=(255, 255, 255, 150), anchor='ra'))
F_H = police('Black', 62)
def titre(g, s): X = 120 if s else 1240 if len(g) < 6 else 120; return calque(('t', g, s), lambda d: (d.rectangle((X, 838, X + 7, 956), fill=(236, 196, 70, 255)), ombre(d, (X + 34, 830 if s else 838 if len(g) < 6 else 860), g, police('Black', 66 if s or len(g) > 5 else 96)), s and ombre(d, (X + 36, 910), s, police('SemiBold', 32))))
def horloge(m): return calque(('h', m), lambda d: (d.rectangle((120, 74, 127, 136), fill=(236, 196, 70, 255)), [ombre(d, (178 + 46 * i - (8 if i > 1 else 0) - (14 if i > 2 else 0), 105), c, F_H, anchor='mm') for i, c in enumerate(f'{m // 60 % 24:02d}:{m % 60:02d}')]))
def carton(d): d.text((W / 2 + 4, 366), TITRES[0], font=police('Black', 168), fill=(0, 0, 0, 110), anchor='mm'); d.text((W / 2, 360), TITRES[0], font=police('Black', 168), fill=(255, 208, 56, 255), anchor='mm'); d.text((W / 2 + 2, 497), TITRES[1], font=police('SemiBold', 54), fill=(0, 0, 0, 120), anchor='mm'); d.text((W / 2, 494), TITRES[1], font=police('SemiBold', 54), fill=(255, 255, 255, 255), anchor='mm')
def pose_calque(im, C, k): return im * (1 - C[1] * k) + C[0] * C[1] * k
rp = np.random.default_rng(8); GP = [(rp.random(260) * (W + 500), rp.random(260) * H_, .5 + rp.random(260) * 1.2) for _ in range(2)]
def pluie(im, t):   # traits de pluie sur deux profondeurs
    c = np.zeros((H_ // 2, W // 2), np.float32)
    for q, (x, y, v) in enumerate(GP):
        yy = (y + t * 2300 * v) % (H_ + 260) - 130; xx = (x - t * 330 * v) % (W + 500) - 250; L = 46 * v * (1 + .5 * q)
        for a, b, l, vv in zip(xx, yy, L, v): cv2.line(c, (int(a / 2 * 16), int(b / 2 * 16)), (int((a - l * .145) / 2 * 16), int((b + l) / 2 * 16)), .16 * vv, 1, cv2.LINE_AA, 4)
    return im + cv2.resize(cv2.GaussianBlur(c, (0, 0), .7), (W, H_))[..., None] * np.array([210, 200, 190], np.float32)
def fumee(im, x, y, t, k, ech=1.):   # nuage verdâtre : bouffées qui montent
    c = np.zeros((H_ // 4, W // 4), np.float32); r = np.random.default_rng(4)
    for i in range(26): p = (t * .16 + r.random()) % 1; a = r.random() * 6.28; X = x * W + ech * (260 * p * math_cos(a + t * .3) + 60 * r.normal()); Y = y * H_ - ech * (330 * p) + 40 * r.normal(); cv2.circle(c, (int(X / 4), int(Y / 4)), max(2, int(ech * (30 + 130 * p) / 4)), 1., -1) if False else c.__iadd__(np.exp(-(((GX4 - X / 4) ** 2 + (GY4 - Y / 4) ** 2) / (ech * (26 + 120 * p) / 4) ** 2)) * .34 * np.sin(np.pi * p))
    c = np.clip(cv2.resize(c, (W, H_)), 0, 1.3); o = int(t * 40) % (W * 2); c = c * (.55 + .75 * nuage[:, o:o + W]); return im * (1 - (.46 * k * c)[..., None]) + np.array([70, 190, 150], np.float32) * (.46 * k * c)[..., None]
math_cos = np.cos; GY4, GX4 = np.mgrid[0:H_ // 4, 0:W // 4].astype(np.float32)
def mouches(im, x, y, t):
    r = np.random.default_rng(3)
    for i in range(7):
        a, b, c, d = r.random(4) * 6.28; X = (x + .13 * np.sin(1.7 * t * (1 + .2 * i) + a) + .03 * np.sin(9 * t + b)) * W; Y = (y - .10 + .13 * np.sin(2.3 * t * (1 + .1 * i) + c) + .02 * np.sin(11 * t + d)) * H_; e = 5 + 2.5 * r.random(); m = np.zeros((H_, W), np.float32) if i == 0 else m
        cv2.ellipse(m, (int(X), int(Y)), (int(e * 1.3), int(e)), 20 * i, 0, 360, .92, -1, cv2.LINE_AA); w_ = 1 if int(t * 48 + i) % 2 else -1; cv2.ellipse(m, (int(X - e), int(Y - e)), (int(e * 1.2), int(e * .5)), 40 + 20 * w_, 0, 360, .35, -1, cv2.LINE_AA); cv2.ellipse(m, (int(X + e), int(Y - e)), (int(e * 1.2), int(e * .5)), -40 - 20 * w_, 0, 360, .35, -1, cv2.LINE_AA)
    return im * (1 - m[..., None]) + 14 * m[..., None]
def coeur(im, t, t0):   # tracé du pouls qui ralentit puis s'aplatit
    X0, Y0, w, h = 1290, 90, 510, 190; im = im.copy(); im[Y0:Y0 + h, X0:X0 + w] = im[Y0:Y0 + h, X0:X0 + w] * .28; c = np.zeros((h, w), np.float32); x = np.arange(w); tt = (t - t0) - (w - x) / 170.; bat = [0.1, .55, 1.05, 1.7, 2.6]; y = sum(np.where(np.abs(tt - b) < .16, np.interp(tt - b, [-.16, -.09, -.05, -.015, .02, .06, .10, .16], [0, .12, 0, 1, -.35, 0, .16, 0]), 0) for b in bat); y[tt < 0] = 0
    P = np.c_[x, h * .60 - y * h * .42].astype(np.int32); cv2.polylines(c, [P.reshape(-1, 1, 2)], False, 1., 4, cv2.LINE_AA); g = cv2.GaussianBlur(c, (0, 0), 7) * 1.1; im[Y0:Y0 + h, X0:X0 + w] += (c + g)[..., None] * np.array([120, 240, 90], np.float32); return im
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H_}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '2', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', SORTIE], stdin=subprocess.PIPE)
for ns in SEULS:
    t0, t1, plan, dec, mode, vit, (ma, mb), c0, c1, op = S[ns]; i0, i1 = round(t0 * FPS), round(t1 * FPS); n = i1 - i0; doss = f'{REP}/{plan}'; mir = op.get('miroir')
    fond = cv2.imread(doss + '/decor/0040.png').astype(np.float32); h, w = fond.shape[:2]; N_ = len(glob.glob(f'{doss}/animal/*.png')); gros = w < 1200 and (c0 is None or c0[2] < 2); amp = 4.6 if gros else 3.0; sx, sy, sr = doux(n, amp, ns + 1), doux(n, amp * .8, ns + 40), doux(n, .07, ns + 80)
    def animal(i): z = [float(v) for v in open(f'{doss}/animal/{i:04d}.txt').read().split()]; return cv2.imread(f'{doss}/animal/{i:04d}.png').astype(np.float32), int(round(z[0] * w)), int(round((1 - z[3]) * h))
    def pose_sur(b_, a_): c_ = b_.copy(); z_, X_, Y_ = a_; c_[Y_:Y_ + z_.shape[0], X_:X_ + z_.shape[1]] = z_; return c_
    def num(i):
        if isinstance(mode, tuple): a, b = mode; L = b - a; j = int(dec - a + i * vit) % (2 * L); return a + (j if j <= L else 2 * L - j)
        j = int(dec + i * vit); return j % N_ if mode else max(0, min(N_ - 1, j))
    if c0 is None: L = [[float(v) for v in open(f'{doss}/animal/{num(i):04d}.txt').read().split()] for i in range(n)]; cx = np.array([(z[0] + z[1]) / 2 for z in L]); suivi = np.polyval(np.polyfit(np.arange(n), cx, 2), np.arange(n))
    v_ = np.clip((fond[..., 1] - np.maximum(fond[..., 2], fond[..., 0] * .9)) / 14, 0, 1).astype(np.float32); vert = cv2.GaussianBlur(v_, (0, 0), w * .006)   # seul le feuillage bouge, pas la clôture
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); haut = np.clip(1.1 - yy / h, .15, 1); vu = {}
    for i in range(0, n, PAS):
        t = (i0 + i) / FPS; tv = t * (3.5 if op.get('accel') else 1); k = i / max(1, n - 1); a = num(i); su = num(i + 1); gain, cb, fb, cr = lumiere(ma, mb, k) if not op.get('propre') else (np.array(op['propre'], np.float32), np.zeros(3, np.float32), 0., np.zeros(3, np.float32)); m = np.zeros((h, w), np.float32)
        if a not in vu or su != vu[a][0]:
            z, X0, Y0 = animal(a)
            if su != a: zh, zw = z.shape[:2]; z = file_mouvement(pose_sur(fond, (z, X0, Y0)), pose_sur(fond, animal(su)))[Y0:Y0 + zh, X0:X0 + zw]
            if len(vu) > 60: vu.clear()
            vu[a] = (su, z, X0, Y0)
        _, z, X0, Y0 = vu[a]; zh, zw = z.shape[:2]; m[Y0:Y0 + zh, X0:X0 + zw] = 1; b = int(w * op.get('fondu', .014)); lim = np.zeros_like(m); lim[(Y0 + b if Y0 > 2 else 0):(Y0 + zh - b if Y0 + zh < h - 2 else h), (X0 + b if X0 > 2 else 0):(X0 + zw - b if X0 + zw < w - 2 else w)] = 1; m = np.minimum(m, cv2.GaussianBlur(lim, (0, 0), b * .5))
        loin = np.clip(cv2.GaussianBlur(1 - cv2.dilate(m, np.ones((5, 5))), (0, 0), w * .02) * 1.6 - .6, 0, 1) * vert
        d = w / 1280 * loin * haut * (2.6 * np.sin(tv * 1.15 + xx / w * 7) + 1.4 * np.sin(tv * 2.3 + xx / w * 19 + yy / h * 3)); e = w / 1280 * loin * .8 * np.sin(tv * 1.7 + xx / w * 13); im = cv2.remap(fond, xx + d, yy + e, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        c = im.copy(); c[Y0:Y0 + zh, X0:X0 + zw] = z; im = im * (1 - m[..., None]) + c * m[..., None]
        if c0 is None: la = c1; q = (min(max(suivi[i] + .03, la / 2 + .006), 1 - la / 2 - .006), .565 if la > .7 else .60, la)
        else: q = [u * (1 - k) + v * k for u, v in zip(c0, c1)]
        q = (min(max(q[0], q[2] / 2 + .004), 1 - q[2] / 2 - .004), min(max(q[1], q[2] / 2 + .004), 1 - q[2] / 2 - .004), q[2])
        ec = W / (q[2] * w); A = cv2.getRotationMatrix2D((q[0] * w, q[1] * h), sr[i], ec); A[0, 2] += W / 2 - q[0] * w + sx[i]; A[1, 2] += H_ / 2 - q[1] * h + sy[i]; im = cv2.warpAffine(im, A, (W, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if mir: im = im[:, ::-1]
        im = im + (im - cv2.GaussianBlur(im, (0, 0), 1.6)) * (.55 if ec > 2 else .38)
        o = int(tv * 26) % (W * 2); im = im + (cb - im) * nuage[:, o:o + W, None] * bande * (.09 if gros else .15) * fb
        if 'nuage' in op: p_ = A @ np.array([op['nuage'][0] * w, op['nuage'][1] * h, 1]); im = fumee(im, p_[0] / W, p_[1] / H_, t, lis(0, 1.2, t - op.get('t0', t0)) * (.6 if op.get('leger') else 1), .55 * ec / 1.6)
        if op.get('mouches'): im = mouches(im, .52, .46, t)
        if not op.get('pluie') and not op.get('propre'): o = int((ns * 233) % (W * .9)) if not op.get('accel') else int(W * .9 * (1 - k)); im = im + (RAYS[:, o:o + W] * (.75 + .25 * np.sin(t * .6 + XX / 260)))[..., None] * cr * (.5 if gros else 1)
        cal = np.zeros((H_ // 2, W // 2), np.float32)
        for j in range(0 if op.get('pluie') or op.get('propre') else NB): px, py = (PX[j] + 22 * t * PZ[j] + 30 * np.sin(t * .7 + PV[j, 0])) % W, (PY[j] + 9 * t + 26 * np.sin(t * .5 + PV[j, 1])) % H_; cv2.circle(cal, (int(px / 2 * 16), int(py / 2 * 16)), int(PZ[j] * 1.6 * 16), .30 / PZ[j] * (.6 + .4 * np.sin(t * 2 + j)), -1, cv2.LINE_AA, 4)
        im = im + cv2.resize(cv2.GaussianBlur(cal, (0, 0), 1.3), (W, H_))[..., None] * np.array([150, 215, 235], np.float32)
        x = np.clip(im / 255, 0, 1); x = x + .12 * (x - .5) * (1 - np.abs(2 * x - 1)); x = x * gain
        if ma == mb == 'nuit': x = x * np.array([1.20, 1.36, 1.42], np.float32) if op.get('pluie') else x * np.array([1.12, 1.22, 1.25], np.float32)   # nuit lisible
        if op.get('police'):   # gyrophare : bleu à gauche, rouge à droite
            r_, b_ = max(0, np.sin(t * 7.2)) ** 3, max(0, np.sin(t * 7.2 + np.pi)) ** 3; G1, G2 = np.exp(-((XX - W * 1.02) / (W * .62)) ** 2)[..., None], np.exp(-((XX + W * .02) / (W * .62)) ** 2)[..., None]; lum = x.mean(2, keepdims=True) + .06; x = x + lum * (G1 * r_ * np.array([.10, .12, 1.5], np.float32) + G2 * b_ * np.array([1.6, .35, .12], np.float32))
        x = np.where(x > .82, .82 + .18 * np.tanh((x - .82) / .18), x); im = x * 255 * vign + grains[(i0 + i) % 6] * 2.4
        if op.get('pluie'): im = pluie(im, t)
        if op.get('coeur'): im = coeur(im, t, t0) if t - t0 > .25 else im
        if op.get('episode'): im = pose_calque(im * (1 - .28 * lis(.1, .5, t - t0)), calque('carton', carton), lis(.2, .6, t - t0) * (1 - lis(t1 - t0 - .3, t1 - t0, t - t0)))
        for a_, b_, g_, s_ in T:
            if a_ <= t <= b_: im = pose_calque(im, titre(g_, s_), lis(a_, a_ + .35, t) * (1 - lis(b_ - .3, b_, t)))
        for a_, b_, d0, d1, h0, h1 in H:
            if a_ <= t <= b_: mn = h0 * 60 + (h1 - h0) * 60 * min(1, max(0, (t - d0) / (d1 - d0))); im = pose_calque(im, horloge(int(mn // 5 * 5)), lis(a_, a_ + .3, t) * (1 - lis(b_ - .3, b_, t)))
        im = pose_calque(im, LO, 1); im = im * min(1, t / .5) * min(1, max(0, (FIN - t) / .6)) * (lis(0, .6, t - t0) if op.get('noir') else 1)
        ff.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('monté', list(SEULS))
