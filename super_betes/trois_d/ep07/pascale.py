# Pascale le pipa américain (Pipa pipa), mare d'Amazonie : python pascale.py sortie/ plan mode images   (1 unité = 6 cm)
from gaine import *
from scipy.spatial import cKDTree
studio.BR = (.115, .085, .030)
PLANS = dict(
 pose=dict(cl='moyen', p=(-4.4, -6.8, 3.3), c=(.0, -.12, .22), f=74, d=.060, fl=(-.2, -.8, .3), s=3),
 gros=dict(cl='gros', p=(-3.2, -6.4, 1.75), c=(-.05, -1.30, .20), f=108, d=.050, fl=(-.1, -1.5, .2), s=4),
 naissance=dict(cl='gros', p=(-3.2, -5.2, 3.3), c=(.02, .02, .36), f=112, d=.055, fl=(-.1, -.1, .45), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; NAIS = PLAN == 'naissance'; BRU, BRC, BRF, OCR = A3(.082, .046, .025), A3(.165, .100, .054), A3(.026, .015, .009), A3(.27, .175, .095)
M_CR = realiste(matiere_attr('peau_p', .46, Subsurface_Weight=.15, Subsurface_Radius=(.05, .03, .015), Coat_Weight=.16, Coat_Roughness=.3), 5, 30, 85, .34, .9, rug=.50); M_PA = m_vegetal('palmure', .40, .35)
YW = ([-1.72, -1.64, -1.45, -1.20, -.95, -.60, .0, .60, 1.0, 1.25, 1.38], [.02, .13, .27, .50, .69, .80, .87, .88, .74, .42, .05]); YH = ([-1.72, -1.6, -1.2, -.6, .0, .6, 1.0, 1.25, 1.38], [.02, .055, .115, .185, .215, .205, .155, .09, .02])
def f_corps(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; w = np.interp(y, *YW); h = np.interp(y, *YH); return ((np.abs(x / w) ** 2.7 + np.abs((z - .012 - .93 * h) / h) ** 2.1) ** (1 / 2.3) - 1) * h * .8
def alveoles():   # nid d'abeilles d'œufs dans la peau du dos
    K = []; g = np.random.default_rng(6); e = .162
    for i in range(-5, 6):
        for j in range(-6, 9):
            x, y = (i + .5 * (j % 2)) * e, j * e * .87 + .16; k = abs(x / .66) ** 2.4 + abs((y - .14) / .80) ** 2.4
            if k < 1: K.append((x + .018 * g.normal(), y + .018 * g.normal(), 0))
    return np.array(K)
class Pipa:
    """crapaud plat comme une feuille morte, tête en triangle, yeux minuscules, étoiles au bout des doigts, grandes palmes ; avant = -Y"""
    def __init__(s, pas=.020, oeufs=True, k=1.):
        r = s.r = vide('pipa'); r.rotation_mode = 'QUATERNION'; V, F = sculpte(f_corps, (-1., -1.8, -.05), (1., 1.45, .52), pas); N = normales(V, F); n = len(V); g = np.random.default_rng(3); up = lisse(.05, .5, N[:, 2]); s.K = K = alveoles() if oeufs else np.zeros((1, 3)) + 9; d, i = cKDTree(K[:, :2]).query(V[:, :2]); K[:, 2] = [V[np.argmin(np.hypot(V[:, 0] - a, V[:, 1] - b) - .5 * (V[:, 2] > .2)), 2] for a, b in K[:, :2]]; al = lisse(.082, .066, d) * up; bo = np.exp(-((d - .074) / .012) ** 2) * up; vd = g.random(len(K)) < (.42 if NAIS else 0); s.vd = vd; cr = al * vd[i]; V = V + N * (.016 * bruit(V, 3.5, 2) + .006 * bruit(V, 13, 5) + .040 * np.sqrt((1 - (d / .078) ** 2).clip(0)) * up * (~vd[i]) + .022 * bo * vd[i])[:, None] - N * (.105 * cr)[:, None]; ve = V[g.choice(n, 420)]; ok = np.hypot(ve[:, 0] / .74, (ve[:, 1] - .14) / .90) > 1; V, ex, _ = boutons(V, N, ve[ok] if oeufs else ve, .020, .017 + .014 * g.random((ok if oeufs else np.ones(420, bool)).sum())); s.V0 = V
        c = LI(V, BRU, BRC, .5 + .7 * bruit(V, 2.3, 1)); c = mx(c, T1(BRF, n), .75 * lisse(.1, .6, bruit(V, 4.6, 5))); c = mx(c, T1(OCR, n), .5 * lisse(.4, .8, bruit(V, 9, 8))); c = mx(c, T1(OCR, n), .45 * ex); c = mx(c, T1(OCR * .9, n), .45 * al * (~vd[i])); c = mx(c, T1(BRF * .7, n), .55 * lisse(.070, .084, d) * lisse(.125, .10, d) * up); c = mx(c, T1((.050, .020, .014), n), .9 * cr); c = mx(c, T1(OCR * .85, n), .6 * lisse(.0, -.5, N[:, 2])); s.B = peau('corps', V, F, c, r, M_CR); MO = matiere('oeil_p', (.006, .005, .004), .06, Coat_Weight=1.)
        for c_ in (-1, 1): bosse('oeil', (.028,) * 3, MO, r, (c_ * .300, -1.235, .225))
        s.T = Tuyaux(r, M_CR, 34, 14); s.D = Tuyaux(r, M_CR, 16, 9); s.P = None
    def pose(s, t, q=qz(0), pos=(0, 0, 0), nage=0., respire=1., sol_=lambda x, y: 0.):   # nage : 0 posée .. 1 battement
        s.r.rotation_quaternion = q; s.r.location = pos; re = math.sin(1.6 * t) * respire; V = s.V0.copy(); k = np.exp(-(V[:, 1] ** 2 + V[:, 0] ** 2) / .5); V[:, 2] += .010 * re * k * lisse(.15, .3, V[:, 2]); maj(s.B, V); L, D, PP = [], [], []; b = math.sin(2 * math.pi * .9 * t)
        for c in (-1, 1):
            h = V3(c * .60, -.86, .15); e = V3(c * 1.02, -.72 + .10 * nage, .20); m = V3(c * (.92 + .06 * math.sin(.8 * t + c)), -1.42, .07 + .03 * math.sin(1.1 * t + c)); L.append(([tuple(h), tuple(h * .5 + e * .5 + V3(0, 0, .02)), tuple(e), tuple(e * .5 + m * .5), tuple(m)], ([0, .25, .5, .8, 1], [.145, .115, .088, .066, .058]), (1, .85)))
            for j, w in enumerate((-.75, -.22, .28, .82)):   # quatre longs doigts, étoile au bout
                w = w * c * 1. - c * .10 + .05 * math.sin(1.3 * t + j + c); f = m + V3(math.sin(w), -math.cos(w), 0) * .40; f[2] = .035 + .02 * math.sin(1.7 * t + 2 * j); D.append(([tuple(m), tuple((m + f) / 2 + V3(0, 0, .035)), tuple(f)], ([0, .3, .8, 1], [.036, .026, .019, .016]), (1, 1)))
                for a in (-1.15, -.38, .38, 1.15): g = f + V3(math.sin(w + a), -math.cos(w + a), .10) * .050; D.append(([tuple(f), tuple((f + g) / 2), tuple(g)], ([0, .6, 1], [.013, .010, .006]), (1, 1)))
            h = V3(c * .58, 1.00, .16); g_ = V3(c * (1.28 - .1 * nage * b), .62 - .2 * nage * b, .24); an = V3(c * 1.12, 1.36 + .30 * nage * b, .12); fo = V3(c * 1.34, 1.30 + .55 * nage * b, .06) if not nage else V3(c * 1.30, 1.55 + .5 * b, .06); L.append(([tuple(h), tuple(h * .45 + g_ * .55 + V3(0, .02, .03)), tuple(g_), tuple(g_ * .45 + an * .55), tuple(an), tuple(fo)], ([0, .2, .42, .62, .85, 1], [.23, .20, .13, .12, .07, .06]), (1, .85))); tips = []
            for j, w in enumerate((-1.15, -.62, -.12, .38, .95)): lg = (.44, .60, .68, .62, .42)[j]; w2 = w + (.25 if not nage else .9); d = V3(c * math.cos(w2), math.sin(w2), 0); f = fo + d * lg; f[2] = .03 + .03 * nage * b; tips.append(f); D.append(([tuple(fo), tuple((fo + f) / 2 + V3(0, 0, .02)), tuple(f)], ([0, .4, 1], [.034, .024, .010]), (1, 1)))
            n1, n2 = 10, 49; U, A = np.meshgrid(np.linspace(.04, 1, n1), np.linspace(0, 4, n2), indexing='ij'); i0 = np.minimum(A.astype(int), 3); fr = A - i0; Tp = np.array(tips); X = Tp[i0] * (1 - fr[..., None]) + Tp[i0 + 1] * fr[..., None]; k_ = U * (1 - .30 * np.sin(np.pi * fr)); X = fo + (X - fo) * k_[..., None]; X[..., 2] += .012 * np.sin(9 * fr * np.pi) * U; PP.append(X.reshape(-1, 3))
        cl = lambda V, u, k: mx(LI(V, BRU, BRC, .5 + .7 * bruit(V, 4, 1)), T1(BRF, len(V)), .65 * lisse(.2, .6, bruit(V, 8, 5))); s.T.pose(L, cl); s.D.pose(D, lambda V, u, k: LI(V, BRC * .9, OCR, .5 + .6 * bruit(V, 9, 1))); X = np.concatenate(PP)
        if s.P is None: g = grille(10, 49); s.P = peau('palmes', X, np.r_[g, g + 490], LI(X, BRU * .9, BRF, .5 + .7 * bruit(X, 9, 1)), s.r, M_PA)
        else: maj(s.P, X)
def mini():   # petit crapaud complet
    V, F = sculpte(f_corps, (-1., -1.8, -.05), (1., 1.45, .52), .050); VV, FF_, k = [V], [np.c_[F, F[:, 2]][:, :3]], len(V); f = np.array(f_tuyau(8, 6)); f3 = np.r_[f[:, [0, 1, 2]], f[:, [0, 2, 3]]]
    def tb(P, R): nonlocal k; X = tuyau(P, R, 8, 6); VV.append(X); FF_.append(f3 + k); k += len(X)
    for c in (-1, 1):
        tb([(c * .55, -.86, .2), (c * 1.05, -.8, .25), (c * 1.0, -1.45, .1)], ([0, 1], [.15, .06])); [tb([(c * 1.0, -1.4, .1), (c * 1.0 + .22 * math.sin(w), -1.4 - .22 * math.cos(w), .1), (c * 1.0 + .45 * math.sin(w), -1.4 - .45 * math.cos(w), .06)], ([0, 1], [.05, .035])) for w in (-.7, -.2, .3, .8)]; tb([(c * .5, 1., .2), (c * 1.35, .7, .28), (c * 1.1, 1.5, .1)], ([0, 1], [.22, .09])); [tb([(c * 1.1, 1.45, .1), (c * (1.1 + .3 * math.cos(w)), 1.45 + .3 * math.sin(w), .1), (c * (1.1 + .65 * math.cos(w)), 1.45 + .65 * math.sin(w), .05)], ([0, 1], [.07, .04])) for w in (-.5, .0, .5, 1.)]
    n = len(V); W, FF = sphere_q(8, 10)
    for c in (-1, 1): VV.append(W * .085 + V3(c * .30, -1.24, .235)); FF_ += [np.r_[FF[:, [0, 1, 2]], FF[:, [0, 2, 3]]] + k]; k += len(W)
    V = np.concatenate(VV); c = mx(LI(V, (.15, .090, .045), (.30, .19, .095), .5 + .7 * bruit(V, 2.5, 1)), T1((.05, .03, .016), len(V)), .6 * lisse(.2, .6, bruit(V, 5, 5))); c[-160:] = (.005, .004, .004); return maille_c('bebe', V, np.concatenate(FF_), c, realiste(matiere_attr('peau_bb', .36, Coat_Weight=.08), 5, 30, 85, .3, .6))
# ---------------------------------------------------------------- fond vaseux : feuilles mortes, branches noyées, racines, eau couleur de thé
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); relief = lambda x, y: -.02 + .12 * bruit(W2(x, y), .8, 3).reshape(np.shape(x)) * lisse(1.2, 2.6, np.hypot(x, y)) + .02 * bruit(W2(x, y), 4, 5).reshape(np.shape(x)); zs = lambda x, y: float(relief(x, y)); M_VA = realiste(matiere_attr('vase', .92), 2, 12, 40, .4, .8); brume(M_VA); sol(relief, 30, 240, lambda V: LI(V, (.058, .036, .015), (.135, .092, .042), .5 + .5 * bruit(V, 2, 1)), M_VA, 2., 1.8)
M_FM = m_vegetal('fm', .7, .12); FM = [feuille_morte(rq, [(.17, .095, .038), (.24, .145, .060), (.11, .062, .026), (.30, .20, .09)][i % 4], M_FM) for i in range(12)]
for i in range(700):
    x, y = rq.normal() * 3.6, .6 + rq.normal() * 3.6; r_ = math.hypot(x / 1.5, (y + .1) / 1.95); e = .30 + .50 * rq.random()
    if r_ > .92 + e * .35: inst(FM[rq.integers(12)], (x, y, zs(x, y) + .015 + .05 * rq.random()), (.16 * rq.normal(), .16 * rq.normal(), 6.28 * rq.random()), e)
M_BO = realiste(matiere_attr('bois_n', .85), 2, 10, 34, .45, 1.4); brume(M_BO); L_ = []
for i in range(34): q = 2.6 + 9 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (5 + q); a = 6.28 * rq.random(); l = 1.2 + 2.4 * rq.random(); r = .03 + .10 * rq.random() ** 2; v = V3(math.cos(a), math.sin(a), .25 + .7 * rq.random()); b = V3(p[0], p[1], zs(p[0], p[1])); L_.append(([tuple(b - v * .3), tuple(b + v * l * .4 + rq.normal(size=3) * .15), tuple(b + v * l * .8 + rq.normal(size=3) * .25), tuple(b + v * l * 1.2)], ([0, .5, 1], [r, r * .8, r * .3]), (1, 1)))
BO = Tuyaux(None, M_BO, 46, 14); BO.pose(L_, lambda V, u, k: mx(LI(V, (.050, .030, .016), (.14, .092, .050), .5 + .5 * bruit(V, 4, 1)), T1((.10, .12, .035), len(V)), .5 * lisse(.2, .5, bruit(V, 2, 6))))
M_VG = m_vegetal('vg', .45, .4); TA = [(.075, .115, .025), (.12, .15, .035), (.10, .09, .03)]; RU = [ruban(rq, TA, M_VG, .035, 34, .05) for _ in range(6)]
for i in range(130): q = 3.0 + 8 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (5 + 1.2 * q); inst(RU[rq.integers(6)], (p[0], p[1], zs(p[0], p[1]) - .03), (1.35 + .3 * rq.normal(), .15 * rq.normal(), 6.28 * rq.random()), .9 + 1.4 * rq.random())
neige(420, (10, 10, 4), (-5, -5.5, .1), .003, .011, (.42, .33, .16), rq); ciel((.050, .036, .012), (.50, .42, .19), .50); soleil_eau(1.1, (1, .90, .62), (.40, -.36, 0), 1.5, .5, 2.4); lampe((-4, -5, 6), (0, -.2, .2), 2.2, 120, (1, .94, .80)); lampe((3.8, 3.4, 4.6), (0, 0, .2), 1.6, 150, (1, .88, .58)); camera(PC, (3.4, 19)); cadre(RU, rq, PC['f'], dict(pose=[(1.22, -1.15, 2)], gros=[(1.25, 1.12, 2)], naissance=[(-1.25, 1.12, 2)])[PLAN], .8)
AVANT = set(o.name for o in bpy.data.objects); P_ = Pipa(); BB = []
if NAIS: ME = mini(); GB = np.random.default_rng(4).random((len(P_.K) + 40, 7)); BB = [inst(ME, (0, 0, -50), (0, 0, 0), .085) for _ in range(int(P_.vd.sum()) + 14)]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    P_.pose(t, qz(0) @ qx(.04 if not NAIS else .0), (0, 0, .02 + .012 * math.sin(1.1 * t) + (.05 if NAIS else 0))); KV = P_.K[P_.vd] if NAIS else []; nv = len(KV); z0 = .07
    for i, o in enumerate(BB):
        g = GB[i]; e = .070 + .014 * g[0]
        if i < nv:   # sort de son alvéole : tête et bras d'abord, puis nage
            a = t - (.2 + 4.2 * g[1]) ; k = E(a, (-2.6, .15), (0, .62), (.8, 1)); an = 6.28 * g[2]; b = V3(*KV[i]) + V3(0, 0, z0); inc = .95 + .22 * math.sin(3 * t + 9 * g[3]); d = V3(math.sin(an) * math.cos(inc), -math.cos(an) * math.cos(inc), math.sin(inc)); x = b + d * (-.085 + .115 * k)
            if a > .8: x = x + (d + V3(.3 * math.sin(an), -.3 * math.cos(an), -.2)) * .42 * (a - .8); inc = inc * math.exp(-1.2 * (a - .8))
            o.location = tuple(x); o.rotation_euler = (Matrix.Rotation(an, 3, 'Z') @ Matrix.Rotation(-inc, 3, 'X')).to_euler()
        else: an = 6.28 * g[2] + .5 * math.sin(.9 * t + 9 * g[4]); r = .45 + 1.1 * g[1] + .16 * t; w = 6.28 * g[3]; o.location = (r * math.cos(w), r * math.sin(w) * 1.05, .72 + .75 * g[5] + .06 * math.sin(2 * t + 9 * g[4])); o.rotation_euler = (-.3 + .7 * (g[4] - .5), .3 * math.sin(3 * t + 9 * g[5]), an)
        o.scale = (e,) * 3
rendu(pose, ACTEURS)
