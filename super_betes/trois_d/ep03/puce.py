# La puce du chat (Ctenocephalides felis), anatomie détaillée : plaques en tuiles, peignes de la joue et du cou, soies en rangées, pattes articulées rigides.
# 1 unité = 1 mm ; avant = -Y ; corps centré, sol à -H0
from arthro import *
H0 = .80; nz = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)
AMB, ROUX, BRUN, NOIR, OR = A3(.262, .086, .021), A3(.165, .043, .010), A3(.085, .022, .007), A3(.020, .007, .004), A3(.46, .215, .070)
M_CU = realiste(matiere_attr('cuticule', .27, Coat_Weight=.55, Coat_Roughness=.13, Subsurface_Weight=.16, Subsurface_Radius=(.16, .055, .018), Subsurface_Scale=.40), 5, 34, 95, .16, .09, rug=.27)
M_EP = matiere_attr('epines', .24, Coat_Weight=.5); M_YE = matiere('oeil_p', (.004, .003, .003), .07, Coat_Weight=1.); M_SP = matiere('soie_p', (.20, .078, .024), .28)
# profil du corps : y, haut, bas, demi-largeur (très plat sur les côtés)
PY = np.array([(-.62, .225, -.225, .112), (-.50, .270, -.245, .126), (-.36, .318, -.285, .138), (-.20, .360, -.335, .148), (0, .402, -.385, .157), (.20, .432, -.428, .163), (.42, .440, -.440, .163), (.62, .412, -.395, .153), (.80, .335, -.290, .128), (.93, .232, -.165, .092), (1.02, .120, -.045, .050), (1.045, .06, .02, .012)])
from scipy.interpolate import PchipInterpolator
_pr = PchipInterpolator(PY[:, 0], PY[:, 1:]); prof = lambda y: _pr(np.clip(y, -.62, 1.045))
def surf(y, a, e=0.):   # point de la surface à la hauteur y et à l'angle a (0 = dos, pi/2 = flanc), décalé de e vers l'extérieur
    y, a, e = np.broadcast_arrays(np.asarray(y, float), np.asarray(a, float), np.asarray(e, float)); p = prof(y); h, b, w = p[..., 0], p[..., 1], p[..., 2]; r = (h - b) / 2; n = np.stack([np.sin(a) / w, 0 * a, np.cos(a) / r], -1); n = nz(n); return np.stack([w * np.sin(a), y, (h + b) / 2 + r * np.cos(a)], -1) + n * e[..., None], n
def dehors(P, f, axe=None):   # faces tournées vers l'extérieur du corps (axe : normales voulues, sinon centre de la pièce)
    f = np.asarray(f); a, b, c = P[f[:, 0]], P[f[:, 1]], P[f[:, 2]]; n = np.cross(b - a, c - a); o = P[f].mean(1) - (P.mean(0) if axe is None else axe(P[f].mean(1))); return f if (n * o).sum() > 0 else f[:, ::-1].copy()
AXE = lambda Q: np.c_[0 * Q[:, 0], Q[:, 1], prof(Q[:, 1])[:, :2].mean(1)]
def grille_(n, m): return np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)])
def plaque(y0, y1, a0, a1, e0, e1, bombe=.05, n=22, m=46, rond=.05):   # sclérite : bord arrière relevé et épais, qui recouvre la plaque suivante
    t = np.r_[np.linspace(0, 1, n) ** .85, 1.004, 1.0]; a = np.r_[a0, np.linspace(a0, a1, m), a1]; T, A = np.meshgrid(t, a, indexing='ij'); mi_ = (a0 + a1) / 2; A = mi_ + (A - mi_) * (1 - rond * np.abs(2 * np.clip(T, 0, 1) - 1) ** 3.5 * (abs(a1 - a0) < 6.2)); c = np.sin(np.pi * (A - a0) / (a1 - a0)); y = y0 + (y1 - y0) * np.minimum(T, 1) + bombe * (np.abs(np.sin(A)) ** 2) * T
    e = e0 + (e1 - e0) * np.clip(T, 0, 1) ** 1.5 + .004 * np.sin(np.pi * np.clip(T, 0, 1)); e[-2] -= .004; e[-1] -= .020; e[:, 0] -= .016; e[:, -1] -= .016; P, N = surf(y, A, e); return P.reshape(-1, 3), dehors(P.reshape(-1, 3), grille_(len(t), len(a)), AXE), np.clip(T, 0, 1).ravel(), A.ravel()
def epine(b, d, L, r, plat=1., courb=None, n=8, m=6):   # piquant effilé
    b, d = np.asarray(b, float), nz(np.asarray(d, float)); k = np.zeros(3) if courb is None else np.asarray(courb, float); return tuyau([tuple(b - d * L * .12), tuple(b + d * L * .45 + k * L * .25), tuple(b + d * L + k * L)], ([0, .15, .6, .9, 1], [r * .9, r, r * .82, r * .38, r * .12]), n, m, (plat, 1))
FEP = np.array(f_tuyau(8, 6))
def assemble(L, f=FEP): return np.concatenate(L), np.concatenate([f + k * len(L[0]) for k in range(len(L))])
YS = [-.615, -.480, -.310, -.115, .055, .230, .405, .575, .735, .865]   # pronotum, méso, méta, puis abdomen
class Puce:
    def __init__(s):
        r = s.r = vide('puce'); r.rotation_mode = 'QUATERNION'; s.D = []; V, F, C, k = [], [], [], 0; gut = lambda P: lisse(.95, .45, np.sqrt(((P[:, 1] - .40) / .50) ** 2 + ((P[:, 2] + .02) / .36) ** 2))
        def ajoute(P, f, c): nonlocal k; V.append(P); F.append(f + k); C.append(c); k += len(P)
        for i in range(9):   # plaques du dos
            P, f, t, a = plaque(YS[i] - .02, YS[i + 1] + .030, -1.98 if i > 2 else -1.55, 1.98 if i > 2 else 1.55, -.012, .019, .040 if i > 2 else .030); n = len(P); c = mx(T1(AMB, n), T1(ROUX, n), .45 + .5 * bruit(P, 3, i)); c = mx(c, T1(BRUN * .85, n), .62 * gut(P)); c = mx(c, T1(BRUN, n), .45 * lisse(.9, .0, np.abs(a)) + .30 * lisse(.50, .74, t) * lisse(.97, .86, t)); c = mx(c, T1(OR, n), .16 * lisse(.90, .97, t)); c = mx(c, T1(BRUN * .55, n), .95 * lisse(.22, .03, t)); ajoute(P, f, c)
        for i in range(2, 9):   # plaques du ventre
            P, f, t, a = plaque(YS[i] - .035, YS[i + 1] + .012, 1.72, 2 * math.pi - 1.72, -.020, .002, -.02); n = len(P); c = mx(T1(AMB * 1.15, n), T1(ROUX, n), .35 + .4 * bruit(P, 4, i + 3)); c = mx(c, T1(BRUN, n), .45 * gut(P)); c = mx(c, T1(OR, n), .7 * lisse(.90, .96, t)); c = mx(c, T1(BRUN * .7, n), .7 * lisse(.18, .02, t)); ajoute(P, f, c)
        P, f, t, a = plaque(.84, 1.045, -math.pi, math.pi, -.012, -.004, 0., 26, 60); ajoute(P, f, mx(T1(AMB, len(P)), T1(ROUX, len(P)), .5 + .4 * bruit(P, 6)))   # bout de l'abdomen
        for y0, y1 in ((-.625, -.44), (-.49, -.27), (-.34, -.06)): P, f, t, a = plaque(y0, y1, 1.30, 2 * math.pi - 1.30, -.016, -.001, .03, rond=.26); n = len(P); c = mx(T1(AMB, n), T1(ROUX, n), .4 + .4 * bruit(P, 5, y0 * 9)); c = mx(c, T1(OR * 1.1, n), .85 * np.exp(-((P[:, 1] + .165) / .042) ** 2 - ((P[:, 2] + .04) / .080) ** 2)); c = mx(c, T1(BRUN * .6, n), .7 * lisse(.88, .99, t)); ajoute(P, f, c)   # côtés du thorax ; tache claire : l'arc pleural (résiline)
        # tête en coin, soudée au thorax
        ht = bezier([(-.992, -.115), (-.972, -.018), (-.905, .076), (-.785, .160), (-.60, .222)], 60); ba = bezier([(-.992, -.115), (-.968, -.172), (-.895, -.214), (-.775, -.236), (-.60, -.226)], 60); w = np.interp(np.linspace(0, 1, 60), [0, .06, .2, .45, .75, 1], [.0, .036, .066, .092, .106, .112]); q = np.linspace(0, 2 * np.pi, 72, endpoint=False); m_, d_ = (ht + ba) / 2, (ht - ba) / 2
        s.tete = lambda i, a: np.array([w[i] * math.sin(a), m_[i, 0] + d_[i, 0] * math.cos(a), m_[i, 1] + d_[i, 1] * math.cos(a)])
        P = np.stack([w[:, None] * np.sin(q), m_[:, :1] + d_[:, :1] * np.cos(q), m_[:, 1:] + d_[:, 1:] * np.cos(q)], -1).reshape(-1, 3); X = np.abs(P[:, 0]) + 1e-9; sg = np.sign(P[:, 0]); si = np.exp(-(((P[:, 1] + .668) * .93 + (P[:, 2] - .02) * .36) / .024) ** 2) * lisse(-.17, -.10, P[:, 2]) * lisse(.15, .08, P[:, 2]); P[:, 0] -= sg * .026 * si   # fossette de l'antenne
        n = len(P); c = mx(T1(AMB, n), T1(ROUX, n), .35 + .45 * bruit(P, 4, 2)); c = mx(c, T1(BRUN, n), .5 * lisse(.06, .20, P[:, 2]) + .55 * si); c = mx(c, T1(BRUN * .7, n), .75 * lisse(-.19, -.225, P[:, 2]) * lisse(-.95, -.88, P[:, 1])); ajoute(P, dehors(P, f_tuyau(60, 72)), c)
        V, F, C = map(np.concatenate, (V, F, C)); s.suit(peau('corps', V, F, np.clip(C * 1.05, 0, 1), r, M_CU), V)
        # peignes, antennes, palpes, yeux
        L, CO = [], []
        for c in (-1, 1):
            for i in range(8): a = .16 + 1.36 * i / 7; p, n_ = surf(-.462 + .028 * math.sin(a) ** 2, a, .010); L.append(epine(p, V3(n_[0] * .10, 1., n_[2] * .06 - .03), .118 - .012 * abs(i - 3.5) / 3.5, .0125, .75)); CO.append(NOIR)   # peigne du cou
            for i in range(8): j = int(20 + 36 * i / 7); p = s.tete(j, c * 2.62) if c > 0 else s.tete(j, -2.62); L.append(epine(p + V3(c * .006, 0, .012), V3(c * .16, 1., -.50), .066 + .036 * min(1, i / 2.), .0125, .8)); CO.append(NOIR)   # peigne de la joue
        for c in (-1, 1):   # bride symétrique du peigne du cou
            pass
        n8 = 16
        for i in range(8): V_ = L[i].copy(); V_[:, 0] *= -1; L[n8 + i] = V_   # côté droit = miroir
        s.nep = len(L)
        for y_, a_ in ((.985, .42), (.985, -.42), (.965, .75), (.965, -.75)): p, n_ = surf(y_, a_, 0); L.append(epine(p, V3(n_[0] * .4, 1, .55), .17, .006)); CO.append(BRUN)   # longues soies du bout
        V, F = assemble(L); s.suit(peau('peignes', V, F, np.repeat(np.array(CO), 48, 0), r, M_EP), V)
        An = [];
        for c in (-1, 1): p = V3(c * .083, -.668, .035); An += [tuyau([tuple(p + V3(0, -.015, .075)), tuple(p + V3(c * .012, -.004, .045)), tuple(p + V3(c * .014, .004, .0))], ([0, .3, 1], [.010, .014, .012]), 14, 10), tuyau([tuple(p + V3(c * .013, .003, .005)), tuple(p + V3(c * .018, .016, -.035)), tuple(p + V3(c * .012, .034, -.075))], ([0, .3, .7, 1], [.014, .024, .021, .008]), 14, 10)]
        V, F = assemble(An, np.array(f_tuyau(14, 10))); s.suit(peau('antennes', V, F, np.tile(OR * .8, (len(V), 1)) * (.8 + .4 * (np.sin(V[:, 2:] * 420) > 0)), r, M_CU), V)
        for c in (-1, 1): W, f = sphere_q(24, 32); V = W * A3(.018, .036, .036) + V3(c * .088, -.775, .020); s.suit(peau('oeil', V, f, T1(NOIR, len(V)), r, M_YE), V)
        s.PA = Tuyaux(r, M_CU, 12, 10)
        # soies : une grande rangée par plaque, une petite devant, quelques-unes sur la tête ; couchées vers l'arrière
        B, Dv, Nn, Lo = [], [], [], []; g = np.random.default_rng(4)
        def rang(y, A, L, e=.014, bo=.040):
            for a in A: a = a + .02 * g.normal(); p, n_ = surf(y + bo * math.sin(a) ** 2 + .004 * g.normal(), a, e - .006); B.append(p); Nn.append(n_); Dv.append(nz(V3(.09 * g.normal(), 1, .09 * g.normal() - .05) + n_ * (.27 + .10 * g.random()))); Lo.append(L * (.88 + .24 * g.random()))
        for i in range(9):
            y0, y1 = YS[i], YS[i + 1]; am = 1.9 if i > 2 else 1.5; k_ = 9 if i > 2 else 7; A = np.linspace(.10, am, k_); rang(y0 + .66 * (y1 - y0), np.r_[-A[::-1], A], (.165, .19, .20, .19, .20, .21, .21, .20, .19)[i])
            if i > 0: A = np.linspace(.10, am, k_); A = (A[1:] + A[:-1]) / 2; rang(y0 + .36 * (y1 - y0), np.r_[-A[::-1], A], .085)
        for i in range(3, 9): A = np.linspace(2.05, 2.85, 4); rang(YS[i] + .62 * (YS[i + 1] - YS[i]), np.r_[-A[::-1], A], .16, .0, 0.)
        for j, aa, L in ((44, (.5, .95, 1.75, 2.1), .085), (56, (.35, .7, 1.05, 1.9), .10), (30, (.8, 1.3, 1.9), .05), (18, (.6, 1.2, 1.9), .035)):
            for a in aa:
                for c in (-1, 1): p = s.tete(j, c * a); n_ = nz(V3(p[0] * 9, -.2, p[2])); B.append(p); Nn.append(n_); Dv.append(nz(V3(0, 1, -.1) + n_ * .30)); Lo.append(L)
        s.B, s.Dv, s.Nn, s.Lo = np.array(B), np.array(Dv), np.array(Nn), np.array(Lo); s.ph = g.random(len(B)) * 6.28; s.hs = .4 + .9 * g.random(len(B)); s.so = soies(r, s.B, s.Dv, s.Lo, .0052, M_SP, 0., 'soies_c'); s.gabarits()
    def suit(s, o, V): s.D.append((o, V.copy()))
    # ---- pattes : gabarits rigides, axe +Z, dos vers +Y
    HAN = (V3(.070, -.555, -.150), V3(.088, -.385, -.190), V3(.098, -.170, -.235)); COX = (.345, .355, .400); FEM = (.300, .350, .480); TIB = (.225, .290, .430); TAR = (.340, .420, .600); DC = (V3(.10, -.05, -1), V3(.16, .10, -1), V3(.15, .26, -1)); PO = (V3(.42, -1., .75), V3(.55, .75, .85), V3(.30, .55, 1.)); TD = (V3(-.18, .84, .50), V3(-.32, -.78, .52), V3(-.10, -.88, .40)); PIED = (V3(.31, -1.08, -H0), V3(.43, .34, -H0), V3(.33, .98, -H0))
    def gabarits(s):
        s.G = []
        def forme(R, L, n=16, m=14):   # R : (t, arrière, avant, épaisseur)
            R = np.array(R, float); t = np.linspace(0, 1, n); t = .5 - .5 * np.cos(np.pi * t); q = np.linspace(0, 2 * np.pi, m, endpoint=False); f = [PchipInterpolator(R[:, 0], R[:, k])(t) for k in (1, 2, 3)]; bo = np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 9, 0, 1)); bo = np.maximum(bo, .10); y = np.where(np.cos(q)[None] > 0, f[0][:, None], f[1][:, None]) * np.cos(q)[None] * bo[:, None]; x = f[2][:, None] * np.sin(q)[None] * bo[:, None]; return np.stack([x, y, np.tile((t * L)[:, None], (1, m))], -1).reshape(-1, 3), np.array(f_tuyau(n, m)), np.repeat(t, m)
        def piece(R, L, EPI, coul=None):
            P, f, t = forme(R, L); n = len(P); c = mx(T1(AMB * 1.12, n), T1(ROUX, n), .30 + .45 * bruit(P, 9, L * 50)); c = mx(c, T1(BRUN * .7, n), .75 * lisse(.90, .99, t) + .6 * lisse(.07, .0, t)); V, F, C = [P], [f], [c]; k = n
            for b, d, l, r_, co_ in EPI: V.append(epine(b, d, l, r_, 1., None, 8, 6)); F.append(FEP + k); C.append(np.tile(co_, (48, 1))); k += 48
            return np.concatenate(V), np.concatenate([dehors(P, F[0])] + F[1:]), np.concatenate(C)
        g = np.random.default_rng(3)
        for i, e in enumerate((.70, .78, 1.)):
            Lc, Lf, Lt, Ls = s.COX[i], s.FEM[i], s.TIB[i], s.TAR[i]; P = []; br = BRUN * 1.1
            cx = [(0, .080, .080, .035), (.18, .125, .105, .052), (.55, .095, .085, .050), (.88, .050, .055, .036), (1, .038, .040, .030)] if i == 2 else [(0, .070, .070, .040), (.2, .092, .088, .056), (.6, .075, .070, .052), (.9, .050, .048, .038), (1, .036, .036, .030)]
            P.append(piece(cx, Lc, [((g.normal() * .012, -.070 + .03 * u, Lc * (.30 + .62 * u)), (.25, -.55, 1.), .075, .0050, br) for u in np.linspace(0, 1, 6)] + [((.040, .02 * g.normal(), Lc * u), (.7, .2, 1.), .055, .0042, br) for u in (.35, .6, .82)]))
            P.append(piece([(0, .040, .040, .034), (.5, .050, .048, .038), (1, .038, .040, .030)], .075, []))
            fe = [(0, .036, .036, .030), (.15, .070, .055, .044), (.42, .135, .088, .060), (.75, .092, .062, .046), (.95, .046, .040, .031), (1, .036, .034, .026)]
            P.append(piece([(a, b * (e if i < 2 else 1.05), c * (e if i < 2 else 1.), d_ * (e if i < 2 else 1.)) for a, b, c, d_ in fe], Lf, [((.030 * e, .035 * e * w_, Lf * u), (.55, .3 * w_, 1.), .060, .0045, br) for u in (.3, .5, .68) for w_ in (-1, .6)] + [((x_, .040 * e, Lf * .93), (x_ * 9, .8, 1.), .085, .0062, br) for x_ in (-.014, .014)]))
            ti = [(0, .032, .030, .026), (.12, .038, .034, .029), (.55, .043, .036, .030), (.93, .052, .040, .034), (1, .042, .034, .028)]
            P.append(piece([(a, b * (.6 + .4 * e), c * (.6 + .4 * e), d_ * (.6 + .4 * e)) for a, b, c, d_ in ti], Lt, [((x_, .036 * (.6 + .4 * e), Lt * u), (x_ * 16, .78, 1.), (.075 + .055 * u) * (.62 + .38 * e), .0074 * (.7 + .3 * e), br) for u in (.17, .33, .49, .65, .81, .96) for x_ in (-.011, .011)] + [((x_, -.028 * e, Lt * u), (x_ * 9, -.5, 1.), .058, .0045, br) for u in (.45, .7, .95) for x_ in (-.012, .012)]))
            for q, (fr, rr) in enumerate(zip((.34, .22, .145, .095, .20), (.0235, .0215, .0205, .0200, .0190))):
                l = Ls * fr * 1.04; rr *= .72 + .28 * e; ep = [((x_, y_, l * .93), (x_ * 26, y_ * 22, 1.), (.075 if q < 3 else .040) * (1.25 if (i == 2 and q < 2 and y_ > 0) else .8) * (.7 + .3 * e), .0048, br) for x_, y_ in ((-.012, .012), (.012, .012), (-.012, -.012), (.012, -.012))] if q < 4 else [((x_, -.012, l * u), (x_ * 26, -.9, .6), .030, .0044, br) for u in (.3, .48, .66, .82) for x_ in (-.012, .012)]
                V, F, C = piece([(0, rr * .72, rr * .72, rr * .72), (.2, rr * .9, rr * .9, rr * .9), (.85, rr * 1.12, rr * 1.12, rr * 1.12), (1, rr * .85, rr * .85, rr * .85)], l, ep)
                if q == 4:   # deux griffes courbes
                    for x_ in (-1, 1): W = tuyau([(x_ * .006, 0, l * .93), (x_ * .020, .010, l + .030), (x_ * .027, -.004, l + .062), (x_ * .029, -.032, l + .070)], ([0, .3, .7, 1], [.0100, .0092, .0062, .0014]), 8, 6); F = np.r_[F, FEP + len(V)]; V = np.r_[V, W]; C = np.r_[C, np.tile(NOIR * 1.4, (48, 1))]
                P.append((V, F, C))
            s.G.append(P)
        F, C, k = [], [], 0
        for i in range(3):
            for c in (-1, 1):
                for V, f, co_ in s.G[i]: F.append((f if c > 0 else f[:, ::-1]) + k); C.append(co_); k += len(V)
        s.FP, s.CP, s.op = np.concatenate(F), np.concatenate(C), None; s.V0 = np.concatenate([V for i in range(3) for c in (-1, 1) for V, _, _ in s.G[i]])
    def courbe(s, P, cambre=0., tete=0., pouls=0.):   # l'abdomen se cambre et respire, la tête s'incline
        P = np.array(P, float); y = P[..., 1]
        if pouls: w = lisse(.0, .5, y); P[..., 0] *= 1 + .8 * pouls * w; P[..., 2] = P[..., 2] * (1 + pouls * w); P[..., 1] += .35 * pouls * w * (y - 0)
        if cambre:
            a = cambre * np.clip(y - .0, 0, None); y = P[..., 1].copy(); q = np.clip(y, 0, None); ca, sa = np.cos(a), np.sin(a); z = P[..., 2].copy(); k = cambre; cy = np.where(q > 0, np.sin(k * q) / k, 0); cz = np.where(q > 0, (1 - np.cos(k * q)) / k, 0); P[..., 1] = np.where(q > 0, cy - z * sa, y); P[..., 2] = np.where(q > 0, cz + z * ca, z)
        if tete: a = tete * lisse(-.52, -.68, y); ca, sa = np.cos(a), np.sin(a); y_, z_ = P[..., 1] + .58, P[..., 2] + .02; P[..., 1], P[..., 2] = -.58 + y_ * ca - z_ * sa, -.02 + y_ * sa + z_ * ca
        return P
    def patte(s, i, c, toe, td, po, V):   # toe : bout du pied dans le repère du corps ; td : direction du bout vers la cheville
        m = V3(c, 1, 1); h = s.HAN[i] * m; ank = toe + nz(td) * s.TAR[i] * .94; dc = nz(nz(s.DC[i] * m) + .30 * nz(ank - h)); tr = h + dc * s.COX[i]; A = tr + dc * .045; L1, L2 = s.FEM[i], s.TIB[i]; d = ank - A; D = np.linalg.norm(d); D_ = min(D, .995 * (L1 + L2)); D_ = max(D_, abs(L1 - L2) * 1.02 + .02); u = d / (D + 1e-9)
        if D > D_: ank = A + u * D_   # jambe tendue : le pied suit
        else: D_ = max(D, D_)
        x = (L1 ** 2 - L2 ** 2 + D_ ** 2) / (2 * D_); hh = math.sqrt(max(0, L1 ** 2 - x ** 2)); p = po - np.dot(po, u) * u; p = nz(p); K = A + u * x + p * hh; ank = A + u * D_; toe = ank - nz(ank - toe) * min(np.linalg.norm(ank - toe), s.TAR[i] * .97)
        Q = [(h, tr, V3(0, 1, 0)), (tr - dc * .015, tr + dc * .06, p), (A - nz(K - A) * .01, K, p), (K, ank, p)]; mi = (ank + toe) / 2 + V3(0, 0, -.075 * s.TAR[i] / .6); w = np.cumsum([0, .34, .22, .145, .095, .20]); J = [(1 - v) ** 2 * ank + 2 * v * (1 - v) * mi + v * v * toe for v in w]; up = V3(0, 0, 1.) + .4 * p
        Q += [(a, b, up) for a, b in zip(J, J[1:])]
        for (G, _, _), (a, b, hi) in zip(s.G[i], Q): z = nz(b - a); y = nz(hi - np.dot(hi, z) * z); x_ = np.cross(y, z) * c; V.append(a + G[:, :1] * x_ + G[:, 1:2] * y + G[:, 2:] * z)
        return K, ank, toe
    def pose(s, q, pos, pieds, cambre=0., tete=0., pouls=0., heriss=0., vib=0., t=0., palpes=0., locaux=False):
        """pieds : {(patte, côté): (bout, direction bout→cheville ou None, genou ou None)} dans le monde (ou locaux)"""
        s.r.rotation_quaternion = q; s.r.location = tuple(pos); R = np.array(q.to_matrix()); pos = np.asarray(pos, float); lo = (lambda P: P) if locaux else (lambda P: (np.asarray(P, float) - pos) @ R)
        dv = (lambda d: d) if locaux else (lambda d: np.asarray(d, float) @ R); co_ = lambda P: s.courbe(P, cambre, tete, pouls)
        for o, V in s.D: maj(o, co_(V))
        V = []
        for i in range(3):
            for c in (-1, 1): m = V3(c, 1, 1); p, td, po = pieds[(i, c)]; s.patte(i, c, lo(p), dv(s.TD[i] * m) if td is None else dv(td), s.PO[i] * m if po is None else dv(po), V)
        V = np.concatenate(V)
        if s.op is None:
            s.op = peau('pattes', s.V0, s.FP, s.CP, s.r, M_CU)
        maj(s.op, V)
        # soies
        k = np.clip(heriss * s.hs, 0, 1.3)[:, None]; D = nz(s.Dv * (1 - .55 * k) + s.Nn * .85 * k); w = vib * .20 * np.sin(2 * math.pi * 9 * t + s.ph)[:, None]; D = nz(D + s.Nn * w + np.stack([w[:, 0] * np.cos(s.ph), 0 * s.ph, 0 * s.ph], 1)); u = np.linspace(0, 1, 5)[None, :, None]; X = s.B[:, None] + (D[:, None] * u + (s.Nn[:, None] * -.10 * (1 - k[:, None])) * u ** 2) * s.Lo[:, None, None]; bouge_soies(s.so, co_(X))
        # palpes et pièces piqueuses
        L = []
        for c in (-1, 1): a = palpes * math.sin(2 * math.pi * 1.7 * t + c * .9); b = V3(c * .034, -.935, -.168); P = [b, b + V3(c * .010, -.045, -.030 + .01 * a), b + V3(c * .014, -.070 - .02 * a, -.095 + .012 * a), b + V3(c * .012, -.062 - .040 * a, -.160 + .015 * a), b + V3(c * .008, -.040 - .060 * a, -.215 + .02 * a)]; L += [([tuple(x) for x in (A, (A + B_) / 2, B_)], ([0, .15, .6, 1], [.0085, .0125, .0145, .0100]), (1, 1)) for A, B_ in zip(P, P[1:])]
        for c in (-1, 0, 1): L.append(([(c * .012, -.905, -.195), (c * .011, -.890, -.285), (c * .008, -.865, -.375)], ([0, .5, 1], [.013, .010 if c else .007, .004]), (1, 1)))
        for c in (-1, 1): L.append(([(c * .030, -.925, -.180), (c * .040, -.900, -.235), (c * .034, -.865, -.285)], ([0, .4, 1], [.022, .026, .006]), (.6, 1)))
        L = [([tuple(p) for p in co_(np.array(P))], r_, e) for P, r_, e in L]; s.PA.pose(L, lambda V, u_, k_: mx(T1(AMB, len(V)), T1(BRUN, len(V)), lisse(.75, .98, u_)))
    # ---- allures
    def pied_repos(s, i, c): return s.PIED[i] * V3(c, 1, 1)
    def marche(s, D, chemin, sol, S=.52, H=H0, ampl=1., **k):   # D : distance parcourue ; chemin(d) -> (x, y, cap) ; pieds plantés au sol
        x, y, cap = chemin(D); PI = {}
        for i in range(3):
            for c in (-1, 1):
                f = D / S + (.5 if (i + (c > 0)) % 2 else 0) + .06 * i; n = math.floor(f); f -= n; p = s.pied_repos(i, c) * V3(1, 1, 0)
                if f < .62: da, lv = D + (.31 - f) * S, 0.
                else: v = (f - .62) / .38; v = v * v * (3 - 2 * v); da, lv = D + (-.31 + .62 * v) * S, .11 * math.sin(math.pi * v)
                X, Y, a = chemin(da); ca, sa = math.cos(a), math.sin(a); px, py = X + p[0] * ca - p[1] * sa, Y + p[0] * sa + p[1] * ca; PI[(i, c)] = (V3(px, py, sol(px, py) + .012 + lv), qrot(a, s.TD[i] * V3(c, 1, 1)), None)
        w = 2 * math.pi * D / S; z = np.mean([sol(x + dx, y + dy) for dx, dy in ((0, 0), (0, -.5), (0, .5))]); s.pose(qz(cap + .035 * ampl * math.sin(w)) @ qy(.045 * ampl * math.sin(w + .8)) @ qx(.022 * ampl * math.sin(2 * w)), V3(x, y, z + H + .016 * ampl * math.sin(2 * w + .5)), PI, **k)
    def debout(s, sol, x=0., y=0., cap=0., dz=0., dy=0., tang=0., roul=0., leve={}, **k):   # posée : pieds fixes, corps mobile
        PI = {}; ca, sa = math.cos(cap), math.sin(cap)
        for i in range(3):
            for c in (-1, 1): p = s.pied_repos(i, c); l_ = leve.get((i, c), (0, 0, 0)); p = p + V3(l_[0], l_[1], 0); px, py = x + p[0] * ca - p[1] * sa, y + p[0] * sa + p[1] * ca; PI[(i, c)] = (V3(px, py, sol(px, py) + .012 + l_[2]), qrot(cap, s.TD[i] * V3(c, 1, 1)), None)
        s.pieds = PI; s.pose(qz(cap) @ qx(tang) @ qy(roul), V3(x - dy * sa * 0 + dy * -sa, y + dy * ca, sol(x, y) + H0 + dz), PI, **k)
def qrot(a, v): c, s_ = math.cos(a), math.sin(a); return V3(v[0] * c - v[1] * s_, v[0] * s_ + v[1] * c, v[2])
