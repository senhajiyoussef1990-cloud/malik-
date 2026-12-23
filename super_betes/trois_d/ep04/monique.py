# Monique le tisserin républicain (Philetairus socius) et son nid collectif, Kalahari : python monique.py sortie/ plan mode images   (1 unité = 7 cm ; plan nid : 1 unité = 1 m)
from oiseau_base import *
studio.BR = (.66, .48, .30); NID = PLAN == 'nid'
PLANS = dict(
 perche=dict(cl='moyen', p=(-3.4, -8.4, 2.5), c=(.05, -.05, 2.62), f=86, d=.060, fl=(0, -.2, 2.7), s=3),
 gros=dict(cl='gros', p=(-4.2, -6.2, 2.55), c=(.10, -.22, 2.86), f=122, d=.055, fl=(0, -.45, 3.0), s=4),
 nid=dict(cl='large', p=(-5.0, -15.5, 1.7), c=(.25, 0, 3.35), f=44, d=.04, fl=(0, 0, 3.4), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); BRU, CRE, NOI, GRI = A3(.165, .092, .048), A3(.60, .47, .33), A3(.022, .017, .014), A3(.42, .33, .24)
def tc(P, t, u, W): bo = np.maximum(lisse(.80, .92, t), lisse(.72, .98, np.abs(u)) * lisse(.3, .6, t)); dos = lisse(.02, .12, P[:, 2]); fl_ = lisse(.13, .19, np.abs(P[:, 0])) * lisse(-.15, .05, P[:, 1]) * lisse(.12, .02, P[:, 2]) * lisse(-.20, -.10, P[:, 2]); c = LI(P, CRE * 1.05, BRU * .75, dos); c = mx(c, T1(CRE, len(P)), dos * bo * .85); c = mx(c, T1(NOI, len(P)), fl_ * (1 - bo) * .9); return mx(c, T1(GRI, len(P)), lisse(-.38, -.55, P[:, 1]) * .5 * (1 - dos))
def tt(P, t, u, W): c = LI(P, CRE * .85, BRU * .95, lisse(.045, .085, P[:, 2] + .15 * P[:, 1])); m = lisse(.115, .085, np.linalg.norm((P - V3(0, -.225, -.055)) * A3(.95, 1, .85), axis=1)); return mx(c, T1(NOI, len(P)), m * .97)
te = uni(BRU * .55, CRE * .9, .72)
SP = espece(tc, tt, te, te, uni(BRU * .38, CRE * .55, .8), queue=(.42, .06, 9, .055), f=lambda P: smin(smin(ell(P, (0, .0, -.01), (.285, .47, .295)), ell(P, (0, -.30, .10), (.225, .28, .24)), .15), ell(P, (0, .38, .02), (.15, .30, .13)), .14), pq=(0, .44, .04), cou=(0, -.47, .28), leve=.06, bec=dict(p=(0, -.200, -.020), L=.165, l=.062, h=.066, crochet=.06, fuse=.70, coul=((.42, .45, .50), (.30, .33, .38)), mat=realiste(matiere_attr('bec_m', .38), 9, 40, 60, .15, .2)), aile=dict(y0=-.22, Lp=lambda f: .40 + .16 * math.sin(math.pi * min(1, f * .85 + .1)), Ls=lambda f: .38 + .05 * f, Lc=.26), **duo_yeux('m', (.045, .026, .016), (.018, .010, .007), .62, (.20, .15, .10), (.14, .09, .055)), **pattes_z((.27, .19, .13), (.07, .05, .04), 'm'))
M_PA = matiere_attr('paille', .75, Specular_IOR_Level=.25); poil_doux(M_PA); TP = [(.42, .30, .145), (.56, .43, .235), (.30, .20, .095), (.66, .54, .34), (.20, .13, .065)]; M_FO = realiste(matiere_attr('fond_n', .95), 3, 16, 22, .4, 1.); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c'])
M_VG = m_vegetal('vg', .55, .35); M_EL = mat_nu(m_mele('ecorce_a', (.075, .055, .040), (.23, .175, .125)), .9); grain(M_EL, 7 if not NID else 5, .9); brume(M_EL); TA = [(.115, .150, .050), (.165, .190, .070), (.21, .21, .09)]; RA = [rameau(M_VG, rq, TA, 34, 1., (.085, .020), (.25, .20, .14), .12, 1.05) for _ in range(5)]
def masse(f, lo, hi, pas, trous, n, L, ray, parent=None):   # gros nid de paille : trous = [(centre, rayon)]
    g = lambda P: (lambda d: [d := np.maximum(d, -(np.linalg.norm((P - V3(*c)) * A3(1, 1, .42), axis=-1) - r)) for c, r in trous] and d)(f(P)) if trous else f(P)
    def g(P):
        d = f(P)
        for c, r in trous: d = np.maximum(d, -(np.linalg.norm((P - V3(*c)) * A3(1, 1, .40), axis=-1) - r))
        return d
    V, F = sculpte(g, lo, hi, pas); F = oriente(V, F); N = studio.normales(V, F); k = np.full(len(V), 9.)
    for c, r in trous: k = np.minimum(k, np.linalg.norm((V - V3(*c)) * A3(1, 1, .40), axis=1) / r)
    peau('nid', V, F, mx(T1((.018, .012, .007), len(V)), LI(V, (.13, .085, .042), (.27, .19, .10), .5 + .5 * bruit(V, 3, 1)), lisse(1.02, 1.3, k)), parent, M_FO); A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); q = rq.choice(len(F), n, p=A / A.sum()); b = rq.dirichlet((1, 1, 1), n); P = (V[F[q]] * b[..., None]).sum(1); N_ = (N[F[q]] * b[..., None]).sum(1); kk = (k[F[q]] * b).sum(1); g_ = kk > 1.04; P, N_, kk = P[g_], N_[g_], kk[g_]; T = rq.normal(size=P.shape); bas = lisse(-.2, -.8, N_[:, 2]); T -= (T * N_).sum(1, keepdims=True) * N_; T /= np.linalg.norm(T, axis=1, keepdims=True); D = T * (1 - .55 * bas[:, None]) + N_ * (.16 + .75 * bas[:, None] + .2 * rq.random((len(P), 1))) ; L_ = L * (.4 + rq.random(len(P))) * (1 - .55 * bas); return paille(P - D * L_[:, None] * .35, D, L_, ray, TP, M_PA, rq, .30, 'brins_nid')
relief = lambda x, y: .10 * np.sin(np.asarray(x) * .22 + np.asarray(y) * .15) + .05 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .5, 3).reshape(np.shape(x)); zs = lambda x, y: float(relief(x, y))
M_SB = realiste(matiere_attr('sable_k', .95), .8, 6, 18, .30, .8); brume(M_SB); sol(relief, 150, 230, lambda V: LI(V, (.33, .165, .080), (.50, .28, .145), .5 + .5 * bruit(V, .7, 1)), M_SB, 30., 1.8)
if NID:   # le vieux camélia-épineux et sa meule géante
    TR = [(.3, .1, -.3), (.2, .1, 1.1), (-.05, 0, 2.2), (.1, 0, 3.0)]; tronc_(TR, .34, .24, M_EL, 50, 22, .16)
    for e, m in (((-3.6, .5, 4.9), (-1.6, .1, 3.0)), ((3.9, -.2, 5.0), (1.9, 0, 3.1)), ((-1.4, 1.6, 5.6), (-.7, .8, 4.0)), ((1.6, 1.3, 5.9), (.9, .6, 4.2)), ((.3, -1.0, 5.7), (.2, -.4, 4.2))): tronc_([(.05, 0, 2.3), m, e], .17, .05, M_EL, 30, 12, .16); [pose_r(RA[rq.integers(5)], tuple(V3(*e) + rq.normal(size=3) * A3(1.15, 1.0, .32) + V3(0, 0, .25)), (rq.normal(), rq.normal(), .4), .75 + .4 * rq.random(), rq) for _ in range(250)]; [tronc_([tuple(V3(*m) * .4 + V3(*e) * .6), tuple(V3(*e) + rq.normal(size=3) * .3), tuple(V3(*e) + rq.normal(size=3) * A3(1.1, 1., .4))], .045, .012, M_EL, 12, 6, .2) for _ in range(6)]
    def f(P): d = ell(P, (.1, 0, 3.75), (2.25, 1.35, .80)); d = smin(d, ell(P, (-1.5, .1, 3.35), (1.15, 1.0, .62)), .35); d = smin(d, ell(P, (1.7, -.1, 3.45), (1.2, 1.05, .66)), .35); d = smin(d, ell(P, (.3, -.2, 4.35), (1.2, .95, .45)), .4); W = P.reshape(-1, 3); d = d + (.10 * bruit(W, 1.5, 3) + .05 * bruit(W, 4, 5)).reshape(d.shape); return np.maximum(d, 2.95 + .12 * np.sin(2.4 * P[..., 0]) - P[..., 2])
    TU = [(x + .06 * rq.normal(), y + .06 * rq.normal(), 2.95) for x in np.arange(-2.3, 2.6, .30) for y in np.arange(-.9, .95, .30)]; masse(f, (-3.2, -1.8, 2.5), (3.5, 1.8, 5.2), .055, [(c, .068) for c in TU], 60000, .30, .0062)
    for q, w, H in ((26, 9, 5.6), (33, -12, 6.2), (46, 2, 6.4), (55, 22, 7), (62, -26, 7), (76, -8, 7.5), (84, 17, 8), (98, -38, 8)): p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]), H, H * .6, RA, M_EL, rq, 420, .22, .18, 0, 8, 1.2)
    n = 36000; k = rq.integers(800, size=n); q = -11 + 70 * rq.random(800) ** 1.5; w = (rq.random(800) - .5) * (14 + np.clip(q, 0, 99) * 1.4)
else:
    BP = [(-3.6, .7, 1.75), (-1.8, .25, 2.05), (-.6, .02, 2.16), (.5, -.02, 2.20), (1.7, .15, 2.42), (3.4, .7, 3.1)]; tronc_(BP, .13, .075, M_EL, 60, 18, .16); bz = bezier(BP, 200); pied = lambda x: tuple(bz[int(np.argmin(np.abs(bz[:, 0] - x)))] + V3(0, 0, .105))
    for i in range(12): b = bz[int(20 + 175 * rq.random())]; a = 6.283 * rq.random(); d = V3(.6 * rq.normal(), math.cos(a), .4 + .6 * abs(math.sin(a))); l = .25 + .25 * rq.random(); (abs(b[0]) > .75) and tube('epine', [tuple(b), tuple(b + d * l * .5), tuple(b + d * l)], .007, matiere('epine', (.30, .24, .17), .5) if 'epine' not in bpy.data.materials else bpy.data.materials['epine'], None)
    for i in range(16): b = bz[int(8 + 190 * rq.random())]; (abs(b[0]) > 1.35) and pose_r(RA[rq.integers(5)], tuple(b), (rq.normal(), rq.normal(), .9), 1.0 + .7 * rq.random(), rq)
    PN = C0 + dc * (1.75 if PLAN == 'gros' else 2.6) + la * (1.6 if PLAN == 'gros' else 1.0); PN[2] = 5.55 if PLAN == 'perche' else 5.75
    def f(P): d = ell(P, (0, 0, 0), (4.6, 2.4, 1.75)); W = P.reshape(-1, 3); return np.maximum(d + (.16 * bruit(W, .8, 3) + .06 * bruit(W, 2.4, 5)).reshape(d.shape), -1.35 + .14 * np.sin(1.5 * P[..., 0] + P[..., 1]) - P[..., 2])
    H0 = vide('masse'); H0.location = tuple(PN); H0.rotation_euler = (0, 0, math.atan2(la[1], la[0])); TU = [(x + .1 * rq.normal(), y + .1 * rq.normal(), -1.4) for x in np.arange(-3.6, 3.8, 1.02) for y in np.arange(-1.6, 1.7, .98)]; masse(f, (-5.2, -2.9, -1.8), (5.2, 2.9, 2.2), .095, [(c, .31) for c in TU], 60000, 1.05, .0150, H0).parent = H0
    for q, w, H in ((34, -13, 15), (44, 9, 16), (62, -4, 17), (75, 27, 19), (84, -34, 20)): p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]) - 1, H, H * .55, RA, M_EL, rq, 420, .25, .5, 0, 8, 2.6)
    n = 30000; k = rq.integers(700, size=n); q = 6 + 80 * rq.random(700) ** 1.3; w = (rq.random(700) - .5) * (10 + q * 1.4)
P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * (.18 if NID else .35); g = np.hypot(P[:, 0], P[:, 1]) > 1.2; P = P[g]; herbes(P[:, 0], P[:, 1], relief(P[:, 0], P[:, 1]), ((.30 + .55 * rq.random(len(q))) * (1 if NID else 2.4))[k][g] * (.5 + .7 * rq.random(len(P))), [(.52, .36, .15), (.66, .50, .25), (.42, .31, .13)], M_VG, rq, .0085 if NID else .02, .5)
ciel((.92, .70, .46), (.30, .50, .84), .85)
if NID: so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.6; so.color = (1, .82, .58); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.02, 0, -.75)
else: lampe((-4.6, -6.2, 6.0), (0, -.2, 2.7), 2.2, 520, (1, .93, .80)); lampe((4.0, 3.4, 4.4), (0, 0, 2.7), 1.6, 760, (1, .78, .50)); lampe((-3, -4, .6), (0, 0, 2.7), 2.4, 120, (1, .80, .60))
camera(PC, (22, 170) if NID else (7, 85)); cadre(RA, rq, PC['f'], dict(perche=[(-1.16, -1.10, 4)], gros=[(1.2, -1.15, 3)], nid=[(-1.12, -1.12, 5)])[PLAN], .55)
AVANT = set(o.name for o in bpy.data.objects); D0 = DENS; O_ = [Oiseau(SP) for _ in range(5 if NID else 1 if PLAN == 'gros' else 2)]; BRI = [] if NID else [maille('brin', tuyau([(0, 0, 0), (0, 0, .2), (0, 0, .4)], ([0, 1], [.01, .01]), 24, 6), f_tuyau(24, 6), matiere('brin_b', (.66, .52, .28), .6)) for _ in range(3)]
if NID:
    for o in O_:
        for ta, D_, G, c in o.P: [setattr(x, 'hide_render', True) for x in [ta] + D_ + G]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if NID:
        for i, o in enumerate(O_): u = .30 * t + (0, .22, .43, .61, .82)[i]; u %= 1; a = 2 * math.pi * u + i; b = math.sin(2 * math.pi * 9 * t + 2 * i); R = 2.9 + .5 * math.sin(2 * i); p = V3(.2 + R * math.cos(a), -1.2 + (1.1 + .3 * i % .7) * math.sin(a), 2.75 + .45 * math.sin(2 * a + i)); v = V3(-R * math.sin(a), 1.1 * math.cos(a), 0); o.r.scale = (.125,) * 3; o.pose(t, qz(math.atan2(v[0], -v[1])) @ qx(-.12), tuple(p), aile=1, batt=.10 + .75 * b, bout=.3 * math.sin(2 * math.pi * 9 * t + 2 * i - .9), queue=(.15, 0, 0))
        return
    lac = .62; sa = lambda a, b: E(t, (a, 0), (a + .09, 1), (b, 1), (b + .09, 0)); tr = .55 * sa(.55, 1.3) - .40 * sa(1.7, 2.5); ho = .12 * sa(1.35, 1.6); av = V3(.30, -.95, 0); base = V3(*pied(0)) + V3(-.03, .02, .30); O_[0].pose(t, qz(lac) @ qx(-.50 + ho), tuple(base), tete=((0, 0, .01), (.42 - .5 * ho, .12 * tr, tr)), bec=.16, queue=(.04, .06 + .10 * ho, 0), perchoir=[(pied(x), av, (0, 0, 1)) for x in (-.10, .12)], clig=cli(t, 1.5, 2.6)); o = O_[0]; M = o.r.matrix_basis @ o.T.matrix_basis; p = np.array(M @ Vector((0, -.335, -.040))); l = np.array(M.to_3x3() @ Vector((1, 0, 0)))
    for i, b in enumerate(BRI): s_ = .03 * math.sin(5 * t + i); bouge(b, tuyau([p - l * (.42 - .1 * i) + V3(0, 0, -.16 + .07 * i + s_), p + V3(0, .01 * i, .012 * i), p + l * (.50 - .13 * i) + V3(0, .02, -.20 + .12 * i - s_)], ([0, .1, .9, 1], [.006, .011, .011, .005]), 24, 6))
    if len(O_) > 1: k = .5 * sa(.9, 1.9); O_[1].pose(t + .7, qz(-1.15) @ qx(-.45), tuple(V3(*pied(1.35)) + V3(0, .02, .30)), tete=((0, 0, .01), (.36, 0, .15 - k)), perchoir=[(pied(1.35 + x), (-.5, -.86, 0), (0, 0, 1)) for x in (-.10, .10)], clig=cli(t, 2.1))
rendu(pose, ACTEURS)
