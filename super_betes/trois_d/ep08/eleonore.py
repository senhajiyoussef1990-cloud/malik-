# Éléonore l'éléphante d'Afrique (Loxodonta africana), savane de Namibie au couchant : python eleonore.py sortie/ plan mode images   (1 unité = 1 m)
from peaux import *
from scipy.interpolate import PchipInterpolator
studio.BR = (.78, .50, .33); TROUPE = PLAN == 'troupeau'
PLANS = dict(
 pose=dict(cl='moyen', p=(-13.2, -8.8, 1.75), c=(0, -.62, 1.62), f=76, d=.090, fl=(-.3, -1.6, 1.9), s=3),
 gros=dict(cl='gros', p=(-7.6, -9.8, 2.25), c=(-.05, -1.95, 2.18), f=118, d=.090, fl=(-.4, -2.0, 2.3), s=4),
 troupeau=dict(cl='large', p=(-20, -15.5, 2.1), c=(1.0, -.2, 2.0), f=62, d=.07, fl=(0, -1, 2), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; GRI, GRC, SOM, TER = A3(.122, .108, .098), A3(.225, .198, .175), A3(.060, .046, .038), A3(.36, .215, .125)
M_PE = realiste(matiere_attr('peau_el', .78, Specular_IOR_Level=.3), 1.1, 9, 34, .26, 1.25, rug=.78); M_IV = realiste(matiere_attr('ivoire', .30, Subsurface_Weight=.3, Subsurface_Radius=(.03, .02, .01), Coat_Weight=.2), 2, 14, 40, .15, .2); M_ON = realiste(matiere_attr('ongle', .55), 3, 20, 60, .2, .4)
def seg(P, a, b, r0, r1): a, b = V3(*a), V3(*b); u = np.clip((P - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(P - a - u[..., None] * (b - a), axis=-1) - (r0 + (r1 - r0) * u)
def f_corps(P):
    Q = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = smin(ell(P, (0, .20, 1.90), (.74, 1.42, .67)), ell(P, (0, -.78, 2.12), (.58, .62, .78)), .35); d = smin(d, ell(P, (0, 1.10, 2.16), (.58, .60, .74)), .35); d = smin(d, ell(P, (0, -1.35, 2.22), (.44, .56, .56)), .25)
    d = smin(d, ell(P, (0, -1.80, 2.46), (.40, .46, .50)), .16); d = smin(d, ell(P, (0, -1.98, 2.66), (.32, .30, .32)), .14); d = smin(d, ell(Q, (.24, -1.86, 2.14), (.17, .32, .30)), .12); d = smin(d, ell(P, (0, -1.92, 1.86), (.15, .36, .14)), .12); d = smin(d, ell(P, (0, -2.20, 2.24), (.235, .22, .36)), .12); d = smin(d, ell(Q, (.19, -2.14, 2.00), (.105, .16, .16)), .06); d = smin(d, ell(Q, (.335, -1.97, 2.50), (.09, .17, .09)), .07)
    d = smin(d, seg(Q, (.40, -.82, 1.75), (.40, -.82, .80), .285, .215), .16); d = smin(d, seg(Q, (.40, -.82, .85), (.40, -.84, .16), .205, .205), .08); d = smin(d, ell(Q, (.40, -.86, .06), (.245, .265, .20)), .07)
    d = smin(d, ell(Q, (.36, 1.14, 1.50), (.29, .44, .66)), .16); d = smin(d, seg(Q, (.39, 1.10, 1.05), (.39, 1.30, .60), .245, .180), .12); d = smin(d, seg(Q, (.39, 1.30, .62), (.39, 1.26, .14), .178, .190), .06); d = smin(d, ell(Q, (.39, 1.23, .06), (.215, .245, .19)), .06)
    for k in range(4): a = -1.05 + .70 * k; d = smin(d, ell(Q, (.40 + .222 * math.sin(a), -.86 - .240 * math.cos(a), .095), (.055, .045, .070)), .012)
    for k in range(3): a = -.75 + .75 * k; d = smin(d, ell(Q, (.39 + .195 * math.sin(a), 1.23 - .222 * math.cos(a), .090), (.050, .042, .062)), .012)
    return np.maximum(d, -P[..., 2])
def plis(X, g=0):   # réseau de rides à trois échelles
    e = 0
    for s_, a, l in ((3.4, .0055, .16), (8.5, .0060, .22), (19., .0034, .34)): e = e + a * (np.exp(-(bruit(X, s_, g + s_) / l) ** 2) + .8 * np.exp(-(bruit(X[:, [1, 2, 0]] * A3(1, .6, 1.2), s_ * 1.13, g + 2) / l) ** 2))
    return np.minimum(e, .0125)
CACHE = {}
class Elephant:
    """grande femelle : dos creux, front arrondi, oreilles en forme d'Afrique, trompe annelée, défenses courtes, peau ridée ; avant = -Y"""
    def __init__(s, ech=1.):
        r = s.r = vide('elephant'); r.scale = (ech,) * 3; s.e = ech
        if not CACHE:
            V, F = sculpte(f_corps, (-.98, -2.6, -.03), (.98, 1.92, 3.12), .031 if TROUPE else .0245); V = detend(V, F); N = normales(V, F); W = plis(V) * lisse(.07, .22, np.linalg.norm(np.c_[np.abs(V[:, 0]), V[:, 1:]] - A3(.33, -2.055, 2.405), axis=1)); an = lisse(.5, .9, np.sin(V[:, 2] * 34 + 2 * bruit(V, 2, 3))) * lisse(1.5, 1.1, V[:, 2]) * lisse(.24, .34, V[:, 2]); V = V - N * (W * lisse(.0, .3, V[:, 2]) + .006 * an)[:, None] + N * (.012 * bruit(V, 2.1, 4))[:, None]; n = len(V); X = np.abs(V[:, 0]); c = LI(V, GRI, GRC, .55 + .6 * bruit(V, 1.3, 1) + .3 * bruit(V, 4, 2)); c = mx(c, T1(SOM, n), np.clip(W * 30 + .22 * an - .10, 0, .70)); c = mx(c, T1(TER, n), .42 * lisse(.9, .1, V[:, 2] + .3 * bruit(V, 2, 6)) + .30 * lisse(.3, .9, N[:, 2]) * lisse(-.2, .5, bruit(V, 1.7, 9)))
            ong = np.zeros(n)
            for k in range(4): a = -1.05 + .70 * k; ong = np.maximum(ong, lisse(1.35, 1., np.linalg.norm((np.c_[X, V[:, 1:]] - A3(.40 + .222 * math.sin(a), -.86 - .240 * math.cos(a), .095)) / A3(.058, .050, .068), axis=1)))
            for k in range(3): a = -.75 + .75 * k; ong = np.maximum(ong, lisse(1.35, 1., np.linalg.norm((np.c_[X, V[:, 1:]] - A3(.39 + .195 * math.sin(a), 1.23 - .222 * math.cos(a), .090)) / A3(.054, .046, .060), axis=1)))
            c = mx(c, LI(V, (.42, .34, .25), (.30, .23, .17), .5 + .5 * bruit(V, 9, 1)), ong); gl = np.exp(-(np.linalg.norm(np.c_[X, V[:, 1:]] - A3(.40, -1.66, 2.40), axis=1) / .035) ** 2); c = mx(c, T1(SOM * .6, n), .8 * gl); CACHE.update(V=V, F=F, c=c)
        V = s.V0 = CACHE['V']; s.B = peau('corps', V, CACHE['F'], CACHE['c'], r, M_PE); Xa = np.abs(V[:, 0]); s.O, s.D = [], []; yo = A3(0, -2.055, 2.405); m_ = np.hypot(V[:, 1] - yo[1], V[:, 2] - yo[2]) < .045; xo = float(np.median(Xa[m_ & (Xa > .15)])); MO = matiere_attr('oeil_el', .08, Coat_Weight=1.)
        for c in (-1, 1): p = (c * (xo - .024), yo[1], yo[2]); globe(r, p, .046, 1.30, c, (.10, .050, .020), (.20, .11, .045), ('ronde', .46), MO); paupieres(r, p, .046, 1.30, c, SOM * 1.3, GRC * .8, M_PE, .42, .40, .20); rv = np.random.default_rng(3); L = [V3(*p) + V3(c * .044, -.026 + .052 * k / 13, .018) for k in range(14)]; soies(r, L, [V3(c * 1., (k - 6.5) * .05, -.25) for k in range(14)], .055, .0011, matiere('cil', (.02, .015, .012), .5), .5)
        for c in (-1, 1): n, m = 60, 24; P = [(c * .20, -2.14, 2.02), (c * .245, -2.34, 1.78), (c * .275, -2.62, 1.62), (c * .265, -2.92, 1.60), (c * .235, -3.08, 1.65)]; V = tuyau(P, ([0, .15, .6, .92, 1], [.068, .066, .050, .028, .006]), n, m); peau('defense', V, np.array(f_tuyau(n, m)), mx(LI(V, (.62, .52, .37), (.78, .70, .54), .5 + .6 * bruit(V, 6, 1)), T1((.26, .17, .10), len(V)), .5 * lisse(.35, .7, bruit(V, 11, 4))), r, M_IV)
        s.nt, s.mt = 260, 48; s.tr = None; n, m = 64, 72; U, W = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij'); s.U, s.W = U.ravel(), W.ravel(); X = np.c_[s.U * 1.3, s.W, 0 * s.U]; ve = np.exp(-(bruit(X, 4.5, 3) / .10) ** 2) * s.W + .6 * np.exp(-(bruit(X, 10, 5) / .14) ** 2); s.ve = ve; co_ = LI(X, GRI, GRC, .55 + .6 * bruit(X, 2.4, 1)); co_ = mx(co_, T1(SOM, len(X)), .40 * np.clip(ve, 0, 1)); co_ = mx(co_, T1(TER, len(X)), .22 * lisse(.0, .6, bruit(X, 1.6, 8))); s.or_ = [peau('oreille', np.c_[c * s.U, s.W, s.U * 0], grille(n, m), co_, r, M_PE) for c in (-1, 1)]; [o.modifiers.new('e', 'SOLIDIFY').__setattr__('thickness', .022) for o in s.or_]
        s.Q = Tuyaux(r, M_PE, 40, 12); rv = np.random.default_rng(8); s.to = rv.random((120, 4)); s.ho = soies(r, np.zeros((120, 3)), np.ones((120, 3)), .2, .0022, matiere('toupet', (.018, .014, .012), .5))
    def trompe(s, t, but):   # but : points de la trompe ; anneaux serrés, dessous plat
        n, m = s.nt, s.mt; C = bezier(but, n); u = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); R = np.interp(u, [0, .10, .3, .6, .85, .97, 1], [.225, .215, .170, .118, .080, .068, .040]); f = u * 62 + .9 * np.sin(u * 17); an = np.abs(np.sin(np.pi * f)) ** .5; an2 = np.abs(np.sin(np.pi * f * 2.6 + 1)) ** .6; V, (T, A, B) = gaine(C, R[:, None] * (1 - .16 * lisse(-.3, -1, np.cos(a))[None] + .040 * (an - .6)[:, None] * (1 + .5 * np.cos(a + 1.3 * np.sin(f * .4)[:, None])) + .014 * (an2 - .5)[:, None]), m, (0, -1, .3))
        if s.tr is None: c = LI(V, GRI, GRC, .55 + .6 * bruit(V, 2.2, 1)); c = mx(c, T1(SOM, len(V)), .62 * np.repeat(1 - an, m)); c = mx(c, T1(TER, len(V)), .35 * np.repeat(lisse(.55, 1, u), m)); s.tr = peau('trompe', V, anneaux(n, m), c, s.r, M_PE)
        else: maj(s.tr, V)
    def pose(s, t, pos=(0, 0, 0), cap=0., pas=None, leve=0., ouvre=.25, tete=0., trompe=None):   # pas : phase de marche ; leve : patte avant gauche soulevée
        s.r.location = pos; s.r.rotation_euler = (0, 0, cap); V = s.V0.copy(); x, y, z = s.V0.T; re = math.sin(2 * math.pi * t / 4.5); V[:, 0] *= 1 + .010 * re * np.exp(-((y - .3) / .8) ** 2 - ((z - 1.9) / .7) ** 2); bob = 0
        for i, (c, av) in enumerate(((-1, 1), (1, 1), (-1, 0), (1, 0))):
            g = lisse(-.05, .05, c * x) * (lisse(.35, .05, y) if av else lisse(.20, .55, y)); yh, zh, zk = (-.80, 1.80, .82) if av else (1.10, 1.75, .92)
            if pas is None: th, ge = ((-.42 * leve, 1.02 * leve) if (c == -1 and av) else (0, 0))
            else: ph = (pas + (.0, .5, .75, .25)[i]) % 1; th = (-.27 + .54 * ph / .64) if ph < .64 else .27 * math.cos(math.pi * (ph - .64) / .36); ge = 0 if ph < .64 else (.72 if av else .60) * math.sin(math.pi * (ph - .64) / .36) ** 1.2
            if abs(th) + abs(ge) < 1e-4: continue
            for (Y, Z, w, an) in ((yh + (.0 if av else .17), zk, lisse(zk + .20, zk - .20, z) * g, ge), (yh, zh, lisse(zh + .25, zh - .55, z) * g, th)): a = an * w; dy, dz = V[:, 1] - Y, V[:, 2] - Z; k = w > 0; ca, sa = np.cos(a[k]), np.sin(a[k]); dy, dz = dy[k], dz[k]; V[k, 1] = Y + dy * ca - dz * sa; V[k, 2] = Z + dy * sa + dz * ca
        te = lisse(-1.2, -1.75, y); dz_ = tete; V[:, 2] += dz_ * te; maj(s.B, V)
        for o in s.r.children:
            if o.name.startswith(('oeil', 'paupiere', 'defense', 'soies')) and o != s.ho: 
                if 'z0' not in o: o['z0'] = o.location[2]
                o.location[2] = o['z0'] + dz_
        w = .05 * math.sin(.9 * t); T0 = trompe(t) if trompe else [(0, -2.16, 2.26), (0, -2.40, 1.98), (.01 + w * .3, -2.56, 1.52), (.02 + w * .7, -2.60, 1.02), (.03 + w, -2.60, .56), (.03 + w * 1.2, -2.54, .26), (.03 + w * 1.3, -2.36, .13), (.03 + w * 1.3, -2.20, .20)]; s.trompe(t, [tuple(V3(*p) + V3(0, 0, dz_ * (1 - i / 8))) for i, p in enumerate(T0)])
        for c, o in zip((-1, 1), s.or_):
            u, v = s.U, s.W; ouv = ouvre + .10 * math.sin(1.7 * t + .4 * c); L = PchipInterpolator([0, .05, .16, .32, .54, .76, .91, 1], [.02, .42, .84, 1.08, 1.06, .80, .44, .04])(u); zz = 2.86 - .86 * u; ya = -1.62 + .10 * np.sin(np.pi * u); ang = ouv + .30 * v * (1 - ouv); hx, hy = np.sin(ang), np.cos(ang); d = L * v; zt = zz + d * (.20 * (1 - u) ** 2 - .55 * u ** 1.6) - .05 * v; pli = .10 * np.exp(-(u / .10) ** 2) * v; onde = .040 * np.sin(5.5 * u + 2.2 * v + .5) * v + .022 * np.sin(13 * u + 1.6 * t) * v ** 2; X = np.c_[c * (np.interp(u, [0, .12, .35, 1], [.215, .31, .40, .385]) + d * hx + onde * hy + pli * lisse(0, .3, v)), ya + d * hy - onde * hx, zt + dz_ - pli * .6]; N = np.c_[c * hy, -hx, 0 * hx]; maj(o, X - N * (.0045 * s.ve)[:, None])
        q = .10 * math.sin(1.5 * t); P = [(0, 1.60, 2.42), (q * .2, 1.76, 2.22), (q * .5, 1.82, 1.75), (q * .9, 1.80, 1.25)]; s.Q.pose([(P, ([0, .15, .6, 1], [.075, .050, .030, .020]), (1, 1))], lambda V, u, k: LI(V, GRI, SOM, .4 + .5 * bruit(V, 6, 1))); e = V3(*P[-1]); D = np.c_[(s.to[:, 0] - .5) * .55, (s.to[:, 1] - .5) * .55, -np.ones(120)]; D /= np.linalg.norm(D, axis=1, keepdims=True); u = np.linspace(0, 1, 5)[None, :, None]; bouge_soies(s.ho, e + V3(0, 0, .16) * (s.to[:, 2:3, None] * A3(0, 0, 1)) + D[:, None] * u * (.22 + .22 * s.to[:, 3])[:, None, None])
# ---------------------------------------------------------------- savane de Namibie : terre rouge, herbes sèches, acacias, soleil couchant
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); QQ = lambda x, y: (np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1]
relief = lambda x, y: (.12 * bruit(W2(x, y), .16, 3).reshape(np.shape(x)) * lisse(3.5, 9, np.abs(QQ(x, y))) + .012 * bruit(W2(x, y), 1.9, 6).reshape(np.shape(x)) + 24 * lisse(200, 340, QQ(x, y) + 50 * bruit(W2(x, y), .010, 5).reshape(np.shape(x)))); zs = lambda x, y: float(relief(x, y)); M_SA = realiste(matiere_attr('terre_n', .95), .9, 7, 20, .35, .9); brume(M_SA); sol(relief, 460, 330, lambda V: LI(V, (.245, .115, .060), (.40, .215, .120), .5 + .5 * bruit(V, .55, 1)), M_SA, 110., 2.4); M_CA = realiste(matiere_attr('caillou', .85), 2.5, 12, 40, .35, .9); brume(M_CA); mottes(3000, (C0[0], C0[1]), .3, 22, .010, .075, relief, [(.24, .13, .08), (.36, .22, .14), (.17, .11, .08)], [.5, .3, .2], M_CA, rq, .8)
M_VG = m_vegetal('vg', .55, .35); TH = [(.48, .33, .150), (.60, .44, .22), (.38, .27, .125)]; n = 105000; nt = 4200; q = -9 + 110 * rq.random(nt) ** 1.5; w = (rq.random(nt) - .5) * (11 + np.clip(q + 9, 0, 199) * .95); H = (.18 + .34 * rq.random(nt)) * np.where(np.abs(q) < 2.6, .42, 1); k = rq.integers(nt, size=n); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * .10; herbes(P[:, 0], P[:, 1], relief(P[:, 0], P[:, 1]) - .01, H[k] * (.5 + .8 * rq.random(n)), TH, M_VG, rq, .0050, .55)
M_EL = mat_nu(m_mele('ecorce_a', (.060, .042, .030), (.20, .145, .100)), .9); grain(M_EL, 7, .9); brume(M_EL); RA = [rameau(M_VG, rq, [(.085, .110, .040), (.130, .145, .055), (.18, .17, .075)], 30, 1., (.10, .024), (.20, .15, .10), .12, 1.05) for _ in range(5)]
for q, w, H in ((26, -13, 7.5), (34, 10, 8.5), (56, -30, 10), (70, 24, 10), (92, -6, 11), (120, 44, 13), (130, -55, 13), (160, 14, 14)): p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]) - .1, H, H * .66, RA, M_EL, rq, 420, .18, .20, 0, 8, 1.5)
for i in range(44): q = 20 + 120 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.3; buisson(p[0], p[1], zs(p[0], p[1]) + .4, 1.2 + rq.random(), .9 + .8 * rq.random(), RA, rq, 40, 1.2)
ciel((.95, .52, .27), (.30, .34, .56), .85); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.4; so.color = (1, .66, .38); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.18, 0, -.80); lampe((-8, -9, 7), (0, -.9, 1.9), 4.5, 700, (1, .95, .88)); lampe((8, 5, 7), (0, 0, 2), 3, 900, (1, .70, .42)); camera(PC, (24, 380)); BN = [ruban(rq, TH, M_VG, .010, 30, .05) for _ in range(4)]; cadre(BN, rq, PC['f'], dict(pose=[(1.2, -1.25, 6)], gros=[(-1.25, -1.35, 4)], troupeau=[(1.2, -1.2, 7)])[PLAN], .9)
AVANT = set(o.name for o in bpy.data.objects); EL = [Elephant(1.)] + ([Elephant(.93), Elephant(.86), Elephant(.42)] if TROUPE else []); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if TROUPE:
        for i, (e, x, y, v, d) in enumerate(zip(EL, (0, 1.6, -.4, -1.9), (-2.6, 2.6, 7.0, 1.4), (1., 1.06, 1.12, 1.9), (.0, .37, .68, .2))): e.pose(t + i, (x, y - 1.15 * t, 0), .03 * math.sin(t + i), .62 * v * t + d, 0, .22 + .12 * i % .3, .05 * math.sin(2 * math.pi * .62 * v * t * 2 + d))
        return
    k = E(t, (-.4, 0), (.2, 1), (3.2, 1), (4, 0)); EL[0].pose(t, (0, 0, 0), 0, None, k if PLAN == 'pose' else 0, .30 if PLAN == 'pose' else .55, .03 * math.sin(.8 * t))
rendu(pose, ACTEURS)
