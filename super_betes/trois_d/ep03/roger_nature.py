# Roger le bousier taureau (Onthophagus taurus), version documentaire : python roger_nature.py sortie/ plan mode images   (1 unité = 5 mm)
import sys, studio
TERRE_ = ('r_entre', 'r_duel', 'r_oeuf', 'r_larve')
studio.BR = (.055, .036, .022) if sys.argv[2] in TERRE_ else (.33, .38, .20)
from arthro import *
TAU = 2 * math.pi; P = dict
PLANS = dict(
 r_arrive=P(env='pre', cl='large', p=(-8.6, -4.6, 1.7), c=(0, -1.6, .85), f=50, d=.05, fl=(-.3, -.4, .5), bo=(1.5, -13.6, 10.5, 2.3)),
 r_grimpe=P(env='pre', cl='moyen', p=(-6.6, -3.0, 2.1), c=(0, -1.75, 1.05), f=52, d=.05, fl=(-.3, -1.6, 1.0), bo=(.5, -11.4, 10.5, 2.3)),
 r_face=P(env='haut', cl='moyen', p=(-1.7, -6.6, 1.0), c=(.0, -.3, .52), f=78, d=.05, fl=(-.1, -.85, .45), bo=(0, 3.5, 9, 2.0)),
 r_cornes=P(env='haut', cl='gros', p=(-3.3, -3.9, 1.35), c=(.02, -.42, .72), f=92, d=.040, fl=(-.25, -.62, .7), bo=(0, 3.5, 9, 2.0)),
 r_profil=P(env='pre', cl='moyen', p=(-8.6, -1.2, 1.05), c=(0, -.10, .62), f=72, d=.05, fl=(-.35, 0, .5), bo=(13, -5.5, 7.5, 2.0)),
 r_dessus=P(env='haut', cl='moyen', p=(-1.5, -2.6, 8.6), c=(0, -.1, .3), f=66, d=.06, fl=(0, 0, .75), bo=(0, 2.0, 11, 2.0)),
 r_mange=P(env='haut', cl='gros', p=(-4.0, -3.7, 1.25), c=(-.02, -.78, .36), f=72, d=.045, fl=(-.2, -.85, .35), bo=(0, 3.5, 9, 2.0)),
 r_creuse=P(env='trou', cl='moyen', p=(-5.6, 3.0, 3.0), c=(0, -.45, .10), f=56, d=.05, fl=(-.3, -.3, .3), bo=(0, -11.2, 10, 2.2)),
 r_ejecte=P(env='trou', cl='moyen', p=(-6.6, 3.9, 2.0), c=(0, .15, .35), f=50, d=.05, fl=(-.3, .6, .4), bo=(0, -11.2, 10, 2.2)),
 r_sort=P(env='trou', cl='moyen', p=(-2.3, 5.0, 2.35), c=(0, -.75, -.10), f=66, d=.045, fl=(-.1, -.3, .0), bo=(0, -11.2, 10, 2.2)),
 r_entre=P(env='tunnel', cl='large', p=(-9.2, -2.2, 1.5), c=(0, -.95, .75), f=44, d=.05, fl=(-.4, -.6, .6)),
 r_duel=P(env='tunnel', cl='moyen', p=(-7.8, -.55, 1.15), c=(0, -.72, .72), f=60, d=.045, fl=(-.35, -.7, .55)),
 r_oeuf=P(env='tunnel', cl='moyen', p=(-9.0, -1.0, 1.9), c=(0, -.75, .95), f=52, d=.05, fl=(-.5, -.8, .7)),
 r_larve=P(env='tunnel', cl='gros', p=(-7.2, -.9, 1.5), c=(0, 0, 1.0), f=62, d=.045, fl=(-.45, 0, 1.0)),
 r_tire=P(env='pre', cl='moyen', p=(-9.6, -2.6, 1.55), c=(0, -.35, .80), f=54, d=.05, fl=(-.4, -.2, .6), bo=(14, -7, 8, 2.1)),
 r_tire2=P(env='pre', cl='moyen', p=(-4.4, 5.4, 1.15), c=(0, .05, .62), f=62, d=.05, fl=(-.3, .5, .5), bo=(9, -13, 8, 2.1)),
 r_faible=P(env='trefle', cl='moyen', p=(-5.4, -5.0, 1.8), c=(0, -.2, .45), f=66, d=.055, fl=(-.3, -.6, .45)))
PC = PLANS[PLAN]; ENV = PC['env']; ETAT['cl'] = PC['cl']; NO, BZ, VE = A3(.014, .012, .011), A3(.070, .042, .022), A3(.018, .034, .020); G0 = {}
M_CU = carapace('carapace_r', .24, .70, .22, .28, 8, 60, 85, Metallic=.35); MO = matiere('oeil_b', (.02, .012, .008), .12, Coat_Weight=1.); M_FR = matiere('frange', (.17, .075, .030), .45); M_FE = realiste(matiere_attr('fanion', .5), 9, 60, 90, .2, .3)
# ---------------------------------------------------------------- l'animal (modèle validé ; pattes posées sur le vrai relief)
def corps_bousier():
    def f(P):
        e = ell(P, (0, .40, .40), (.50, .64, .345)); e = np.maximum(e, .16 - P[..., 2]); pr = ell(P, (0, -.30, .42), (.525, .41, .375)); pr = np.maximum(pr, .14 - P[..., 2]); t = ell(P, (0, -.76, .27), (.275, .245, .105)); v = ell(P, (0, .10, .23), (.40, .72, .19)); d = smin(e, pr, .012); d = smin(d, v, .03); d = smin(d, t, .035)
        return smin(d, ell(P, (0, -.93, .235), (.21, .12, .045)), .05)
    V, F = sculpte(f, (-.62, -1.12, -.02), (.62, 1.12, .86), .0165 if PC['cl'] != 'gros' else .0125); N = normales(V, F); x, y, z = V[:, 0], V[:, 1], V[:, 2]; ax = np.abs(x); n = len(V); el = lisse(.0, .04, y - .045 + .10 * (x / .5) ** 2) * lisse(.17, .22, z)
    w = ax / np.sqrt(np.clip(1 - ((y - .40) / .68) ** 2, .05, 1)); st = np.abs(np.sin(w * 2 * np.pi * 6.6)) ** .35 - 1; su = np.exp(-(ax / .009) ** 2); V = V + N * (el * (.015 * st - .022 * su))[:, None]; pt = (1 - el) * lisse(.15, .25, z) * (y > -.75); V = V - N * (.006 * pt * lisse(.35, .75, np.sin(x * 95) * np.sin(y * 95) + .3 * bruit(V, 20, 2)))[:, None]
    c = mx(T1(NO, n), T1(BZ, n), .5 * lisse(-.2, .6, bruit(V, 2.4, 2))); c = mx(c, T1(VE, n), .5 * lisse(0, .6, bruit(V, 1.8, 6))); c = mx(c, T1(BZ * 1.7, n), .5 * el * lisse(.5, .9, bruit(V, 6, 4))); c = c * (1 + .8 * el * np.clip(st + .6, -.6, 0))[:, None]; return V, F, N, c
class Bousier:
    """avant = -Y ; femelle : pas de cornes, une simple crête"""
    def __init__(s, k=1., femelle=False, ton=1., g=0):
        if not G0: G0['c'] = corps_bousier()
        V, F, N, c = G0['c']; r = s.r = vide('bousier'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; s.g = g; s.V0 = V; s.B = peau('corps', V, F, c * ton, r, M_CU); s.t = vide('tete', r); n1 = 60; ft = np.array(f_tuyau(n1, 18))
        for c_ in (-1, 1):
            if not femelle: w = tuyau([(c_ * .15, -.70, .33), (c_ * .30, -.74, .52), (c_ * .435, -.62, .76), (c_ * .43, -.36, .98), (c_ * .30, -.08, 1.10)], ([0, .1, .4, .75, 1], [.075, .066, .050, .032, .006]), n1, 18); w = w + .004 * bruit(w, 14, 3)[:, None]; peau('corne', w, ft, mx(T1(NO, len(w)), T1(BZ * 1.5, len(w)), .7 * np.repeat(np.linspace(0, 1, n1), 18)) * ton, s.t, M_CU)
            bosse('oeil', (.052, .075, .042), MO, s.t, (c_ * .232, -.665, .300))
        if femelle: w = tuyau([(-.19, -.70, .345), (0, -.73, .375), (.19, -.70, .345)], ([0, .5, 1], [.018, .034, .018]), 30, 10); peau('crete', w, np.array(f_tuyau(30, 10)), T1(NO, len(w)), s.t, M_CU)
        rq = np.random.default_rng(3 + g); k_ = rq.choice(np.where((V[:, 2] < .25) & (V[:, 1] > -.72))[0], 1500); soies(r, V[k_], N[k_] + np.array([0, .3, -.25]) + .5 * rq.normal(size=(1500, 3)), .035 + .06 * rq.random(1500), .0022, M_FR, .12)
        k_ = rq.choice(np.where((V[:, 2] < .235) & (V[:, 1] < -.80))[0], 260); soies(s.t, V[k_] - np.array([0, -.60, .27]) * 0, N[k_] + np.array([0, -.3, -.3]) + .3 * rq.normal(size=(260, 3)), .025 + .035 * rq.random(260), .0020, M_FR, .1); s.T = Tuyaux(r, M_CU, 20, 13); s.D = Tuyaux(r, M_CU, 7, 6); s.A = Tuyaux(s.t, M_FE, 12, 8)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., tete=0., cote=0., amp=.17, sol=None, av=None, ecart=1., ant=1., batt=0., W=3.):
        """tete : hauteur des cornes ; sol(x, y) : hauteur du terrain ; av(c) : point du monde tenu par la patte avant ; batt : pattes en l'air qui battent ; W : pulsation des antennes"""
        s.r.rotation_quaternion = q; s.r.location = pos; Rm = np.array(q.to_matrix()); pos = V3(*pos); piv = V3(0, -.60, .27); R = np.array((qz(cote) @ qx(tete)).to_matrix()); V = s.V0.copy(); k = lisse(-.60, -.66, V[:, 1])[:, None] * (V[:, 2] < .38)[:, None]; V = V + ((V - piv) @ R.T + piv - V) * k; maj(s.B, V); s.t.matrix_local = Matrix.Translation(Vector(piv)) @ Matrix(R.tolist()).to_4x4() @ Matrix.Translation(-Vector(piv)); L, D_ = [], []
        for i, (y0, yp, xp, h_) in enumerate(((-.38, -.84, .60, .24), (.04, .10, .86, .30), (.34, .92, .74, .32))):
            for c in (-1, 1):
                a, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), amp, .13); h = V3(c * .24, y0, .17); p = V3(c * xp * ecart, yp + a, .03 + lv); fa = 5. * i + 2.1 * c
                if batt: p = p + batt * V3(c * .10 * math.sin(9 * t + fa), .20 * math.sin(11 * t + fa), .22 + .16 * math.sin(10 * t + 1.7 * fa))
                elif av is not None and i == 0: p = Rm.T @ (V3(*av(c)) - pos) / s.k
                elif sol is not None: w_ = Rm @ (p * s.k) + pos; w_[2] = sol(w_[0], w_[1]) + (.03 + lv) * s.k; p = Rm.T @ (w_ - pos) / s.k; p[2] = np.clip(p[2], -.42, .52)
                g = genou(h, p, c, h_, .10, .50); ti = g * .22 + p * .78 + V3(0, 0, .03); w = ti - g; w /= np.linalg.norm(w); L += segs([h, h + V3(c * .12, (.0 if i else -.05), .0), g, ti], (.085, .098, .062 if i else .078)); L += [([tuple(g), tuple(g * .4 + ti * .6), tuple(ti)], ([0, .3, .9, 1], [.035, .055, .085 if i else .100, .05]), (1, .5))]; ex = V3(c * .10, .12 * (i - .7), -.02); L += segs([ti, ti * .5 + p * .5 + ex * .5, p + ex], (.022, .017))
                for j in range(4): b = g + (ti - g) * (.32 + .20 * j); o = V3(c * .75, -.55 if i == 0 else -.1, -.10); o -= w * (o @ w); o /= np.linalg.norm(o); lg = (.085 + .018 * j) * (1 if i == 0 else .55); D_.append(([tuple(b + o * .03), tuple(b + o * (.03 + lg * .6)), tuple(b + o * (.03 + lg) + w * .03)], ([0, .5, 1], [.034, .022, .005]), (1, .7)))
        s.T.pose(L, lambda V, u, k_: mx(T1(NO * 1.3, len(V)), T1(BZ * 1.3, len(V)), .4 + .4 * bruit(V, 6, 1))); s.D.pose(D_, lambda V, u, k_: T1(NO * 1.3, len(V))); A = []
        for c in (-1, 1): b = V3(c * .27, -.80, .27); m = b + V3(c * .15, -.08 - .03 * math.sin(2 * W * t + 2 * c), (.03 + .035 * math.sin(W * t + c)) * ant - .06 * (1 - ant)); A.append(([tuple(b), tuple((b + m) / 2 + V3(0, 0, .015)), tuple(m)], ([0, 1], [.013, .010]), (1, 1))); A += [([tuple(m), tuple(m + V3(c * .05, -.05 + (.020 + .020 * ant) * j, .015)), tuple(m + V3(c * .115, -.055 + (.030 + .035 * ant) * j, .02))], ([0, .5, .9, 1], [.010, .026, .024, .008]), (.45, 1)) for j in range(3)]
        s.A.pose(A, lambda V, u, k_: T1((.20, .085, .030), len(V)))
    def marche(s, t, x, y, cap=0., dz=0., tang=0., **k):   # corps couché sur la pente réelle sous ses pattes
        S = SOL; f, d = V3(math.sin(cap), -math.cos(cap), 0), V3(math.cos(cap), math.sin(cap), 0); e = .75 * s.k; h = lambda v: float(S(x + v[0], y + v[1])); a = h(f * e); b = h(-f * e); l = h(d * .5 * s.k); r = h(-d * .5 * s.k); av_ = f * 2 * e + V3(0, 0, a - b); la_ = d * s.k + V3(0, 0, l - r); Y = -av_ / np.linalg.norm(av_); X_ = la_ - Y * (la_ @ Y); X_ /= np.linalg.norm(X_); Z = np.cross(X_, Y); q = Matrix(np.c_[X_, Y, Z].tolist()).to_quaternion() @ qx(tang); s.pose(t, q, (x, y, (a + b + h(f * 0)) / 3 + dz), sol=S, **k)
# ---------------------------------------------------------------- matières et décor
rq = np.random.default_rng(9); ONDES = {}
def fb(V, s, g=0, n=26):   # bruit sans direction ni quadrillage : somme d'ondes de directions quelconques
    if g not in ONDES: q = np.random.default_rng(100 + g); d = q.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; ONDES[g] = d * (.55 + 1.3 * q.random((n, 1)) ** 1.5), q.random(n) * TAU
    k, p = ONDES[g]; V = np.asarray(V, float).reshape(-1, 3); o = np.zeros(len(V))
    for a, b in zip(k, p): o += np.sin(V @ (a * s * 2.6) + b)
    return o / n ** .5 * .75
_n = lambda x, y, s, g: fb(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), s, g).reshape(np.shape(x))
M_TE = realiste(matiere_attr('terre_p', .95, Specular_IOR_Level=.2), 2.5, 16, 24, .4, 1.); brume(M_TE); M_MO = mat_nu(m_mele('motte', (.05, .032, .018), (.17, .115, .065)), .95); grain(M_MO, 12, 1.); M_BO = realiste(matiere_attr('bouse', .62, Coat_Weight=.22, Coat_Roughness=.38, Specular_IOR_Level=.35), 2.2, 11, 17, .35, .8); M_BS = realiste(matiere_attr('bouse_s', .80, Coat_Weight=.05, Coat_Roughness=.5, Specular_IOR_Level=.16), 2.2, 11, 17, .30, .9); M_VG = m_vegetal('vg', .45, .38); TA = [(.055, .140, .020), (.090, .190, .032), (.150, .225, .050), (.24, .22, .10)]; M_PAI = matiere_attr('paille', .6)
C0 = V3(*PC['c']); dc = C0 - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); BO = PC.get('bo')
def bouse_h(x, y):   # hauteur d'une bouse fraîche : bord roulé, cercles d'étalement, grumeaux
    cx, cy, R, H0 = BO; X, Y = (np.asarray(x, float) - cx) / R, (np.asarray(y, float) - cy) / R; rr = np.hypot(X, Y) + .030 * _n(X, Y, 3, 2) + .012 * _n(X, Y, 9, 5); h = H0 * np.clip(1 - rr ** 5, 0, 1) ** .6 * (1 + .06 * np.cos(rr * 26 + 1.5 * _n(X, Y, 2, 4))) + .10 * _n(x, y, .8, 3) + .055 * _n(x, y, 2.2, 6) + .034 * np.abs(_n(x, y, 5., 1)) - .022 * np.abs(_n(x, y, 11., 9)); return np.where(rr < 1.0, h, -.5), rr
Z0 = float(bouse_h(0., 0.)[0]) if ENV == 'haut' else 0.
def tranchee(x, y): return -1.65 * lisse(1.3, -2.4, np.asarray(y, float)) * lisse(1.35, .95, np.abs(x) + .10 * _n(x, y, 2.2, 3)) if ENV == 'trou' else 0.
def relief(x, y):
    p = lisse(.6, 2.2, np.hypot(x, np.asarray(y) + .6)) if ENV != 'trou' else lisse(1.0, 2.6, np.abs(x)); z = .10 * _n(x, y, .8, 3) * p + .03 * _n(x, y, 3.1, 5) + tranchee(x, y) - Z0
    if ENV == 'trou': z = z + np.where(np.asarray(x) < 0, .12, .42) * np.exp(-((np.abs(x) - 1.75) / .55) ** 2 - ((np.asarray(y) - .9) / 1.1) ** 2) * (1 + .3 * _n(x, y, 3.3, 8))   # déblais de chaque côté
    return z
def dessus_b(x, y):
    h, rr = bouse_h(x, y); h = h - Z0
    if PLAN == 'r_mange': h = h + .26 * np.exp(-(np.asarray(x) / .60) ** 2 - ((np.asarray(y) + 1.40) / .34) ** 2) - .07 * np.exp(-(np.asarray(x) / .35) ** 2 - ((np.asarray(y) + .95) / .22) ** 2)
    return h
SOL = lambda x, y: np.maximum(relief(x, y), dessus_b(x, y)) if BO and ENV != 'trou' else relief(x, y)
def col_te(V): return mx(T1((.055, .036, .020), len(V)), T1((.145, .100, .058), len(V)), .5 + .5 * bruit(V, 2.6, 1))
def col_bo(V, g=1.): c = mx(T1((.020, .015, .006), len(V)), T1((.072, .052, .019), len(V)), np.clip(.5 + .5 * fb(V, 2.2, 1), 0, 1)); return mx(c, T1((.115, .092, .034), len(V)), .55 * lisse(.35, 1., fb(V, 7, 4))) * g
def brins_paille(n, f, L=(.10, .45), g=4):   # débris d'herbe non digérée
    r = np.random.default_rng(g); X = [(p, d / np.linalg.norm(d)) for p, d in (f(r) for _ in range(n))]; V = []; ff = np.array(f_tuyau(4, 4)); F = []
    for i, (p, d) in enumerate(X): l = L[0] + (L[1] - L[0]) * r.random() ** 2; V.append(tuyau([tuple(p - d * l / 2), tuple(p + r.normal(size=3) * .02), tuple(p + d * l / 2)], ([0, 1], [.012, .008]), 4, 4)); F.append(ff + i * 16)
    V = np.concatenate(V); return V, np.concatenate(F), np.repeat(np.array([(.30, .24, .10), (.20, .19, .06), (.42, .34, .17)])[r.integers(3, size=n)] * (.6 + .6 * r.random((n, 1))), 16, 0)
from scipy.spatial import cKDTree as KDTree
def colle(V2, V, c=(0, 0, 0)):   # chaque brin de paille épouse la surface réelle (anneaux de 4 points), rien ne flotte
    c = np.array(c, float); S = V - c; R = np.linalg.norm(S, axis=1); a = KDTree(S / R[:, None]); W = (V2 - c).reshape(-1, 4, 3); m = W.mean(1); n = np.linalg.norm(m, axis=1); u = m / n[:, None]; k = a.query(u, 4)[1]; return (W + (u * (R[k].mean(1) + .004 - n)[:, None])[:, None]).reshape(-1, 3) + c
def brin(rq): return ruban(rq, TA[:3] + [TA[3]] * (rq.random() < .3), M_VG, .013, 30, .05)
BN = [brin(rq) for _ in range(12)]
def trefle(mat, r):   # feuille de trèfle blanc : trois folioles en coeur renversé, chevron pâle
    V, F, C = [], [], []; k = 0; n, m = 15, 11; b = np.array((.050, .150, .026)) * (.8 + .5 * r.random())
    for a in (-2.09, 0, 2.09):
        t, u = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing='ij'); l = .40 * np.sin(np.pi * np.clip(t * .80, 0, 1)) ** .8; y = .04 + t * (1 - .10 * np.exp(-(u / .22) ** 2) * t ** 6) * .92; x = l * u; z = .16 * np.abs(x) + .10 * t - .16 * t ** 2 + .012 * np.sin(u * 26 + t * 8); v = rotz(np.stack([x, y, z], -1).reshape(-1, 3), a); ch = np.exp(-((t - .50 + .25 * np.abs(u)) / .07) ** 2).ravel(); V.append(v); C.append(mx(T1(b, n * m) * (1 + .22 * np.cos(u.ravel() * 40 + t.ravel() * 9))[:, None], T1((.26, .36, .19), n * m), .55 * ch)); F += [(k + i * m + j, k + i * m + j + 1, k + (i + 1) * m + j + 1, k + (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; k += n * m
    return maille_c('trefle', np.concatenate(V), F, np.concatenate(C), mat)
if ENV != 'tunnel':
    if ENV == 'trou':   # terrain plus fin autour du trou
        g_ = np.linspace(-1, 1, 330); g_ = np.sign(g_) * np.abs(g_) ** 2.1 * 30; X, Y = np.meshgrid(g_, g_ - .3, indexing='ij'); V = np.c_[X.ravel(), Y.ravel(), relief(X, Y).ravel()]; n_ = len(g_); peau('sol', V, np.array([(i * n_ + j, (i + 1) * n_ + j, (i + 1) * n_ + j + 1, i * n_ + j + 1) for i in range(n_ - 1) for j in range(n_ - 1)]), mx(col_te(V), col_te(V) * .55, lisse(-.15, -1.0, V[:, 2])), None, M_TE)
    else: sol(relief, 34, 200, col_te, M_TE, 4.)
    sur_b = (lambda x, y: bool(bouse_h(x, y)[1] < 1.01)) if BO else (lambda x, y: False)
    for i in range(900 if ENV != 'trou' else 1500):
        x, y = rq.normal() * 3.4, -.5 + rq.normal() * 3.4; k = .015 + .13 * rq.random() ** 4
        if sur_b(x, y): continue
        if ENV == 'trou' and abs(x) < 1.15 and k > .045: continue
        if math.hypot(x, y + .6) > 1.5 or k < .035: rocher(x, y, float(relief(x, y)) + k * .3, k, M_MO, i * .7, (1.2, 1, .8))
    if ENV == 'trou':
        for i in range(420): c = rq.choice((-1, 1)); x, y = c * (1.75 + .40 * rq.normal()), .9 + .8 * rq.normal(); k = .03 + .10 * rq.random() ** 2; abs(x) > 1.05 and (x > 0 or i % 5 == 0) and not sur_b(x, y) and rocher(x, y, float(relief(x, y)) + k * .4, k, M_MO, i * .9, (1.2, 1, .85))
    if BO:
        n1 = 420; g = np.linspace(-1, 1, n1); g = np.sign(g) * np.abs(g) ** 1.45; X, Y = np.meshgrid(g * (BO[2] + 1.5 + abs(BO[0])), g * (BO[2] + 1.5 + abs(BO[1])) * 1.05, indexing='ij'); h, rr = bouse_h(X, Y); h = dessus_b(X, Y)
        if ENV == 'trou': m = lisse(1.7, 1.0, np.abs(X)) * (Y > -6); vo = .06 + .16 * m + .07 * _n(X, Y, 1.6, 2) + .03 * _n(X, Y, 5, 3); h = np.where(m > 0, np.where(rr >= 1.0, h * (1 - m) + vo * m, np.maximum(h, vo * m - .5 * (1 - m))), h); M_NO = matiere('noir', (.006, .004, .003), 1.); planche('fond', 6, .1, 3.2, (0, -3.9, -.9), mat=M_NO); planche('plafond', 5.4, 6, .06, (0, -5.2, .02), mat=M_NO)
        V = np.c_[X.ravel(), Y.ravel(), h.ravel()]; ra = rr.ravel(); F = np.array([(i * n1 + j, (i + 1) * n1 + j, (i + 1) * n1 + j + 1, i * n1 + j + 1) for i in range(n1 - 1) for j in range(n1 - 1)]); F = F[(ra[F] < 1.03).any(1)]; peau('bouse', V, F, col_bo(V, .72), None, M_BS)
        def p_(r): x, y = r.normal() * 2.6, r.normal() * 2.6; x, y = (x, y) if sur_b(x, y) else (BO[0] + .5 * BO[2] * r.normal(), BO[1] + .5 * BO[2] * r.normal()); return V3(x, y, float(dessus_b(x, y)) + .008), V3(r.normal(), r.normal(), .12 * r.normal())
        V, F, c = brins_paille(420, p_); V = V[:]; peau('paille', V, F, c, None, M_PAI)
    for i in range(3000):
        q = 1.9 + 24 * rq.random() ** 1.3; p = C0 + dc * q + la * (rq.random() - .5) * (6 + q * 1.25)
        if not sur_b(p[0], p[1]) and math.hypot(p[0], p[1] + .6) > (1.7 if ENV != 'trou' else 2.7) and (PLAN not in ('r_tire', 'r_profil', 'r_arrive') or abs(p[0]) > 1.35): inst(BN[rq.integers(12)], (p[0], p[1], float(relief(p[0], p[1])) - .05), (1.25 + .32 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), 2.6 + 3.2 * rq.random())
    for i in range(60): x, y = rq.normal() * 3, -.5 + rq.normal() * 3; math.hypot(x, y + .6) > 1.6 and abs(x) > 1.3 and not sur_b(x, y) and ENV != 'trou' and (ENV != 'pre' or x > 2.2) and inst(BN[rq.integers(12)], (x, y, float(relief(x, y)) + .05), (.10 * rq.normal(), .1 * rq.normal(), 6.28 * rq.random()), 1.4 + 1.6 * rq.random())
    if ENV == 'trefle':
        TR = [trefle(M_VG, rq) for _ in range(6)]; M_TG = matiere_attr('tige', .5)
        for i in range(120):
            q = -1.2 + 11 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (5 + abs(q)); d_ = math.hypot(p[0], p[1])
            if d_ < 1.7 or (q < 1.2 and abs((p - C0) @ la) < 1.7): continue
            H_ = .5 + 1.9 * rq.random(); z = float(relief(p[0], p[1])); herbes(np.array([p[0]]), np.array([p[1]]), np.array([z]), np.array([H_]), [(.16, .20, .06)], M_VG, rq, .035, .0, 'tige'); inst(TR[rq.integers(6)], (p[0], p[1], z + H_ * .84), (.30 * rq.normal(), .30 * rq.normal(), 6.28 * rq.random()), .75 + .55 * rq.random())
        inst(TR[0], (-.95, -1.65, .02), (.05, -.06, .5), .90); inst(TR[2], (1.15, -1.35, .30), (-.15, .2, 2.), 1.0)
    MF = [matiere(f'fl{i}', c, .5, Subsurface_Weight=.3) for i, c in enumerate(((.85, .62, .03), (.80, .80, .78)))]
    for i in range(26 if ENV != 'haut' else 0):
        q = 6 + 13 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (4 + q); H_ = 2.4 + 2.6 * rq.random(); e = (p[0], p[1], H_ - Z0)
        if sur_b(p[0], p[1]): continue
        herbes(np.array([p[0]]), np.array([p[1]]), np.array([-Z0]), np.array([H_ * 1.12]), TA[:2], M_VG, rq, .035, .05, 'tige')
        for j in range(5 if i % 2 else 11): a = 6.283 * j / (5 if i % 2 else 11); bosse('petale', (.20, .13, .035) if i % 2 else (.26, .055, .02), MF[0 if i % 2 else 1], None, (e[0] + .24 * math.cos(a), e[1] + .24 * math.sin(a), e[2]), (0, -.3, a))
    ciel((.11, .13, .07), (.80, .92, 1.), .90); k_ = C0 - dc * 3; lampe(tuple(k_ + la * -2.8 + V3(0, 0, 5.4)), tuple(C0), 2.4, 760, (1, .96, .88)); lampe(tuple(C0 + dc * 5 + la * 1.5 + V3(0, 0, 5)), tuple(C0), 1.6, 1150, (1, .90, .66)); camera(PC, (1.8, 27) if ENV != 'haut' else (5, 48))
    AVP = dict(r_arrive=[(-1.2, -1.2, 3)], r_grimpe=[(-1.18, -1.2, 3)], r_profil=[(1.2, -1.22, 3)], r_tire=[(-1.2, -1.22, 3)], r_tire2=[(1.2, -1.2, 3)], r_faible=[(1.2, -1.2, 3)], r_ejecte=[(1.2, -1.2, 3)], r_creuse=[(-1.2, -1.25, 3)]).get(PLAN)
    if AVP: cadre(BN[:3], rq, PC['f'], AVP, 1.1)
else:   # galerie en coupe : le terrain est ouvert du côté de la caméra
    HT, PR = dict(r_oeuf=(2.75, 2.7), r_larve=(4.6, 3.0)).get(PLAN, (1.95, 2.0)); XC = -1.0; ny = 330
    if PLAN == 'r_oeuf': ht = lambda y: 1.75 + 1.05 * lisse(1.9, .6, y) * lisse(-4.4, -3.2, y)
    else: ht = lambda y: HT + 0 * y
    zs = lambda y: .06 * np.sin(np.asarray(y) * .9 + .5) + .035 * np.sin(np.asarray(y) * 2.3) - .06 * math.sin(.5); SOL = lambda x, y: zs(y) + 0 * np.asarray(x) - (.9 if PLAN == 'r_larve' else 0)
    y_ = np.linspace(-9.5, 9.5, ny); u1, u2 = np.linspace(1, 0, 60) ** 1.7, np.linspace(0, 1, 50) ** 1.7; fi = np.linspace(np.pi / 2, -np.pi / 2, 130); s_ = lambda a: np.sign(a) * np.abs(a) ** .62; h = ht(y_)[:, None]; z0 = np.array([float(SOL(0, v)) for v in y_])[:, None]
    Xa = np.concatenate([np.full((ny, 60), XC), XC + PR * np.abs(np.cos(fi))[None] ** .62 * np.ones((ny, 1)), np.full((ny, 50), XC)], 1); Za = np.concatenate([z0 + h + 6 * u1[None], z0 + h / 2 + h / 2 * s_(np.sin(fi))[None], z0 - 5 * u2[None]], 1); Ya = np.repeat(y_[:, None], Xa.shape[1], 1); m_ = Xa.shape[1]; V = np.stack([Xa, Ya, Za], -1).reshape(-1, 3); k = np.concatenate([np.full(60, 1.), np.where(np.sin(fi) < -.80, .16, 1.), np.full(50, 1.)]); k = np.tile(k, ny)[:, None]
    b1 = np.stack([fb(V, .7, 3) * .12 + fb(V, 2.4, 4) * .055 + np.abs(fb(V, 6., 5)) * .035, 0 * V[:, 0], fb(V, .8, 7) * .09 + fb(V, 2.7, 8) * .045 + fb(V, 7., 9) * .015], -1); V = V + b1 * k; F = np.array([(i * m_ + j, i * m_ + j + 1, (i + 1) * m_ + j + 1, (i + 1) * m_ + j) for i in range(ny - 1) for j in range(m_ - 1)]); fa = np.tile(np.concatenate([np.ones(60), np.zeros(130), np.ones(50)]), ny); co_ = mx(T1((.075, .047, .026), len(V)), T1((.19, .125, .070), len(V)), .5 + .5 * np.clip(fb(V, 1.4, 1), -1, 1)); co_ = mx(co_, T1((.045, .030, .018), len(V)), .55 * lisse(.2, .9, fb(V * [1, .35, 1.6], .9, 6))); peau('galerie', V, F, co_ * (1 - .12 * fa)[:, None], None, M_TE)
    for i in range(520):   # cailloux et mottes pris dans la coupe
        y, z = (rq.random() - .5) * 13, -3.5 + 9 * rq.random(); k = .03 + .15 * rq.random() ** 4; zz = float(SOL(0, y)); hh = float(ht(np.array(y)))
        if zz - k * 1.1 < z < zz + hh + k * 1.1: continue
        rocher(XC + .12 * fb(V3(XC, y, z)[None], .7, 3)[0] + .02, y, z, k, M_MO, i * .7, (.8, 1.2, .9))
    for i in range(150): x, y = -.8 + 1.9 * rq.random(), (rq.random() - .5) * 11; k = .015 + .06 * rq.random() ** 3; (abs(x) > .75 or k < .03) and rocher(x, y, float(SOL(x, y)) + k * .3, k, M_MO, i * .9)
    M_RA = matiere_attr('racine', .7, Subsurface_Weight=.15)
    for i in range(34):   # radicelles
        y = (rq.random() - .5) * 13; z = 2.0 + 4 * rq.random() if i % 3 else -.6 - 1.6 * rq.random(); P_ = [V3(XC - .02, y, z)]; d = V3(0, rq.normal(), -.8 * rq.random())
        for j in range(7): d = d + V3(0, .5 * rq.normal(), .25 * rq.normal()); q_ = P_[-1] + .28 * d / np.linalg.norm(d); q_[0] = XC + .12 * fb(V3(XC, q_[1], q_[2])[None], .7, 3)[0] - .05; P_.append(q_)
        zz = [(float(SOL(0, p[1])), float(ht(np.array(p[1])))) for p in P_]
        if any(a - .1 < p[2] < a + b + .1 for p, (a, b) in zip(P_, zz)): continue
        w = tuyau([tuple(p) for p in P_], ([0, 1], [.022 + .02 * rq.random(), .006]), 40, 7); peau('racine', w, np.array(f_tuyau(40, 7)), T1((.42, .33, .21), len(w)) * (.7 + .4 * rq.random()), None, M_RA)
    ciel((.10, .075, .05), (.42, .36, .30), .60); lampe((-6.6, 1.4, 4.4), (0, -.4, .6), 2.4, 760, (1, .92, .80)); lampe((-.1, -7.4, 1.25), (0, -1.0, .6), 1.1, 430, (.92, .96, 1)); lampe((-4.5, -6.0, 1.2), (0, -.8, .5), 1.6, 230, (1, .84, .62)); camera(PC, (5., 60))
def boule(c, r, g, ouverte=False, creux=None, pas=.034):   # boule de ponte : bouse tassée ; ouverte = coupée face à la caméra
    c, r = V3(*c), V3(*r); L_ = r * 1.25
    def f(P): d = ell(P, (0, 0, 0), r) + .05 * fb(P, 1.6, g).reshape(P.shape[:-1]) + .022 * fb(P, 5, g + 20).reshape(P.shape[:-1]); return d if not ouverte else np.maximum(np.maximum(d, -.42 * r[0] - P[..., 0] + .03 * bruit(P.reshape(-1, 3), 5, 2).reshape(P.shape[:-1])), -ell(P, creux[0], creux[1]))
    V, F = sculpte(f, -L_, L_, pas); V = V + normales(V, F) * (.012 * fb(V, 14, g + 30))[:, None]; o = peau('boule', V + c, F, col_bo(V, .95), None, M_BO); V2, F2, c2 = brins_paille(90, lambda q: (lambda u: (c + (u / np.linalg.norm(u)) * r * 1.005, np.cross(u, q.normal(size=3))))((lambda u: V3(abs(u[0]) if ouverte else u[0], u[1], u[2]))(q.normal(size=3))), (.08, .34), g); peau('paille', colle(V2, V + c, c), F2, c2, None, M_PAI); return o
if PLAN == 'r_oeuf':
    boule((.05, -1.55, .80), (.78, .98, .82), 3, True, ((-.42, 0, .22), (.42, .36, .42))); boule((.30, -3.35, .74), (.80, .92, .78), 7); M_OE = matiere('oeuf', (.86, .80, .66), .30, Subsurface_Weight=.5, Subsurface_Radius=(.2, .12, .06), Coat_Weight=.4); bosse('oeuf', (.155, .155, .30), M_OE, None, (-.40, -1.55, 1.00), (.10, .12, 0))
if PLAN == 'r_larve': boule((.10, 0, 1.0), (1.55, 1.95, 1.65), 5, True, ((-.62, 0, 0), (.98, 1.20, 1.12)), .042)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); R_ = Bousier(femelle=PLAN == 'r_oeuf') if PLAN != 'r_larve' else None; RV = Bousier(.95, ton=1.25, g=5) if PLAN in ('r_duel', 'r_entre', 'r_ejecte') else None
if ENV == 'pre' and 'tire' in PLAN:   # la charge : un énorme morceau de bouse
    CH = vide('charge'); r_ = V3(1.20, 1.18, 1.02)
    def f(P): p = P.reshape(-1, 3); return np.maximum(ell(P, (0, 0, 0), r_) + (.13 * fb(p, 1.0, 4) + .055 * fb(p, 3.2, 2) + .022 * fb(p, 8, 6)).reshape(P.shape[:-1]), -.80 - P[..., 2])
    V, F = sculpte(f, (-1.5,) * 3, (1.5,) * 3, .036); peau('charge', V, F, col_bo(V), CH, M_BO); V2, F2, c2 = brins_paille(220, lambda q: (lambda u: (u / np.linalg.norm(u) * r_ * V3(1, 1, .98) * .99, np.cross(u, q.normal(size=3))))(q.normal(size=3) + V3(0, 0, .25)), (.10, .55), 8); peau('paille', colle(V2, V), F2, c2, CH, M_PAI)
MT = []
if PLAN in ('r_creuse', 'r_ejecte'): r9 = np.random.default_rng(4); MT = [(rocher(0, 0, 0, .035 + .085 * r9.random() ** 1.5, M_MO, i * 1.3, (1.1, 1, .85)), r9.random(6)) for i in range(34)]
if PLAN == 'r_larve':
    M_LA = realiste(matiere_attr('larve', .38, Subsurface_Weight=.45, Subsurface_Radius=(.16, .09, .05), Coat_Weight=.35, Coat_Roughness=.25), 6, 40, 90, .10, .16); M_TL = matiere('tete_l', (.105, .036, .010), .42, Coat_Weight=.25); grain(M_TL, 22, .25); LT = vide('tl'); bosse('tete_l', (.235, .200, .215), M_TL, LT, (0, 0, 0), extra=lambda W: W * (1 + .06 * bruit(W, 5, 3) - .10 * np.exp(-(W[:, 0] / .05) ** 2))[:, None]); [bosse('mand', (.060, .045, .115), matiere(f'md{c}', (.07, .025, .012), .25), LT, (c * .075, -.075, -.185), (.5, -c * .35, 0)) for c in (-1, 1)]; LV = {}; LP = Tuyaux(None, M_LA, 14, 8); r8 = np.random.default_rng(2)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def larve(t):   # grosse larve blanche en C, bossue ; elle ronge sa paroi en se contractant
    w = TAU / 2; b = math.sin(w * t); n, m = 190, 34; u = np.linspace(0, 1, n); a = (-.60 + 4.55 * u) + .05 * b * (1 - u); ry, rz = .56 + .012 * b, .60; C = np.c_[np.full(n, -.62), -ry * np.sin(a), 1.02 + rz * np.cos(a) * 1.0]; C[:, 1] += .02 * b * (1 - u)
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; X_ = np.tile([1., 0, 0], (n, 1)); Nn = np.cross(T, X_); r = .355 * np.clip(np.sin(np.pi * np.clip(u * .90 + .06, 0, 1)), 0, 1) ** .42 * (1 + .20 * np.exp(-((u - .36) / .13) ** 2)); se = np.abs(np.sin(np.pi * 12 * u)) ** .45; vg = 1 + .030 * np.sin(TAU * (u * 2.0) - 2 * w * t); th = np.linspace(0, TAU, m, endpoint=False); ex = -np.sin(th)
    RR = r[:, None] * vg[:, None] * (.90 + .10 * se[:, None] * (.55 + .45 * np.clip(-np.sign((C[:, 1:2] * Nn[:, 1:2] + (C[:, 2:3] - 1.02) * Nn[:, 2:3])) * np.sin(th)[None] + 1, 0, 2))); RR[-1] = RR[0] = .01; V = C[:, None] + RR[..., None] * (np.cos(th)[None, :, None] * X_[:, None] + np.sin(th)[None, :, None] * Nn[:, None]); V = V.reshape(-1, 3); uu = np.repeat(u, m)
    if not LV: c = mx(T1((.60, .51, .37), len(V)), T1((.20, .19, .15), len(V)), .90 * lisse(.55, .80, uu)); c = c * (.72 + .28 * np.repeat(se, m))[:, None] * (1 + .12 * fb(V, 3, 5))[:, None]; LV['o'] = peau('larve', V, np.array(f_tuyau(n, m)), c, None, M_LA); ACTEURS.append(LV['o'])
    else: maj(LV['o'], V)
    d = -T[4]; e = C[4] + d * .10; LT.location = tuple(e); LT.rotation_euler = (Vector((0, -d[1], -d[2]))).to_track_quat('Z', 'X').to_euler(); LT.rotation_euler.rotate_axis('X', .16 * math.sin(3 * w * t)); L = []
    for i in range(3):
        k = 12 + 11 * i
        for s in (-1, 1): o = C[k]; dn = V3(0, 0, 1.02) - V3(0, o[1], o[2]); dn[0] = 0; dn = V3(0, -o[1], 1.02 - o[2]); dn /= np.linalg.norm(dn); p0 = o + V3(s * .20, 0, 0) + dn * .20; p1 = p0 + dn * .15 + V3(s * .07 - .05, 0, 0); p2 = p1 + dn * .12 + V3(-.03, .03 * math.sin(3 * w * t + i + s), .02); L.append(([tuple(p0), tuple(p1), tuple(p2)], ([0, .5, 1], [.045, .034, .010]), (1, 1)))
    LP.pose(L, lambda V, u, k_: T1((.62, .42, .20), len(V))); LP.o not in ACTEURS and ACTEURS.append(LP.o)
def mottes(t, y0=-1.5, y1=1.5):   # terre fraîche repoussée vers l'arrière, le long du corps
    for o, a in MT: u = (t / (1.6 + a[0]) + a[1]) % 1; y = y0 + (y1 - y0) * u ** .8; x = (1 if a[2] > .5 else -1) * (.72 + .55 * a[3] + .30 * u); z = float(SOL(x, y)); o.location = (x, y, z + .03 + .10 * abs(math.sin(9 * u + 6 * a[4])) * (1 - u)); o.rotation_euler = (6 * u + 6 * a[4], 4 * u, 6 * a[5]); q = min(1, 9 * u, 9 * (1 - u)); o.scale = (max(.01, q),) * 3
class M_: pass
def saccade(t, v, T_=.95, k=.75): return v * (t - k * T_ / TAU * math.sin(TAU * t / T_))   # effort par à-coups, sans jamais reculer
def _r_arrive(t): d = .62 * t; R_.marche(t, .02 * math.sin(t), 2.1 - d, .05 * math.sin(.9 * t), pas=d / .55, tete=.08 + .05 * math.sin(2.1 * t), cote=.10 * math.sin(1.3 * t))
def _r_grimpe(t): d = saccade(t, .50, .8, .45); R_.marche(t, 0, .35 - d, .04 * math.sin(1.4 * t), pas=d / .55, tete=.05 + .10 * math.sin(2.4 * t), cote=.10 * math.sin(1.7 * t))
def _r_profil(t): d = .40 * t; R_.marche(t, 0, .85 - d, 0., pas=d / .55, tete=.06 + .05 * math.sin(1.8 * t), cote=.06 * math.sin(1.1 * t))
def _r_face(t): w = TAU / 3; R_.marche(t, 0, 0, -.16 + .02 * math.sin(w * t), dz=.012 * math.sin(2 * w * t), pas=.31, amp=.03, tete=.10 + .07 * math.sin(w * t), cote=.16 * math.sin(w * t + 1), W=2 * w)
def _r_cornes(t): w = TAU / 2; R_.marche(t, 0, 0, -.05, dz=.008 * math.sin(2 * w * t), pas=.31, amp=.03, tete=.06 + .05 * math.sin(w * t), cote=.07 * math.sin(w * t + 1), W=w)
def _r_dessus(t): w = TAU / 3; R_.marche(t, 0, 0, .45 + .10 * math.sin(w * t), pas=.31 + .30 * math.sin(w * t), amp=.07, tete=.05 + .06 * math.sin(2 * w * t), cote=.20 * math.sin(w * t + .6), W=2 * w)
def _r_mange(t): w = TAU / 2; R_.marche(t, 0, .03 * math.sin(w * t), -.04, dz=.01, tang=.07 + .02 * math.sin(w * t), pas=.31, amp=.03, tete=.30 + .14 * math.sin(2 * w * t), cote=.10 * math.sin(w * t + 1), W=2 * w)
def _r_creuse(t): d = saccade(t, .28, .75, .95); R_.marche(t, .02 * math.sin(3 * t), .35 - d, .07 * math.sin(2 * t), dz=-.03, tang=.04 + .06 * math.sin(TAU * t / .75), pas=d / .30 + .3, amp=.10, tete=.14 + .30 * math.sin(TAU * t / .75), cote=.16 * math.sin(TAU * t / 1.5)); mottes(t, .1 - d - .5)
def _r_ejecte(t):
    y = E(t, (0, -3.6), (.62, .30), (1.0, 1.35), (1.5, 1.60)); ro = E(t, (.45, 0), (.95, 1.75), (1.35, 1.95), (2.0, .55), (2.4, .0)); z = float(SOL(.0, y)) + E(t, (.35, 0), (.70, .28), (1.0, .10)); fl = lisse(.3, .5, t) * (1 - lisse(1.9, 2.3, t))
    if fl < .02: RV.marche(t, .05, y, .0, pas=-y / .55, tete=.2)
    else: RV.pose(t, qz(.18 * lisse(.5, 1.5, t)) @ qy(-ro) @ qx(.22 * math.sin(3 * t) * fl), (.05 - .42 * math.sin(min(ro, 1.6)) * 0, y, z + .30 * math.sin(min(ro, 1.7)) + .02), batt=.85 * fl, tete=.15 + .1 * math.sin(9 * t), W=6.)
    yr = E(t, (0, -5.6), (.75, -2.6), (1.5, -1.75), (2.6, -1.6)); R_.marche(t, 0, yr, math.pi, pas=yr / .55, tete=.12 + .08 * math.sin(4 * t)); mottes(t * 1.4, -1.6, 2.2)
def _r_sort(t): w = TAU / 2; R_.marche(t, 0, -1.05 + .03 * math.sin(w * t), math.pi + .06 * math.sin(w * t), dz=.01 * math.sin(2 * w * t), pas=.31, amp=.03, tete=.10 + .08 * math.sin(w * t + .5), cote=.14 * math.sin(w * t), W=2 * w)
def _r_entre(t):
    d = saccade(t, 1.02, .9, .35); yv = -6.0 + min(d, 3.55 + .3 * lisse(3.4, 4, t)); a = lisse(1.6, 2.6, t); R_.marche(t, 0, 1.35 - .42 * lisse(2.5, 3.8, t), .0, dz=.01 * math.sin(3 * t), pas=.31 + .42 * lisse(2.5, 3.8, t) / .55, amp=.03 + .14 * lisse(2.4, 2.7, t), tete=.05 + .20 * a + .05 * math.sin(5 * t) * a, cote=.10 * math.sin(1.4 * t) * (1 - a), W=2.5 + 0 * a); RV.marche(t, .02, yv, math.pi, pas=-d / .55 * -1, tete=.10 + .08 * math.sin(2.2 * t), cote=.08 * math.sin(1.9 * t))
def _r_duel(t):
    g = .42 * lisse(.6, 3.6, t); f = .055 * math.sin(6.6 * t) + .05 * math.sin(2.3 * t); y = .52 - f - g; s = .045 * math.sin(4.1 * t); R_.marche(t, 0, y, .05 * math.sin(2.7 * t), tang=.05 + .03 * math.sin(6.6 * t), pas=(.6 - y) / .55 + .35 * t, tete=.24 + .13 * math.sin(4.7 * t), cote=.10 * math.sin(3.1 * t), amp=.11); RV.marche(t, .03 + s, y - 1.93, math.pi + .06 * math.sin(2.4 * t), tang=.03 + .04 * math.sin(6.6 * t + 1), pas=-(.6 - y) / .55 + .30 * t, tete=.06 + .15 * math.sin(4.7 * t + 1.7), cote=.12 * math.sin(3.1 * t + 1), amp=.11)
def _r_oeuf(t): w = TAU / 3; R_.marche(t, -.05, 1.05 + .03 * math.sin(w * t), .02 * math.sin(w * t), dz=.012 * math.sin(2 * w * t), pas=.31, amp=.03, tete=-.02 + .13 * math.sin(2 * w * t), cote=.12 * math.sin(w * t), W=2 * w)
def _r_larve(t): larve(t)
def tire(t, v, y0, cap=0.):
    d = saccade(t, v); y = y0 + d; e = math.sin(TAU * t / .95); yc = y - 2.06 - .035 * e; CH.location = (0, yc, .80 + float(SOL(0, yc))); CH.rotation_euler = (.035 * e, .012 * math.sin(3 * t), .3); av = lambda c: (c * .50, yc + 1.02, .62 + .05 * c * math.sin(1.7 * t)); R_.marche(t, 0, y, .02 * math.sin(2 * t), tang=.10 - .05 * e, pas=-d / .40, amp=.13, tete=.12 + .06 * e, av=av, ecart=1.06, W=4.)
def _r_tire(t): tire(t, .30, .15)
def _r_tire2(t): tire(t, .26, -.05)
def _r_faible(t): w = TAU / 3; R_.marche(t, 0, 0, .10, dz=-.075 + .012 * math.sin(w * t), pas=.31, amp=.02, tete=.20 + .035 * math.sin(w * t), cote=.03 * math.sin(w * t + 1), ecart=1.20, ant=.12, W=w)
for _t in (0., 1.2, 2.4): globals()['_' + PLAN](_t)   # pattes et antennes ne naissent qu'à la première pose : on pose avant de lister ce qui bouge
ACTEURS[:] = [o for o in bpy.data.objects if o.name not in AVANT]
rendu(globals()['_' + PLAN], ACTEURS, ombre=1.2 if ENV in ('pre', 'trefle', 'haut') else .45)
