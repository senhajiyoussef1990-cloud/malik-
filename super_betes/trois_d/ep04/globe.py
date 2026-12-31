# Poisson-globe à taches blanches (Torquigener albomaculosus) : nage, se gonfle, laboure le sable   (1 unité = 5 cm) ; avant = -Y
from arthro import *
SAB, BRN, ARG, BLA = A3(.30, .205, .105), A3(.125, .078, .036), A3(.64, .64, .58), A3(.82, .82, .76)
M_PO = realiste(matiere_attr('peau_ph', .34, Coat_Weight=.55, Coat_Roughness=.12, Subsurface_Weight=.18, Subsurface_Radius=(.06, .05, .04)), 7, 46, 95, .24, .5, rug=.32); M_NA = realiste(matiere_attr('nageoire_ph', .35, Subsurface_Weight=.4, Subsurface_Radius=(.06, .05, .04), Alpha=.62), 7, 40, 60, .15, .2)
class Globe:
    """corps en massue, dos brun à points blancs, ventre argenté, gros yeux hauts, petite bouche en bec, pectorales en éventail ; avant = -Y"""
    def __init__(s, fem=0):
        r = s.r = vide('globe'); r.rotation_mode = 'QUATERNION'
        def f(P):
            d = ell(P, (0, -.22, .0), (.285, .50, .285)); d = smin(d, ell(P, (0, -.62, -.015), (.185, .24, .170)), .13); d = smin(d, ell(P, (0, -.84, -.030), (.085, .10, .080)), .07); d = smin(d, ell(P, (0, .32, .01), (.175, .52, .175)), .16); d = smin(d, ell(P, (0, .80, .02), (.075, .30, .085)), .10)
            for c in (-1, 1): d = smin(d, ell(P, (c * .150, -.50, .155), (.105, .135, .100)), .05); d = smin(d, ell(P, (c * .070, -.72, .105), (.028, .034, .032)), .02)
            return np.maximum(d, -ell(P, (0, -.955, -.030), (.055, .045, .012)))
        V, F = sculpte(f, (-.42, -1.05, -.42), (.42, 1.15, .42), .0165); N = normales(V, F); s.V0 = V; n = len(V); x, y, z = V[:, 0], V[:, 1], V[:, 2]; k = lisse(-.075, .035, z + .035 * bruit(V, 5, 3)); SB_, BR_ = (SAB * 1.25, BRN * 1.7) if fem else (SAB, BRN); c = mx(T1(ARG, n), mx(T1(SB_, n), T1(BR_, n), np.clip(.5 + .6 * bruit(V, 3.4, 1), 0, 1)), k); g = np.random.default_rng(7); Q = V[g.choice(np.where(z > -.10)[0], 330)]; rr = .013 + .016 * g.random(330)
        d = np.min(np.concatenate([np.linalg.norm(V[:, None] - Q[None, j:j + 40], axis=2) / rr[None, j:j + 40] for j in range(0, 330, 40)], 1), 1); c = mx(c, T1(BLA, n), .88 * lisse(1.15, .80, d) * lisse(-.12, -.04, z)); c = mx(c, T1((.60, .42, .13), n), .55 * np.exp(-((z + .03) / .030) ** 2) * (y > -.7)); c = mx(c, T1((.10, .05, .045), n), .8 * np.exp(-((y + .925) / .03) ** 2) * (np.abs(z + .03) < .02)); s.B = peau('corps', V, F, c, r, M_PO); MI = realiste(matiere_attr('iris_ph', .12, Coat_Weight=1., Coat_Roughness=.02), 9, 60, 200, .3, .1); W, FF = sphere_q(); s.Y = []
        for c_ in (-1, 1):
            h_ = vide('orbite', r); e = vide('oeil', h_); a = V3(c_ * .90, -.18, .32); a /= np.linalg.norm(a); u = W @ a; q = np.arccos(np.clip(u, -1, 1)); c = mx(T1((.62, .50, .22), len(W)), T1((.20, .30, .26), len(W)), .5 + .5 * np.sin(np.arctan2(W[:, 2], W[:, 1]) * 30)); c = mx(c, T1((.85, .72, .35), len(W)), lisse(.52, .46, q)); c = mx(c, T1((.003, .003, .005), len(W)), lisse(.46, .42, q)); c = mx(c, T1(BRN * .8, len(W)), lisse(.86, .95, q)); peau('oeil', W * .078, FF, c, e, MI); s.Y.append((e, c_, h_)); w = tuyau([tuple(.080 * (np.cos(b) * V3(.10 * c_, 1, 0) + np.sin(b) * V3(-.30 * c_, 0, .95)) + a * .032) for b in np.linspace(0, 2 * np.pi, 9)], ([0, 1], [.017, .017]), 40, 8); peau('paupiere', w, f_tuyau(40, 8), T1(SAB * .8, len(w)), h_, M_PO)
        s.F = []
        for nom, R, n_, base, ty in (('pec', .34, 17, .0, 0), ('pec', .34, 17, 0, 1), ('dors', .30, 11, 0, 2), ('anale', .27, 10, 0, 3), ('caud', .46, 13, 0, 4)):
            m, k_ = n_ * 4, 14; U, A_ = np.meshgrid(np.linspace(0, 1, k_), np.linspace(-1, 1, m), indexing='ij'); s.F.append((peau(nom, np.zeros((k_ * m, 3)), np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(k_ - 1) for j in range(m - 1)]), (lambda ra: mx(T1((.62, .54, .36), k_ * m), T1((.40, .28, .13), k_ * m), ra * (1 - .4 * U.ravel())))(lisse(.2, .8, np.cos(A_.ravel() * np.pi * n_))), r, M_NA), R, ty, U.ravel(), A_.ravel(), n_))
    def pose(s, t, pos=(0, 0, 0), q=qz(0), vif=1., f=1.6, gonfle=0., pec=1., regard=0.):   # vif : force des battements au ras du sable
        s.r.location = pos; s.r.rotation_quaternion = q; on = lambda y: .16 * vif * np.clip(y + .1, 0, 2) ** 1.6 * np.sin(2 * math.pi * f * t - 3.0 * y); V = s.V0.copy(); g_ = gonfle * np.exp(-((V[:, 1] - .0) / .53) ** 4); W = V * A3(1 / .285, 0, 1 / .285); rr = np.linalg.norm(W[:, [0, 2]], axis=1) + 1e-6; k_ = (1 + g_ * (.95 + .55 * lisse(.3, -.5, V[:, 2]))); V[:, 0] *= k_; V[:, 2] = V[:, 2] * k_ - .10 * g_; V[:, 0] += on(V[:, 1]); maj(s.B, V)
        for e, c, h_ in s.Y: g0 = gonfle * math.exp(-(.505 / .53) ** 4); k0 = 1 + g0 * .97; h_.location = (c * .205 * k0, -.505, .175 * k0 - .10 * g0); e.rotation_euler = (.12 * math.sin(1.3 * t), 0, .15 * math.sin(1.9 * t + c) + regard)
        for o, R, ty, U, A_, n_ in s.F:
            pl = .010 * np.cos(A_ * np.pi * n_) * U
            if ty < 2: c = -1 if ty else 1; b = 2 * math.pi * 3.4 * t + ty * math.pi * .9; a = A_ * .95 + .15; r_ = R * U * (.86 + .14 * np.cos(A_ * 1.4)); w = .62 + .42 * pec * np.sin(b - 1.6 * U + 1.2 * A_); X = np.c_[c * (.245 + .24 * gonfle + r_ * np.sin(w) * .95), -.17 + r_ * np.cos(a) * np.cos(w) * .55 + r_ * .35 * np.cos(w) + pl, -.055 + r_ * np.sin(a) * .95 - .06 * U + pl]
            elif ty == 2: a = .85 + A_ * .42; L = .11 * A_; b = .28 * np.sin(2 * math.pi * 3.2 * t + 1.2 * A_ - 1.0 * U) * U; X = np.c_[b * R + pl, .42 + L + R * U * np.cos(a) * .9, .165 - .10 * L + R * U * np.sin(a)]
            elif ty == 3: a = .85 + A_ * .42; L = .10 * A_; b = -.28 * np.sin(2 * math.pi * 3.2 * t + 1.2 * A_ - 1.0 * U) * U; X = np.c_[b * R + pl, .47 + L + R * U * np.cos(a) * .9, -.130 + .10 * L - R * U * np.sin(a)]
            else: a = A_ * .40; X = np.c_[pl, 1.02 + R * U * np.cos(a), .02 + .070 * A_ * (1 - U) + R * U * np.sin(a) * 1.15]
            if ty >= 2: X[:, 0] += on(X[:, 1])
            maj(o, X)
