# Josiane la méduse immortelle (Turritopsis dohrnii), Méditerranée la nuit : python josiane.py sortie/ plan mode images   (1 unité = 4 mm)
from base1 import *
studio.BR = (.006, .034, .072)
PLANS = dict(
 pose=dict(cl='moyen', p=(-1.6, -9.6, 1.9), c=(.05, 0, 1.75), f=84, d=.05, fl=(0, -.3, 2.0), s=3),
 gros=dict(cl='gros', p=(-1.2, -6.6, 2.5), c=(-.03, 0, 2.18), f=108, d=.050, fl=(0, -.25, 2.2), s=4),
 polype=dict(cl='moyen', p=(-1.4, -8.6, 1.9), c=(.05, .1, 1.08), f=84, d=.05, fl=(0, -.2, 1.1), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']
M_CL = m_gelee('cloche', (.60, .76, .84), (.45, .70, .95), .022, .72, 2.9, .24); M_SU = m_gelee('sous_ombrelle', (.60, .70, .80), (.55, .70, .95), .02, .38, 2.2, .14); M_ES = realiste(matiere_attr('estomac', .35, Subsurface_Weight=.45, Subsurface_Radius=(.10, .03, .02), Coat_Weight=.35), 16, 60, 34, .35, .6); M_ES.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (.80, .05, .02, 1); M_ES.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .16
M_TE = matiere_attr('tentacule', .35, Subsurface_Weight=.4, Alpha=.82); b_ = M_TE.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.55, .75, 1., 1); b_.inputs['Emission Strength'].default_value = .10; M_CA = m_gelee('canal', (.7, .75, .8), (.7, .85, 1.), .18, .5, 1.4, .25)
class Meduse:
    """cloche transparente plus haute que large, estomac rouge en croix, quatre canaux, couronne d'environ 80 tentacules fins"""
    def __init__(s, k=1., nt=84):
        r = s.r = vide('meduse'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.nt = nt; s.a = np.linspace(math.pi / 2, .0, 30); s.th = np.linspace(0, 2 * np.pi, 64, endpoint=False); m = 64; F = np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(29) for j in range(m)]); s.CL = maille_np('cloche', s.cloche(0, 1, 1), F, M_CL, r); s.SU = maille_np('ombrelle', s.cloche(0, .87, .80), F, M_SU, r); s.VE = maille_np('velum', s.velum(0), np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(5) for j in range(m)]), M_SU, r)
        def f(P):
            d = ell(P, (0, 0, .55), (.13, .13, .17))
            for c, e in ((-1, 0), (1, 0), (0, -1), (0, 1)): d = smin(d, ell(P, (c * .125, e * .125, .56), (.115 if c else .072, .115 if e else .072, .165)), .05); d = smin(d, ell(P, (c * .055, e * .055, .335), (.050, .050, .075)), .05)
            return d + .006 * np.sin(P[..., 2] * 60 + 4 * np.arctan2(P[..., 1], P[..., 0]))
        s.E0, F = sculpte(f, (-.3, -.3, .05), (.3, .3, .8), .014); V = s.E0; c = mx(T1((.50, .022, .012), len(V)), T1((.66, .10, .028), len(V)), .5 + .5 * bruit(V, 14, 2)); c = mx(c, T1((.80, .62, .42), len(V)), lisse(.33, .27, V[:, 2])); s.ES = peau('estomac', V, F, c, r, M_ES)
        s.CN = Tuyaux(r, M_CA, 24, 7); s.TE = Tuyaux(r, M_TE, 30, 5); g = np.random.default_rng(4); s.ja = g.random((nt, 5))
    def prof(s, a, k, er, eh): R = .62 * er; H = 1.0 * eh * (1 + .10 * k); z = H * np.sin(a) ** .90; q = np.cos(a) ** .80; return R * q * (1 - .27 * k * (1 - z / (1.03 * eh * (1 + .1 * k))) ** .8) * (1 - .05 * k), z
    def cloche(s, k, er, eh): R, z = s.prof(s.a, k, er, eh); o = 1 + .012 * np.cos(4 * s.th)[None]; return np.stack([R[:, None] * np.cos(s.th) * o, R[:, None] * np.sin(s.th) * o, np.tile(z[:, None], (1, 64))], -1).reshape(-1, 3)
    def velum(s, k): R, _ = s.prof(np.array([0.]), k, .97, 1); q = np.linspace(1, .60 - .1 * k, 6); return np.stack([R * q[:, None] * np.cos(s.th), R * q[:, None] * np.sin(s.th), np.tile((-.10 * (1 - q) * (1 if k < .5 else 1.6))[:, None], (1, 64))], -1).reshape(-1, 3)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), f=1.1, amp=1., age=0.):   # age : la cloche se referme, les tentacules se résorbent
        s.r.rotation_quaternion = q; s.r.location = pos; ph = (t * f) % 1; bat = lambda p: np.where(p % 1 < .28, np.sin(np.clip(p % 1, 0, .28) / .28 * np.pi / 2) ** 2, np.cos(np.clip((p % 1 - .28) / .72, 0, 1) * np.pi / 2) ** 2); k = float(bat(ph)) * amp + .8 * age
        maj(s.CL, s.cloche(k, 1, 1 - .35 * age)); maj(s.SU, s.cloche(k, .87, .80 - .3 * age)); maj(s.VE, s.velum(k)); V = s.E0.copy(); V[:, :2] *= 1 - .07 * k; V[:, 2] += .03 * k; V[:, 0] += .02 * np.sin(2 * t) * (V[:, 2] < .4) * (.4 - V[:, 2]) * 4; maj(s.ES, V * (1, 1, 1 - .25 * age)); L = []
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2; aa = np.linspace(1.35, .0, 7); R, z = s.prof(aa, k, .885, .815 - .3 * age); L.append(([(R_ * math.cos(a), R_ * math.sin(a), z_) for R_, z_ in zip(R, z)], ([0, 1], [.013, .012]), (1, 1)))
        R, _ = s.prof(np.array([0.]), k, .985, 1); aa = np.linspace(0, 2 * math.pi, 25); L.append(([(float(R[0]) * math.cos(a), float(R[0]) * math.sin(a), .0) for a in aa], ([0, 1], [.016, .016]), (1, 1))); s.CN.pose(L, lambda V, u, k_: T1((.7, .8, .9), len(V))); L = []; u = np.linspace(0, 1, 7)
        for i in range(s.nt):
            J = s.ja[i]; a = 2 * math.pi * (i + .5 * J[0]) / s.nt; lg = (1.05 + .75 * J[1]) * (1 - .82 * age); d = V3(math.cos(a), math.sin(a), 0); n = V3(-d[1], d[0], 0); kr = bat(ph - .32 * u) * amp; ecart = (.30 + .28 * J[2]) * u ** .8 * (1.35 - 1.0 * kr) - .16 * u ** 2 * J[3]; tomb = -u ** 1.15 * (.80 + .22 * kr) + .10 * np.sin(math.pi * u) * J[4]; on = .055 * u * np.sin(5.5 * u - 2 * math.pi * f * t * .5 + 9 * J[0]); P = [tuple(d * (float(R[0]) + e * lg) + n * o_ + V3(0, 0, z_ * lg)) for e, z_, o_ in zip(ecart, tomb, on)]; L.append((P, ([0, .012, .035, .07, .5, 1], [.009, .017, .016, .0066, .0050, .0026]), (1, 1)))
        s.TE.pose(L, lambda V, u, k_: mx(mx(T1((.62, .72, .80), len(V)), T1((.62, .20, .07), len(V)), lisse(.075, .03, u)), T1((.82, .84, .86), len(V)), .5 * (np.cos(u * 170) > .4) * lisse(.1, .2, u)))
# ---------------------------------------------------------------- herbier de posidonie, vu à l'échelle de l'animal
rq = np.random.default_rng(9); M_PO = m_vegetal('posidonie', .4, .4); TA = [(.030, .085, .030), (.050, .115, .035), (.090, .100, .040)]; RU = [ruban(rq, TA, M_PO, .035, 40, .03) for _ in range(5)]
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); P = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); return (.45 * bruit(P, .30, 3) + .16 * bruit(P, 1.0, 5) + .05 * bruit(P, 3.4, 2)).reshape(np.shape(x)) - .55 + (.62 * np.exp(-(np.hypot(x, y) / 1.5) ** 2) if PLAN == 'polype' else -.7) + .06 * np.clip(y - 4, 0, 20)
M_RC = matiere_attr('roche', .9); grain(M_RC, 16, .9); brume(M_RC); sol(relief, 44, 230, lambda V: mx(mx(T1((.040, .032, .030), len(V)), T1((.150, .110, .100), len(V)), .5 + .5 * bruit(V, 2.2, 1)), T1((.21, .060, .085), len(V)), .8 * lisse(.15, .5, bruit(V, 1.3, 7))), M_RC, 4., 1.8)
for i in range(150): y = 6 + 22 * rq.random(); x = (rq.random() - .5) * (9 + y * 1.1); o = inst(RU[rq.integers(5)], (x, y, float(relief(x, y)) - .2), (1.28 + .28 * rq.normal(), .25 * rq.normal(), 6.28 * rq.random()), 9 + 9 * rq.random())
n = 5200; x, y = (rq.random(n) - .5) * 16, -4 + 14 * rq.random(n); g = bruit(np.c_[x, y, x * 0], .8, 2) > 0; x, y = x[g], y[g]; herbes(x, y, relief(x, y), .08 + .25 * rq.random(len(x)), [(.10, .035, .025), (.16, .06, .035), (.06, .09, .035)], M_PO, rq, .008, .9, 'gazon')
neige(420, (12, 13, 7), (-6.5, -6.5, -.5), .004, .016, (.16, .26, .36), rq); ciel((.002, .012, .030), (.016, .11, .26), .95); soleil_eau(.55, (.45, .75, 1), (.35, -.4, 0), .9, .4, 2.4); lampe((-3.5, -4.5, 5.5), (0, 0, 1.6), 2.0, 210, (.65, .85, 1)); lampe((2.6, 3.6, 3.8), (0, 0, 1.7), 1.6, 420, (.50, .78, 1)); lampe((-3.2, 2.4, .8), (0, 0, 1.6), 1.2, 150, (.9, .75, 1)); camera(PC, (1.5, 22))
# ---------------------------------------------------------------- polypes : tiges fines ramifiées, chacune coiffée d'une couronne de tentacules
M_PY = matiere_attr('polype', .45, Subsurface_Weight=.45, Subsurface_Radius=(.08, .04, .03)); b_ = M_PY.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.9, .55, .40, 1); b_.inputs['Emission Strength'].default_value = .035
class Colonie:
    def __init__(s, n=30):
        g = np.random.default_rng(12); s.P = []; s.T = Tuyaux(None, M_PY, 22, 7); s.F = Tuyaux(None, M_TE, 14, 5)
        for i in range(n): a = 6.28 * g.random(); q = .12 + .95 * g.random() ** .8; s.P.append((q * math.cos(a), q * math.sin(a) * .8, .50 + .75 * g.random(), g.random(), g.normal()))
    def pose(s, t):
        L, M = [], []
        for x, y, H, j, k in s.P:
            z = float(relief(x, y)); b = .07 * math.sin(1.1 * t + 6 * j); c = V3(x + .16 * k + b, y - .06 * k, z + H); ax = [(x, y, z - .05), (x + .03 * k, y, z + H * .45), tuple(c)]; L.append((ax, ([0, .3, .72, .80, .90, .97, 1], [.017, .014, .016, .036, .050, .036, .016]), (1, 1)))
            for i in range(15): a = 6.283 * i / 15 + j; e = .8 + .4 * math.sin(i * 2.4 + j * 9); d = V3(math.cos(a), math.sin(a), 0); w = .5 + .5 * math.sin(.9 * t + 5 * j); lg = .25 * e; zt = -.20 + .043 * (i % 5); B = c + V3(0, 0, zt) + d * .034; M.append(([tuple(B), tuple(B + d * lg * .55 + V3(0, 0, .07 + .03 * w)), tuple(B + d * lg * (.95 + .1 * w) + V3(.02 * math.sin(2 * t + i), 0, .10 - .07 * w))], ([0, .3, 1], [.0105, .0085, .0055]), (1, 1)))
        s.T.pose(L, lambda V, u, k: mx(mx(T1((.30, .19, .10), len(V)), T1((.58, .36, .26), len(V)), lisse(.66, .80, u)), T1((.74, .22, .13), len(V)), lisse(.84, .90, u) * lisse(.99, .94, u))); s.F.pose(M, lambda V, u, k: T1((.70, .66, .64), len(V)))
AVANT = set(o.name for o in bpy.data.objects); J_ = [Meduse(), ] + ([Meduse(.42, 40)] if PLAN != 'gros' else []); CO = Colonie() if PLAN == 'polype' else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    mo = .10 * t - .035 * math.cos(2 * math.pi * 1.1 * t - 1.2)
    if PLAN == 'polype': CO.pose(t); J_[0].r.scale = (.34,) * 3; J_[0].pose(t, qz(.4) @ qy(.35), (.98 + .10 * t, .5, 1.35 + 1.3 * mo), f=1.5); J_[1].pose(t + .4, qz(1.4) @ qy(-.3), (-1.45, 1.5, 1.72 + mo), f=1.7); return
    J_[0].pose(t, qz(.25 + .1 * t) @ qy(.16 + .03 * math.sin(t)), (.03 * t, 0, 1.70 + mo))
    if len(J_) > 1: J_[1].pose(t + .37, qz(.9) @ qy(-.35), (1.75 - .06 * t, 2.6, 2.75 + mo), f=1.5)
rendu(pose, ACTEURS)
