# Didier le castor du Canada au bord de son étang : python didier.py sortie/ plan mode images   (1 unité = 40 cm)
from arthro import *
studio.BR = (.30, .38, .31)
PLANS = dict(
 ronge=dict(cl='moyen', p=(-7.6, -4.6, 1.35), c=(0, -.22, .80), f=80, d=.07, fl=(-.2, -.5, 1.1), s=3),
 gros=dict(cl='gros', p=(-5.0, -4.4, 1.40), c=(0, -.52, 1.10), f=122, d=.06, fl=(-.15, -.6, 1.2), s=4),
 nage=dict(cl='moyen', p=(-6.6, -6.0, .85), c=(.05, -.02, .16), f=84, d=.08, fl=(-.2, -.6, .3), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; NAGE = PLAN == 'nage'; ROU, BRU, GRI, NOI = A3(.185, .098, .046), A3(.080, .042, .022), A3(.135, .092, .058), A3(.018, .014, .012); mil = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), k)
def t_corps(P): c = mil(P, ROU, BRU, np.clip(.5 + .55 * bruit(P, 2.2, 1), 0, 1)); return mx(c, T1(GRI, len(P)), .75 * lisse(.45, .1, P[:, 2]) * lisse(.25, -.2, P[:, 1]))
def f_tete(P):
    d = ell(P, (0, .02, .0), (.275, .32, .245)); d = smin(d, ell(P, (0, -.27, -.045), (.175, .20, .150)), .10)
    for c in (-1, 1): d = smin(d, ell(P, (c * .125, -.16, -.10), (.125, .19, .125)), .07); d = smin(d, ell(P, (c * .070, -.36, -.085), (.075, .085, .070)), .05)
    return d
YO = np.array([.214, -.165, .070]); RY = .040; pres = lambda P, y: np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - np.array(y), axis=1)
def t_tete(P): c = mil(P, ROU * 1.08, BRU, np.clip(.45 + .5 * bruit(P, 4, 2), 0, 1)); c = mx(c, T1(GRI * 1.15, len(P)), .7 * lisse(-.02, -.14, P[:, 2])); return mx(c, T1(BRU * .7, len(P)), .6 * lisse(.10, .05, pres(P, YO)))
M_CU = realiste(matiere_attr('cuir', .42, Coat_Weight=.25), 6, 30, 26, .30, .8, rug=.42); M_DE = realiste(matiere_attr('incisive', .28, Coat_Weight=.6), 5, 30, 60, .2, .1)
class Castor:
    """silhouette en poire, grosse tête ronde, petites oreilles, incisives orange, mains fines, pieds palmés, queue plate écailleuse ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('castor'); r.rotation_mode = 'QUATERNION'
        if not NAGE:
            def f(P): d = ell(P, (0, .34, .44), (.47, .56, .45)); d = smin(d, ell(P, (0, .10, .80), (.37, .37, .42)), .22); d = smin(d, ell(P, (0, -.12, 1.05), (.27, .28, .25)), .16); [d := smin(d, ell(P, (c * .30, .16, .26), (.20, .36, .25)), .12) for c in (-1, 1)]; return d
            B = ((-.75, -.6, -.1), (.75, 1.1, 1.5)); sens = lambda P: np.c_[.25 * np.sign(P[:, 0]) * np.abs(P[:, 0]), .55 + 0 * P[:, 0], -1. + 0 * P[:, 0]]
        else: f = lambda P: smin(ell(P, (0, .45, -.10), (.40, .85, .30)), ell(P, (0, -.25, .0), (.27, .40, .23)), .2); B = ((-.6, -.9, -.6), (.6, 1.5, .4)); sens = (0, 1, -.15)
        s.Vc, F = sculpte(f, *B, .034); s.C = Piece('corps', s.Vc, F, t_corps, 95000, lambda P: .115 + .03 * bruit(P, 3, 7), sens, r, ray=.0044, meche=1.5 if NAGE else 1.1, sale=.5)
        T = s.T = vide('tete', r); s.Vt, F = sculpte(f_tete, (-.42, -.56, -.36), (.42, .46, .36), .0165); s.H = Piece('tete', s.Vt, F, t_tete, 60000, lambda P: .075 * (1 - .62 * lisse(-.12, -.40, P[:, 1])) * (1 - .6 * lisse(.10, .045, pres(P, YO))), lambda P: (P - V3(0, -.55, .0)) + V3(0, .30, -.12), T, chauve=lambda P: (pres(P, YO) < RY * 1.22) | (np.linalg.norm((P - V3(0, -.445, -.005)) / A3(1.25, 1, .85), axis=1) < .066), meche=.7, ray=.0034)
        V, F = sculpte(lambda P: np.maximum(np.maximum(smin(ell(P, (0, 0, 0), (.080, .050, .050)), ell(P, (0, .0, -.035), (.045, .040, .035)), .03), -ell(P, (.047, -.030, .004), (.020, .030, .017))), -ell(P, (-.047, -.030, .004), (.020, .030, .017))), (-.11, -.08, -.09), (.11, .08, .08), .005); peau('nez', V, F, T1((.022, .016, .014), len(V)), T, realiste(matiere_attr('nez', .30, Coat_Weight=.6), 12, 60, 110, .2, .5)).location = (0, -.445, -.005); MI = m_iris('oeil_ca', (.030, .015, .008), (.010, .006, .004), pup=.6, blanc=(.02, .012, .01)); s.Y = [oeil(T, (c * YO[0], YO[1], YO[2]), RY, MI, c, .95, (.05, .027, .014), 420, .007) for c in (-1, 1)]; s.O = []
        for c in (-1, 1):
            e = vide('oreille', T); e.location = (c * .235, .10, .175); e.rotation_euler = (.2, 0, c * .7); V, F = sculpte(lambda P: np.maximum(ell(P, (0, 0, .02), (.066, .034, .078)), -ell(P, (0, -.030, .025), (.048, .030, .056))), (-.1, -.08, -.1), (.1, .08, .13), .008); Piece('oreille', V, F, lambda P: T1(BRU * .7, len(P)), 5000, .030, (0, .2, .8), e, ray=.0020); s.O.append(e)
        s.m = vide('machoire', T); s.m.location = (0, -.10, -.14); ft = np.array(f_tuyau(12, 10))
        for c in (-1, 1): w = tuyau([(c * .027, -.385, -.105), (c * .027, -.418, -.155), (c * .026, -.405, -.215)], ([0, .5, 1], [.027, .028, .022]), 12, 10, (1, .55)); peau('inc', w, ft, mx(T1((.62, .24, .035), 120), T1((.78, .52, .22), 120), np.repeat(np.linspace(0, 1, 12), 10) ** 2), T, M_DE); w = tuyau([(c * .023, -.27, -.09), (c * .023, -.30, -.055), (c * .022, -.292, .0)], ([0, .5, 1], [.023, .024, .017]), 12, 10, (1, .55)); peau('inc_b', w, ft, T1((.66, .30, .06), 120), s.m, M_DE)
        V, F = sculpte(lambda P: ell(P, (0, -.16, -.05), (.085, .17, .055)), (-.12, -.36, -.13), (.12, .05, .03), .012); Piece('menton', V, F, lambda P: T1(GRI, len(P)), 6000, .035, (0, 1, -.3), s.m, ray=.002); bosse('bouche', (.062, .10, .05), M_BOUCHE, T, (0, -.31, -.135)); rv = np.random.default_rng(5); M_V = matiere('moustache', (.05, .035, .025), .4)
        soies(T, [V3(c * (.075 + .035 * rv.random()), -.40 + .07 * rv.random(), -.05 - .06 * rv.random()) for c in (-1, 1) for _ in range(16)], [V3(c * 1., -.25 + .7 * rv.random(), -.45 + .6 * rv.random()) for c in (-1, 1) for _ in range(16)], np.full(32, .27), .0022, M_V, .35); s.B = []
        if not NAGE:
            for c in (-1, 1): s.B.append((c, Piece('bras', membre(*s.bras(c, 0), s.RB), FM, lambda P: mil(P, BRU, ROU, np.clip(.5 + bruit(P, 5), 0, 1)), 12000, .060, (0, -.3, -1), r, ray=.0024)))
            # queue plate posée au sol derrière
            n, m = 90, 46; U, W = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing='ij'); lq = .235 * np.clip(U * 5 + .42, 0, 1) ** .6 * np.sqrt(np.clip(1 - np.clip((U - .55) / .45, 0, 1) ** 2.6, .0, 1)) + .004; ep = .045 * (1 - .6 * U) * np.sqrt(np.clip(1 - W ** 2, 0, 1)); V = np.concatenate([np.stack([W * lq + .10 * U ** 2, .74 + .95 * U, .11 - .07 * lisse(0, .3, U) + g * ep + .012 * np.sin(5 * U)], -1).reshape(-1, 3) for g in (1, -1)]); f_ = [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]; o = peau('queue', V, np.array(f_ + [tuple(n * m + q for q in x[::-1]) for x in f_]), mx(T1((.050, .042, .038), len(V)), T1((.105, .088, .075), len(V)), .5 + .5 * bruit(V, 7, 1)), r, realiste(matiere_attr('ecaille_q', .7, Specular_IOR_Level=.2), 6, 30, 34, .35, 1., rug=.7)); [b_.inputs['Distance'].__setattr__('default_value', .030) for b_ in o.data.materials[0].node_tree.nodes if b_.type == 'BUMP']
            s.PI = Tuyaux(r, M_CU, 14, 12); L = []
            for c in (-1, 1):   # pieds arrière palmés
                h = V3(c * .30, .02, .10); L.append(([(c * .29, .22, .13), tuple(h), (c * .31, -.12, .075)], ([0, .4, 1], [.09, .10, .075]), (1, .75)))
                for j in range(5): a = (j - 2) * .24 + c * .18; p0 = V3(c * .31 + (j - 2) * .028, -.10, .065); p1 = p0 + V3(math.sin(a), -math.cos(a), 0) * (.30 - .03 * abs(j - 2)); p1[2] = .022; L.append(([tuple(p0), tuple((p0 + p1) / 2 + V3(0, 0, .025)), tuple(p1)], ([0, .5, .85, 1], [.036, .030, .022, .006]), (1, 1)))
                for j in range(4): a = (j - 1.5) * .24 + c * .18; p0 = V3(c * .31 + (j - 1.5) * .028, -.10, .050); p1 = p0 + V3(math.sin(a), -math.cos(a), 0) * .22; p1[2] = .018; L.append(([tuple(p0), tuple((p0 + p1) / 2), tuple(p1)], ([0, .5, 1], [.030, .045, .035]), (1, .22)))
            s.PI.pose(L, lambda V, u, k: mx(T1(NOI * 1.6, len(V)), T1((.075, .055, .045), len(V)), .5 + .5 * bruit(V, 12, 1)))
        s.D = Tuyaux(r, M_CU, 9, 8)
    RB = ([0, .25, .6, .85, 1], [.125, .105, .070, .052, .050])
    def bras(s, c, b): return (c * .24, -.10, .82), (c * .33, -.30, .60 + .02 * b), (c * .15, -.68, .80 + .03 * b)
    def pose(s, t, ronge=0., tete=(0, 0, 0), clig=0, pos=(0, 0, 0), av=0.):   # ronge : va-et-vient de la tête et de la mâchoire
        s.r.location = pos; re = math.sin(2 * math.pi * t / 1.7); V = s.Vc.copy(); g = np.exp(-((V[:, 2] - (.5 if not NAGE else 0)) / .4) ** 2); V[:, 0] *= 1 + .012 * re * g; k = ronge * math.sin(2 * math.pi * 3.1 * t); av = av + .5 * ronge * (.5 + .5 * math.sin(2 * math.pi * .55 * t))
        if not NAGE: w = lisse(.6, 1.2, V[:, 2]); V[:, 1] -= (.05 * av + .012 * k) * w
        s.C.pose(V); s.T.location = (0, -.335 - .06 * av - .016 * k, 1.145 - .010 * k) if not NAGE else (0, -.55, .115); s.T.rotation_euler = (tete[0] + .045 * k, tete[1], tete[2]); s.m.rotation_euler = (.10 + .10 * ronge * (.5 + .5 * math.sin(2 * math.pi * 3.1 * t + 1)), 0, 0)
        for i, e in enumerate(s.O): e.rotation_euler[0] = .2 + .25 * max(0, math.sin(2.1 * t + 2 * i)) ** 8
        for O in s.Y: regard(O, 0, 0, .80 * (1 - clig), .60 * (1 - clig))
        L = []
        for c, p in s.B:
            b = .25 * k; j_ = s.bras(c, b); p.pose(membre(*j_, s.RB)); m = V3(*j_[2])
            for j in range(5): a = (j - 2) * .30; p0 = m + V3((j - 2) * .020, -.02, .01); p1 = p0 + V3(-c * .035 + math.sin(a) * .07, -.115, .055 - .02 * abs(j - 2)); p2 = p1 + V3(-c * .035 + math.sin(a) * .03, -.055, -.045); L.append(([tuple(p0), tuple(p1), tuple(p2)], ([0, .5, .80, 1], [.021, .017, .014, .003]), (1, 1)))
        if L: s.D.pose(L, lambda V, u, k: mx(T1(NOI * 1.7, len(V)), T1((.05, .035, .028), len(V)), u))
# ---------------------------------------------------------------- étang de castor en forêt boréale
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); ZE = 0. if NAGE else -.35
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; W = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); b = bruit(W, .3, 2).reshape(np.shape(x)); r = .05 * bruit(W, 1.3, 5).reshape(np.shape(x)); return r + (-1.3 * lisse(2.6, 5.2, q + .8 * b) + 1.9 * lisse(24, 31, q + 2.5 * b) if not NAGE else -1.4 + 2.2 * lisse(17, 24, q + 2.5 * b))
zs = lambda x, y: float(relief(x, y)); M_SO = realiste(matiere_attr('humus', .95), 3, 16, 26, .4, 1.); brume(M_SO); sol(relief, 70, 240, lambda V: mx(T1((.040, .028, .016), len(V)), T1((.105, .075, .042), len(V)), .5 + .5 * bruit(V, 2, 1)), M_SO, 6., 1.8)
M_EA = matiere('eau', (.028, .036, .026), .035, IOR=1.33, Specular_IOR_Level=.6); grain(M_EA, 2.4, .10); brume(M_EA); n1 = 330; g = np.linspace(-1, 1, n1); g = np.sign(g) * np.abs(g) ** 2. * 75; GX, GY = np.meshgrid(g, g + 1, indexing='ij'); W_ = np.c_[GX.ravel(), GY.ravel(), 0 * GX.ravel()]; ZW = ZE + (.010 * bruit(W_ * A3(1, 1.7, 1), .9, 1) + .005 * bruit(W_, 2.8, 4)).reshape(GX.shape); EA = maille('eau', np.c_[GX.ravel(), GY.ravel(), ZW.ravel()], [(i * n1 + j, (i + 1) * n1 + j, (i + 1) * n1 + j + 1, i * n1 + j + 1) for i in range(n1 - 1) for j in range(n1 - 1)], M_EA)
def sillage(t, y0): X, Y = GX, GY - y0; der = np.clip(Y + .85, 0, 30); d = np.abs(X) - (.20 + .32 * der ** .9); return ZW + .030 * np.sin(9 * d + 1) * np.exp(-(d / (.28 + .10 * der)) ** 2) * lisse(0, .4, der) * np.exp(-der / 9) + .003 * np.sin(2.2 * GX + 1.4 * GY + 1.7 * t)
M_BO = realiste(matiere_attr('bois', .75), 3, 22, 30, .30, .8); M_EC = mat_nu(m_mele('ecorce', (.060, .046, .034), (.17, .135, .105)), .95); grain(M_EC, 7, .9); brume(M_EC); M_EC2 = realiste(matiere_attr('tremble', .8), 2.5, 14, 30, .3, .9); brume(M_EC2)
def tremble(x, y, H, R, coupe=None, bout=None, inc=0.):   # tronc de peuplier faux-tremble, entaille en sablier
    n, m = 420 if coupe else 110, 72 if coupe else 26; z = np.r_[np.linspace(-.3, 2.2, 300), np.linspace(2.22, H, n - 300)] if coupe else np.linspace(-.3, H, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); Z, A_ = np.meshgrid(z, a, indexing='ij'); W = np.c_[(np.cos(A_) * R).ravel(), (np.sin(A_) * R).ravel(), Z.ravel()]; r = R * (1 - .35 * Z / H) * (1 + .5 * np.exp(-np.clip(Z, 0, 9) / .16)) + (.010 * bruit(W * A3(1, 1, .35), 9, 1)).reshape(Z.shape); c = mx(T1((.33, .35, .25), W.shape[0]), T1((.50, .50, .40), W.shape[0]), .5 + .5 * bruit(W, 3, 2)); c = mx(c, T1((.050, .045, .038), W.shape[0]), .85 * lisse(.42, .62, bruit(W * A3(1, 1, 3.2), 3.4, 8))); c = mx(c, T1((.09, .075, .055), W.shape[0]), .7 * lisse(.5, .0, W[:, 2]))
    if coupe:
        face = .5 + .5 * np.cos(A_ - np.pi / 2); e = np.exp(-np.abs((Z - coupe) / .235) ** 1.7) * (.42 + .58 * face); r0 = r.copy(); cr = .017 * np.abs(np.sin(Z * 46 + 3 * np.cos(A_ * 5) + 2 * bruit(W, 4, 3).reshape(Z.shape))) ; r = np.where(e > .10, np.minimum(r, R * (1.08 - .92 * e) + cr), r); k = lisse(.004, .016, (r0 - r).ravel()); bo = mx(T1((.62, .45, .25), len(W)), T1((.76, .60, .38), len(W)), .5 + .5 * bruit(W, 6, 4)) * (1 - 14 * np.clip(.010 - cr.ravel(), 0, .02))[:, None]; c = mx(c, bo, k)
    if bout: r = np.where(Z > bout, r * np.clip(1 - (Z - bout) / .28, .02, 1) ** .7, r); c = mx(c, T1((.60, .45, .27), len(W)), lisse(bout - .01, bout + .02, W[:, 2]))
    V = np.c_[(x + r * np.cos(A_) + inc * Z).ravel(), (y + r * np.sin(A_)).ravel(), (Z + zs(x, y)).ravel()]; return peau('tremble', V, anneaux(n, m), c, None, M_BO if coupe or bout else M_EC2)
M_VG = m_vegetal('vg', .45, .4); TA = [(.075, .150, .030), (.120, .205, .045), (.20, .24, .055)]; TS = [(.022, .060, .030), (.035, .085, .040), (.050, .100, .045)]; RA = [rameau(M_VG, rq, TA, 15, 1., (.13, .060), (.14, .12, .09), .15, 1.05) for _ in range(4)]; RS = [rameau(M_VG, rq, TS, 64, 1., (.115, .0085), (.09, .06, .04), .30, .75) for _ in range(4)]
def sapin(x, y, H):
    z0 = zs(x, y); tronc_([(x, y, z0 - .2), (x, y, z0 + H * .5), (x + .1 * rq.normal(), y, z0 + H)], .035 * H, .006 * H, M_EC, 20, 9, .1); ne = int(9 + H * 1.5)
    for i in range(ne):
        f = i / (ne - 1); h = z0 + H * (.10 + .88 * f); R = (.21 * H) * (1 - f) ** .85 + .12
        for j in range(max(4, int(10 * (1 - .5 * f)))): a = 6.283 * rq.random(); pose_r(RS[rq.integers(4)], (x, y, h + .1 * rq.normal()), (math.cos(a), math.sin(a), .12 - .30 * (1 - f)), R * (.8 + .4 * rq.random()), rq)
for i in range(46): q = (27 if not NAGE else 20) + 16 * rq.random() ** 1.3; p = C0 + dc * q + la * ((i % 23) / 22 - .5 + .03 * rq.normal()) * q * 1.25; sapin(p[0], p[1], 6 + 7 * rq.random())
for i in range(20): q = (25 if not NAGE else 18) + 9 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.2; H = 6 + 5 * rq.random(); tremble(p[0], p[1], H, .14 + .08 * rq.random()); [buisson(p[0], p[1], zs(p[0], p[1]) + H * h_, 1.3, 1.3, RA, rq, 40, 1.) for h_ in (.72, .95)]
def hutte(x, y, R, H, n):   # hutte de branches et de boue
    V, F = sculpte(lambda P: ell(P, (0, 0, 0), (R, R, H)) - .10 * bruit(P.reshape(-1, 3), 1.6, 3).reshape(P.shape[:-1]), (-R * 1.2, -R * 1.2, -.3), (R * 1.2, R * 1.2, H * 1.3), R / 16); peau('boue', V + V3(x, y, ZE - .05), F, mx(T1((.05, .036, .024), len(V)), T1((.11, .082, .055), len(V)), .5 + .5 * bruit(V, 3, 1)), None, M_SO)
    for i in range(n): a = 6.283 * rq.random(); e = rq.random() ** .7 * 1.35; d = V3(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)); p = d * A3(R, R, H) * 1.03; tg = np.cross(d, V3(*rq.normal(size=3))); tg /= np.linalg.norm(tg); tg[2] *= .6; l = R * (.35 + .5 * rq.random()); k = .018 + .035 * rq.random(); tronc_([tuple(p - tg * l + V3(x, y, ZE)), tuple(p + V3(x, y, ZE) + d * .05), tuple(p + tg * l + V3(x, y, ZE))], k, k * .6, (M_EC, M_GR)[rq.random() < .45], 7, 6, .1)
M_GR = mat_nu(m_mele('bois_gris', (.21, .175, .13), (.42, .36, .27)), .85); brume(M_GR); p = C0 + dc * (13.5 if not NAGE else 11) + la * (-3.4 if not NAGE else -3.0); hutte(p[0], p[1], 2.1, 1.55, 240)
if not NAGE:
    tremble(0, -1.07, 9, .27, 1.03); tremble(1.25, 1.75, .62, .17, None, .42); n = 5200; x, y = rq.normal(size=n) * 3.2, rq.normal(size=n) * 3.2 + .3; q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; ok = (np.hypot(x, y) > .95) & (np.hypot(x, y + 1.1) > .6) & (bruit(np.c_[x, y, 0 * x], .7, 4) > -.15) & (q < 4) & (q > -4.5); x, y = x[ok], y[ok]; herbes(x, y, relief(x, y), .14 + .34 * rq.random(len(x)) + .35 * (q[ok] > 1.5) * rq.random(len(x)), [(.070, .120, .028), (.11, .16, .04), (.23, .19, .09)], M_VG, rq, .0065, .7)
    for i in range(170): a = 6.283 * rq.random(); d = .30 + .55 * rq.random() ** 1.5; x, y = d * math.cos(a), -1.1 + d * math.sin(a); o = bosse('copeau', (.055 + .03 * rq.random(), .022 + .012 * rq.random(), .006), M_CP if i else (M_CP := mat_nu(m_mele('copeau', (.58, .41, .22), (.78, .62, .40)), .8)), None, (x, y, zs(x, y) + .012 + .02 * rq.random()), (.5 * rq.normal(), .4 * rq.normal(), 6.28 * rq.random()))
    M_FM = m_vegetal('fm', .7, .12); FM_ = [feuille_morte(rq, [(.30, .20, .06), (.20, .12, .05), (.34, .26, .08)][i % 3], M_FM) for i in range(6)]
    for i in range(120): x, y = rq.normal() * 2.4, rq.normal() * 2.4; (math.hypot(x, y) > .8) and inst(FM_[rq.integers(6)], (x, y, zs(x, y) + .02), (.15 * rq.normal(), .15 * rq.normal(), 6.28 * rq.random()), .10 + .07 * rq.random())
    for i in range(9): w = (-1) ** i * (1.0 + 2.6 * rq.random()); p = C0 + dc * (2.4 + .8 * rq.random()) + la * w; k = .10 + .16 * rq.random(); rocher(p[0], p[1], zs(p[0], p[1]) + k * .3, k, M_EC, i)
n = 900; q = (4 + 1.0 * rq.random(n)) if not NAGE else 14 + 3 * rq.random(n); w = (rq.random(n) - .5) * (9 if not NAGE else 26); g = bruit(np.c_[w, q, 0 * w], .5, 7) > .05; P = C0[None] + dc[None] * q[:, None] + la[None] * w[:, None]; P = P[g]; herbes(P[:, 0], P[:, 1], np.full(len(P), ZE - .15), .7 + .8 * rq.random(len(P)), [(.09, .15, .035), (.17, .20, .06), (.30, .25, .12)], M_VG, rq, .011, .25, 'joncs')
ciel((.13, .16, .13), (.80, .90, 1.), .95); lampe((-5.5, -4.5, 5.5), (0, -.3, .8), 2.4, 330, (1, .94, .84)); lampe((3.5, 5, 4.6), (0, -.1, .9), 1.7, 900, (1, .84, .58)); camera(PC, (7, 75)); cadre(RA, rq, PC['f'], dict(ronge=[(1.15, 1.08, 4)], gros=[(1.18, 1.1, 3)], nage=[(-1.15, 1.08, 4)])[PLAN], .55)
AVANT = set(o.name for o in bpy.data.objects); D_ = Castor()
if NAGE: BR_ = vide('branche'); tronc_([(-.75, .06, .0), (.0, -.03, .02), (.85, .10, -.02)], .030, .020, M_GR, 16, 9, .1).parent = BR_; [setattr(pose_r(RA[i % 4], (.35 + .16 * i, .05 * (-1) ** i, .0), (.8, .5 * (-1) ** i, .12), .42, rq), 'parent', BR_) for i in range(5)]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT] + ([EA] if NAGE and MODE != 'animal' else [])
def pose(t):
    if NAGE: y = .28 - .42 * t; z = .012 * math.sin(2.4 * t); D_.pose(t, 0, (.02 + .02 * math.sin(1.1 * t), 0, .02 * math.sin(.8 * t)), cli(t, 1.4), (0, y, z)); BR_.location = (0, y - .55 - .37, z + .02); EA.data.vertices.foreach_set('co', np.c_[GX.ravel(), GY.ravel(), sillage(t, y).ravel()].ravel().astype(np.float32)); EA.data.update(); return
    p = E(t, (1.55, 1), (1.75, 0), (2.35, 0), (2.55, 1)); D_.pose(t, p, (.10 * p, .10 * p, .06 * p + (1 - p) * (.42)), cli(t, .9, 2.0), av=.5 * p)
rendu(pose, ACTEURS)
