# Tardigrade : corps sculpté, tête et pattes rétractables, tonnelet, marche à pattes posées (1 unité = 0,25 mm ; avant = -Y)
from base1 import *
M_CU = matiere_attr('cuticule', .36, Subsurface_Weight=.50, Subsurface_Radius=(.15, .11, .065), Subsurface_Scale=.6, Coat_Weight=.20, Coat_Roughness=.28); realiste(M_CU, 8, 40, 60, .24, .34, rug=.42)
M_CS = matiere_attr('cuticule_s', .62, Subsurface_Weight=.22, Subsurface_Radius=(.10, .06, .03), Subsurface_Scale=.4, Coat_Weight=.04, Coat_Roughness=.4); realiste(M_CS, 9, 40, 60, .30, .45, rug=.60)
M_GF = matiere('griffe_t', (.15, .080, .028), .25, Coat_Weight=.6, Subsurface_Weight=.2, Subsurface_Radius=(.03, .02, .01)); M_YT = matiere('oeil_t', (.012, .008, .008), .22, Coat_Weight=.5)
CL, AM, BR_, CS = A3(.47, .375, .235), A3(.27, .180, .095), A3(.19, .115, .050), A3(.36, .215, .095)
PAIRES = ((-.52, -.17, .22), (-.10, -.20, .22), (.32, -.20, .22), (.86, -.10, -.02)); DUTY, PAS_ = .70, .36   # part du cycle où la patte est posée ; avance par cycle
def _forme(P):
    d = ell(P, (0, -.78, -.02), (.255, .27, .235))
    for y, a, b, c in ((-.42, .335, .25, .300), (-.02, .385, .27, .345), (.38, .385, .27, .345), (.74, .315, .27, .290)): d = smin(d, ell(P, (0, y, 0), (a, b, c)), .085)
    rh = np.hypot(P[..., 0], P[..., 2] + .065); d = smin(d, ell(P, (0, -1.02, -.05), (.125, .14, .115)), .09); d = smin(d, np.maximum(rh - .072 - .010 * np.cos((P[..., 1] + 1.17) * 60), np.maximum(-1.225 - P[..., 1], P[..., 1] + 1.)), .03); d = np.maximum(d, -(rh - .040 + .35 * np.maximum(0, P[..., 1] + 1.18)))
    for y, z in ((-.52, -.15), (-.10, -.18), (.32, -.18)):
        for c in (-1, 1): d = smin(d, ell(P, (c * .22, y, z), (.158, .135, .160)), .09)
    d = smin(d, ell(P, (0, .92, -.10), (.19, .14, .15)), .10); k = lisse(-1.05, -.7, P[..., 1]); q = np.sin(P[..., 1] * 9 + P[..., 0] * 5) * np.sin(P[..., 2] * 8 + P[..., 0] * 7)
    return d + .0070 * k * np.cos(P[..., 1] * 44 + 1.2 * np.sin(P[..., 2] * 6) + .7 * q) + .0035 * k * np.cos(P[..., 1] * 97 + 2.2 * np.sin(P[..., 2] * 9 + P[..., 0] * 4))
MOULE = {}
def moule(pas):
    if pas not in MOULE:
        V, F = sculpte(_forme, (-.6, -1.32, -.55), (.6, 1.2, .5), pas); MOULE[pas] = V, F
    return MOULE[pas]
def teintes(V, sec=0., jeune=0.):   # beige translucide, intestin plus sombre, contenu vert de la mousse mangée
    n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; c = mx(T1(CL, n), T1(AM, n), np.clip(.42 + .42 * bruit(V, 4.5, 2), 0, 1)); c = mx(c, T1(BR_, n), .42 * lisse(.25, .7, bruit(V, 9, 5)) * lisse(-.7, -.4, y))
    c = mx(c, T1((.20, .23, .055), n), (.50 - .3 * jeune) * np.exp(-(((y - .15) / .55) ** 2 + ((z + .02) / .20) ** 2)) * lisse(.1, .3, x)); c = mx(c, T1(AM * .8, n), .50 * lisse(.2, .9, np.cos(y * 44 + 1.2 * np.sin(z * 6)))); rh = np.hypot(V[:, 0], z + .065); c = mx(c, T1(BR_ * .35, n), lisse(.050, .034, rh) * lisse(-1.10, -1.17, y)); c = c * (1 + .35 * jeune)
    s = T1(CS, n) * (1 + .30 * bruit(V, 6, 8) + .18 * bruit(V, 17, 3))[:, None]; s = mx(s, T1((.13, .070, .030), n), .65 * lisse(.35, 1., np.sin(y * 21 + 1.6 * bruit(V, 4, 3)) * -1)); s = mx(s, T1((.50, .36, .20), n), .55 * lisse(.45, 1., np.sin(y * 21 + 1.6 * bruit(V, 4, 3)))); return np.clip(mx(c, s, np.full(n, float(sec))), 0, 1)
def tonneau(V):   # tonnelet : cylindre court à bouts bombés, plaques qui se chevauchent, plis profonds
    y = np.where((np.hypot(V[:, 0], V[:, 2] + .065) < .055) & (V[:, 1] < -.85), -1.215, V[:, 1]); Y = np.where(y < 0, -1, 1) * .56 * np.clip(np.abs(y) / np.where(y < 0, 1.225, 1.06), 0, 1) ** .86; rr = np.hypot(V[:, 0], V[:, 2]) + 1e-6; a = np.arctan2(V[:, 2], V[:, 0]); e = np.sqrt(np.clip(1 - (np.abs(Y) / .615) ** 2.6, 0, 1)); bout = lisse(.40, .56, np.abs(Y)); rm = np.interp(y, [-1.23, -1.1, -.95, -.78, -.42, 0, .38, .74, .95, 1.06], [.070, .11, .17, .25, .32, .37, .37, .30, .20, .10]); q = np.clip(rr / rm, 0, 1.15); q = np.where(bout > 0, q, 1) * bout + (1 - bout) * (.88 + .12 * q)
    B = np.c_[np.cos(a) * .4, y, np.sin(a) * .4]; ph = y * 21 + 1.6 * bruit(B, 4, 3); pl = .046 * np.abs(np.sin(ph / 2)) ** .7 - .020 + .013 * bruit(B, 12, 5) + .007 * bruit(B, 27, 2) + .014 * np.sin(a * 9 + 2.4 * np.sin(y * 5)) * (1 - bout); r = (.400 * (1 - .17 * (Y / .6) ** 2) * e * np.where(np.abs(Y) > .50, q, np.maximum(q, .8)) + pl * (.35 + .65 * e)) * (1 - .10 * np.sin(np.clip(-np.sin(a), 0, 1) * 1.5))
    Z = np.sin(a) * r * .94; Z = np.where(Z < -.27, -.27 + (Z + .27) * .35, Z); return np.c_[np.cos(a) * r * 1.04, Y + .012 * bruit(B, 7, 4), Z]
class Tardigrade:
    def __init__(s, pas=.0135, k=1., sec=False, jeune=0., fin=True, teinte=(1, 1, 1)):
        r = s.r = vide('tardigrade'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; s.V0, F = moule(pas); s.sec = sec; s.jeune = jeune; te = A3(*teinte); s.te = te; m = M_CS if sec else M_CU; s.c0, s.c1 = teintes(s.V0, 0, jeune) * te, teintes(s.V0, 1, jeune) * te; s.B = peau('corps', s.V0, F, s.c1 if sec else s.c0, r, m); s.W = tonneau(s.V0); sec and s.B.data.attributes['repos'].data.foreach_set('vector', (s.W * 1.5).ravel().astype(np.float32)); s.kc = float(sec)
        s.Y = [bosse('oeil', (.016, .030, .030), M_YT, r, (c_ * .190, -.90, .085), (0, 0, c_ * .6)) for c_ in (-1, 1)]; s.iy = [int(np.argmin(np.linalg.norm(s.V0 - np.array(o.location), axis=1))) for o in s.Y]; s.T = Tuyaux(r, m, 44, 22); s.G = Tuyaux(r, M_GF, 12, 8)
    def monde(s, p): return np.array(s.r.matrix_basis @ Vector(p)) if 0 else s.R @ (np.asarray(p, float) * s.k) + s.P
    def pose(s, t, H, xy=(0, 0), lacet=0., pas=0., tete=0., leve=0., bouche=0., st=0., sp=0., sc_=0., libre=None, enfonce=0., gonfle=0.):
        """H(x, y) : hauteur du sol ; pas : cycles de marche ; tete, leve : lacet et tangage de la tête ; st, sp, sc_ : rentrée de la tête, des pattes, contraction du corps (0..1) ; libre : (quaternion, position) dans le vide"""
        k = s.k; V = s.V0.copy(); y = V[:, 1]; w = 2 * math.pi; on = lambda y_: .020 * math.sin(w * pas + 2.2 * y_)
        def tet(P):   # rotation progressive de la tête et du cou, trompe qui s'allonge, tête qui rentre
            P = np.array(P, float); y = P[:, 1]; kt = lisse(-.35, -.85, y); a, b = tete * kt, leve * kt; d = y + .45; z = P[:, 2] + .02; X0_ = P[:, 0].copy(); P[:, 1] = y + d * (np.cos(a) * np.cos(b) - 1) * kt - bouche * .07 * lisse(-1.0, -1.12, y); P[:, 0] += -d * np.sin(a) + 0; P[:, 2] += -d * np.sin(b); P[:, 2] += z * (np.cos(b) - 1); P[:, 1] += z * np.sin(b) + X0_ * np.sin(a)
            if st > 0: yy = P[:, 1]; c = st * lisse(-.40, -.62, y); P[:, 1] = yy * (1 - c) + c * (-.50 + (yy + .50) * .22); f = 1 - .28 * st * lisse(-.80, -1.02, y); P[:, 0] *= f; P[:, 2] *= f
            return P
        V = tet(V); V[:, 0] += .020 * np.sin(w * pas + 2.2 * y); V[:, 2] += .010 * np.sin(2 * w * pas + 3 * y); rr = 1 - .05 * gonfle * np.cos(y * 3); V[:, 0] *= rr; V[:, 2] *= rr
        if sc_ > 0: V = V * (1 - sc_) + s.W * sc_
        for o, i in zip(s.Y, s.iy): o.location = tuple(V[i] * A3(.965, 1, 1)); q_ = max(1e-3, 1 - 1.3 * max(sc_, .8 * st - .3)); o.scale = (q_,) * 3
        kc = max(float(s.sec), 0 if not s.sec else 1)
        ca, sa = math.cos(lacet), math.sin(lacet); xy = np.array(xy, float); loin = lambda x_, y_: (xy[0] + k * (ca * x_ - sa * y_), xy[1] + k * (sa * x_ + ca * y_))
        if libre is None:
            hs = [H(*loin(c * .38, y_)) for y_ in (-.45, .45) for c in (-1, 1)]; h0 = sum(hs) / 4; ta = math.atan2((hs[2] + hs[3] - hs[0] - hs[1]) / 2, .9 * k); ro = -math.atan2((hs[1] + hs[3] - hs[0] - hs[2]) / 2, .76 * k); q = qz(lacet) @ qx(ta * .9) @ qy(ro * .8); s.R = np.array(q.to_matrix()); bas = (V[:, 2].min()) if sc_ > .02 or sp > .02 else -9
            zc = max(-bas * k + (-.022 - enfonce), .548 * k * (1 - sp)) if bas > -8 else .548 * k; s.P = A3(xy[0], xy[1], h0 + zc + .006 * k * math.sin(2 * w * pas))
        else: q, p = libre; s.R = np.array(q.to_matrix()); s.P = A3(*p)
        s.r.rotation_quaternion = q; s.r.location = tuple(s.P); maj(s.B, V); L, G = [], []; inv = lambda p: s.R.T @ (p - s.P) / k
        for i, (y0, z0, av) in enumerate(PAIRES):
            for c in (-1, 1):
                ph = (pas - .24 * i + (.5 if c > 0 else 0)) % 1.; ar = i == 3; lev = 0.
                if ph < DUTY: rel = PAS_ * DUTY * (.5 - ph / DUTY)
                else: u = (ph - DUTY) / (1 - DUTY); u2 = u * u * (3 - 2 * u); rel = PAS_ * DUTY * (-.5 + u2); lev = .085 * math.sin(math.pi * u)
                h = V3(c * (.18 if not ar else .11) + on(y0), y0 + (.04 if ar else 0), z0); py = y0 + (av - .20 if not ar else .21) - rel; px = c * (.40 if not ar else .21)
                if libre is None: X = loin(px, py); f = inv(A3(X[0], X[1], H(*X) + (.030 + lev) * k))
                else: f = V3(px, py, -.50)
                r_ = 1 - sp; h = h * (1 - .35 * sp); hs_ = h * A3(.8, .62, .9); f = hs_ + (f - hs_) * (1 - .92 * sp ** 1.5) if sp > 0 else f; m = h * .5 + f * .5 + V3(c * .055, (-.03 if not ar else .05), .035) * r_; L.append(([tuple(h), tuple(m), tuple(f)], ([0, .15, .33, .48, .60, .72, .82, .90, .955, 1], np.array([.140, .158, .134, .138, .112, .112, .092, .080, .062, .026]) * (1 - .55 * sp)), (1, 1)))
                for g in range(4):
                    w_ = (g - 1.5) * .44; d = V3(c * .38 + .55 * math.sin(w_), -math.cos(w_) * (1 if not ar else -.85), 0); d /= np.linalg.norm(d); lg = (.185 if g in (1, 2) else .155) * max(0, 1 - 1.6 * sp) + .001; up = .016 + .25 * lev; b = f + d * .040 * r_ + V3(0, 0, .006); G.append(([tuple(b), tuple(b + d * lg * .55 + V3(0, 0, up)), tuple(b + d * lg + V3(0, 0, -.034 * r_))], ([0, .4, .8, 1], np.array([.019, .014, .007, .002]) * max(.05, 1 - 1.6 * sp)), (1, 1)))
        te = s.te * (1 + .35 * s.jeune) * A3(1.06, .99, .86); s.T.pose(L, lambda V, u, j: (mx(mx(T1(CL * .95, len(V)), T1(AM, len(V)), np.clip(.40 + .30 * np.cos(u * 40) + .3 * bruit(V, 5, 2), 0, 1)), T1(CS, len(V)), np.full(len(V), .95 * s.sec))) * te); s.G.pose(G, lambda V, u, j: T1((.4, .26, .1), len(V)))
        for o in (s.T.o, s.G.o): o.hide_render = libre is not None and sc_ > .98   # tonnelet qui flotte : pattes entièrement rentrées sous les plis
