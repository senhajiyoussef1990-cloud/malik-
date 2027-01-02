# Le castor du Canada (1 unité = 40 cm, avant = -Y) : trois formes, assis, à quatre pattes (marche) et nage ; même tête, même queue
from arthro import *
import base1
from scipy.interpolate import PchipInterpolator
def tuyau_d(P, ray, n=48, m=16, ecr=(1, 1), up=(0, .3, 1.)):   # membres arrondis : profil sans cassure, bouts bombés
    u = .5 - .5 * np.cos(np.pi * np.linspace(0, 1, n)); u = .5 * u + .5 * np.linspace(0, 1, n); C = bezier(P, 4 * n); w = np.linspace(0, 1, 4 * n); C = np.stack([np.interp(u, w, C[:, k]) for k in range(3)], 1)
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; A = np.cross(T, np.array(up)); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T)
    r = PchipInterpolator(*ray)(u); b = np.minimum(1, np.minimum(u, 1 - u) / .10); r = np.maximum(r * np.sqrt(np.clip(1 - (1 - b) ** 2, 0, 1)), .0015); a = np.linspace(0, 2 * np.pi, m, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] * ecr[0] + B[:, None] * np.sin(a)[None, :, None] * ecr[1])).reshape(-1, 3)
base1.tuyau = tuyau_d
ROU, BRU, GRI, NOI = A3(.200, .104, .047), A3(.082, .043, .022), A3(.145, .098, .060), A3(.018, .014, .012)
mil = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1))
YO = np.array([.205, -.150, .078]); RY = .034; pres = lambda P, y: np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - np.array(y), axis=1)
def f_tete(P):   # tête massive, museau court et carré, joues pleines
    d = ell(P, (0, .03, .005), (.275, .32, .245)); d = smin(d, ell(P, (0, -.235, -.030), (.188, .205, .165)), .11)
    for c in (-1, 1): d = smin(d, ell(P, (c * .125, -.13, -.10), (.135, .19, .130)), .07); d = smin(d, ell(P, (c * .070, -.345, -.075), (.088, .085, .088)), .05)
    return smin(d, ell(P, (0, -.36, .0), (.080, .070, .055)), .05)
def t_tete(P): c = mil(P, ROU * 1.10, BRU, .42 + .5 * bruit(P, 4, 2)); c = mx(c, T1(GRI * 1.25, len(P)), .75 * lisse(-.02, -.14, P[:, 2])); c = mx(c, T1(NOI, len(P)), lisse(.115, .075, np.linalg.norm((P - V3(0, -.41, .008)) / A3(1.3, 1, 1), axis=1))); return mx(c, T1(BRU * .7, len(P)), .6 * lisse(.09, .045, pres(P, YO)))
class Queue:   # queue plate en raquette, écailleuse, qui suit un chemin
    def __init__(s, parent, mat, n=100, m=52):
        s.n, s.m = n, m; s.U, s.W = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing='ij'); U, W = s.U, s.W
        s.l = .205 * (np.clip(U * 4.2 + .36, 0, 1) ** .7) * np.sqrt(np.clip(1 - np.clip((U - .58) / .42, 0, 1) ** 2.5, 0, 1)) + .003; s.e = (.075 * np.exp(-U * 9) + .036 * (1 - .65 * U)) * np.sqrt(np.clip(1 - np.abs(W) ** 2.4, 0, 1))
        f = [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]; s.F = np.array(f + [tuple(n * m + q for q in x[::-1]) for x in f]); s.par, s.mat, s.o = parent, mat, None
    def pose(s, P, vrille=0., onde=0.):
        C = bezier(P, s.n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); A = np.cross(T, [0, 0, 1.]); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T); a = vrille * np.linspace(0, 1, s.n)[:, None]; A, B = A * np.cos(a) + B * np.sin(a), B * np.cos(a) - A * np.sin(a)
        V = np.concatenate([(C[:, None] + A[:, None] * (s.W * s.l)[..., None] + B[:, None] * (g * s.e + onde * np.sin(4 * s.U + 1) * s.W ** 2 + .010 * s.W ** 2)[..., None]).reshape(-1, 3) for g in (1, -1)])
        if s.o is None:
            R = np.c_[(s.W * s.l).ravel(), .85 * s.U.ravel(), s.e.ravel()]; R = np.concatenate([R, R * A3(1, 1, -1)]); k = np.clip(.5 + .5 * bruit(R, 7, 1), 0, 1); c = mx(T1((.020, .017, .016), len(V)), T1((.052, .044, .038), len(V)), k); c = mx(c, T1(BRU * .8, len(V)), .9 * lisse(.10, .02, R[:, 1])); s.o = maille_np('queue', V, s.F, s.mat, s.par); couleurs(s.o, c); repos(s.o, R)
        else: maj(s.o, V)
RB = ([0, .25, .6, .85, 1], [.125, .105, .070, .052, .050]); RC = ([0, .3, .65, .88, 1], [.235, .225, .150, .090, .075])
class Castor:
    """silhouette en poire, grosse tête carrée, petites oreilles, incisives orange, mains fines, pieds palmés, queue plate écailleuse"""
    def __init__(s, forme='assis', mouille=0.):
        s.forme = forme; s.mo = mouille; r = s.r = vide('castor'); r.rotation_mode = 'QUATERNION'; ec = 1 - .42 * mouille; s.M_CU = realiste(matiere_attr('cuir', .42 - .15 * mouille, Coat_Weight=.25 + .4 * mouille), 6, 30, 26, .30, .8, rug=.42 - .12 * mouille); s.M_DE = realiste(matiere_attr('incisive', .24, Coat_Weight=.7), 7, 26, 9, .22, .10); s.M_Q = realiste(matiere_attr('ecaille_q', .55, Specular_IOR_Level=.35, Coat_Weight=.10 + .10 * mouille, Coat_Roughness=.4), 6, 30, 46, .34, 1., rug=.58); [b_.inputs['Distance'].__setattr__('default_value', .026) for b_ in s.M_Q.node_tree.nodes if b_.type == 'BUMP']
        if mouille: s.MP = matiere_attr('poil_m', .30, Specular_IOR_Level=.55); poil_doux(s.MP)
        else: s.MP = None
        def t_corps(P): c = mil(P, ROU, BRU, .48 + .55 * bruit(P, 2.2, 1)); bas = lisse(.45, .1, P[:, 2]) * lisse(.25, -.2, P[:, 1]) if forme == 'assis' else lisse(-.10, -.32, P[:, 2]); return mx(c, T1(GRI, len(P)), .75 * bas) * ec
        if forme == 'assis':
            def f(P):
                d = ell(P, (0, .34, .44), (.47, .56, .45)); d = smin(d, ell(P, (0, .10, .80), (.37, .37, .42)), .22); d = smin(d, ell(P, (0, -.12, 1.05), (.27, .28, .25)), .16)
                for c in (-1, 1): d = smin(d, ell(P, (c * .30, .16, .26), (.20, .36, .25)), .12)
                return smin(d, ell(P, (0, .86, .14), (.17, .20, .12)), .12)
            B = ((-.75, -.6, -.1), (.75, 1.15, 1.5)); sens = lambda P: np.c_[.25 * np.sign(P[:, 0]) * np.abs(P[:, 0]), .55 + 0 * P[:, 0], -1. + 0 * P[:, 0]]
        else:
            def f(P): d = ell(P, (0, .40, .0), (.45, .58, .42)); d = smin(d, ell(P, (0, -.10, .02), (.38, .52, .37)), .2); d = smin(d, ell(P, (0, -.52, -.02), (.29, .34, .28)), .16); d = smin(d, ell(P, (0, -.80, .02), (.23, .25, .205)), .12); return smin(d, ell(P, (0, .96, -.13), (.16, .24, .115)), .14)
            B = ((-.6, -1.15, -.55), (.6, 1.3, .55)); sens = lambda P: np.c_[.10 * np.sign(P[:, 0]), np.ones(len(P)), -.45 + 0 * P[:, 0]]
        s.Vc, F = sculpte(f, *B, .034); lg = .115 if not mouille else .115 - .035 * mouille; s.C = Piece('corps', s.Vc, F, t_corps, 95000 if forme == 'assis' else 105000, lambda P: lg + .03 * bruit(P, 3, 7), sens, r, ray=.0044, meche=1.1 + .9 * mouille, sale=.4, couche=.75 + .15 * mouille, mat=s.MP)
        s.tete_(r, ec); s.Q = Queue(r, s.M_Q); s.PI = Tuyaux(r, s.M_CU, 16, 12); s.D = Tuyaux(r, s.M_CU, 12, 10); s.B, s.J = [], []; fo = lambda P: mil(P, BRU, ROU, .5 + bruit(P, 5)) * ec
        for c in (-1, 1):
            s.B.append((c, Piece('bras', membre(*s.bras0(c), RB), FM, fo, 12000, .060, (0, -.3, -1), r, ray=.0024, mat=s.MP)))
            if forme != 'assis': s.J.append((c, Piece('cuisse', membre((c * .24, .40, -.05), (c * .34, .10, -.25), (c * .31, .30, -.42), RC), FM, fo, 26000, .085, (0, .5, -1), r, ray=.0036, mat=s.MP)))
    def tete_(s, r, ec):
        M_DE = s.M_DE; T = s.T = vide('tete', r); s.Vt, F = sculpte(f_tete, (-.42, -.56, -.36), (.42, .46, .36), .0165); s.H = Piece('tete', s.Vt, F, lambda P: t_tete(P) * ec, 64000, lambda P: .075 * (1 - .64 * lisse(-.10, -.38, P[:, 1])) * (1 - .6 * lisse(.09, .04, pres(P, YO))) * (1 - .25 * s.mo), lambda P: (P - V3(0, -.55, .0)) + V3(0, .30, -.12), T, chauve=lambda P: (pres(P, YO) < RY * 1.25) | (np.linalg.norm((P - V3(0, -.425, .010)) / A3(1.35, 1, .95), axis=1) < .062), meche=.7 + .5 * s.mo, ray=.0032, mat=s.MP)
        def f_nez(P):   # truffe large, deux narines en virgule, sillon
            d = smin(ell(P, (0, 0, 0), (.088, .046, .050)), ell(P, (0, .0, -.040), (.046, .036, .036)), .03)
            for c in (-1, 1): d = np.maximum(d, -ell(P, (c * .050, -.030, .002), (.018, .030, .020)))
            return np.maximum(d, .004 - np.hypot(P[..., 0], .6 * (P[..., 1] + .050)) + .0 * P[..., 2]) if 0 else d
        V, F = sculpte(f_nez, (-.12, -.08, -.10), (.12, .08, .08), .0045); peau('nez', V, F, T1((.024, .018, .016), len(V)), T, realiste(matiere_attr('nez', *((.62,) if 'd_chambre' in sys.argv[2] else (.34,)), Coat_Weight=0. if 'd_chambre' in sys.argv[2] else .6), 12, 60, 130, .2, .22)).location = (0, -.418, .008)
        MI = m_iris('oeil_ca', (.032, .016, .008), (.010, .006, .004), pup=.6, blanc=(.02, .012, .01)); s.Y = [oeil(T, (c * YO[0], YO[1], YO[2]), RY, MI, c, 1.0, (.05 * ec, .027 * ec, .014 * ec), 420, .007) for c in (-1, 1)]; s.O = []
        for c in (-1, 1): e = vide('oreille', T); e.location = (c * .225, .12, .178); e.rotation_euler = (.2, 0, c * .7); V, F = sculpte(lambda P: np.maximum(ell(P, (0, 0, .02), (.062, .032, .070)), -ell(P, (0, -.030, .025), (.045, .029, .050))), (-.1, -.08, -.1), (.1, .08, .13), .008); Piece('oreille', V, F, lambda P: T1(BRU * .7 * ec, len(P)), 5000, .028, (0, .2, .8), e, ray=.0020); s.O.append(e)
        s.m = vide('machoire', T); s.m.location = (0, -.10, -.14); n, m = 26, 14; ft = np.array(f_tuyau(n, m)); u = np.repeat(np.linspace(0, 1, n), m); DE = lambda a, b: mx(T1(a, n * m), T1(b, n * m), u ** 2.2)
        for c in (-1, 1):   # incisives : longues, larges, émail orange, bord tranchant plus clair
            w = tuyau([(c * .0262, -.350, -.100), (c * .0262, -.392, -.150), (c * .0258, -.384, -.215)], ([0, .3, .85, 1], [.026, .0265, .0255, .020]), n, m, (1, .52)); peau('inc', w, ft, DE((.60, .20, .022), (.80, .46, .14)), T, M_DE)
            w = tuyau([(c * .0228, -.255, -.075), (c * .0228, -.290, -.035), (c * .0222, -.285, .020)], ([0, .3, .85, 1], [.0225, .0232, .022, .016]), n, m, (1, .52)); peau('inc_b', w, ft, DE((.62, .24, .04), (.80, .50, .18)), s.m, M_DE)
        V, F = sculpte(lambda P: ell(P, (0, -.16, -.05), (.092, .17, .055)), (-.12, -.36, -.13), (.12, .05, .03), .012); Piece('menton', V, F, lambda P: T1(GRI * ec, len(P)), 6000, .035, (0, 1, -.3), s.m, ray=.002, mat=s.MP); bosse('bouche', (.066, .10, .05), M_BOUCHE, T, (0, -.29, -.135)); rv = np.random.default_rng(5); M_V = matiere('moustache', (.05, .035, .025), .4)
        soies(T, [V3(c * (.085 + .04 * rv.random()), -.38 + .07 * rv.random(), -.04 - .07 * rv.random()) for c in (-1, 1) for _ in range(18)], [V3(c * 1., -.25 + .7 * rv.random(), -.45 + .6 * rv.random()) for c in (-1, 1) for _ in range(18)], .16 + .16 * rv.random(36), .0020, M_V, .35)
    def bras0(s, c): return ((c * .24, -.10, .82), (c * .33, -.30, .60), (c * .15, -.68, .80)) if s.forme == 'assis' else ((c * .19, -.52, -.10), (c * .25, -.44, -.30), (c * .20, -.60, -.46))
    def patte(s, m, d, haut, nb=5, l=.115, ec_=.30, creux=.045):   # main : cinq doigts fins et griffus depuis le poignet m, vers d
        L = []; d = d / np.linalg.norm(d); la = np.cross(d, haut); la /= np.linalg.norm(la) + 1e-9
        for j in range(nb):
            a = (j - 2) * ec_; p0 = m + la * (j - 2) * .020 + d * .01; di = d * math.cos(a) + la * math.sin(a); p1 = p0 + di * l * .62 + haut * .022; p2 = p1 + di * l * .52 - haut * creux; L.append(([tuple(p0), tuple(p1), tuple(p2)], ([0, .5, .80, 1], [.021, .018, .014, .004]), (1, 1)))
        return L
    def pied(s, a, d, haut, ouv=.24, l=.34):   # pied arrière palmé : talon a, direction d
        d = d / np.linalg.norm(d); la = np.cross(d, haut); la /= np.linalg.norm(la) + 1e-9; L = [([tuple(a - d * .10 + haut * .02), tuple(a + haut * .01), tuple(a + d * .10)], ([0, .4, 1], [.052, .072, .070]), (1, .62))]
        E_ = [(d * math.cos((j - 2) * ouv) + la * math.sin((j - 2) * ouv), a + d * .06 + la * (j - 2) * .030) for j in range(5)]
        for j, (e, p) in enumerate(E_): k = l * (1 - .09 * abs(j - 2)); L.append(([tuple(p), tuple(p + e * k * .5 + haut * .026), tuple(p + e * k)], ([0, .5, .85, 1], [.036, .030, .020, .005]), (1, 1)))
        for j in range(4): e = (E_[j][0] + E_[j + 1][0]) / 2; p = (E_[j][1] + E_[j + 1][1]) / 2; w = l * ouv * .52; L.append(([tuple(p), tuple(p + e * l * .42 + haut * .006), tuple(p + e * l * .80)], ([0, .5, .9, 1], [.030, .026 + w * .5, .030 + w, .030 + w * .6]), (1, .012 / (.03 + w))))
        return L
    def commun(s, t, V, tete, clig, machoire, regard_, oreilles=(0, 0), inc=(0, 0, 0)):
        s.C.pose(V); s.T.rotation_euler = tete; s.m.rotation_euler = (machoire, 0, 0)
        for i, e in enumerate(s.O): e.rotation_euler[0] = .2 + .25 * max(0, math.sin(2.1 * t + 2 * i)) ** 8; e.rotation_euler[2] = (-1, 1)[i] * .7 + oreilles[i]
        for O in s.Y: regard(O, regard_[0] * O[3], regard_[1], .84 * (1 - clig), .64 * (1 - clig))
    def coul_cu(s, V, u, k): return mx(T1(NOI * 1.7, len(V)), T1((.078, .056, .046), len(V)), np.clip(.5 + .5 * bruit(V, 12, 1), 0, 1))
    def assis(s, t, pos=(0, 0, 0), cap=0., penche=0., av=0., k=0., tete=(0, 0, 0), clig=0., mains=None, machoire=.10, regard_=(0, 0), oreilles=(0, 0), queue=0., souffle=1., doigts=None):   # k : va-et-vient de rongement ; mains : {-1 / 1 : (poignet, direction)}
        s.r.location = pos; s.r.rotation_quaternion = qz(cap) @ qx(penche); re = souffle * math.sin(2 * math.pi * t / 1.7); V = s.Vc.copy(); g = np.exp(-((V[:, 2] - .5) / .4) ** 2); V[:, 0] *= 1 + .012 * re * g; V[:, 1] += .008 * re * g * np.sign(V[:, 1]); w = lisse(.6, 1.2, V[:, 2]); V[:, 1] -= (.05 * av + .012 * k) * w; V[:, 2] -= .06 * max(0, av) * w * 0
        s.T.location = (0, -.335 - .06 * av - .016 * k, 1.145 - .010 * k + .006 * re); s.commun(t, V, (tete[0] + .045 * k, tete[1], tete[2]), clig, machoire, regard_, oreilles); L = []
        for c, p in s.B:
            m, d = (mains or {}).get(c, ((c * .15, -.68, .80 + .02 * k), (-c * .35, -1, .25))); m = V3(*m); sh = V3(c * .24, -.10 - .03 * av, .82); q = m - sh; co_ = (sh + m) / 2 + V3(c * .10, .02, -.12 - .10 * max(0, 1 - np.linalg.norm(q) / .7)); p.pose(membre(sh, co_, m, RB)); L += s.patte(m, V3(*d), V3(0, 0, 1.), **(doigts or {}))
        s.D.pose(L, s.coul_cu); L = []
        for c in (-1, 1): L.append(([(c * .29, .22, .13), (c * .30, .02, .10), (c * .31, -.12, .075)], ([0, .4, 1], [.09, .10, .075]), (1, .75))); L += s.pied(V3(c * .31, -.10, .055), V3(c * .18, -1, -.02), V3(0, 0, 1.))
        s.PI.pose(L, s.coul_cu); s.Q.pose([(0, .80, .13), (.02, 1.00, .085 + .02 * queue), (.05, 1.32, .050 + .16 * queue), (.10, 1.68, .040 + .34 * queue)])
    def monde(s, pos, cap, tang): s.r.location = pos; s.r.rotation_quaternion = qz(cap) @ qx(tang)
    def marche(s, t, pos, cap=0., pas=0., tete=(0, 0, 0), clig=0., sol_=None, tang=0., machoire=.08, h=.50, ampl=1., regard_=(0, 0), queue=0., mains=None, courbe=0.):   # dandinement du castor à terre ; pas : avancée des pattes (tours)
        rl = .05 * ampl * math.sin(2 * math.pi * pas); s.monde((pos[0], pos[1], pos[2] + h + .012 * ampl * math.sin(4 * math.pi * pas)), cap, tang); re = math.sin(2 * math.pi * t / 1.5); V = s.Vc.copy(); g = np.exp(-(V[:, 1] / .5) ** 2); V[:, 0] *= 1 + .012 * re * g; yy = V[:, 1]; dx = lambda y: .045 * ampl * np.sin(2 * math.pi * pas + 2.2 * y) + courbe * (y / 1.2) ** 2 * np.sign(-y); V[:, 0] += dx(yy); V[:, 2] += .55 * rl * V[:, 0]
        s.T.location = (float(dx(-1.0)), -1.00, .10); s.commun(t, V, tete, clig, machoire, regard_); L, K = [], []; R = np.array((qz(cap) @ qx(tang)).to_matrix()); Z = np.array(s.r.location); zl = lambda p: ((sol_ or (lambda x, y: pos[2]))(*(R @ p + Z)[:2]) - Z[2] - (R @ p)[2] + p[2])
        for i, (c, p) in enumerate(s.B):
            a, lv = foulee(pas + .5 * i, .17 * ampl, .10 * ampl); sh = V3(c * .19 + dx(-.5), -.52, -.10); q = V3(c * .21 + dx(-.5), -.60 + a, 0); q[2] = zl(q) + .045 + lv; d = V3(0, -1, -.12)
            if mains and c in mains: q, d = V3(*mains[c][0]), V3(*mains[c][1])
            co_ = (sh + q) / 2 + V3(c * .06, .13, .0); p.pose(membre(sh, co_, q, RB)); L += s.patte(q, d, V3(0, 0, 1.), creux=.035)
        for i, (c, p) in enumerate(s.J):
            a, lv = foulee(pas + .5 * (1 - i) + .08, .17 * ampl, .09 * ampl); q = V3(c * .31, .34 + a, 0); q[2] = zl(q) + .060 + lv; hi = V3(c * .24, .44, -.02); g_ = V3(c * .36, .16 + .5 * a, -.20 + .4 * lv); p.pose(membre(hi, g_, q + V3(0, .06, .04), RC)); K += s.pied(q, V3(c * .22, -1, -.55 * lv / .09 * .5), V3(0, 0, 1.))
        s.D.pose(L, s.coul_cu); s.PI.pose(K, s.coul_cu); b = V3(0, 1.10, -.17); f = V3(.10 * math.sin(2 * math.pi * pas - 1) * ampl, 1.92, 0); f[2] = zl(f) + .035 + .3 * queue; mi = (b + f) / 2; mi[2] = max(zl(mi) + .06, b[2] * .45 + f[2] * .55 - .03) + .12 * queue; s.Q.pose([tuple(b), tuple(b * .72 + mi * .28 + V3(0, 0, -.01)), tuple(mi), tuple(f)], .5 * rl)
    def nage(s, t, pos, cap=0., tang=0., tete=(0, 0, 0), clig=0., ph=None, force=1., batt=0., roul=0., ensemble=False, machoire=.06, arc=0., mains=None, regard_=(0, 0)):   # ph : battement des pieds ; batt : queue qui ondule de haut en bas ; arc : dos cambré (plongeon)
        ph = 1.1 * t if ph is None else ph; s.r.location = pos; s.r.rotation_quaternion = qz(cap) @ qx(tang) @ qy(roul); V = s.Vc.copy(); y = V[:, 1]
        def plie(P):   # flexion du corps dans le plan vertical
            P = P.copy(); k = arc * (P[:, 1] + .2); P[:, 2] -= .5 * k * (P[:, 1] + .2) * np.sign(1); return P
        V[:, 0] *= 1 - .05 * lisse(-.2, 1.1, y); V[:, 0] += .025 * force * np.sin(2 * math.pi * ph + 2 * y); V = plie(V); H_ = plie(np.array([[0, -1.0, .10]]))[0]; s.T.location = tuple(H_); s.commun(t, V, (tete[0] - arc * .8, tete[1], tete[2]), clig, machoire, regard_); L, K = [], []
        for i, (c, p) in enumerate(s.B):   # mains repliées sous le menton
            sh = V3(c * .19, -.52, -.10); q, d = V3(c * .10, -.70, -.24 + .008 * math.sin(3 * t + c)), V3(-c * .3, -.6, -.6)
            if mains and c in mains: q, d = V3(*mains[c][0]), V3(*mains[c][1])
            sh, q = plie(np.array([sh, q])); p.pose(membre(sh, (sh + q) / 2 + V3(c * .07, .12, -.05), q, RB)); L += s.patte(q, d, V3(0, 0, 1.), creux=.055, l=.09)
        for i, (c, p) in enumerate(s.J):
            f = (ph + (0 if ensemble else .5 * i)) % 1; po = E(f, (0, 0), (.42, 1), (1, 0)); q = V3(c * (.30 - .04 * po), .62 + .50 * po, -.40 + .16 * po * (1 if f < .42 else .4)); hi = V3(c * .22, .50, -.08); g_ = V3(c * .38, .28 + .22 * po, -.26); X = plie(np.array([hi, g_, q])); p.pose(membre(X[0], X[1], X[2], RC)); a_ = (-1.5 + 1.9 * po) if f < .42 else (.4 - 1.9 * (1 - po)); di = V3(c * .15, math.cos(a_) , math.sin(a_)); K += s.pied(X[2], di, V3(0, math.sin(a_), -math.cos(a_)) * -1., ouv=.30 if f < .42 else .13)
        s.D.pose(L, s.coul_cu); s.PI.pose(K, s.coul_cu); w = lambda u: batt * (u - 1.0) * math.sin(2 * math.pi * ph * (1 if ensemble else .5) - 2.4 * (u - 1.0)); s.Q.pose([tuple(x) for x in plie(np.array([(0, u, -.15 + .02 * (u - 1.05) + w(u)) for u in (1.08, 1.28, 1.60, 1.95)]))], .25 * math.sin(.8 * t))
