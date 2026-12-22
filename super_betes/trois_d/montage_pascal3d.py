# Montage de la séquence : décor fixe animé (vent, brume, poussières, rayons), animal, caméra, heure du jour, textes
# python montage_pascal3d.py dossier_images sortie.mp4 [numéros de plans séparés par des virgules]
import cv2, numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
from plan_montage import *
cv2.setNumThreads(1); REP, SORTIE = sys.argv[1:3]; SEULS = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(len(S)); W, H_, FPS = 1920, 1080, 24
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; PAS = int(os.environ.get('PAS', 1))   # PAS=12 : une image sur 12, pour contrôler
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
def titre(g, s): X = (1330 if '14 H' in g else 120) if s else 1500; return calque(('t', g, s), lambda d: (d.rectangle((X, 838, X + 7, 956), fill=(236, 196, 70, 255)), ombre(d, (X + 34, 830 if s else 838), g, police('Black', 66 if s else 96)), s and ombre(d, (X + 36, 910), s, police('SemiBold', 32))))
F_H = police('Black', 62)
def horloge(m): return calque(('h', m), lambda d: (d.rectangle((120, 74, 127, 136), fill=(236, 196, 70, 255)), [ombre(d, (178 + 46 * i - (8 if i > 1 else 0) - (14 if i > 2 else 0), 105), c, F_H, anchor='mm') for i, c in enumerate(f'{m // 60:02d}:{m % 60:02d}')]))
LO = calque('logo', lambda d: d.text((W - 90, 62), 'SUPER-BÊTES', font=police('Black', 30), fill=(255, 255, 255, 150), anchor='ra'))
def pose_calque(im, C, k): return im * (1 - C[1] * k) + C[0] * C[1] * k
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H_}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '2', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', SORTIE], stdin=subprocess.PIPE)
for ns in SEULS:
    t0, t1, plan, dec, boucle, vit, (ma, mb), c0, c1 = S[ns]; i0, i1 = round(t0 * FPS), round(t1 * FPS); n = i1 - i0; vide = plan == 'foret'; doss = f'{REP}/' + ('marche' if vide else plan)
    fond = cv2.imread(doss + '/decor/0040.png').astype(np.float32); h, w = fond.shape[:2]; gros = plan in ('intro', 'mache', 'sourire'); amp = 5.5 if gros else 4.2 if plan in ('croque', 'profil', 'ventre', 'steak', 'glouton', 'zen') else 3.0; sx, sy, sr = doux(n, amp, ns + 1), doux(n, amp * .8, ns + 40), doux(n, .07, ns + 80)
    existe = lambda i: os.path.exists(f'{doss}/animal/{i:04d}.txt') and os.path.exists(f'{doss}/animal/{i:04d}.png')
    def animal(i): z = [float(v) for v in open(f'{doss}/animal/{i:04d}.txt').read().split()]; return cv2.imread(f'{doss}/animal/{i:04d}.png').astype(np.float32), int(round(z[0] * w)), int(round((1 - z[3]) * h))
    def pose_sur(b_, a_): c_ = b_.copy(); z_, X_, Y_ = a_; c_[Y_:Y_ + z_.shape[0], X_:X_ + z_.shape[1]] = z_; return c_
    num = lambda i: (dec + i * (vit if i / FPS + t0 < 4.0 or ns == 9 else 1)) % 104 if boucle else dec + i
    if c0 is None:   # la caméra suit la marche, un peu en avance sur lui
        L = [[float(v) for v in open(f'{doss}/animal/{i:04d}.txt').read().split()] if existe(i) else None for i in range(n)]; cx = [(z[0] + z[1]) / 2 if z else None for z in L]; d_ = [c for c in cx if c is not None][-1]; cx = np.array([c if c is not None else d_ for c in cx]); p_ = np.polyfit(np.arange(n), cx, 2); suivi = np.polyval(p_, np.arange(n))
    for i in range(0, n, PAS):
        t = (i0 + i) / FPS; tv = t * (1 if not (ns in (0, 1) and t < 4 or ns == 9) else 3.2); k = i / max(1, n - 1); a = num(i); im = fond
        if not vide and not existe(a): break
        gain, cb, fb, cr = lumiere(ma, mb, lis(1.6, 4.0, t) if ns == 1 else k)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); m = np.zeros((h, w), np.float32)
        if not vide:
            z, X0, Y0 = animal(a); zh, zw = z.shape[:2]; su = num(i + 1)
            if existe(su): z = file_mouvement(pose_sur(fond, (z, X0, Y0)), pose_sur(fond, animal(su)))[Y0:Y0 + zh, X0:X0 + zw]
            m[Y0:Y0 + zh, X0:X0 + zw] = 1; b = int(w * .014); lim = np.zeros_like(m); lim[(Y0 + b if Y0 > 2 else 0):(Y0 + zh - b if Y0 + zh < h - 2 else h), (X0 + b if X0 > 2 else 0):(X0 + zw - b if X0 + zw < w - 2 else w)] = 1; m = np.minimum(m, cv2.GaussianBlur(lim, (0, 0), b * .5))
        loin = np.clip(cv2.GaussianBlur(1 - cv2.dilate(m, np.ones((5, 5))), (0, 0), w * .02) * 1.6 - .6, 0, 1) if not vide else np.ones_like(m); haut = np.clip(1.1 - yy / h, .15, 1)
        if plan == 'wc': loin = loin * (1 - np.clip(1.6 - np.abs(xx / w - .655) / .06, 0, 1))   # la cabane ne bouge pas
        d = w / 1280 * loin * haut * (2.6 * np.sin(tv * 1.15 + xx / w * 7) + 1.4 * np.sin(tv * 2.3 + xx / w * 19 + yy / h * 3)); e = w / 1280 * loin * .8 * np.sin(tv * 1.7 + xx / w * 13); im = cv2.remap(fond, xx + d, yy + e, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if not vide: c = im.copy(); c[Y0:Y0 + zh, X0:X0 + zw] = z; im = im * (1 - m[..., None]) + c * m[..., None]
        # caméra
        if c0 is None: la = .72; q = (min(max(suivi[i] + .035, la / 2 + .006), 1 - la / 2 - .006), .555, la)
        else: ke = lis(2.95, 3.75, t - t0) if plan == 'wc' else lis(.7, 2.1, t - t0) if ns == 5 else k; q = [u * (1 - ke) + v * ke for u, v in zip(c0, c1)]; q = (min(max(q[0], q[2] / 2 + .004), 1 - q[2] / 2 - .004), min(max(q[1], q[2] / 2 + .004), 1 - q[2] / 2 - .004), q[2])
        ec = W / (q[2] * w); A = cv2.getRotationMatrix2D((q[0] * w, q[1] * h), sr[i], ec); A[0, 2] += W / 2 - q[0] * w + sx[i]; A[1, 2] += H_ / 2 - q[1] * h + sy[i]; im = cv2.warpAffine(im, A, (W, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if plan == 'intro' and i < 14: im = cv2.GaussianBlur(im, (0, 0), .1 + 9 * (1 - i / 14) ** 2)
        im = im + (im - cv2.GaussianBlur(im, (0, 0), 1.6)) * (.55 if ec > 2 else .38)
        o = int(tv * 26) % (W * 2); im = im + (cb - im) * nuage[:, o:o + W, None] * bande * (.09 if gros else .15) * fb
        o = int(W * .9 * (1 - lis(1.0, 4.2, t)) if ns in (0, 1) else W * .9 * (1 - k) if ns == 9 else (ns * 233) % (W * .9)); im = im + (RAYS[:, o:o + W] * (.75 + .25 * np.sin(t * .6 + XX / 260)))[..., None] * cr * (.5 if gros else 1)
        cal = np.zeros((H_ // 2, W // 2), np.float32)
        for j in range(NB): px, py = (PX[j] + 22 * t * PZ[j] + 30 * np.sin(t * .7 + PV[j, 0])) % W, (PY[j] + 9 * t + 26 * np.sin(t * .5 + PV[j, 1])) % H_; cv2.circle(cal, (int(px / 2 * 16), int(py / 2 * 16)), int(PZ[j] * 1.6 * 16), .30 / PZ[j] * (.6 + .4 * np.sin(t * 2 + j)), -1, cv2.LINE_AA, 4)
        im = im + cv2.resize(cv2.GaussianBlur(cal, (0, 0), 1.3), (W, H_))[..., None] * np.array([150, 215, 235], np.float32)
        x = np.clip(im / 255, 0, 1); x = x + .12 * (x - .5) * (1 - np.abs(2 * x - 1)); x = x * gain; x = np.where(x > .82, .82 + .18 * np.tanh((x - .82) / .18), x); im = x * 255 * vign + grains[(i0 + i) % 6] * 2.4
        for a_, b_, g_, s_ in T:
            if a_ <= t <= b_: im = pose_calque(im, titre(g_, s_), lis(a_, a_ + .45, t) * (1 - lis(b_ - .35, b_, t)))
        for a_, b_, d0, d1, h0, h1 in H:
            if a_ <= t <= b_: mn = h0 * 60 + (h1 - h0) * 60 * min(1, max(0, (t - d0) / (d1 - d0))); im = pose_calque(im, horloge(int(mn // 5 * 5)), lis(a_, a_ + .3, t) * (1 - lis(b_ - .3, b_, t)))
        im = pose_calque(im, LO, 1); im = im * min(1, t / .5) * min(1, max(0, (FIN - t) / .6))
        ff.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('monté', list(SEULS))
