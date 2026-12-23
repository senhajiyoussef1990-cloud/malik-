# Gaston le guépard (Acinonyx jubatus), savane du Kenya : python gaston.py sortie/ plan mode images   (1 unité = 40 cm)
from arthro import *
from scipy.spatial import cKDTree
studio.BR = (.80, .66, .47); COURSE = PLAN == 'course'
PLANS = dict(
 pose=dict(cl='moyen', p=(-9.6, -6.6, 2.2), c=(0, -.25, 1.32), f=78, d=.060, fl=(-.2, -.9, 1.6), s=3),
 gros=dict(cl='gros', p=(-3.6, -8.2, 2.35), c=(-.02, -1.60, 1.98), f=125, d=.060, fl=(-.05, -1.95, 2.0), s=4),
 course=dict(cl='moyen', p=(-11.5, -1.6, 1.35), c=(0, -.1, 1.15), f=66, d=.045, fl=(0, 0, 1.2), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; OR, SA, BL, NO = A3(.50, .300, .125), A3(.60, .41, .215), A3(.72, .64, .50), A3(.016, .012, .010); LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1) * np.ones(len(P)))
class Taches:   # taches pleines, espacées régulièrement
    def __init__(s, V, ec, r, g): rq = np.random.default_rng(g); Q = V[rq.choice(len(V), min(len(V), 9000), False)]; K = []; [K.append(q) for q in Q if not K or np.min(np.linalg.norm(np.array(K[-900:]) - q, axis=1)) > ec]; s.K = np.array(K); s.t = cKDTree(s.K); s.r = r * (.75 + .5 * rq.random(len(K)))
    def __call__(s, P): d, i = s.t.query(P + .016 * np.c_[bruit(P, 14, 1), bruit(P, 14, 2), bruit(P, 14, 3)]); return lisse(1.12, .88, d / s.r[i])
def f_corps(P):
    d = smin(ell(P, (0, -.72, 1.36), (.285, .60, .42)), ell(P, (0, .15, 1.50), (.235, .75, .27)), .20); d = smin(d, ell(P, (0, .86, 1.46), (.255, .42, .33)), .18)
    for c in (-1, 1): d = smin(d, ell(P, (c * .175, -.78, 1.42), (.135, .27, .40)), .08); d = smin(d, ell(P, (c * .17, .90, 1.32), (.150, .34, .36)), .10)
    d = smin(d, ell(P, (0, -1.22, 1.66), (.165, .36, .22)), .16); return smin(d, ell(P, (0, -1.52, 1.86), (.145, .26, .17)), .12)
def f_tete(P):
    d = ell(P, (0, .02, .025), (.185, .215, .165)); d = smin(d, ell(P, (0, -.195, -.050), (.100, .150, .078)), .07); d = smin(d, ell(P, (0, -.14, .030), (.052, .19, .052)), .05)
    for c in (-1, 1): d = smin(d, ell(P, (c * .112, -.05, -.055), (.080, .13, .085)), .06); d = smin(d, ell(P, (c * .046, -.285, -.070), (.054, .062, .046)), .03); d = smin(d, ell(P, (c * .092, -.118, .092), (.048, .050, .018)), .03)
    return smin(d, ell(P, (0, -.20, -.125), (.055, .10, .035)), .03)
YO = np.array([.092, -.136, .046]); RY = .037; pres = lambda P, y: np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - np.array(y), axis=1)
def seg_(P, a, b): Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; a, b = V3(*a), V3(*b); u = np.clip((Q - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(Q - a - u[:, None] * (b - a), axis=1)
M_NEZ = realiste(matiere_attr('nez', .32, Coat_Weight=.5), 14, 70, 120, .2, .5); M_CO = realiste(matiere_attr('coussinet', .6), 9, 40, 60, .2, .5)
def ik(a, b, l1, l2, sens): d = b - a; L = min(np.linalg.norm(d), (l1 + l2) * .995); u = d / (np.linalg.norm(d) + 1e-9); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - x * x)); s_ = V3(*sens); s_ = s_ - u * (s_ @ u); s_ /= np.linalg.norm(s_); return a + u * x + s_ * h, a + u * L
class Guepard:
    """félin fin à longues pattes, petite tête ronde, deux larmes noires, taches pleines, queue annelée au bout ; avant = -Y"""
    NT, MT = 60, 18
    def __init__(s):
        r = s.r = vide('guepard'); r.rotation_mode = 'QUATERNION'; s.Vc, F = sculpte(f_corps, (-.48, -1.85, .75), (.48, 1.45, 2.15), .028); TA = Taches(s.Vc, .118, .044, 1)
        def tc(P): c = LI(P, OR, SA, .5 + .5 * bruit(P, 2, 1) - .3 * lisse(1.55, 1.75, P[:, 2])); ve = lisse(1.24, 1.08, P[:, 2] + .10 * lisse(.2, .8, P[:, 1])); c = mx(c, T1(BL, len(P)), ve); return mx(c, T1(NO, len(P)), .95 * TA(P) * (1 - ve))
        s.C = Piece('corps', s.Vc, F, tc, 150000, lambda P: .050 + .018 * bruit(P, 4, 7) + .045 * np.exp(-(P[:, 0] / .06) ** 2) * lisse(-.6, -1.3, P[:, 1]) * lisse(1.6, 1.8, P[:, 2]), (0, 1, -.25), r, ray=.0024, meche=.6, couche=.88); T = s.T = vide('tete', r); s.Vt, F = sculpte(f_tete, (-.28, -.42, -.24), (.28, .30, .26), .0105); TT = Taches(s.Vt, .050, .013, 3)
        def tt(P):
            c = LI(P, OR * 1.03, SA, .5 + .5 * bruit(P, 6, 2)); mu = np.maximum(lisse(-.035, -.075, P[:, 2]) * lisse(-.03, -.12, P[:, 1]), lisse(.060, .045, pres(P, YO + A3(0, -.004, -.038))) * .8); mu = np.maximum(mu, .8 * lisse(.05, .035, pres(P, YO + A3(.004, .0, .045)))); c = mx(c, T1(BL, len(P)), mu); ta = TT(P) * lisse(.03, .06, P[:, 2]) * lisse(-.18, -.10, P[:, 1]) + TT(P) * lisse(.0, .08, P[:, 1]) * (P[:, 2] <= .05); c = mx(c, T1(NO, len(P)), .85 * np.clip(ta, 0, 1))
            Q2 = P * A3(1, 0, 1); la_ = np.minimum(np.minimum(seg_(Q2, (.080, 0, .046), (.056, 0, -.006)), seg_(Q2, (.056, 0, -.006), (.068, 0, -.060))), seg_(Q2, (.066, 0, -.060), (.092, 0, -.105))) + 9 * (P[:, 1] > -.06); c = mx(c, T1(NO, len(P)), .97 * lisse(.0150, .0085, la_)); c = mx(c, T1(NO, len(P)), .9 * lisse(RY * 1.42, RY * 1.22, pres(P, YO))); ro = lisse(.45, .75, np.sin((P[:, 2] + .3 * P[:, 1]) * 260)) * lisse(-.22, -.25, P[:, 1]) * lisse(.03, .05, np.abs(P[:, 0])) * lisse(-.12, -.10, P[:, 2]) * lisse(-.05, -.065, P[:, 2]); return mx(c, T1(NO, len(P)), .7 * ro)
        s.H = Piece('tete', s.Vt, F, tt, 80000, lambda P: .028 + .022 * lisse(-.05, .15, P[:, 1]) - .010 * lisse(-.18, -.28, P[:, 1]) - .012 * lisse(.09, .05, pres(P, YO)), lambda P: (P - V3(0, -.36, -.02)) + V3(0, .15, 0), T, chauve=lambda P: (pres(P, YO) < RY * 1.12) | (np.linalg.norm((P - V3(0, -.342, -.028)) / A3(1.25, 1, .85), axis=1) < .034), meche=.35, ray=.0014, couche=.85)
        V, F = sculpte(lambda P: np.maximum(np.maximum(smin(ell(P, (0, 0, 0), (.040, .026, .024)), ell(P, (0, .004, -.026), (.012, .018, .024)), .014), -ell(P, (.024, -.014, -.002), (.009, .015, .008))), -ell(P, (-.024, -.014, -.002), (.009, .015, .008))), (-.055, -.045, -.06), (.055, .04, .04), .0026); peau('nez', V, F, T1((.030, .020, .018), len(V)), T, M_NEZ).location = (0, -.338, -.022); bpy.data.objects['nez'].scale = (1.18, 1, 1.05); MI = m_iris('oeil_g', (.42, .20, .045), (.16, .06, .015), pup=.46, blanc=(.03, .02, .012)); s.Y = [oeil(T, (c * YO[0], YO[1], YO[2]), RY, MI, c, .52, (.018, .013, .010), 420, .004) for c in (-1, 1)]; s.O = []; tube('levre', [(-.090, -.200, -.106), (-.046, -.298, -.106), (0, -.326, -.080), (.046, -.298, -.106), (.090, -.200, -.106)], .0048, matiere('levre', (.018, .013, .012), .5), T)
        for c in (-1, 1): e = vide('oreille', T); e.location = (c * .145, .055, .140); e.rotation_euler = (-.10, c * .45, c * .45); V, F = sculpte(lambda P: np.maximum(ell(P, (0, 0, .02), (.062, .026, .058)), -ell(P, (0, -.024, .024), (.046, .024, .042))), (-.09, -.06, -.08), (.09, .06, .12), .0065); Piece('oreille', V, F, lambda P: mx(LI(P, BL, OR, lisse(.02, .05, np.abs(P[:, 0]))), T1(NO, len(P)), lisse(.002, .012, P[:, 1]) * lisse(.065, .045, P[:, 2])), 6000, .024, (0, .1, .8), e, ray=.0014); s.O.append(e)
        rv = np.random.default_rng(5); soies(T, [V3(c * (.055 + .03 * rv.random()), -.29 + .05 * rv.random(), -.060 - .035 * rv.random()) for c in (-1, 1) for _ in range(13)], [V3(c * 1., -.25 + .6 * rv.random(), -.35 + .6 * rv.random()) for c in (-1, 1) for _ in range(13)], np.full(26, .19), .0013, matiere('mou', (.75, .70, .62), .4), .3); ft = np.array(f_tuyau(s.NT, s.MT)); ft = np.concatenate([ft[:, [0, 1, 2]], ft[:, [0, 2, 3]]]); s.M = []
        for k, c in ((k, c) for k in 'aj' for c in (-1, 1)):
            V = s.patte(k, c, V3(c * .17, -.85 if k == 'a' else 1.02, 0), 0)[0]; TL = Taches(V, .085, .026, 7 + c); inte = lambda P, c=c: lisse(.0, -.07, c * (P[:, 0] - c * .17)); p = Piece('patte', V, ft, lambda P, TL=TL, inte=inte: mx(mx(LI(P, OR, SA, .6 + .4 * bruit(P, 4)), T1(BL, len(P)), .45 * inte(P)), T1(NO, len(P)), .9 * TL(P) * (1 - inte(P)) * lisse(.10, .22, P[:, 2])), 26000, .038, (0, .25, -1), r, ray=.0020, meche=.5, couche=.88); e = vide('pied', r)
            def fp(P):
                d = ell(P, (0, .02, .050), (.070, .105, .055))
                for j in range(4): d = smin(d, ell(P, ((j - 1.5) * .034, -.098 + .016 * abs(j - 1.5), .034), (.024, .050, .030)), .016)
                return np.maximum(d, -P[..., 2])
            V, F = sculpte(fp, (-.12, -.2, -.02), (.12, .16, .14), .0095); Piece('pied_p', V, F, lambda P: LI(P, SA * 1.05, NO, .85 * lisse(.022, .012, P[:, 2])), 7000, .022, (0, -.4, -.4), e, ray=.0018); [tube('griffe', [((j - 1.5) * .034, -.140 + .016 * abs(j - 1.5), .036), ((j - 1.5) * .034, -.162 + .016 * abs(j - 1.5), .030), ((j - 1.5) * .034, -.176 + .016 * abs(j - 1.5), .014)], .0055, bpy.data.materials.get('griffe_g') or matiere('griffe_g', (.05, .035, .025), .35), e) for j in range(4)]; s.M.append((k, c, p, e))
        s.Kq = lambda V: V; V = s.queue(0, 0, 0); TQ = Taches(V, .10, .030, 21); lq = np.repeat(np.linspace(0, 1, s.NT), s.MT); tq = cKDTree(V); def_ = lambda P: lq[tq.query(P)[1]]
        s.Q = Piece('queue', V, ft, lambda P: (lambda u: mx(mx(LI(P, OR, BL, .5 * lisse(.03, -.05, P[:, 2] - np.interp(P[:, 1], np.sort(V[:, 1]), V[np.argsort(V[:, 1]), 2]))), T1(NO, len(P)), .95 * np.maximum(TQ(P) * (u < .62), lisse(.1, .5, np.sin((u - .62) * 62)) * (u >= .62))), T1(BL * 1.1, len(P)), lisse(.965, .985, u)))(def_(P)), 30000, lambda P: .050 + .035 * lisse(.6, 1., def_(P)), (0, 1, -.1), r, ray=.0022, meche=.6)
    def epine(s, V, fx):   # flexion de la colonne : + détendue, - ramassée
        V = np.array(V, float); y = V[..., 1]; V[..., 2] += fx * .10 * np.minimum(np.abs(y), 1.7) ** 1.8 * np.where(y > 0, 1.15, .85) - .03 * fx; V[..., 1] = y * (1 + .10 * fx); return V
    def patte(s, k, c, pied, fx, pl=0.):   # pied : position au sol ; pl : pliure du poignet / du pied
        if k == 'a': S = s.epine(V3(c * .17, -.80, 1.28), fx); W = pied + V3(0, .02 + .16 * pl, .20 - .02 * pl); W0 = W; El, W = ik(S, W, .535, .585, (0, 1, .1)); pied = pied + W - W0; P = [S + V3(0, -.03, .14), S, S * .5 + El * .5, El + V3(0, .015, 0), El * .5 + W * .5, W, W * .35 + (pied + V3(0, 0, .07)) * .65]; R = ([0, .16, .32, .46, .62, .84, 1], [.11, .125, .108, .078, .062, .050, .054])
        else: S = s.epine(V3(c * .16, .95, 1.34), fx); H = pied + V3(0, .16 + .16 * pl, .46 - .10 * pl); H0 = H; G, H = ik(S, H, .515, .535, (0, -1, .1)); pied = pied + H - H0; P = [S + V3(0, 0, .10), S, S * .5 + G * .5, G + V3(0, -.015, 0), G * .5 + H * .5, H + V3(0, .02, 0), H * .5 + (pied + V3(0, .02, .07)) * .5, pied + V3(0, .02, .07)]; R = ([0, .13, .28, .42, .58, .74, .88, 1], [.15, .185, .165, .115, .072, .048, .044, .052])
        return tuyau([tuple(p) for p in P], R, s.NT, s.MT), P
    def queue(s, t, fx, br): B = s.epine(V3(0, 1.20, 1.52), fx); return tuyau([tuple(B + V3(0, -.12, 0)), tuple(B + V3(.02, .22, -.04 + .06 * br)), tuple(B + V3(.10 * math.sin(2 * t) + .18 * br, .62, -.34 + .40 * br)), tuple(B + V3(.16 * math.sin(2 * t - .6) + .30 * br * math.sin(3 * t), 1.02, -.66 + .72 * br)), tuple(B + V3(.22 * math.sin(2 * t - 1.2) - .1 * br, 1.50, -.72 + .95 * br))], ([0, .1, .5, .9, .98, 1], [.075, .066, .050, .050, .040, .012]), s.NT, s.MT)
    def pose(s, t, pos=(0, 0, 0), ph=None, tete=(0, 0, 0), clig=0, bouche=0.):   # ph : phase du galop (None : debout)
        s.r.location = pos; re = math.sin(2 * math.pi * t / 1.8); fx = math.cos(ph) if ph is not None else 0; V = s.Vc.copy()
        if ph is None: V[:, 0] *= 1 + .015 * re * np.exp(-((V[:, 1] + .3) / .6) ** 2)
        s.C.pose(s.epine(V, fx)); cou = s.epine(V3(0, -1.70, 1.985), fx); cou[2] = cou[2] if ph is None else 1.80 + .06 * fx; dy = cou - V3(0, -1.70, 1.985)
        if ph is not None: W = s.epine(s.Vc.copy(), fx); k = lisse(-1.0, -1.65, s.Vc[:, 1])[:, None]; W = W * (1 - k) + (s.Vc + dy) * k; s.C.pose(W)
        s.T.location = tuple(V3(0, -1.70, 1.985) + dy); s.T.rotation_euler = tete
        for i, e in enumerate(s.O): e.rotation_euler[0] = -.10 + .15 * max(0, math.sin(1.7 * t + 2 * i)) ** 8 - .5 * (ph is not None)
        for O in s.Y: regard(O, 0, 0, .56 * (1 - clig), .50 * (1 - clig))
        for k, c, p, e in s.M:
            if ph is None: pi, pl, an = {('a', -1): V3(-.15, -.98, 0), ('a', 1): V3(.16, -.68, 0), ('j', -1): V3(-.16, .92, 0), ('j', 1): V3(.17, 1.26, 0)}[(k, c)], 0, 0
            elif k == 'a': q = ph - .30 * (c > 0) - .10; sw = max(0, -math.sin(q)); pi = V3(c * .12, -.70 - (1.05 if math.cos(q) > 0 else .68) * math.cos(q), .62 * sw ** 1.3 + .10 * max(0, math.cos(q)) ** 6); pl = 1.2 * sw; an = -1.5 * sw + .3 * max(0, math.cos(q)) ** 4
            else: q = ph - .28 * (c > 0) + .15; sw = max(0, math.sin(q)); pi = V3(c * .14, .72 + 1.15 * math.cos(q), .50 * sw ** 1.2 + .16 * max(0, math.cos(q)) ** 4); pl = 1.0 * sw; an = -.9 * sw - .9 * max(0, math.cos(q)) ** 3
            V, P = s.patte(k, c, pi, fx, pl); p.pose(V); e.location = tuple(V3(*P[-1]) - V3(0, .02, .065)); e.rotation_euler = (an, 0, 0)
        s.Q.pose(s.queue(t, fx, .75 if ph is not None else .0))
# ---------------------------------------------------------------- savane dorée, acacias, collines
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); QQ = lambda x, y: (np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1]
relief = lambda x, y: .10 * bruit(W2(x, y), .25, 3).reshape(np.shape(x)) * lisse(1., 4, np.abs(QQ(x, y))) + 9 * lisse(120, 210, QQ(x, y) + 30 * bruit(W2(x, y), .012, 5).reshape(np.shape(x))); zs = lambda x, y: float(relief(x, y)); M_SA = realiste(matiere_attr('terre_s', .95), 1.2, 8, 22, .35, .8); brume(M_SA); sol(relief, 330, 260, lambda V: LI(V, (.30, .185, .090), (.47, .33, .175), .5 + .5 * bruit(V, .6, 1)), M_SA, 60., 2.2); M_VG = m_vegetal('vg', .55, .35); TH = [(.50, .355, .150), (.63, .475, .235), (.40, .295, .130)]
n = 120000; nt = 5200; q = -6.5 + 78 * rq.random(nt) ** 1.55; w = (rq.random(nt) - .5) * (9 + np.clip(q + 6.5, 0, 99) * 1.05); H = (.30 + .55 * rq.random(nt)) * np.where(np.abs(q) < 1.2, .42, 1) * np.where(q < -1, .55, 1); k = rq.integers(nt, size=n); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * .11; herbes(P[:, 0], P[:, 1], relief(P[:, 0], P[:, 1]) - .01, H[k] * (.5 + .7 * rq.random(n)), TH, M_VG, rq, .0065, .55)
M_EL = mat_nu(m_mele('ecorce_a', (.075, .055, .040), (.23, .175, .125)), .9); grain(M_EL, 7, .9); brume(M_EL); RA = [rameau(M_VG, rq, [(.095, .130, .042), (.145, .170, .062), (.20, .20, .085)], 30, 1., (.10, .024), (.22, .17, .12), .12, 1.05) for _ in range(5)]
for q, w, H in ((30, -11, 8), (38, 8, 9), (52, -24, 10), (60, 22, 10), (74, -4, 11), (92, 34, 12), (100, -42, 12), (120, 12, 13)): p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]) - .1, H, H * .62, RA, M_EL, rq, 420, .20, .16, 0, 8, 1.5)
for i in range(46): q = 24 + 90 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.3; buisson(p[0], p[1], zs(p[0], p[1]) + .5, 1.3 + rq.random(), 1.0 + .8 * rq.random(), RA, rq, 40, 1.2)
ciel((.95, .80, .58), (.34, .54, .86), .92); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.3; so.color = (1, .83, .60); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (.95, 0, -.95); lampe((-5, -6, 6), (0, -.4, 1.3), 2.6, 330, (1, .95, .86)); lampe((4.6, 3, 4.8), (0, -.2, 1.4), 1.8, 520, (1, .86, .62)); camera(PC, (18, 330)); BN = [ruban(rq, TH, M_VG, .010, 30, .05) for _ in range(4)]; cadre(BN, rq, PC['f'], dict(pose=[(1.18, -1.2, 6)], gros=[(1.3, -1.35, 5)], course=[(1.2, -1.2, 6)])[PLAN], .9)
AVANT = set(o.name for o in bpy.data.objects); G_ = Guepard(); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if COURSE: ph = 2 * math.pi * 1.25 * t; G_.pose(t, (0, 1.9 - 2.4 * t, .02 + .07 * math.cos(2 * ph)), ph, (.10, 0, 0)); return
    k = E(t, (.7, 0), (1.5, 1), (2.4, 1), (3.1, 0)); G_.pose(t, (0, 0, 0), None, (.02 + .03 * math.sin(1.1 * t), .03 * math.sin(.8 * t), (-.62 + .75 * k) if PLAN == 'pose' else (-.12 - .20 * k)), cli(t, 1.2, 2.7))
rendu(pose, ACTEURS)
