# Termites champignonnistes (Macrotermes) : ouvrière, soldat, reine, roi ; foule légère ; meule à champignon ; termitière ; girafe   (1 unité = 2 mm)
from arthro import *
from scipy.spatial import cKDTree
A_ = A3
TE, TF, CR, IN = A3(.42, .165, .045), A3(.23, .070, .020), A3(.74, .60, .42), A3(.26, .15, .085); TR1, TR2 = A3(.105, .042, .021), A3(.24, .105, .055)
M_CU = carapace('peau_t', .30, .38, .20, .16, 5, 34, 80, Subsurface_Weight=.55, Subsurface_Radius=(.16, .09, .05), Subsurface_Scale=.6); M_DU = matiere('duv', (.70, .52, .32), .4)
M_TB = realiste(matiere_attr('terre', .92), 4, 20, 34, .35, 1.); M_NO = matiere('nodule', (.90, .87, .80), .5, Subsurface_Weight=.5, Subsurface_Radius=(.05, .04, .03)); M_OE = matiere('oeuf', (.86, .78, .62), .22, Subsurface_Weight=.7, Subsurface_Radius=(.10, .08, .05), Coat_Weight=.4)
G0 = {}
def corps_t(sol_, pas=.0165):
    k = 1.55 if sol_ else 1.
    def f(P):
        d = ell(P, (0, -.80 - .20 * sol_, .03), (.225 * k ** .75, .235 * k, .185 * k ** .6)); d = smin(d, ell(P, (0, -1.0 - .33 * sol_, -.02), (.085 * k, .06 * k, .06)), .05); t = ell(P, (0, -.50, .05), (.175, .105, .105)); t = smin(t, ell(P, (0, -.33, .02), (.165, .13, .125)), .04); t = smin(t, ell(P, (0, -.16, .02), (.18, .13, .135)), .04); return smin(smin(d, t, .035), ell(P, (0, .36, .0), (.32, .58, .285)), .05)
    V, F = sculpte(f, (-.5, -1.6, -.42), (.5, 1.1, .42), pas); N = normales(V, F); x, y, z = V.T; n = len(V); g = lisse(-.05, .02, y); q = (y + .02) / .108; u = np.mod(q, 1); V = V + N * (g * (.014 * np.sin(np.pi * u) ** .5 - .008))[:, None]; te = TF if sol_ else TE
    c = mx(T1(CR, n), T1(CR * A3(.92, .86, .74), n), .5 + .5 * bruit(V, 4, 1)); c = mx(c, T1(IN, n), .62 * lisse(.0, .45, bruit(V * A3(1, .6, 1), 3.0, 4) + .25) * lisse(.10, .32, y) * lisse(.92, .7, y)); c = mx(c, T1((.60, .36, .17), n), .55 * g * lisse(.05, .22, z) * lisse(.30, .5, u)); c = mx(c, T1((.56, .33, .15), n), .75 * lisse(-.02, -.12, y) * lisse(-.05, .06, z)); c = mx(c, T1(te, n), lisse(-.575, -.61, y))
    yt = -.80 - .20 * sol_; su = np.abs(np.abs(x) - .5 * np.clip(yt + .02 - y, 0, 1)); c = mx(c, T1(te * 2.1, n), .55 * lisse(.016, .004, su) * lisse(.10, .16, z) * (y < -.60)); c = mx(c, T1((.62, .42, .22), n), .6 * lisse(-.96 - .33 * sol_, -1.02 - .33 * sol_, y)); return V, F, N, c   # suture pâle en Y, bord de la bouche clair
class Termite:
    """tête ronde ambrée, aveugle, antennes en chapelet, abdomen pâle et translucide ; soldat : grosse tête et longues mandibules ; charge : 'boule', 'oeuf', 'pate'"""
    def __init__(s, k=1., soldat=0, charge=None, pas=.0165, fin=1):
        cle = (soldat, pas)
        if cle not in G0: G0[cle] = corps_t(soldat, pas)
        V, F, N, c = G0[cle]; r = s.r = vide('termite'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k, s.sd = k, soldat; s.V0 = V; s.B = peau('corps', V, F, c, r, M_CU); s.t = vide('tete', r); s.M = []; s.g = rq_.random() * 9; na, nb = (18, 9) if fin else (8, 5)
        for c_ in (-1, 1):
            e = vide('mand', s.t); e.location = (c_ * (.13 if soldat else .085), -1.0 - .34 * soldat, -.03); P = [(0, .05, 0), (c_ * .07, -.20, .01), (c_ * .04, -.40, .02), (-c_ * .07, -.56, .02)] if soldat else [(0, .05, 0), (c_ * .04, -.05, 0), (c_ * .015, -.11, 0), (-c_ * .03, -.145, 0)]; w = tuyau(P, ([0, .3, .75, 1], [.075, .055, .034, .008]) if soldat else ([0, .4, .8, 1], [.050, .048, .036, .012]), na, nb, (.7, 1)); peau('mand', w, np.array(f_tuyau(na, nb)), T1((.05, .018, .010), len(w)), e, M_CU); s.M.append((e, c_))
        if fin:
            g = np.random.default_rng(4); k_ = g.choice(len(V), 330); soies(r, V[k_], N[k_] + np.array([0, .8, 0]), .035 + .055 * g.random(330), .0018, M_DU, .1)
        s.T = Tuyaux(r, M_CU, *((14, 9) if fin else (6, 5))); s.A = Tuyaux(s.t, M_CU, *((76, 8) if fin else (12, 4))); s.fin = fin; s.ch = None
        if charge:
            if charge == 'oeuf': o = bosse('oeuf', (.085, .19, .085), M_OE, s.t, (0, -1.15, -.06), (0, 0, 1.25))
            else: V, F = sculpte(lambda P: ell(P, (0, 0, 0), (.165, .15, .145)) - .02 * bruit(P.reshape(-1, 3), 8, 2).reshape(P.shape[:-1]) - .008 * bruit(P.reshape(-1, 3), 24, 5).reshape(P.shape[:-1]), (-.22,) * 3, (.22,) * 3, .014 if fin else .05); o = peau('boulette', V, F, T1((.20, .060, .026) if charge == 'boule' else (.42, .30, .18), len(V)) * (1 + .2 * bruit(V, 9, 1))[:, None], s.t, M_TB); o.location = (0, -1.155, -.05)
            s.ch = o
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., tete=(0, 0), sol_=None, mand=.3, ant=1., resp=0.):
        s.r.rotation_quaternion = q; s.r.location = pos; piv = V3(0, -.58, .03); R = np.array((qz(tete[1]) @ qx(tete[0])).to_matrix()); V = s.V0.copy(); k = lisse(-.57, -.60, V[:, 1])[:, None]; V = V + ((V - piv) @ R.T + piv - V) * k; V[:, 0] += .02 * np.sin(2 * math.pi * pas + 2 * V[:, 1]) * lisse(0, .8, V[:, 1]); V[:, [0, 2]] *= (1 + .025 * resp * math.sin(2 * math.pi * .9 * t + s.g) * lisse(-.05, .3, V[:, 1]))[:, None]; maj(s.B, V); s.t.matrix_local = Matrix.Translation(Vector(piv)) @ Matrix(R.tolist()).to_4x4() @ Matrix.Translation(-Vector(piv)); L = []; Rq = np.array(q.to_matrix())
        for e, c in s.M: e.rotation_euler = (0, 0, c * (-.35 * mand - .05 * math.sin(3 * t + s.g)))
        for i, (y0, yp, xp) in enumerate(((-.48, -.86, .46), (-.32, -.18, .60), (-.14, .56, .54))):
            for c in (-1, 1):
                a, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), .17, .10); h = V3(c * .11, y0, -.05); p = V3(c * xp, yp + a, -.42); w = Rq @ (p * s.k) + np.array(pos); p[2] = ((sol_(w[0], w[1]) - pos[2]) / s.k if sol_ else -.42) + .015 + lv; g = genou(h, p, c, .15, .05, .45); ch = g * .25 + p * .75 + V3(0, 0, .04); L += segs([h, h + V3(c * .05, 0, -.05), g, ch, p + V3(c * .05, .08 * (i - .8), 0)], (.060, .058, .032, .017))
        s.T.pose(L, lambda V, u, k_: mx(T1((.62, .40, .20), len(V)), T1((.45, .24, .10), len(V)), .5 + .5 * bruit(V, 5, 1))); A = []; ub = np.linspace(0, 1, 90 if s.fin else 12); rb = .0125 + .0085 * np.abs(np.sin(ub * np.pi * 17)) ** .7 - .003 * ub if s.fin else .017 - .004 * ub; yb = -.90 - .24 * s.sd
        for c in (-1, 1): b = 2.3 * t + c * 1.4 + s.g; A.append(([(c * .15, yb, .06), (c * (.30 + .05 * ant * math.sin(b)), yb - .25, .20 + .05 * ant * math.sin(1.3 * b)), (c * (.46 + .09 * ant * math.sin(b + .6)), yb - .52, .12 + .10 * ant * math.sin(1.3 * b + .8)), (c * (.54 + .12 * ant * math.sin(b + 1.1)), yb - .78, -.05 + .12 * ant * math.sin(1.3 * b + 1.5))], (list(ub), list(rb)), (1, 1)))
        s.A.pose(A, lambda V, u, k_: mx(T1((.50, .24, .08), len(V)), T1((.76, .52, .27), len(V)), .5 * np.abs(np.sin(u * np.pi * 17)) + .3))
rq_ = np.random.default_rng(21)
def descend(o): L = [o]; [L.extend(descend(e)) for e in o.children]; return L
def cuire(faire, n=8):   # foule : un cycle de marche figé en n maillages légers ; faire(phase) pose le modèle et le rend
    ME = []
    for i in range(n):
        T = faire(i / n); bpy.context.view_layer.update(); VV, FF, CC, d = [], [], [], 0; Mi = T.r.matrix_world.inverted()
        for o in descend(T.r):
            if o.type != 'MESH': continue
            m = o.data; m.calc_loop_triangles(); V = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', V); M = np.array(Mi @ o.matrix_world); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; f = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('vertices', f); a = m.color_attributes.get('teinte'); c = np.empty(len(V) * 4, np.float32); (a.data.foreach_get('color', c) if a else None); c = c.reshape(-1, 4)[:, :3] if a else T1((.86, .78, .62), len(V)); VV.append(V); FF.append(f.reshape(-1, 3) + d); CC.append(c); d += len(V)
        ME.append(maille_c('foule', np.concatenate(VV), np.concatenate(FF), np.concatenate(CC), M_CU))
    for o in descend(T.r): bpy.data.objects.remove(o)
    return ME
def espece_foule(charge=None, soldat=0, n=8):
    T = Termite(1., soldat, charge, .042, 0)
    def faire(ph): T.pose(ph * 1.3, pas=ph, tete=(.05 * math.sin(6.28 * ph), .08 * math.sin(6.28 * ph + 1)), mand=.4); return T
    return cuire(faire, n)
class Foule:   # marcheurs légers : ch = liste de (chemin(s) -> (pos, avant, normale), départ, vitesse, taille, maillages, phase)
    def __init__(s, L):
        s.L = []
        for ch, d, v, k, ME, ph in L: o = bpy.data.objects.new('marcheur', ME[0]); col.objects.link(o); o.rotation_mode = 'QUATERNION'; o.scale = (k,) * 3; s.L.append((o, ch, d, v, k, ME, ph))
    def pose(s, t):
        for o, ch, d, v, k, ME, ph in s.L:
            p, a, n = ch(d + v * t); a, n = V3(*a), V3(*n); n = n / np.linalg.norm(n); a = a - n * (a @ n); a = a / np.linalg.norm(a) * (1 if v >= 0 else -1); x = np.cross(-a, n); M = Matrix(np.stack([x, -a, n], 1).tolist()); o.location = tuple(V3(*p) + n * .43 * k); o.rotation_quaternion = M.to_quaternion(); q = (abs(v) * t / (.548 * k) + ph) % 1; o.data = ME[int(q * len(ME)) % len(ME)]
class Reine:   # abdomen énorme et pâle, plaques brunes écartées, vagues lentes ; avant = -Y
    def __init__(s, L=34., R=5.2):
        s.L, s.R = L, R; r = s.r = vide('reine'); ns, na = 420, 120; u, a = np.meshgrid(np.linspace(0, 1, ns), np.linspace(0, 2 * np.pi, na, endpoint=False), indexing='ij'); s.u, s.a = u.ravel(), a.ravel(); s.pr = np.interp(s.u, np.linspace(0, 1, 11), [.10, .52, .80, .94, 1, 1, .98, .93, .82, .56, .10]) * np.sqrt(np.clip(1 - np.clip((s.u - .93) / .07, 0, 1) ** 2, .0, 1)) * np.sqrt(np.clip(np.clip(s.u / .035, 0, 1), .02, 1)); V = s.forme(0); n = len(V); z = np.cos(s.a)
        c = mx(T1((.80, .66, .46), n), T1((.70, .50, .31), n), .5 + .5 * bruit(V, .35, 1)); W = V * A3(1, .55, 1); vn = np.abs(bruit(W, .9, 3)) ; c = mx(c, T1((.92, .84, .68), n), .55 * lisse(.12, .02, vn)); vn2 = np.abs(bruit(W, 1.9, 8)); c = mx(c, T1((.56, .34, .19), n), .30 * lisse(.10, .02, vn2))   # trachées et graisse visibles sous la peau tendue
        s.seg = 9; q = s.u * s.seg + .35; pl = np.exp(-(((q % 1) - .5) / .085) ** 4) * lisse(.55, .72, z + .04 * bruit(V, 1.2, 2)); c = mx(c, T1((.17, .060, .022), n), .95 * pl); pv = np.exp(-(((q % 1) - .5) / .06) ** 4) * lisse(-.62, -.78, z); c = mx(c, T1((.30, .13, .05), n), .8 * pv); st = np.exp(-((((q + .5) % 1) - .5) / .03) ** 2 - ((z - .05) / .05) ** 2); c = mx(c, T1((.25, .10, .04), n), st)
        s.pl = pl; M = realiste(matiere_attr('peau_r', .34, Coat_Weight=.35, Coat_Roughness=.2, Subsurface_Weight=.55, Subsurface_Radius=(.8, .45, .25), Subsurface_Scale=.8), .8, 5, 14, .18, .5); s.B = peau('reine', V, anneaux(ns, na), c, r, M); s.T = Termite(2.6, 0, None, .0165); s.T.r.parent = r
    def forme(s, t):
        o = .030 * np.sin(2 * np.pi * (s.u * 2.6 - .42 * t)) + .018 * np.sin(2 * np.pi * (s.u * 5.1 - .55 * t) + 1); pli = .020 * np.cos(2 * np.pi * (s.u * 9 + .35)); r = s.R * s.pr * (1 + o * lisse(0, .15, s.u) + pli + (.018 * s.pl if hasattr(s, 'pl') else 0)); y = s.L * s.u + .22 * np.cos(2 * np.pi * (s.u * 2.6 - .42 * t)) * lisse(0, .2, s.u); x = r * np.sin(s.a) * 1.12 + .55 * np.sin(1.1 * np.pi * s.u + .22 * t) * s.u; z = r * np.cos(s.a) * .93; z = np.where(z < -.72 * s.R, -.72 * s.R + .25 * (z + .72 * s.R), z); return np.c_[x, y, z + .72 * s.R]
    def pose(s, t): maj(s.B, s.forme(t)); s.T.pose(t, qx(-.05), (0, -.1, 1.05), 0., (.10 + .06 * math.sin(1.7 * t), .10 * math.sin(.9 * t)), None, .4 + .3 * math.sin(3 * t))
# ---------------------------------------------------------------- décors
def boules(n=7):   # boulettes de terre maçonnée
    BO = []
    for i in range(n): W, FF = sphere_q(18, 24); W = W * A3(1.15, 1, .85) * (1 + .22 * bruit(W, 1.7, i) + .08 * bruit(W, 5, i))[:, None]; BO.append(maille_c('boul', W, FF, mx(T1(TR1 * (.8 + .1 * i), len(W)), T1(TR2 * (.8 + .07 * i), len(W)), .5 + .5 * bruit(W, 2, i)), M_TB))
    return BO
def tord(V, e=1.): W = V * e; return V + np.stack([bruit(W, .9, 11) + .4 * bruit(W, 2.3, 4), bruit(W, 1.0, 17) + .4 * bruit(W, 2.1, 9), bruit(W, .8, 23) + .4 * bruit(W, 2.6, 2)], 1) * .55 / e   # casse la régularité des motifs
def terre_c(V, e=1.): V = tord(V, e); n = len(V); c = mx(T1(TR1, n), T1(TR2, n), np.clip(.5 + .45 * bruit(V, 2.5 * e, 1) + .25 * bruit(V, 9 * e, 4), 0, 1)); return mx(c, T1(TR1 * .55, n), .6 * lisse(.25, .7, bruit(V, .9 * e, 8)))
def meule(p, R, rq, nb=420, pas=.045, mat=[None]):   # meule à champignon : lames plissées comme un cerveau, nodules blancs ; renvoie les nodules (monde)
    mat[0] = mat[0] or realiste(matiere_attr('meule', .9, Subsurface_Weight=.25, Subsurface_Radius=(.12, .07, .04)), 5, 26, 44, .3, 1.); g = rq.random(3) * 6; a_ = lambda P: np.sin(3.1 * P[..., 0] + 1.3 * np.sin(2.2 * P[..., 1] + g[0])) * np.cos(3.3 * P[..., 1] + 1.1 * np.sin(2.6 * P[..., 2] + g[1])) + np.sin(3.0 * P[..., 2] + 1.2 * np.sin(2.4 * P[..., 0] + g[2])); sm = lambda a, b, k: -smin(-a, -b, k)
    bo = lambda P: P * (1 + .13 * np.sin(P[..., :1] * 2.1 / R + g[0]) * np.cos(P[..., 1:2] * 2.6 / R + g[1]) + .10 * np.sin(P[..., 2:] * 3.1 / R + P[..., :1] * 1.7 / R + g[2]))
    V, F = sculpte(lambda P: sm(ell(bo(P), (0, 0, .42 * R), (R, R, R * .84)), (np.abs(a_(P * 1.5 / 1.35 * 1.35 / max(R / 1.35, 1) ** .35)) - .60) * .16, .07), (-R * 1.15, -R * 1.15, -R * .6), (R * 1.15, R * 1.15, R * 1.5), pas); N = normales(V, F); V = V + N * (.016 * bruit(V, 9, 1) + .010 * bruit(V, 21, 3))[:, None]; n = len(V); c = mx(T1((.20, .125, .070), n), T1((.42, .30, .185), n), .5 + .5 * bruit(V, 3, 1)); c = mx(c, T1((.52, .42, .29), n), .5 * lisse(.2, .8, bruit(V, 13, 2))); V = V + V3(*p); peau('meule', V, F, c, None, mat[0]); k = rq.choice(n, nb); r = .018 + .036 * rq.random(nb); P = V[k] + N[k] * (r * .7)[:, None]
    for q, r_ in zip(P, r): o = bosse_l(M_NO); o.location = tuple(q); o.scale = (r_, r_, r_ * (.9 + .3 * rq.random()))
    return P, N[k], r
SP_ = {}
def bosse_l(mat):   # petite sphère partagée
    if mat.name not in SP_: W, FF = sphere_q(14, 20); m = bpy.data.meshes.new('pt'); m.from_pydata(W.tolist(), [], FF.tolist()); m.polygons.foreach_set('use_smooth', [True] * len(m.polygons)); m.materials.append(mat); SP_[mat.name] = m
    o = bpy.data.objects.new('pt', SP_[mat.name]); col.objects.link(o); return o
def tour(M, pas=.062, H=1.):   # termitière cathédrale, 5,2 unités de haut
    def f(P):
        w = P + np.stack([.16 * np.sin(1.5 * P[..., 2] + 1), .13 * np.sin(1.2 * P[..., 2]), 0 * P[..., 2]], -1); z = w[..., 2]; r = np.hypot(w[..., 0], w[..., 1]); a = np.arctan2(w[..., 1], w[..., 0]); d = (r - (1.55 * np.exp(-np.clip(z, 0, 9) / 1.05) + .62 * np.clip(1 - z / 5.4, 0, 1) ** .55) * (1 + .13 * np.cos(5 * a + .8 * z) + .07 * np.cos(9 * a - 1.3 * z))) * .75
        for x, y, h, r_ in ((.75, -.35, 2.9, .34), (-.70, .15, 3.5, .36), (.15, -.70, 2.2, .30), (-.95, -.55, 1.5, .28), (1.25, .25, 1.6, .28), (.35, .55, 3.9, .34)): q = np.hypot(P[..., 0] - x * (1 - .06 * P[..., 2]), P[..., 1] - y * (1 - .06 * P[..., 2])); d = smin(d, np.maximum(q - r_ * np.clip(1.25 - .75 * P[..., 2] / h, .05, 2), P[..., 2] - h) * .8, .22)
        return np.maximum(d, P[..., 2] - 5.2)
    V, F = sculpte(f, (-2.9, -2.9, -.3), (2.9, 2.9, 5.5), pas); N = normales(V, F); V = V + N * (.05 * bruit(V, 2.2, 1) + .035 * bruit(V, 6, 4) + .02 * bruit(V, 14, 2) + .012 * bruit(V, 31, 6))[:, None]; n = len(V); return peau('tour', V, F, mx(mx(T1((.24, .085, .035), n), T1((.42, .18, .078), n), .5 + .5 * bruit(V, 1.4, 1)), T1((.13, .05, .025), n), .6 * lisse(.2, .6, bruit(V * A3(1, 1, .3), 2.4, 8))), None, M)
class Girafe:   # 5 m de haut ; avant = -Y ; cou, oreilles et queue bougent
    def __init__(s, M):
        def cap(P, a, b, r0, r1): a, b = V3(*a), V3(*b); d = b - a; h = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - h[..., None] * d, axis=-1) - (r0 + (r1 - r0) * h)
        def f(P):
            d = ell(P, (0, .05, 2.42), (.42, .92, .52)); d = smin(d, ell(P, (0, -.62, 2.62), (.36, .46, .60)), .25); d = smin(d, cap(P, (0, -.80, 2.85), (0, -1.55, 4.55), .30, .125), .22); d = smin(d, cap(P, (0, -1.50, 4.62), (0, -1.98, 4.50), .135, .075), .09); d = smin(d, ell(P, (0, -2.03, 4.47), (.085, .10, .075)), .05)
            for c in (-1, 1):
                d = smin(d, cap(P, (c * .055, -1.50, 4.70), (c * .065, -1.44, 4.90), .028, .034), .03); d = smin(d, cap(P, (c * .13, -1.44, 4.68), (c * .30, -1.38, 4.74), .055, .018), .04)
                for y0, y1, y2, zk in ((-.62, -.66, -.64, 1.22), (.66, .74, .70, 1.28)): d = smin(d, cap(P, (c * .20, y0, 2.35), (c * .19, y1, zk), .19, .080), .12); d = smin(d, cap(P, (c * .19, y1, zk), (c * .18, y2, .14), .080, .052), .04); d = smin(d, cap(P, (c * .18, y2, .14), (c * .18, y2 - .05, .02), .062, .085), .03)
            return smin(d, cap(P, (0, .95, 2.65), (0, 1.12, 1.75), .040, .022), .05)
        V, F = sculpte(f, (-.6, -2.3, -.1), (.6, 1.3, 5.05), .030); n = len(V); g = np.random.default_rng(3); w = V + .05 * np.stack([bruit(V, 4, 1), bruit(V, 4, 5), bruit(V, 4, 9)], 1); Q = V[g.choice(n, 260)]; k = []
        for q in Q:   # taches écartées
            if all(np.linalg.norm(q - z) > (.24 if q[2] > 1.4 else .15) for z in k): k.append(q)
        D, _ = cKDTree(np.array(k)).query(w, 2); e = lisse(.018, .050, D[:, 1] - D[:, 0]); e = e * lisse(.55, 1.25, V[:, 2]) * (1 - .8 * lisse(-1.60, -1.80, V[:, 1])); c = mx(T1((.66, .48, .28), n), mx(T1((.24, .095, .030), n), T1((.34, .15, .05), n), .5 + .5 * bruit(V, 3, 2)), e); c = mx(c, T1((.035, .022, .016), n), np.maximum.reduce([lisse(.16, .08, V[:, 2]), lisse(4.83, 4.87, V[:, 2]), lisse(1.10, 1.04, V[:, 1]) * 0, (V[:, 1] > .93) * lisse(2.15, 1.95, V[:, 2])])); 
        for c_ in (-1, 1): c = mx(c, T1((.01, .007, .005), n), lisse(.045, .035, np.linalg.norm(V - V3(c_ * .115, -1.60, 4.62), axis=1)))
        s.r = vide('girafe'); s.r.rotation_mode = 'QUATERNION'; s.V0 = V; s.B = peau('girafe', V, F, c, s.r, M)
    def pose(s, t, pos=(0, 0, 0), cap=0.):
        s.r.location = pos; s.r.rotation_quaternion = qz(cap); V = s.V0.copy(); k = lisse(2.7, 4.6, V[:, 2]) * (V[:, 1] < -.5); a = .10 * math.sin(.9 * t); b = .07 * math.sin(.63 * t + 1); V[:, 1] += -k * a * 1.4; V[:, 2] -= k * abs(a) * .3; V[:, 0] += k * b * 1.2; h = lisse(-1.60, -1.95, s.V0[:, 1]); V[:, 2] += .10 * h * math.sin(1.3 * t + .5); q = lisse(2.55, 1.8, V[:, 2]) * (s.V0[:, 1] > .92); V[:, 0] += .30 * q * math.sin(2.4 * t); maj(s.B, V)
