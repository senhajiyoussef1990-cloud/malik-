# Montage documentaire : python montage_nature.py plan_xxx dossier_images sortie.mp4 [numéros de plans]   (PAS=n : une image sur n ; FORMAT=vertical)
# La lumière vient du rendu 3D : ici seulement caméra portée, vent dans le feuillage, flou de mouvement, grain léger, textes.
import cv2, numpy as np, subprocess, sys, os, importlib
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); D_ = importlib.import_module(sys.argv[1]); S, T, FIN = D_.S, D_.T, D_.FIN; BO = getattr(D_, 'BOUCLE', {}); cv2.setNumThreads(1)
REP, SORTIE = sys.argv[2:4]; SEULS = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(S)); W, H_, FPS = 1920, 1080, 24; PAS = int(os.environ.get('PAS', 1)); SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'
def police(p, t): f = ImageFont.truetype(SB + 'anim/fonts/Montserrat.ttf', t); f.set_variation_by_axes([dict(Black=900, SemiBold=600)[p]]); return f
def lis(a, b, x): k = min(1, max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k)
def doux(n, s, g): r = np.random.default_rng(g); t = np.arange(n) / FPS; return s * sum(a * np.sin(2 * np.pi * f * t + p) for a, f, p in zip((1, .5, .22, .06), (.17, .47, 1.05, 2.6), r.random(4) * 6.28))
def lit(f): x = cv2.imread(f, cv2.IMREAD_UNCHANGED); assert x is not None, f; x = x[..., :3]; return x.astype(np.float32) / (257. if x.dtype == np.uint16 else 1.)
YY, XX = np.mgrid[0:H_, 0:W].astype(np.float32); rng = np.random.default_rng(2)
vign = 1 - .22 * np.clip(np.hypot((XX - W / 2) / (W * .62), (YY - H_ / 2) / (H_ * .72)) - .45, 0, 1)[..., None] ** 1.5; grains = [cv2.GaussianBlur(rng.normal(size=(H_, W)).astype(np.float32), (0, 0), .8)[..., None] * 2.2 for _ in range(8)]
NB = 26; PX, PY, PZ, PV = rng.random(NB) * W, rng.random(NB) * H_, .5 + rng.random(NB) ** 2 * 2., rng.random((NB, 2)) * 6.28
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def file_mouvement(im, suiv):   # obturateur à 180°
    h, w = im.shape[:2]; q = 960 / max(w, 960); s_ = (max(64, int(w * q)), max(64, int(h * q))); g0, g1 = [cv2.resize(cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), s_, interpolation=cv2.INTER_AREA) for x in (im, suiv)]; fl = np.clip(cv2.resize(cv2.GaussianBlur(dis.calc(g0, g1, None), (0, 0), 3), (w, h)) * (w / s_[0]), -46, 46)
    if np.abs(fl).max() < .8: return im
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); return sum(cv2.remap(im, xx + fl[..., 0] * k, yy + fl[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for k in (-.25, -.15, -.05, .05, .15, .25)) / 6
SOIR = ('n_gros', 'n_dessus', 'n_fouille', 'n_loin', 'n_vient', 'n_oeil', 'n_morts')
def ciel_soir(im, y0=0, H=1080):   # trouées de ciel gris-bleu en haut de l'image : ramenées à la couleur de la brume du soir
    y = (y0 + np.arange(im.shape[0], dtype=np.float32))[:, None] / H; k = np.clip((im[..., 0] / (im[..., 2] + 1) - .64) / .12, 0, 1) * np.clip((im.max(2) - 60) / 30, 0, 1) * np.clip((.40 - y) / .06, 0, 1)
    if k.max() < .05: return im
    k = cv2.GaussianBlur(cv2.dilate(k.astype(np.float32), np.ones((5, 5))), (0, 0), 1.2)[..., None]; l = im.mean(2, keepdims=True); return im * (1 - k) + np.array([92, 138, 178], np.float32) * (.45 + .55 * l / 103) * k
if getattr(D_, 'EAU', 0): YE, XE = np.mgrid[0:270, 0:480].astype(np.float32) / 270; TRB_ = getattr(D_, 'TROUBLE', ())
def eau_vive(im, t, trouble=0.):   # sous l'eau (EAU = 1 dans le plan) : rais de lumière qui dérivent, reflets des vagues qui dansent sur le fond et sur l'animal
    x = XE + .42 * YE; r = np.sin(3.1 * x + .21 * t) * np.sin(7.3 * x - .33 * t + 1) + .6 * np.sin(13.7 * x + .52 * t) * np.sin(5.1 * x + .17 * t + 2); r = np.clip(r, 0, 1.2) ** 1.5 * np.clip(1.05 - YE, 0, 1) ** 1.3
    u, v = XE * 1.0 + .06 * np.sin(5 * YE + .9 * t), YE * 2.1 + .06 * np.sin(6 * XE - .8 * t); q = np.sin(9 * u + .9 * t) + np.sin(7 * v - 1.1 * t + 2 * np.sin(3 * u)) + np.sin(6 * u + 8 * v + .7 * t) + np.sin(-8 * u + 5 * v - 1.3 * t); k = (np.exp(-np.abs(q) * 2.2) - .22) * np.clip(YE * 1.5 - .15, .10, 1)
    r, k = [cv2.resize(cv2.GaussianBlur(z.astype(np.float32), (0, 0), 2.), (W, H_), interpolation=cv2.INTER_CUBIC)[..., None] for z in (r, k)]; l = 1 - .55 * trouble
    return im * (1 + .17 * (1 - .75 * trouble) * k) + r * l * (np.array([26, 46, 34], np.float32) * (1 - trouble) + np.array([14, 32, 42], np.float32) * trouble)
MEM = {}
def calque(cle, f):
    if cle not in MEM: im = Image.new('RGBA', (W, H_)); f(im); z = np.array(im).astype(np.float32); MEM[cle] = z[..., 2::-1], z[..., 3:] / 255
    return MEM[cle]
def ecrit(im, xy, t, f, a=235, anc=None):
    o = Image.new('RGBA', im.size); ImageDraw.Draw(o).text((xy[0], xy[1] + 2), t, font=f, fill=(0, 0, 0, 150), anchor=anc); a_ = np.array(o); a_[..., 3] = cv2.GaussianBlur(a_[..., 3], (0, 0), 6); a_[..., :3] = 0; im.alpha_composite(Image.fromarray(a_)); ImageDraw.Draw(im).text(xy, t, font=f, fill=(255, 255, 255, a), anchor=anc)
def titre(g, s):
    def f(im):
        if g in getattr(D_, 'FOND_TEXTE', ()):   # fond sombre dégradé derrière un texte posé sur une image chargée
            y_, x_ = np.mgrid[0:H_, 0:W].astype(np.float32); q_ = np.zeros((H_, W, 4), np.uint8); q_[..., 3] = 190 * np.exp(-np.clip(np.abs(y_ - 900) / 95, 0, None) ** 2.6) * np.clip((900 - x_) / 420, 0, 1) ** 1.2 * np.clip((x_ + 60) / 120, 0, 1); im.alpha_composite(Image.fromarray(q_))
        ImageDraw.Draw(im).rectangle((120, 850, 125, 950 if s else 940), fill=(236, 196, 70, 235)); ecrit(im, (150, 842 if s else 838), g, police('Black', 58 if s else 88)); s and ecrit(im, (152, 914), s, police('SemiBold', 30))
    return calque((g, s), f)
LO = calque('logo', lambda im: ecrit(im, (W - 84, 58), 'SUPER-BÊTES', police('Black', 26), 130, 'ra'))
def pose_calque(im, C, k): return im * (1 - C[1] * k) + C[0] * C[1] * k
def lucioles(im, p, t, masque):   # lucioles lointaines, floues, qui clignotent chacune à son rythme en remontant (une lumière par cycle, à un endroit nouveau)
    nb, ray, y0, y1, fo = D_.LUCIOLES[p]; h, w = im.shape[:2]; q = 2; cal = np.zeros((h // q, w // q), np.float32); gr = sum(map(ord, p))
    for u in range(nb):
        r_ = np.random.default_rng(gr * 100 + u); T_ = 2.6 + 4.2 * r_.random(); d = .42 + .30 * r_.random(); x = (t + T_ * r_.random()) / T_; c = int(x); f = (x - c) * T_
        if f > d: continue
        r2 = np.random.default_rng(gr * 7919 + u * 131 + c); z = r2.random(); px = r2.random() * w + (r2.random() - .5) * .05 * w * f / d; py = (y0 + (y1 - y0) * r2.random()) * h - .022 * h * (f / d) ** 2; k = lis(0, .07, f) * (1 - lis(d * .5, d, f)) * (.35 + .65 * z); ra = ray * w * (.55 + .8 * z) / q; cv2.circle(cal, (int(px / q * 16), int(py / q * 16)), max(8, int(ra * 16)), float(k), -1, cv2.LINE_AA, 4)
    if cal.max() <= 0: return im
    fl = max(.7, ray * w / q * .10); cal = cv2.GaussianBlur(cal, (0, 0), fl) + .16 * cv2.GaussianBlur(cal, (0, 0), max(3, ray * w / q * 1.6)); cal = cv2.resize(cal, (w, h))[..., None] * (1 - masque[..., None]) * fo; return im + cal * np.array([70, 235, 175], np.float32)
class Plan:   # décor fixe + zone animée
    def __init__(s, p):
        d = f'{REP}/{p}'; s.d = d; s.p = p; s.soir = p in SOIR; s.fond = lit(d + '/decor/0040.png'); s.fond = ciel_soir(s.fond, 0, len(s.fond)) if s.soir else s.fond; s.h, s.w = s.fond.shape[:2]; f = s.fond; v = np.clip((f[..., 1] - np.maximum(f[..., 2], f[..., 0]) * 1.02) / 10, 0, 1).astype(np.float32); s.vert = cv2.GaussianBlur(v, (0, 0), s.w * .006); s.yy, s.xx = np.mgrid[0:s.h, 0:s.w].astype(np.float32); s.haut = np.clip(1.15 - s.yy / s.h, .12, 1); s.N = max(int(x[:4]) for x in os.listdir(d + '/animal') if x.endswith(('.png', '.webp'))); s.vu = {}
    def animal_(s, i): z = [float(v) for v in open(f'{s.d}/animal/{i:04d}.txt').read().split()]; f_ = f'{s.d}/animal/{i:04d}'; a_ = lit(f_ + ('.png' if os.path.exists(f_ + '.png') else '.webp')); return (ciel_soir(a_, int(round((1 - z[3]) * s.h)), s.h) if s.soir else a_), int(round(z[0] * s.w)), int(round((1 - z[3]) * s.h))
    def animal(s, i): z, X, Y = s.animal_(i); X, Y = max(0, X), max(0, Y); return z[:s.h - Y, :s.w - X], X, Y   # arrondi : jamais un pixel hors du décor
    def sur(s, a): c = s.fond.copy(); z, X, Y = a; c[Y:Y + z.shape[0], X:X + z.shape[1]] = z; return c
    def image(s, a, su, t):
        a, su = min(a, s.N), min(su, s.N)
        if s.vu.get('cle') != (a, su):
            z, X, Y = A = s.animal(a)
            if su != a: zh, zw = z.shape[:2]; z = file_mouvement(z, s.sur(s.animal(su))[Y:Y + zh, X:X + zw])
            s.vu = dict(cle=(a, su), A=(z, X, Y))
        z, X, Y = s.vu['A']; zh, zw = z.shape[:2]; h, w = s.h, s.w; b = int(w * .012); m = np.zeros((h, w), np.float32); m[(Y + b if Y > 2 else 0):(Y + zh - b if Y + zh < h - 2 else h), (X + b if X > 2 else 0):(X + zw - b if X + zw < w - 2 else w)] = 1; m = cv2.GaussianBlur(m, (0, 0), b * .4); cad = np.zeros_like(m); cad[Y:Y + zh, X:X + zw] = 1; m = np.minimum(m, cad)
        for c_, l_ in getattr(D_, 'PLUME', {}).get(s.p, {}).items():   # bord d'ombre adouci : PLUME = {plan: {'b': largeur du fondu en part de l'image}}, h b g d
            q_ = {'h': s.yy - Y, 'b': Y + zh - 1 - s.yy, 'g': s.xx - X, 'd': X + zw - 1 - s.xx}[c_]
            if {'h': Y > 2, 'b': Y + zh < h - 2, 'g': X > 2, 'd': X + zw < w - 2}[c_]: e_ = np.clip(q_ / (l_ * w), 0, 1); m = m * e_ * e_ * (3 - 2 * e_)
        raf = float(.55 + .45 * np.sin(t * .5) * np.sin(t * .23 + 1)); d = w / 1280 * (1 - m) * s.vert * s.haut * raf; im = cv2.remap(s.fond, s.xx + d * (2.0 * np.sin(t * 1.3 + s.xx / w * 8) + 1.0 * np.sin(t * 2.7 + s.xx / w * 23 + s.yy / h * 5)), s.yy + d * .7 * np.sin(t * 1.9 + s.xx / w * 15), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        c = im.copy(); c[Y:Y + zh, X:X + zw] = z; im = im * (1 - m[..., None]) + c * m[..., None]
        return lucioles(im, s.p, t, m) if s.p in getattr(D_, 'LUCIOLES', {}) else im
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H_}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '3', '-crf', '15', '-preset', 'medium', '-tune', 'grain' if PAS == 1 else 'film', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', SORTIE], stdin=subprocess.PIPE)
for ns in SEULS:
    t0, t1, plan, dec, mode, vit, c0, c1, op = S[ns]; i0, i1 = round(t0 * FPS), round(t1 * FPS); n = i1 - i0; PL = [Plan(p) for p in (plan if isinstance(plan, tuple) else (plan,))]; sx, sy, sr = doux(n, 3.2, ns + 1), doux(n, 2.4, ns + 40), doux(n, .05, ns + 80); per = BO.get(PL[0].p, PL[0].N) + 1
    def num(i):
        if isinstance(mode, tuple): a, b = mode; L = b - a; j = int(dec - a + i * vit) % (2 * L); return a + (j if j <= L else 2 * L - j)
        j = int(dec + i * vit); return j % per if mode else max(0, min(PL[0].N, j))
    for i in range(0, n, PAS):
        t = (i0 + i) / FPS; k = i / max(1, n - 1); a, su = num(i), num(i + 1); q = k * (len(PL) - 1); j = min(int(q), len(PL) - 1); f = lis(.15, .85, q - j); im = PL[j].image(a, su, t)
        if f > 0 and j + 1 < len(PL): im = im * (1 - f) + PL[j + 1].image(a, su, t) * f
        h, w = PL[0].h, PL[0].w; ke = k * k * (3 - 2 * k) * .5 + k * .5; c = [u * (1 - ke) + v * ke for u, v in zip(c0, c1)]; c = (min(max(c[0], c[2] / 2 + .005), .995 - c[2] / 2), min(max(c[1], c[2] / 2 + .005), .995 - c[2] / 2), c[2]); ec = W / (c[2] * w); A = cv2.getRotationMatrix2D((c[0] * w, c[1] * h), sr[i], ec); A[0, 2] += W / 2 - c[0] * w + sx[i]; A[1, 2] += H_ / 2 - c[1] * h + sy[i]; im = cv2.warpAffine(im, A, (W, H_), flags=cv2.INTER_AREA if ec < .9 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if getattr(D_, 'EAU', 0): w_ = [float(p.p in TRB_) for p in PL]; im = eau_vive(im, t, w_[j] * (1 - f) + w_[min(j + 1, len(PL) - 1)] * f)
        im = im + (im - cv2.GaussianBlur(im, (0, 0), 1.2)) * (.45 if ec > 1.2 else .22)
        if not any(x in ('n_route', 'n_nez', 'n_routeg', 'n_mortn') or x in getattr(D_, 'SANS_POUSSIERE', ()) for x in [p.p for p in PL]):   # poussière et pollen dans la lumière
            cal = np.zeros((H_ // 2, W // 2), np.float32)
            for u in range(NB): px, py = (PX[u] + 14 * t * PZ[u] + 26 * np.sin(t * .6 + PV[u, 0])) % W, (PY[u] + 6 * t + 22 * np.sin(t * .45 + PV[u, 1])) % H_; cv2.circle(cal, (int(px / 2 * 16), int(py / 2 * 16)), int(PZ[u] * 1.5 * 16), .16 / PZ[u] * (.5 + .5 * np.sin(t * 1.4 + u)), -1, cv2.LINE_AA, 4)
            im = im + cv2.resize(cv2.GaussianBlur(cal, (0, 0), 1.6), (W, H_))[..., None] * np.array([170, 215, 232], np.float32)
        x = np.clip(im / 255, 0, 1); x = x + .05 * (x - .5) * (1 - np.abs(2 * x - 1)); lum = x.mean(2, keepdims=True); im = x * 255 * vign + grains[(i0 + i) % 8] * (.5 + .8 * (1 - lum))
        for a_, b_, g_, s_ in T:
            if a_ <= t <= b_: im = pose_calque(im, titre(g_, s_), lis(a_, a_ + .5, t) * (1 - lis(b_ - .4, b_, t)))
        im = pose_calque(im, LO, 1); im = im * min(1, t / .8) * min(1, max(0, (FIN - t) / 1.2)); ff.stdin.write(np.clip(im + rng.random(1) * .5, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('monté', list(SEULS))
