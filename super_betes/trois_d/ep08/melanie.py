# Mélanie la fausse teigne de la cire (Galleria mellonella), près d'une ruche la nuit : python melanie.py sortie/ plan mode images   (1 unité = 4,5 mm)
from peaux import *
studio.BR = (.012, .022, .050); CIRE = PLAN == 'cire'; VOL = PLAN == 'vol'
if CIRE: studio.BR = (.10, .050, .012)
PLANS = dict(
 pose=dict(cl='moyen', p=(-5.4, -6.2, 2.9), c=(.02, .05, .40), f=82, d=.055, fl=(-.3, -.7, .5), s=3),
 gros=dict(cl='gros', p=(-3.8, -5.4, 1.65), c=(-.02, -1.02, .44), f=118, d=.050, fl=(-.1, -1.2, .45), s=4),
 vol=dict(cl='moyen', p=(-5.0, -6.6, 5.6), c=(0, -.05, 3.4), f=52, d=.045, fl=(0, -.7, 3.5), s=5),
 cire=dict(cl='gros', p=(-3.6, -5.6, 5.0), c=(0, .1, .0), f=66, d=.050, fl=(-.1, -.5, .2), s=6))
PC = PLANS[PLAN]; ETAT["cl"] = PC["cl"]; BE, GRI, BRU, OCR = A3(.36, .30, .235), A3(.200, .165, .140), A3(.070, .046, .032), A3(.42, .29, .165); rq = np.random.default_rng(9)
class Teigne:
    """petit papillon gris-beige, ailes en toit au bord arrière échancré, palpes pointés, antennes en fil ; avant = -Y"""
    N, M = 56, 26
    def __init__(s):
        r = s.r = vide('teigne'); r.rotation_mode = 'QUATERNION'
        f = lambda P: smin(smin(ell(P, (0, -.82, .43), (.27, .40, .27)), ell(P, (0, -1.28, .39), (.165, .165, .155)), .08), ell(P, (0, .30, .30), (.23, 1.05, .20)), .15); V, F = sculpte(f, (-.4, -1.6, 0), (.4, 1.5, .85), .024); s.V0 = V
        def tc(P): c = LI(P, BE * 1.5, GRI * 1.5, .4 + .6 * bruit(P, 7, 1)); c = mx(c, T1(OCR * 1.5, len(P)), .6 * lisse(-1.05, -1.2, P[:, 1])); return mx(c, T1(BRU, len(P)), .55 * lisse(.3, .6, bruit(P, 11, 5)) * (P[:, 1] > -1.1))
        s.C = Piece('corps', V, F, tc, 60000, lambda P: .075 + .05 * lisse(-1.1, -.7, P[:, 1]), (0, 1, -.1), r, chauve=lambda P: np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - A3(.135, -1.335, .405), axis=1) < .082, ray=.0060, meche=.6, couche=.9)
        n, m = s.N, s.M; g = grille(n, m); s.S, s.W = [q.ravel() for q in np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij')]; t3 = lambda q: np.r_[q[:, [0, 1, 2]], q[:, [0, 2, 3]]]; F = np.r_[t3(g), t3(g[:, ::-1]) + n * m]; V = s.ailes(0, 0); K = cKDTree(V); sw = np.c_[np.tile(s.S, 2), np.tile(s.W, 2)]
        def te(P, t, u, W):
            q = sw[K.query(P)[1]]; S, w = q.T; X = np.c_[S * 5, w * 9, np.sign(P[:, 0])]; c = LI(P, BE, GRI, .5 + .8 * bruit(X, 1.1, 2)); c = mx(c, T1(OCR, len(P)), .75 * lisse(.34, .10, w)); tr = lisse(.25, .7, np.sin(S * 38 + 3 * bruit(X, .7, 4))) * lisse(.05, .5, bruit(X, 1.7, 7) + .3); c = mx(c, T1(BRU, len(P)), .75 * tr * (.5 + .5 * lisse(.4, .1, w))); c = mx(c, T1(BRU * .7, len(P)), .8 * lisse(.2, .5, bruit(X * A3(1.4, .8, 1), 1.9, 11)) * lisse(.30, .16, w)); c = mx(c, T1((.30, .25, .23), len(P)), .55 * lisse(.72, .84, S)); c = mx(c, T1(BRU, len(P)), .7 * lisse(.955, .975, S) * lisse(-.2, .4, np.sin(w * 44))); return c * (.80 + .35 * lisse(.0, .9, t))[:, None]
        s.A = Plumage('ailes', V, F, M_EC, te, 21000, .100, .30, (lambda P: np.tile(V3(0, 1, -.03), (len(P), 1))) if not VOL else (lambda P: np.c_[np.sign(P[:, 0]), .45 * np.ones(len(P)), 0 * P[:, 0]]), r, courbe=.3, leve=.03, dessous=tuple(GRI * .8))
        U, A = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 40), indexing='ij'); s.u, s.a = U.ravel(), A.ravel(); X = np.c_[s.u, s.a, 0 * s.u]; s.P = [peau('aile2', X + c, grille(26, 40), mx(LI(X, (.50, .43, .34), (.36, .29, .22), .4 + .6 * s.u), T1(BRU * 1.6, len(X)), .5 * lisse(.93, .97, s.u) + .35 * lisse(.86, .97, np.cos(s.a * 2 * np.pi * 7))), r, M_A2) for c in (-1, 1)] if VOL else []
        MO = matiere('oeil_t', (.030, .016, .010), .12, Coat_Weight=1.); grain(MO, 85, .5); [bosse('oeil', (.078,) * 3, MO, r, (c * .130, -1.335, .405)) for c in (-1, 1)]; s.L, s.An = Tuyaux(r, M_PT, 14, 10), Tuyaux(r, M_PT, 60, 8)
    def ailes(s, vol, b):
        S, w = s.S, s.W; V = []
        for c in (-1, 1):
            if not vol: y0, y1 = -1.03 + .20 * w, 1.60 + .26 * w - .24 * np.sin(np.pi * w) ** 1.3; y = y0 + (y1 - y0) * S; W_ = .16 + .46 * lisse(0, .40, S) + .05 * S; zt = .50 + .235 * lisse(0, .16, S) - .13 * S + .05 * lisse(.8, 1, S); zb = .10; X = np.c_[c * (.012 + W_ * np.sin(w * np.pi / 2 * .94)), y, zb + (zt - zb) * np.cos(w * np.pi / 2 * .97) ** .85 + .012 * bruit(np.c_[S * 3, w * 2, 0 * w + c], 2, 3)]
            else: d = S * (2.25 + .18 * w - .16 * np.sin(np.pi * w)); lead = -.98 - .42 * np.sin(np.pi * .62 * S); ch = .30 + .82 * lisse(0, .75, S); an = b * (.75 + .35 * S); X = np.c_[c * (.17 + d * np.cos(an)), lead + ch * (1 - w) + .10 * S, .58 + d * np.sin(an) + .10 * np.sin(np.pi * w) * S - .10 * (1 - w) * b * S]
            V.append(X)
        return np.concatenate(V)
    def pose(s, t, pos=(0, 0, 0), q=qz(0), b=0.):
        s.r.location = pos; s.r.rotation_quaternion = q; V = s.V0.copy(); V[:, 2] += .006 * math.sin(3 * t) * lisse(-.2, .6, V[:, 1]); s.C.pose(V); s.A.pose(s.ailes(VOL, b)); w = lambda i, f=1.: math.sin(f * 2.3 * t + 1.7 * i)
        for c, o in zip((-1, 1), s.P): u, a = s.u, s.a; an = b * .9 + .05; d = u * (1.55 - .30 * np.abs(a - .35)); f = .15 + 1.25 * a; maj(o, np.c_[c * (.16 + d * np.cos(f - .15) * math.cos(an)), -.62 + d * np.sin(f) * 1.05 + .25 * a, .50 + d * np.cos(f) * math.sin(an) + .03 * np.sin(9 * a) * u])
        L = []
        for c in (-1, 1):
            for i, (y, fx, fy) in enumerate(((-1.06, .46, -1.62), (-.84, .74, -.92), (-.60, .70, -.10))):
                h = V3(c * .13, y, .26); p = V3(c * fx, fy, .012) if not VOL else V3(c * .30, y + .55 + .1 * i, -.06 + .04 * w(i)); g_ = h * .45 + p * .55 + V3(c * .10, 0, .20 if not VOL else -.12); k = g_ * .30 + p * .70 + V3(c * .03, 0, .02); L += segs([h, g_, k, p], (.046, .029, .018))
            pa = V3(c * .050, -1.38, .33); L.append(([tuple(pa), tuple(pa + V3(-c * .004, -.09, .0)), tuple(pa + V3(-c * .008, -.19, -.045 + .01 * w(c)))], ([0, .2, .6, 1], [.050, .056, .044, .016]), (1, 1)))
        s.L.pose(L, lambda V, u, k: mx(LI(V, BE, OCR, .5 + .6 * bruit(V, 9, 1)), T1(BRU, len(V)), .6 * lisse(.2, .6, np.sin(u * 22 + k)))); o_ = .10 * w(1, 1.4) + .06 * w(2, 3.1)
        s.An.pose([([(c * .085, -1.37, .50), (c * .20, -1.52, .66), (c * (.40 + o_ * c), -1.76, .80 + .1 * o_), (c * .66 + o_, -2.12 + .05 * w(c), .92 + .10 * w(c)), (c * .86 + 1.3 * o_, -2.50 + .1 * w(c), .94 + .16 * w(c))], ([0, .03, .08, .9, 1], [.040, .040, .023, .013, .008]), (1, 1)) for c in (-1, 1)], lambda V, u, k: LI(V, OCR * .8, BRU * 1.4, .5 + .5 * np.sin(u * 230)))
M_EC = matiere_attr('ecaille', .48, Specular_IOR_Level=.35, Sheen_Weight=.25); M_A2 = matiere_attr('aile2', .5, Sheen_Weight=.2); M_PT = realiste(matiere_attr('patte_t', .5), 9, 60, 160, .25, .5)
# ---------------------------------------------------------------- la planche d'envol, la ruche, le jardin la nuit ; ou un rayon de cire
dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); LV = []
if not CIRE:
    M_BO = realiste(matiere_attr('bois', .72), .9, 7, 24, .35, .9); brume(M_BO); fil = lambda a, b: (lambda p: .45 * np.sin(p) + .35 * np.abs(np.sin(p * 1.37 + 1)) ** .4 - .5 * (np.abs(np.sin(p * .61)) < .10) + .25 * np.sin(p * 3.3 + 2))(a * 13 + 5.5 * bruit(np.c_[b * .10, a * .25, 0 * a], 1, 3) + 1.6 * bruit(np.c_[b * .35, a * .9, 0 * a], 1, 7)); cb = lambda k, V: mx(LI(V, (.075, .046, .026), (.30, .205, .125), .5 + .55 * k), T1((.15, .135, .115), len(V)), .5 * lisse(-.2, .7, bruit(V, .35, 4)))
    def relief(x, y): X = W2(x, y); a, b = X @ dc, X @ la; return (.016 * fil(a, b) * lisse(12, 5, np.hypot(X[:, 0], X[:, 1])) - .10 * lisse(.80, .97, np.cos((a + .10 * bruit(X, .5, 9)) * 1.15 + 2.2)) * lisse(-.2, .3, bruit(X, .22, 6)) + .01 * bruit(X, .6, 2)).reshape(np.shape(x)) - .02
    sol(relief, 34, 460, lambda V: cb(fil(V @ dc, V @ la), V), M_BO, 0., 1.7); g1, g2 = np.linspace(-34, 5 if not VOL else 34, 200), np.linspace(0, 26, 150); A, B = np.meshgrid(g1, g2, indexing='ij'); A, B = A.ravel(), B.ravel(); q0 = 8.5; k = fil(B * .8, A); V = C0 * A3(1, 1, 0) + dc * (q0 + .05 * k + 1.8 * lisse(1.7, 1.5, B))[:, None] + la * A[:, None] + V3(0, 0, 1) * B[:, None]; c = cb(k, V) * 1.25; c = mx(c, T1((.002, .002, .002), len(V)), .97 * lisse(1.7, 1.5, B) * lisse(4, 3, np.abs(A + 7))); peau('ruche', V, grille(200, 150), c, None, M_BO)
    M_VG = m_vegetal('vg', .45, .4); RA = [rameau(M_VG, rq, [(.045, .085, .040), (.070, .12, .055), (.035, .060, .045)], 16, 1., (.24, .07), (.10, .08, .06)) for _ in range(5)]
    for i in range(26): q = 14 + 16 * rq.random(); w = -4 + 26 * rq.random(); p = C0 + dc * q + la * w; buisson(p[0], p[1], -4 + 9 * rq.random(), 3.2, 3.0, RA, rq, 46, 2.6)
    ciel((.012, .024, .060), (.035, .075, .17), .9); lampe((-5, -5.5, 6.5), (0, 0, PC['c'][2]), 1.3, 430, (1, .86, .66)); lampe((4.4, 4.2, 6.5), (0, 0, PC['c'][2]), 1.6, 360, (.55, .72, 1)); lampe((-6, 3.5, 4), (0, 0, PC['c'][2]), 1.8, 130, (.55, .72, 1)); camera(PC, (6, 34))
else:
    a_ = 1.20; I, J = np.meshgrid(np.arange(-16, 17), np.arange(-18, 19), indexing='ij'); H = np.c_[(I + .5 * (J % 2)).ravel() * a_, J.ravel() * a_ * .866]; TH = cKDTree(H); gh = np.random.default_rng(4).random((len(H), 3)); M_CI = realiste(matiere_attr('cire', .38, Subsurface_Weight=.45, Subsurface_Radius=(.25, .12, .03), Coat_Weight=.15), 1.4, 9, 30, .22, .35)
    def hx(X): d, i = TH.query(X[:, :2]); q = np.abs(X[:, :2] - H[i]); return np.maximum(q[:, 0], q[:, 0] * .5 + q[:, 1] * .866) / (a_ / 2), i
    def relief(x, y): X = W2(x, y); h, i = hx(X); op = gh[i, 0] < .24; cr = np.where(op, -.10 + .10 * (1 - h ** 2) + .02 * bruit(X, 5, 1), -1.15 + .12 * h ** 2); return (cr * lisse(.93, .82, h) + .05 * bruit(X, .8, 3) + .02 * bruit(X, 4, 5)).reshape(np.shape(x))
    def ci(V): h, i = hx(V); c = LI(V, (.42, .22, .050), (.66, .42, .13), .5 + .6 * bruit(V, .7, 2)); c = mx(c, T1((.20, .085, .018), len(V)), .85 * lisse(-.12, -.9, V[:, 2])); return mx(c, T1((.62, .46, .25), len(V)), .7 * (gh[i, 0] < .24) * lisse(.95, .8, h))
    sol(relief, 9.5, 620, ci, M_CI, .6, 1.0); mottes(900, (0, 0), 0, 6, .012, .035, relief, [(.030, .018, .012), (.06, .035, .02)], [.7, .3], matiere_attr('crotte', .8), rq, .7); M_SO = matiere('soie', (.80, .76, .66), .4); n = 1500; K = rq.normal(size=(n, 2)) * A3(1.9, 1.5); P = np.c_[K, relief(K[:, 0], K[:, 1]) * .2 + .04 + .16 * rq.random(n)]; soies(None, P, np.c_[rq.normal(size=(n, 2)), .12 * rq.normal(size=n)], .5 + .9 * rq.random(n), .0035, M_SO, .05)
    ciel((.03, .015, .004), (.16, .10, .05), .8); lampe((-4.5, -3, 6), (0, 0, 0), 1.3, 330, (1, .93, .80)); lampe((4, 4, 3.6), (0, 0, 0), 1.2, 330, (1, .72, .36)); camera(PC, (6, 24))
AVANT = set(o.name for o in bpy.data.objects)
if not CIRE: T_ = Teigne()
else:
    M_LV = realiste(matiere_attr('larve', .34, Subsurface_Weight=.55, Subsurface_Radius=(.12, .08, .05), Coat_Weight=.35), 2, 14, 60, .10, .25)
    for i in range(5): LV.append([None, None])
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def larve(i, t):   # chenille crème, tête brune, douze anneaux, qui avance par vagues
    B = [[(-1.9, -.95, .16), (-1.0, -1.05, .30), (-.1, -.65, .30), (.8, -.75, .28), (1.6, -.45, .20)], [(2.0, -2.3, .20), (2.1, -1.5, .32), (2.9, -.7, .26), (3.5, .3, .24)], [(-.9, .55, .18), (-.3, .95, .30), (.7, .85, .30), (1.5, 1.35, .2)], [(-2.7, .1, -.55), (-2.45, .55, .10), (-2.0, 1.2, .30), (-1.2, 1.9, .28), (-.4, 2.3, .26)], [(.6, 2.1, .2), (1.6, 2.5, .3), (2.6, 2.1, .28), (3.4, 2.5, .2)]][i]; n, m = 260, 30; C = bezier(B, 2000); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; C = np.stack([np.interp(np.linspace(0, d[-1], n), d, C[:, k]) for k in range(3)], 1); u = np.linspace(0, 1, n); C[:, 2] += .035 * np.sin(14 * u + 3 * t + i); s_ = u * 13; an = np.abs(np.sin(np.pi * s_)) ** .55; r = .265 * np.interp(u, [0, .02, .07, .13, .4, .85, .97, 1], [.0, .40, .62, .78, 1, .92, .55, 0]) * (.88 + .12 * an) * (1 + .05 * np.sin(2 * np.pi * u * 1.5 - 4 * t + i)); V, _ = gaine(C, r, m)
    if LV[i][0] is None: a = np.tile(np.linspace(0, 2 * np.pi, m, endpoint=False), n); U_ = np.repeat(u, m); c = LI(V, (.70, .60, .43), (.56, .43, .27), .4 + .5 * bruit(V, 3, 1) + .4 * np.repeat(1 - an, m)); c = mx(c, T1((.36, .27, .19), len(V)), .5 * lisse(.95, 1., np.cos(a)) * (U_ > .1)); c = mx(c, T1((.20, .085, .035), len(V)), lisse(.074, .068, U_)); c = mx(c, T1((.26, .13, .06), len(V)), .85 * lisse(.082, .088, U_) * lisse(.135, .125, U_) * lisse(-.1, .3, np.cos(a))); LV[i][0] = peau('larve', V, anneaux(n, m), c, None, M_LV); LV[i][1] = Tuyaux(None, M_LV, 10, 8)
    else: maj(LV[i][0], V)
    T, A, B_ = repere(C); LV[i][1].pose([([tuple(C[k] - A[k] * r[k] * .6 + B_[k] * c * r[k] * .5), tuple(C[k] - A[k] * r[k] * 1.05 + B_[k] * c * r[k] * .75), tuple(C[k] - A[k] * r[k] * 1.35 + B_[k] * c * r[k] * .7)], ([0, 1], [.055 if k > 60 else .035, .030 if k > 60 else .010]), (1, 1)) for k in (24, 32, 40, 104, 122, 140, 158) for c in (-1, 1)], lambda V, u, k: LI(V, (.62, .50, .33), (.35, .20, .10), .4))
def pose(t):
    if CIRE: [larve(i, t) for i in range(5)]; return
    if VOL: b = .22 + .62 * math.sin(2 * math.pi * 6.5 * t); T_.pose(t, (0, .3 - .5 * t, 3.4 + .15 * math.sin(2 * t)), qz(-.25) @ qx(.20) @ qy(-.28), b); return
    T_.pose(t)
rendu(pose, ACTEURS)
