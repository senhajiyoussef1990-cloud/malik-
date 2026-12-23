# Roger le bousier taureau (Onthophagus taurus) : python roger.py sortie/ plan mode images   (1 unité = 5 mm)
from arthro import *
studio.BR = (.33, .38, .20)
PLANS = dict(
 pose=dict(cl='moyen', p=(-5.6, -5.6, 1.5), c=(0, -.15, .50), f=96, d=.055, fl=(-.2, -.5, .6), s=3),
 gros=dict(cl='gros', p=(-3.6, -5.4, 1.05), c=(-.02, -.50, .62), f=116, d=.050, fl=(-.15, -.75, .6), s=4),
 duel=dict(cl='moyen', p=(-6.6, -4.2, 1.4), c=(0, -.95, .52), f=84, d=.050, fl=(-.3, -.9, .55), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; M_CU = carapace('carapace_r', .24, .70, .22, .28, 8, 60, 85, Metallic=.35); NO, BZ, VE = A3(.014, .012, .011), A3(.070, .042, .022), A3(.018, .034, .020); G0 = {}
def corps_bousier():
    def f(P):
        e = ell(P, (0, .40, .40), (.50, .64, .345)); e = np.maximum(e, .16 - P[..., 2]); pr = ell(P, (0, -.30, .42), (.525, .41, .375)); pr = np.maximum(pr, .14 - P[..., 2]); t = ell(P, (0, -.76, .27), (.275, .245, .105)); v = ell(P, (0, .10, .23), (.40, .72, .19)); d = smin(e, pr, .018); d = smin(d, v, .03); d = smin(d, t, .035)
        return smin(d, ell(P, (0, -.93, .235), (.21, .12, .045)), .05)
    V, F = sculpte(f, (-.62, -1.12, -.02), (.62, 1.12, .86), .0165); N = normales(V, F); x, y, z = V[:, 0], V[:, 1], V[:, 2]; ax = np.abs(x); n = len(V); el = lisse(.0, .04, y - .045 + .10 * (x / .5) ** 2) * lisse(.17, .22, z)
    w = ax / np.sqrt(np.clip(1 - ((y - .40) / .68) ** 2, .05, 1)); st = np.abs(np.sin(w * 2 * np.pi * 6.6)) ** .35 - 1; su = np.exp(-(ax / .008) ** 2); V = V + N * (el * (.011 * st - .018 * su))[:, None]; pt = (1 - el) * lisse(.15, .25, z) * (y > -.75); V = V - N * (.006 * pt * lisse(.35, .75, np.sin(x * 95) * np.sin(y * 95) + .3 * bruit(V, 20, 2)))[:, None]
    c = mx(T1(NO, n), T1(BZ, n), .5 * lisse(-.2, .6, bruit(V, 2.4, 2))); c = mx(c, T1(VE, n), .5 * lisse(0, .6, bruit(V, 1.8, 6))); c = mx(c, T1(BZ * 1.7, n), .5 * el * lisse(.5, .9, bruit(V, 6, 4))); c = c * (1 + .8 * el * np.clip(st + .6, -.6, 0))[:, None]; return V, F, N, c
class Bousier:
    """corps trapu noir bronze, grand bouclier, élytres striés, deux longues cornes courbées vers l'arrière, pattes de fouisseur dentées ; avant = -Y"""
    def __init__(s, k=1.):
        if not G0: G0['c'] = corps_bousier()
        V, F, N, c = G0['c']; r = s.r = vide('bousier'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; s.V0 = V; s.B = peau('corps', V, F, c, r, M_CU); s.t = vide('tete', r); ft = np.array(f_tuyau(44, 14)); MO = matiere('oeil_b', (.02, .012, .008), .15, Coat_Weight=1.)
        for c_ in (-1, 1):
            w = tuyau([(c_ * .15, -.70, .33), (c_ * .30, -.74, .52), (c_ * .435, -.62, .76), (c_ * .43, -.36, .98), (c_ * .30, -.08, 1.10)], ([0, .1, .4, .75, 1], [.075, .066, .050, .032, .006]), 44, 14); peau('corne', w, ft, mx(T1(NO, len(w)), T1(BZ * 1.5, len(w)), .7 * np.repeat(np.linspace(0, 1, 44), 14)), s.t, M_CU); bosse('oeil', (.045, .060, .035), MO, s.t, (c_ * .235, -.68, .295))
        rq = np.random.default_rng(3); k_ = rq.choice(np.where(V[:, 2] < .26)[0], 520); soies(r, V[k_], N[k_] + np.array([0, .2, -.3]), .05 + .07 * rq.random(520), .0038, matiere('frange', (.30, .13, .045), .4), .1); s.T = Tuyaux(r, M_CU, 16, 11); s.D = Tuyaux(r, M_CU, 7, 6); s.A = Tuyaux(s.t, realiste(matiere_attr('antenne_b', .5), 9, 60, 90, .2, .3), 12, 8)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., tete=0., cote=0., amp=.17):   # tete : hauteur des cornes
        s.r.rotation_quaternion = q; s.r.location = pos; piv = V3(0, -.60, .27); R = np.array((qz(cote) @ qx(tete)).to_matrix()); V = s.V0.copy(); k = lisse(-.60, -.66, V[:, 1])[:, None] * (V[:, 2] < .38)[:, None]; V = V + ((V - piv) @ R.T + piv - V) * k; maj(s.B, V); s.t.matrix_local = Matrix.Translation(Vector(piv)) @ Matrix(R.tolist()).to_4x4() @ Matrix.Translation(-Vector(piv)); L, D_ = [], []
        for i, (y0, yp, xp, h_) in enumerate(((-.38, -.84, .60, .24), (.04, .10, .86, .30), (.34, .92, .74, .32))):
            for c in (-1, 1):
                a, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), amp, .12); h = V3(c * .24, y0, .17); p = V3(c * xp, yp + a, .03 + lv); g = genou(h, p, c, h_, .10, .50); ti = g * .22 + p * .78 + V3(0, 0, .03); w = ti - g; w /= np.linalg.norm(w); L += segs([h, h + V3(c * .12, (.0 if i else -.05), .0), g, ti], (.085, .098, .062 if i else .078)); L += [([tuple(g), tuple(g * .4 + ti * .6), tuple(ti)], ([0, .3, .9, 1], [.035, .055, .085 if i else .100, .05]), (1, .5))]; ex = V3(c * .10, .12 * (i - .7), -.02); L += segs([ti, ti * .5 + p * .5 + ex * .5, p + ex], (.022, .017))
                for j in range(4): b = g + (ti - g) * (.32 + .20 * j); o = V3(c * .75, -.55 if i == 0 else -.1, -.10); o -= w * (o @ w); o /= np.linalg.norm(o); lg = (.085 + .018 * j) * (1 if i == 0 else .55); D_.append(([tuple(b + o * .03), tuple(b + o * (.03 + lg * .6)), tuple(b + o * (.03 + lg) + w * .03)], ([0, .5, 1], [.034, .022, .005]), (1, .7)))
        s.T.pose(L, lambda V, u, k_: mx(T1(NO * 1.3, len(V)), T1(BZ * 1.3, len(V)), .4 + .4 * bruit(V, 6, 1))); s.D.pose(D_, lambda V, u, k_: T1(NO * 1.3, len(V))); A = []
        for c in (-1, 1): b = V3(c * .27, -.80, .27); m = b + V3(c * .15, -.08, .03 + .02 * math.sin(3 * t + c)); A.append(([tuple(b), tuple((b + m) / 2), tuple(m)], ([0, 1], [.014, .012]), (1, 1))); A += [([tuple(m), tuple(m + V3(c * .05, -.05 + .035 * j, .015)), tuple(m + V3(c * .115, -.055 + .055 * j, .02))], ([0, .5, .9, 1], [.013, .028, .026, .010]), (.5, 1)) for j in range(3)]
        s.A.pose(A, lambda V, u, k_: T1((.17, .075, .030), len(V)))
# ---------------------------------------------------------------- pâture, au ras du sol
relief = lambda x, y: .10 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .8, 3).reshape(np.shape(x)) * lisse(.6, 2.2, np.hypot(x, y + .6)) + .03 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), 3.1, 5).reshape(np.shape(x))
rq = np.random.default_rng(9); M_TE = realiste(matiere_attr('terre_p', .95, Specular_IOR_Level=.2), 2.5, 16, 24, .4, 1.); brume(M_TE); sol(relief, 34, 200, lambda V: mx(T1((.055, .036, .020), len(V)), T1((.145, .100, .058), len(V)), .5 + .5 * bruit(V, 2.6, 1)), M_TE, 4.); M_MO = mat_nu(m_mele('motte', (.05, .032, .018), (.17, .115, .065)), .95); grain(M_MO, 12, 1.); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c'])
for i in range(900): x, y = rq.normal() * 3.4, -.5 + rq.normal() * 3.4; k = .015 + .13 * rq.random() ** 4; (math.hypot(x, y + .6) > 1.5 or k < .035) and rocher(x, y, float(relief(x, y)) + k * .3, k, M_MO, i * .7, (1.2, 1, .8))
M_BO = realiste(matiere_attr('bouse', .62, Coat_Weight=.35, Coat_Roughness=.3), 2.2, 11, 17, .45, 1.); n1 = 170; g = np.linspace(-1, 1, n1); X, Y = np.meshgrid(g, g, indexing='ij'); W = np.c_[X.ravel(), Y.ravel(), 0 * X.ravel()]; rr = np.hypot(X, Y).ravel() + .07 * bruit(W, 3, 2); H = 1.35 * np.clip(1 - rr ** 5, 0, 1) ** .6 * (1 + .12 * np.cos(rr * 17 + 1.5 * bruit(W, 2, 4))) + .06 * bruit(W, 7, 3) + .03 * bruit(W, 19, 6); PB = C0 + dc * 5.4 + la * -2.6; V = np.c_[W[:, 0] * 3.7 + PB[0], W[:, 1] * 3.7 + PB[1], np.where(rr < 1.03, H - .06, -.4)]; F = np.array([(i * n1 + j, (i + 1) * n1 + j, (i + 1) * n1 + j + 1, i * n1 + j + 1) for i in range(n1 - 1) for j in range(n1 - 1)]); peau('bouse', V, F, mx(T1((.050, .036, .014), len(V)), T1((.135, .098, .042), len(V)), .5 + .5 * bruit(V, 4, 1)), None, M_BO)
M_VG = m_vegetal('vg', .45, .38); TA = [(.055, .140, .020), (.090, .190, .032), (.150, .225, .050), (.24, .22, .10)]
def brin(rq): return ruban(rq, TA[:3] + [TA[3]] * (rq.random() < .3), M_VG, .013, 30, .05)
BN = [brin(rq) for _ in range(9)]
for i in range(2600):
    q = 1.9 + 22 * rq.random() ** 1.3; p = C0 + dc * q + la * (rq.random() - .5) * (6 + q * 1.25)
    if math.hypot(p[0] - PB[0], p[1] - PB[1]) > 3.6 and math.hypot(p[0], p[1] + .6) > 1.7: inst(BN[rq.integers(9)], (p[0], p[1], float(relief(p[0], p[1])) - .05), (1.25 + .32 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), 2.6 + 3.2 * rq.random())
for i in range(60): x, y = rq.normal() * 3, -.5 + rq.normal() * 3; (math.hypot(x, y + .6) > 1.6) and inst(BN[rq.integers(9)], (x, y, float(relief(x, y)) + .05), (.10 * rq.normal(), .1 * rq.normal(), 6.28 * rq.random()), 1.4 + 1.6 * rq.random())   # brins couchés
MF = [matiere(f'fl{i}', c, .5, Subsurface_Weight=.3) for i, c in enumerate(((.85, .62, .03), (.80, .80, .78)))]
for i in range(26):   # boutons d'or et pâquerettes, flous
    q = 5 + 13 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (4 + q); H_ = 2.4 + 2.6 * rq.random(); tronc_([(p[0], p[1], -.1), (p[0] + .1, p[1], H_ * .5), (p[0] + .3 * rq.normal(), p[1], H_)], .030, .020, M_VG, 14, 6) if False else None; e = (p[0], p[1], H_)
    herbes(np.array([p[0]]), np.array([p[1]]), np.array([0.]), np.array([H_ * 1.12]), TA[:2], M_VG, rq, .035, .05, 'tige')
    for j in range(5 if i % 2 else 11): a = 6.283 * j / (5 if i % 2 else 11); bosse('petale', (.20, .13, .035) if i % 2 else (.26, .055, .02), MF[0 if i % 2 else 1], None, (e[0] + .24 * math.cos(a), e[1] + .24 * math.sin(a), e[2]), (0, -.3, a))
ciel((.11, .13, .07), (.80, .92, 1.), .90); lampe((-4.5, -5.5, 6), (0, -.3, .5), 2.4, 560, (1, .96, .88)); lampe((3.5, 5, 5), (0, -.2, .5), 1.6, 1100, (1, .90, .66)); camera(PC, (1.8, 27)); cadre(BN[:3], rq, PC['f'], dict(pose=[(1.18, -1.2, 3)], gros=[(-1.2, -1.2, 3)], duel=[(1.18, -1.25, 3)])[PLAN], 1.1)
AVANT = set(o.name for o in bpy.data.objects); R_ = Bousier(); RV = Bousier(.96) if PLAN == 'duel' else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    b = .03 * math.sin(2.2 * t)
    if PLAN == 'duel': f = .05 * math.sin(7 * t) + .06 * math.sin(2.3 * t); R_.pose(t, qx(.05), (0, .52 - f, .0), pas=.9 * t, tete=.25 + .10 * math.sin(5 * t), amp=.07); RV.pose(t, qz(math.pi) @ qx(.03), (.02, -1.86 - f, 0), pas=.8 * t + .3, tete=-.02 + .12 * math.sin(5 * t + 1.4), amp=.07); return
    if PLAN == 'pose': v = .30; y = .55 - v * t; R_.pose(t, qx(-.05 + b * .5), (0, y, .0), pas=v * t / .55, tete=.10 + b); return
    R_.pose(t, qz(-.05), (0, 0, .0), pas=.25 * t, tete=.06 + .10 * math.sin(1.5 * t), cote=.12 * math.sin(1.1 * t), amp=.06)
rendu(pose, ACTEURS)
