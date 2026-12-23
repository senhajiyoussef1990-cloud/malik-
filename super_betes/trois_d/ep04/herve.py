# Hervé le poisson-globe à taches blanches (Torquigener albomaculosus) et sa rosace : python herve.py sortie/ plan mode images   (1 unité = 4 cm)
from arthro import *
studio.BR = (.035, .20, .27)
PLANS = dict(
 sillon=dict(cl='moyen', p=(-6.8, -5.6, 1.55), c=(0, -.05, .42), f=86, d=.060, fl=(-.2, -.7, .4), s=3),
 gros=dict(cl='gros', p=(-5.0, -4.8, .95), c=(0, -.32, .42), f=122, d=.055, fl=(-.2, -.65, .5), s=4),
 rosace=dict(cl='large', p=(-6., -33, 21.), c=(0, 1.5, 0), f=43, d=.02, fl=(0, 0, 0), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ROS = PLAN == 'rosace'; SAB, BRN, ARG, BLA = A3(.30, .205, .105), A3(.125, .078, .036), A3(.64, .64, .58), A3(.82, .82, .76); M_PO = realiste(matiere_attr('peau_ph', .34, Coat_Weight=.55, Coat_Roughness=.12, Subsurface_Weight=.18, Subsurface_Radius=(.06, .05, .04)), 7, 46, 95, .24, .5, rug=.32); M_NA = realiste(matiere_attr('nageoire_ph', .35, Subsurface_Weight=.4, Subsurface_Radius=(.06, .05, .04), Alpha=.62), 7, 40, 60, .15, .2)
class Globe:
    """corps en massue, dos brun à points blancs, ventre argenté, gros yeux hauts, petite bouche en bec, pectorales en éventail ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('globe'); r.rotation_mode = 'QUATERNION'
        def f(P):
            d = ell(P, (0, -.22, .0), (.285, .50, .285)); d = smin(d, ell(P, (0, -.62, -.015), (.185, .24, .170)), .13); d = smin(d, ell(P, (0, -.84, -.030), (.085, .10, .080)), .07); d = smin(d, ell(P, (0, .32, .01), (.175, .52, .175)), .16); d = smin(d, ell(P, (0, .80, .02), (.075, .30, .085)), .10)
            for c in (-1, 1): d = smin(d, ell(P, (c * .150, -.50, .155), (.105, .135, .100)), .05); d = smin(d, ell(P, (c * .070, -.72, .105), (.028, .034, .032)), .02)
            return np.maximum(d, -ell(P, (0, -.955, -.030), (.055, .045, .012)))
        V, F = sculpte(f, (-.42, -1.05, -.42), (.42, 1.15, .42), .0165); N = normales(V, F); s.V0 = V; n = len(V); x, y, z = V[:, 0], V[:, 1], V[:, 2]; k = lisse(-.075, .035, z + .035 * bruit(V, 5, 3)); c = mx(T1(ARG, n), mx(T1(SAB, n), T1(BRN, n), np.clip(.5 + .6 * bruit(V, 3.4, 1), 0, 1)), k); g = np.random.default_rng(7); Q = V[g.choice(np.where(z > -.10)[0], 330)]; rr = .013 + .016 * g.random(330)
        d = np.min(np.concatenate([np.linalg.norm(V[:, None] - Q[None, j:j + 40], axis=2) / rr[None, j:j + 40] for j in range(0, 330, 40)], 1), 1); c = mx(c, T1(BLA, n), .88 * lisse(1.15, .80, d) * lisse(-.12, -.04, z)); c = mx(c, T1((.60, .42, .13), n), .55 * np.exp(-((z + .03) / .030) ** 2) * (y > -.7)); c = mx(c, T1((.10, .05, .045), n), .8 * np.exp(-((y + .925) / .03) ** 2) * (np.abs(z + .03) < .02)); s.B = peau('corps', V, F, c, r, M_PO); MI = realiste(matiere_attr('iris_ph', .12, Coat_Weight=1., Coat_Roughness=.02), 9, 60, 200, .3, .1); W, FF = sphere_q(); s.Y = []
        for c_ in (-1, 1):
            e = vide('oeil', r); e.location = (c_ * .205, -.505, .175); a = V3(c_ * .90, -.18, .32); a /= np.linalg.norm(a); u = W @ a; q = np.arccos(np.clip(u, -1, 1)); c = mx(T1((.62, .50, .22), len(W)), T1((.20, .30, .26), len(W)), .5 + .5 * np.sin(np.arctan2(W[:, 2], W[:, 1]) * 30)); c = mx(c, T1((.85, .72, .35), len(W)), lisse(.52, .46, q)); c = mx(c, T1((.003, .003, .005), len(W)), lisse(.46, .42, q)); c = mx(c, T1(BRN * .8, len(W)), lisse(.86, .95, q)); peau('oeil', W * .078, FF, c, e, MI); s.Y.append((e, c_)); w = tuyau([tuple(V3(c_ * .205, -.505, .175) + .080 * (np.cos(b) * V3(.10 * c_, 1, 0) + np.sin(b) * V3(-.30 * c_, 0, .95)) + a * .032) for b in np.linspace(0, 2 * np.pi, 9)], ([0, 1], [.017, .017]), 40, 8); peau('paupiere', w, f_tuyau(40, 8), T1(SAB * .8, len(w)), r, M_PO)
        s.F = []
        for nom, R, n_, base, ty in (('pec', .34, 17, .0, 0), ('pec', .34, 17, 0, 1), ('dors', .30, 11, 0, 2), ('anale', .27, 10, 0, 3), ('caud', .46, 13, 0, 4)):
            m, k_ = n_ * 4, 14; U, A_ = np.meshgrid(np.linspace(0, 1, k_), np.linspace(-1, 1, m), indexing='ij'); s.F.append((peau(nom, np.zeros((k_ * m, 3)), np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(k_ - 1) for j in range(m - 1)]), (lambda ra: mx(T1((.62, .54, .36), k_ * m), T1((.40, .28, .13), k_ * m), ra * (1 - .4 * U.ravel())))(lisse(.2, .8, np.cos(A_.ravel() * np.pi * n_))), r, M_NA), R, ty, U.ravel(), A_.ravel(), n_))
    def pose(s, t, pos=(0, 0, 0), q=qz(0), vif=1., f=1.6):   # vif : force des battements au ras du sable
        s.r.location = pos; s.r.rotation_quaternion = q; on = lambda y: .16 * vif * np.clip(y + .1, 0, 2) ** 1.6 * np.sin(2 * math.pi * f * t - 3.0 * y); V = s.V0.copy(); V[:, 0] += on(V[:, 1]); maj(s.B, V)
        for e, c in s.Y: e.rotation_euler = (.12 * math.sin(1.3 * t), 0, .15 * math.sin(1.9 * t + c))
        for o, R, ty, U, A_, n_ in s.F:
            pl = .010 * np.cos(A_ * np.pi * n_) * U
            if ty < 2: c = -1 if ty else 1; b = 2 * math.pi * 3.4 * t + ty * math.pi * .9; a = A_ * .95 + .15; r_ = R * U * (.86 + .14 * np.cos(A_ * 1.4)); w = .62 + .42 * np.sin(b - 1.6 * U + 1.2 * A_); X = np.c_[c * (.245 + r_ * np.sin(w) * .95), -.17 + r_ * np.cos(a) * np.cos(w) * .55 + r_ * .35 * np.cos(w) + pl, -.055 + r_ * np.sin(a) * .95 - .06 * U + pl]
            elif ty == 2: a = .85 + A_ * .42; L = .11 * A_; b = .28 * np.sin(2 * math.pi * 3.2 * t + 1.2 * A_ - 1.0 * U) * U; X = np.c_[b * R + pl, .42 + L + R * U * np.cos(a) * .9, .165 - .10 * L + R * U * np.sin(a)]
            elif ty == 3: a = .85 + A_ * .42; L = .10 * A_; b = -.28 * np.sin(2 * math.pi * 3.2 * t + 1.2 * A_ - 1.0 * U) * U; X = np.c_[b * R + pl, .47 + L + R * U * np.cos(a) * .9, -.130 + .10 * L - R * U * np.sin(a)]
            else: a = A_ * .40; X = np.c_[pl, 1.02 + R * U * np.cos(a), .02 + .070 * A_ * (1 - U) + R * U * np.sin(a) * 1.15]
            if ty >= 2: X[:, 0] += on(X[:, 1])
            maj(o, X)
# ---------------------------------------------------------------- fond de sable clair, la rosace : couronne de crêtes et de vallées rayonnantes
rq = np.random.default_rng(9); RC = 12.5; CX, CY = (0., 1.5) if ROS else (3.0, 13.6)
def relief(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); X, Y = x - CX, y - CY; r = np.hypot(X, Y); a = np.arctan2(Y, X); W = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); b = bruit(W, .8, 2).reshape(np.shape(x)); rid = lisse(6.0, 7.6, r) * lisse(RC + 1.2, RC - .6, r); a2 = a + .010 * b; cr = np.abs(np.cos(a2 * 13.5)) ** 1.0; z = rid * (.72 * cr ** .9 - .22); z += rid * .07 * np.sin(r * 5.2 + .5 * b) * cr; ce = lisse(6.3, 5.4, r); laby = np.sin(2.3 * X + 1.1 * np.sin(1.7 * Y + 1) + .6 * b) * np.sin(2.4 * Y + 1.1 * np.sin(1.6 * X)); z += ce * (.10 * laby + .02 * np.sin(8 * r)); lib = lisse(RC + .6, RC + 2.5, r)
    return z + lib * (.045 * np.sin(4.2 * y + 1.0 * np.sin(x * .8) + .3 * x) + .05 * b) + .018 * bruit(W, 3.2, 5).reshape(np.shape(x))
if not ROS:   # sillon fraîchement tracé sous le poisson : une vallée de la rosace vue de près
    _r = relief; relief = lambda x, y: (lambda x, y: .30 * lisse(.30, .95, np.abs(x + .03 * np.sin(2 * y))) * lisse(1.9, 1.05, np.abs(x)) * lisse(-1.7, -.3, y) + .020 * np.sin(np.abs(x) * 9 + y * 1.2) * lisse(.3, .6, np.abs(x)) + .026 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), 2.6, 5).reshape(np.shape(x)) + _r(x, y) * lisse(2.6, 5., np.hypot(x, y)))(np.asarray(x, float), np.asarray(y, float))
zs = lambda x, y: float(relief(x, y)); M_SA = matiere_attr('sable_h', .85, Specular_IOR_Level=.2); grain(M_SA, 110 if not ROS else 30, .9); brume(M_SA); gr = np.random.default_rng(3); sol(relief, 60, 420 if not ROS else 640, lambda V: mx(T1((.125, .098, .062), len(V)), T1((.345, .285, .195), len(V)), np.clip(.42 * (.5 + .5 * bruit(V, 1.1, 1)) + .55 * gr.random(len(V)) + (.25 * np.clip(V[:, 2], -.3, .6) if ROS else 0), 0, 1)), M_SA, 1.5 if ROS else 3., 1.25 if ROS else 1.9)
M_CQ = [mat_nu(m_mele(f'coq{i}', a, b), .5) for i, (a, b) in enumerate((((.55, .48, .40), (.85, .80, .72)), ((.40, .22, .18), (.66, .45, .38)), ((.14, .12, .10), (.30, .26, .21))))]
for i in range(620 if not ROS else 900):   # éclats de coquillages, déposés sur les crêtes
    if ROS: a = (rq.integers(27) + .06 * rq.normal()) / 13.5 * math.pi; r_ = 7.4 + 5 * rq.random(); x, y = CX + r_ * math.cos(a), CY + r_ * math.sin(a); k = .035 + .05 * rq.random()
    else: x, y = rq.normal() * 3.2, rq.normal() * 3.2; k = .007 + .038 * rq.random() ** 3; k *= 1.6 if .8 < abs(x) < 1.5 else 1.
    rocher(x, y, zs(x, y) + k * .3, k, M_CQ[rq.choice(3, p=[.6, .25, .15])], i, (1.5, 1, .4))
M_VG = m_vegetal('algue', .5, .4); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); RU = [ruban(rq, [(.05, .10, .03), (.08, .14, .04), (.13, .11, .04)], M_VG, .022, 34, .03) for _ in range(5)]
for i in range(90): q = (9 + 24 * rq.random()) if not ROS else (17 + 20 * rq.random()); p = C0 + dc * q + la * (rq.random() - .5) * (8 + q * 1.4); (math.hypot(p[0] - CX, p[1] - CY) > RC + 2) and [inst(RU[rq.integers(5)], (p[0] + .3 * rq.normal(), p[1] + .3 * rq.normal(), zs(p[0], p[1]) - .05), (1.4 + .2 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), .8 + 1.6 * rq.random()) for _ in range(6)]
M_RC = realiste(matiere_attr('roche_h', .9), 1.4, 7, 9, .5, 1.); brume(M_RC)
for i in range(11): q = (13 + 14 * rq.random()) if not ROS else 24 + 12 * rq.random(); p = C0 + dc * q + la * ((i / 10 - .5) * q * 1.7 + rq.normal()); k = .5 + 1.2 * rq.random(); W, FF = sphere_q(50, 64); W = W * (1 + .28 * bruit(W, 1.7, i) + .10 * bruit(W, 5, i))[:, None] * k * A3(1.4, 1, .7) + V3(p[0], p[1], zs(p[0], p[1])); (math.hypot(p[0] - CX, p[1] - CY) > RC + 2) and peau('roche', W, FF, mx(T1((.05, .05, .045), len(W)), T1((.17, .14, .12), len(W)), .5 + .5 * bruit(W, 2, 2)), None, M_RC)
neige(320 if not ROS else 700, (11, 12, 6) if not ROS else (40, 50, 18), (-5.5, -6, .1) if not ROS else (-20, -28, .5), .003 if not ROS else .012, .010 if not ROS else .035, (.30, .46, .48), rq); ciel((.012, .085, .13), (.045, .25, .34), .95); soleil_eau(1.5 if not ROS else 2.6, (.85, 1, .97), (.35, -.45, 0) if not ROS else (.95, -.5, 0), 1.4 if not ROS else .5, .6, 2.2); lampe((-4.2, -5.4, 5) if not ROS else (-22, -10, 18), (0, -.2, .4), 2.4, 230 if not ROS else 5200, (1, .96, .88))
if not ROS: lampe((3.2, 3.6, 4.4), (0, 0, .4), 1.6, 360, (.70, .95, 1))
camera(PC, (1.6, 24) if not ROS else (18, 95))
if not ROS: cadre(RU, rq, PC['f'], dict(sillon=[(1.18, -1.15, 2)], gros=[(1.2, -1.15, 2)])[PLAN], .7)
AVANT = set(o.name for o in bpy.data.objects); H_ = Globe(); M_GS = matiere('grain_s', (.40, .33, .23), .8); PS = [bosse('nuage', (r_, r_, r_), M_GS, None, (0, 0, -9)) for r_ in (.006 + .020 * rq.random(520 if not ROS else 160) ** 2.5) * (2.5 if ROS else 1)]; PV = rq.random((len(PS), 4)); PN = rq.normal(size=(len(PS), 3)); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def sable(t, tr, v, k=1.):   # sable soulevé par les nageoires, qui retombe derrière lui
    for o, p, n_ in zip(PS, PV, PN): vie = .9 + .9 * p[1]; u = ((t / vie + p[0]) % 1); t0 = t - u * vie; x, y, z = tr(t0 - 0); c = 1 if p[2] > .5 else -1; o.location = (x + k * (c * (.16 + .55 * u ** .6 * (.4 + .8 * p[3])) + .06 * n_[0]), y + k * (.05 + .35 * p[3] + .10 * n_[1] + .25 * u), max(z + k * (.55 * u - .75 * u * u) * (.5 + .9 * p[1]) + k * .03 * n_[2], z - .02))
def pose(t):
    if ROS: a = .9 + .10 * t; R = 9.8 - .35 * t; tr = lambda w: (CX + (9.8 - .35 * w) * math.cos(-.95), CY + (9.8 - .35 * w) * math.sin(-.95), .05); x, y, z = tr(t); H_.r.scale = (1.35,) * 3; H_.pose(t, (x, y, zs(x, y) + .42), qz(-.95 - math.pi / 2)); sable(t, lambda w: tr(w)[:2] + (zs(*tr(w)[:2]),), 1, 1.6); return
    v = .38 if PLAN == 'sillon' else .12; y = .30 - v * t if PLAN == 'sillon' else .06 - v * t; H_.pose(t, (0, y, .315 + .02 * math.sin(2.2 * t)), qx(.10) @ qy(.05 * math.sin(3 * t)), 1.); sable(t, lambda w: (0, (.30 if PLAN == 'sillon' else .06) - v * w, zs(0, .30 - v * w) + .01), 1)
rendu(pose, ACTEURS)
