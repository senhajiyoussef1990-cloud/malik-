# Rocky, crevette-mante paon (Odontodactylus scyllarus), au naturel sur son récif : python rocky_nature.py sortie/ plan mode images   (1 unité = 3 cm)
import os
from arthro import *
studio.BR = (.040, .22, .30); LEG = 'LEGER' in os.environ
# scene : marche, menace, face, crabe, escargot, choc (coup sur la coquille), mange, terrier (sort de son trou)
PLANS = dict(
 r_sort=dict(cl='moyen', p=(-4.3, -5.2, 1.7), c=(-.25, .75, .62), f=58, d=.055, fl=(-.2, .4, .9), s=21, sc='terrier', tr=(0, 2.35)),
 r_terrier=dict(cl='moyen', p=(-3.0, -4.3, .95), c=(-.75, 1.15, .80), f=78, d=.045, fl=(-.1, .9, .9), s=22, sc='terrier', tr=(0, 2.35)),
 r_marche=dict(cl='moyen', p=(-7.6, -3.9, 1.35), c=(0, -.40, .78), f=68, d=.060, fl=(-.3, -.6, .9), s=3, sc='marche'),
 r_menace=dict(cl='moyen', p=(-2.9, -7.2, 1.05), c=(.0, -1.2, 1.02), f=92, d=.050, fl=(-.1, -1.4, 1.0), s=24, sc='menace'),
 r_large=dict(cl='large', p=(-6.6, -8.6, 2.3), c=(-1.5, .6, 1.15), f=44, d=.050, fl=(0, -.6, .9), s=25, sc='marche'),
 r_face=dict(cl='gros', p=(-.9, -6.9, 1.30), c=(-.30, -1.3, 1.24), f=106, d=.045, fl=(-.02, -1.45, 1.2), s=26, sc='face'),
 r_dos=dict(cl='moyen', p=(-2.4, -2.6, 7.2), c=(-.1, -.05, .30), f=50, d=.060, fl=(0, .2, .6), s=27, sc='marche'),
 r_coul=dict(cl='moyen', p=(-4.9, 4.6, 1.55), c=(-.05, 1.75, .42), f=78, d=.050, fl=(-.3, 2.0, .4), s=28, sc='marche'),
 r_sous=dict(cl='gros', p=(-2.6, -5.2, .50), c=(-.05, -1.42, .84), f=138, d=.036, fl=(-.25, -1.55, .8), s=29, sc='face'),
 r_yeux=dict(cl='gros', p=(-1.7, -5.4, 1.75), c=(.0, -1.35, 1.44), f=205, d=.030, fl=(-.06, -1.45, 1.45), s=30, sc='face'),
 r_crabe=dict(cl='moyen', p=(-.9, -5.6, 1.15), c=(.35, .0, .42), f=62, d=.045, fl=(0, -.5, .4), s=31, sc='crabe'),
 r_crabeg=dict(cl='gros', p=(-1.9, -4.6, .85), c=(-.0, -.1, .28), f=84, d=.036, fl=(-.05, -.4, .38), s=32, sc='crabe'),
 r_escargot=dict(cl='gros', p=(-4.4, -3.6, .90), c=(-.05, -.05, .38), f=100, d=.040, fl=(-.2, -.2, .4), s=33, sc='escargot'),
 r_frappe=dict(cl='moyen', p=(-7.0, -4.7, 1.45), c=(0, -1.55, .72), f=92, d=.050, fl=(-.25, -1.9, .7), s=5, sc='choc'),
 r_ralenti=dict(cl='gros', p=(-4.3, -3.6, .95), c=(-.05, -1.80, .68), f=88, d=.040, fl=(-.25, -2.0, .65), s=34, sc='choc'),
 r_bulle=dict(cl='gros', p=(-3.5, -3.5, .86), c=(-.20, -2.20, .58), f=122, d=.032, fl=(-.22, -2.42, .56), s=35, sc='choc'),
 r_onde=dict(cl='gros', p=(-3.0, -5.9, 1.05), c=(-.05, -2.3, .62), f=108, d=.040, fl=(-.15, -2.6, .55), s=36, sc='choc'),
 r_mange=dict(cl='gros', p=(3.3, -5.0, .95), c=(.0, -1.75, .62), f=104, d=.040, fl=(.1, -1.7, .6), s=37, sc='mange'))
def regards(t, c, force):   # chaque œil suit sa propre route : arrêts, puis bascules rapides (lacet, tangage, roulis)
    g = np.random.default_rng(PC['s'] * 10 + (c > 0)); T_ = np.cumsum(np.r_[-.5, .45 + .75 * g.random(16)]); A_ = g.uniform(-1, 1, (17, 3)) * (.75, .42, .55); k = int(np.clip(np.searchsorted(T_, t, side='right') - 1, 0, 15)); u = min(1., max(0., (t - T_[k]) / .22)); u = u * u * (3 - 2 * u); a = A_[max(k - 1, 0)] * (1 - u) + A_[k] * u; return tuple(force * a + (.05 * math.sin(1.7 * t + c), .04 * math.sin(1.3 * t + 2 * c), .05 * math.sin(1.1 * t + c)))
def libre(x, y, k): return not (abs(x) < .8 and -3.4 < y < 3.4)
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; VE, VS, BL, OR, RG, OLI, CRE = A3(.030, .170, .075), A3(.012, .055, .035), A3(.020, .150, .330), A3(.62, .17, .025), A3(.52, .035, .020), A3(.155, .165, .040), A3(.70, .66, .48)
M_CU = carapace('carapace_k', .22, .75, .24, .20, 5, 38, 90, Subsurface_Weight=.18, Subsurface_Radius=(.05, .06, .05), Specular_IOR_Level=.55); b_ = M_CU.node_tree.nodes['Principled BSDF']; b_.inputs['Thin Film Thickness'].default_value = 420.; b_.inputs['Thin Film IOR'].default_value = 1.45; M_SR = matiere('soie_r', (.62, .07, .03), .4, Subsurface_Weight=.3); M_SO2 = matiere('soie_o', (.75, .28, .06), .4, Subsurface_Weight=.3)
M_OE = realiste(matiere_attr('oeil_k', .20, Coat_Weight=1., Coat_Roughness=.05), 6, 60, 210, .18, .22, rug=.2)
SG = np.array([0, .10, 1.10, 1.30, 1.50, 1.70, 1.90, 2.18, 2.48, 2.78, 3.08, 3.38, 3.70, 4.30]); LA = lambda s: 1.10 * np.interp(s, [0, .06, .35, .8, 1.15, 1.9, 2.8, 3.5, 3.75, 4.1, 4.3], [.10, .22, .30, .37, .355, .37, .425, .42, .40, .33, .06]); HA = lambda s: 1.12 * np.interp(s, [0, .06, .35, .8, 1.15, 1.9, 2.8, 3.5, 3.75, 4.1, 4.3], [.06, .16, .25, .30, .28, .29, .30, .27, .20, .11, .03]); BB = lambda s: np.interp(s, [0, .06, .35, 1.15, 1.9, 3.5, 3.75, 4.3], [.05, .12, .20, .20, .17, .14, .08, .02])
class Mante:
    """carapace verte tachetée, sept anneaux puis telson épineux, yeux ovales à bande centrale sur pédoncules mobiles, massues orange repliées sous la tête ; avant = -Y"""
    def __init__(s):
        s.chemin = None; s.po = {}; r = s.r = vide('mante'); r.rotation_mode = 'QUATERNION'; ns, na = 560, 128; s.S = np.linspace(0, 4.3, ns); a = np.linspace(-np.pi, np.pi, na, endpoint=False); S_, A_ = np.meshgrid(s.S, a, indexing='ij'); ca, sa = np.cos(A_), np.sin(A_); k = np.clip(np.searchsorted(SG, S_, side='right') - 1, 0, len(SG) - 2); u = (S_ - SG[k]) / (SG[k + 1] - SG[k]); x = LA(S_) * np.sign(sa) * np.abs(sa) ** .85; z = np.where(ca > 0, HA(S_) * np.abs(ca) ** .85, -BB(S_) * np.abs(ca) ** .7); de = (k >= 2) * (k < 12) * (.030 * u - .016) * lisse(-.35, .05, ca); arc = np.abs(A_)
        de += (k == 1) * (-.022 * np.exp(-((arc - .55) / .06) ** 2) - .016 * np.exp(-((arc - 1.15) / .05) ** 2)) * lisse(0, .15, u) * lisse(1, .9, u); de += (k == 12) * .040 * (np.exp(-(arc / .10) ** 2) + np.exp(-((arc - .55) / .09) ** 2) + np.exp(-((arc - 1.0) / .09) ** 2)) * np.sin(np.pi * np.clip(u, 0, 1)) ** .5
        de += .014 * np.sin(S_ * 29) * lisse(2.2, 2.6, arc) * (S_ > .25) * (S_ < 3.6); s.x, s.z = x + sa * de, z + ca * de; P = np.c_[s.x.ravel(), S_.ravel(), s.z.ravel()]; n = len(P); uu, kk, cc, ar = u.ravel(), k.ravel(), ca.ravel(), arc.ravel(); c = mx(T1(VE, n), T1(OLI, n), .5 + .5 * bruit(P, 1.6, 2)); c = mx(c, T1(VS, n), .65 * lisse(.1, .6, bruit(P, 3.0, 5))); ca_ = kk <= 1; c = mx(c, T1(OLI * 1.1, n), .6 * ca_); lat = lisse(.9, 1.3, ar) * lisse(2.2, 1.9, ar)
        g = np.random.default_rng(6); Q = np.stack([.16 + .92 * g.random(17), g.choice([-1, 1], 17) * (1.05 + .75 * g.random(17))], 1); ds = np.min(np.hypot((P[:, 1:2] - Q[None, :, 0]) / 1., (A_.ravel()[:, None] - Q[None, :, 1]) * .32), 1) + .008 * bruit(P, 14, 1); c = mx(c, T1(NOI := A3(.012, .016, .014), n), .95 * ca_ * lisse(.062, .050, ds)); c = mx(c, T1(CRE, n), .55 * ca_ * lisse(.080, .070, ds) * lisse(.050, .062, ds))   # taches de léopard
        an = (kk >= 2) & (kk < 12); c = mx(c, T1(BL, n), .75 * an * lisse(.74, .82, uu) * lisse(.93, .90, uu)); c = mx(c, T1(RG, n), .85 * an * lisse(.91, .95, uu)); c = mx(c, T1(NOI, n), .7 * an * lisse(.10, .02, uu)); c = mx(c, T1(BL * 1.2, n), .5 * an * lat); c = mx(c, T1(OR, n), .7 * an * lisse(1.75, 1.95, ar) * lisse(2.4, 2.2, ar)); c = mx(c, T1(A3(.20, .185, .075), n), .85 * lisse(2.1, 2.45, ar)); c = mx(c, T1(A3(.42, .13, .03), n), .55 * lisse(2.2, 2.5, ar) * lisse(.1, .5, bruit(P, 4.2, 9))); c = mx(c, c * .35, .8 * lisse(2.2, 2.5, ar) * lisse(.75, .98, .5 + .5 * np.cos(P[:, 1] * 29))); te = kk >= 12; c = mx(c, T1(BL, n), .45 * te); c = mx(c, T1(RG, n), .8 * te * lisse(.72, .85, uu)); s.B = peau('corps', P, anneaux(ns, na), c, r, M_CU); s.ns, s.na = ns, na
        s.t = vide('tete', r); W, FF = sphere_q(150, 200); s.E = []
        for c_ in (-1, 1):   # yeux : grain d'ommatidies, bande centrale, pseudopupille
            e = vide('oeil', s.t); X, Y, Z = W[:, 0], W[:, 1], W[:, 2]; V = np.c_[X * .125, Y * .150, Z * .105]; n = len(V); c = mx(T1((.055, .110, .20), n), T1((.17, .085, .24), n), .5 + .5 * Z); ba = lisse(.19, .15, np.abs(Z)); c = mx(c, T1((.090, .045, .100), n), ba * .85); c = mx(c, T1((.56, .30, .34), n), .85 * ba * lisse(.25, .6, np.abs(np.sin(Z * 50 + 1.57)))); c = c * (1 + .22 * np.sin(np.arctan2(X, -Y) * 95) * np.sin(Z * 70) * (1 - ba))[:, None]; ps = np.maximum.reduce([lisse(.20, .13, np.hypot(X * 1.6 - c_ * .75, (Z - q) * 1.0)) * (Y < .3) for q in (-.42, .0, .42)]); c = mx(c, T1((.004, .004, .010), n), .97 * ps * (X * c_ > 0)); peau('globe', V, FF, c, e, M_OE); s.E.append((e, c_))
        Wf, Ff = sphere_q(40, 60); s.fa = peau('face', Wf * A3(.215, .13, .15) * (1 + .06 * bruit(Wf, 6, 1))[:, None] + V3(0, .06, -.01), Ff, mx(T1(OLI, len(Wf)), T1(BL, len(Wf)), lisse(-.2, .6, bruit(Wf, 2.5, 4))), s.t, M_CU); s.K = Tuyaux(s.t, M_CU, 28, 28); s.T = Tuyaux(r, M_CU, 44, 36); s.F = Tuyaux(r, M_CU, 34, 10); s.PL = Tuyaux(r, realiste(matiere_attr('nageur', .4, Subsurface_Weight=.5, Subsurface_Radius=(.10, .04, .03)), 8, 40, 60, .2, .2), 18, 18); s.sa = s.sb = None; M_EC = realiste(matiere_attr('ecaille_k', .32, Coat_Weight=.5, Subsurface_Weight=.3, Subsurface_Radius=(.06, .04, .04)), 7, 40, 60, .22, .2); s.EC = []
        def palette(L, l, c1, c2, par, soie, ns_=54, ls=.12):   # rame ovale bordée de soies
            U, V_ = np.meshgrid(np.linspace(0, 1, 26), np.linspace(-1, 1, 15), indexing='ij'); w = l * np.sqrt(np.clip(1 - (2 * U - 1) ** 2, .02, 1)) * (.75 + .25 * U); V = np.concatenate([np.c_[(V_ * w).ravel(), (-U * L).ravel(), (sg * .018 * (1 - V_ ** 2) + .03 * V_ ** 2).ravel()] for sg in (1, -1)]); F = [(i * 15 + j, (i + 1) * 15 + j, (i + 1) * 15 + j + 1, i * 15 + j + 1) for i in range(25) for j in range(14)]; F = np.array(F + [tuple(390 + q for q in f[::-1]) for f in F]); b = np.tile(np.maximum(np.abs(V_), np.abs(2 * U - 1) ** 3).ravel(), 2); c = mx(T1(c1, len(V)), T1(c2, len(V)), lisse(.70, .90, b)); c = mx(c, c * .5, .5 * lisse(.05, .0, np.abs(np.tile(V_.ravel(), 2)))); peau('palette', V, F, c, par, M_EC); a = np.linspace(.35, 2 * np.pi - .35, ns_) + np.pi / 2 + np.pi; X = np.c_[np.sin(a - np.pi) * l * .98, -L / 2 - np.cos(a) * 0 + np.cos(a - np.pi) * -L / 2, 0 * a + .02]; X = np.c_[l * .97 * np.sin(np.linspace(.4, 2 * np.pi - .4, ns_)), -L / 2 + L / 2 * np.cos(np.linspace(.4, 2 * np.pi - .4, ns_)), np.full(ns_, .02)]; D = X - np.array([0, -L * .45, .02]); soies(par, X, D, np.full(ns_, ls), .0050, soie, .05)
        for c_ in (-1, 1): e = vide('ecaille', s.t); palette(.62, .125, OR * .9 + BL * .2, BL, e, M_SR); s.EC.append((e, c_))
        s.q = vide('queue', r); s.q.rotation_mode = 'QUATERNION'; s.U = []
        for c_ in (-1, 1):
            for i in range(2): e = vide('uropode', s.q); e.location = (c_ * (.27 + .06 * i), .10 + .06 * i, -.02); palette(.62 - .06 * i, .125, BL * 1.1, RG if i else OR, e, M_SR, 44, .10); s.U.append((e, c_, i))
        D = [tuyau([(x, .42 + yy, .02), (x * 1.08, .60 + yy, .02), (x * 1.12, .72 + yy, .03)], ([0, .4, 1], [.030, .022, .003]), 9, 8) for x, yy in ((-.26, -.10), (-.15, .02), (-.05, .05), (.05, .05), (.15, .02), (.26, -.10))]; VD = np.concatenate(D); peau('epines', VD, np.concatenate([np.array(f_tuyau(9, 8)) + i * 72 for i in range(6)]), T1(OR, len(VD)), s.q, M_CU)
    def ligne(s, t, dresse=1.):   # axe du corps : abdomen au sol, thorax relevé
        if s.chemin is not None: return s.chemin(t, s.S)
        P = bezier([(0, -1.28, .98 * dresse + .22), (0, -.55, 1.02 * dresse + .10), (.02 * math.sin(1.3 * t), .55, .30), (.05 * math.sin(.9 * t), 1.55, .36), (.10 * math.sin(.7 * t), 2.75, .30)], s.ns); return P
    def pose(s, t, pos=(0, 0, 0), q=qz(0), coup=0., garde=0., pas=0., regard=0., dresse=1., sol_=None, coup2=None, ecart=0., antennes=1.):   # coup : 0 replié, 1 massue lancée
        s.r.location = pos; s.r.rotation_quaternion = q; P = s.ligne(t, dresse); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); A = np.cross(T, [0, 0, 1.]); A /= np.linalg.norm(A, axis=1, keepdims=True); U = np.cross(A, T); W = P[:, None] + s.x[:, :, None] * A[:, None] + s.z[:, :, None] * U[:, None]; maj(s.B, W.reshape(-1, 3)); at = lambda sv, x=0, z=0: (lambda i: P[i] + A[i] * x + U[i] * z)(int(np.clip(sv / 4.3 * (s.ns - 1), 0, s.ns - 1))); ax = lambda sv: int(np.clip(sv / 4.3 * (s.ns - 1), 0, s.ns - 1)); base = lambda i, o: Matrix.Translation(Vector(o)) @ Matrix(np.stack([A[i], T[i], U[i]], 1).tolist()).to_4x4(); s.t.matrix_local = base(3, P[0]); s.q.matrix_local = base(ax(3.62), at(3.72)); K = []
        for (e, c) in s.E: ya, yb, yr = regards(t, c, regard); o = V3(c * (.175 + .03 * yr), -.06 - .05 * yb, .24 + .03 * abs(yr)); e.location = o; e.rotation_euler = (yb, .30 * c + yr, ya + .25 * c); K.append(([(c * .05, .06, .05), (c * .115, .0, .13), tuple(o - V3(c * .01, 0, .06))], ([0, .4, .8, 1], [.050, .048, .070, .050]), (1, 1)))
        for c in (-1, 1):
            K.append(([(c * .07, .04, .0), (c * .10, -.10, .02), (c * .115, -.24, .03)], ([0, .5, 1], [.045, .040, .032]), (1, 1)))
            K.append(([(c * .16, .06, -.02), (c * .22, -.03, -.03), (c * .27, -.10, -.03)], ([0, .5, 1], [.055, .055, .045]), (1, 1)))
        s.K.pose(K, lambda V, u, k_: mx(T1(BL, len(V)), T1(OLI, len(V)), .4 + .3 * np.isin(k_, (0, 1)))); FL = []
        for (e, c) in s.EC: e.location = (c * .27, -.08, -.02); e.rotation_euler = (.25 + .10 * math.sin(1.4 * t + c), c * .5, c * (.75 + .14 * math.sin(1.1 * t + 2 * c)))
        for e, c, i in s.U: e.rotation_euler = (.05, c * .15, math.pi - c * (.55 + .28 * i + .06 * math.sin(1.2 * t + i)))
        H = np.stack([A[3], T[3], U[3]], 1)
        for c in (-1, 1):
            for j in range(3): b = P[0] + H @ V3(c * .115, -.24, .03); m = b + H @ V3(c * (.12 + .14 * j), -.42, .22 + .10 * j + .05 * math.sin(2.1 * t + j + c)); f_ = b + H @ V3(c * (.28 + .26 * j + .08 * math.sin(1.6 * t + 2 * j)), -.86, .30 + .26 * j + .10 * math.sin(1.9 * t + j * 2 + c)); FL.append(([tuple(b), tuple(m), tuple(f_)], ([0, 1], [.0155, .004]), (1, 1)))
            b = P[0] + H @ V3(c * .27, -.10, -.03); FL.append(([tuple(b), tuple(b + H @ V3(c * .40, -.35, .10 + .05 * math.sin(1.5 * t))), tuple(b + H @ V3(c * .85, -.25 + .12 * math.sin(1.2 * t + c), .32))], ([0, 1], [.0165, .004]), (1, 1)))
        s.F.pose(FL, lambda V, u, k_: mx(T1(RG, len(V)), T1(OR, len(V)), .5 + .5 * np.sign(np.sin(u * 60)))); L, CO = [], []
        for c in (-1, 1):   # pattes ravisseuses : bras, avant-bras, massue
            k_ = coup if c < 0 else (coup * .25 if coup2 is None else coup2); h = at(.42, c * .22, -.12); co = h * (1 - k_) + (h + V3(c * .02, -.42, -.04)) * k_ + V3(c * .10, .34 * (1 - k_), -.36 * (1 - k_)) + V3(c * .30 * ecart, -.10 * garde - .12 * ecart, .04 * garde + .16 * ecart); po = co * 1 + (V3(c * .015, -.60, .24) * (1 - k_) + V3(-c * .04, -.62, -.24) * k_) + V3(c * .26 * ecart, .10 * ecart, .02 * math.sin(2 * t + c)); da = po + (V3(-c * .01, .40, -.20) * (1 - k_) + V3(0, .30, -.20) * k_); L.append(([tuple(h), tuple((h + co) / 2 + V3(c * .04, 0, 0)), tuple(co)], ([0, .15, .55, .9, 1], [.09, .135, .150, .110, .06]), (.80, 1))); d = po - co; L.append(([tuple(co - d * .06), tuple((co + po) / 2 + V3(0, 0, .02)), tuple(po + d * .04)], ([0, .15, .5, .85, 1], [.08, .125, .130, .105, .06]), (.75, 1))); L.append(([tuple(po), tuple((po + da) / 2), tuple(da)], ([0, .10, .30, .55, .80, .93, 1], [.06, .115, .150, .125, .070, .035, .01]) if k_ < .5 else ([0, .10, .30, .55, .80, .93, 1], [.06, .115, .150, .125, .070, .035, .01]), (.80, 1))); CO.append(po); s.po[c] = po
        n1 = len(L)
        for i in range(3):   # pattes marcheuses
            for c in (-1, 1): sv = 1.42 + .22 * i; h = at(sv, c * .20, -.14); a_, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), .14, .12); p = h + V3(c * (.34 + .04 * i), -.16 + .16 * i + a_, 0); w = np.array(q.to_matrix()) @ p + np.array(pos); p[2] = (sol_(w[0], w[1]) - pos[2] if sol_ else 0) + .02 + lv; g = h * .55 + p * .45 + V3(c * .16, 0, .14); L += segs([h, g, g * .35 + p * .65 + V3(c * .03, 0, .02), p], (.050, .040, .030))
        n2 = len(L)
        for i in range(6):   # maxillipèdes, sous la bouche, toujours en mouvement
            c = -1 if i % 2 else 1; j = i // 2; h = at(.30 + .10 * j, c * .10, -.13); m = h + V3(c * (.06 + .03 * j), -.16, -.16 - .05 * j); e = m + V3(-c * .03, -.18 + .06 * math.sin(4 * t + i), .10 + .05 * math.sin(4.6 * t + 1.7 * i)); L += segs([h, m, e], (.040, .036)); L.append(([tuple(e), tuple(e + V3(0, -.03, .02)), tuple(e + V3(-c * .01, -.05, .02))], ([0, .5, 1], [.030, .050, .015]), (.6, 1)))
        def coul(V, u, k_): c = mx(T1(OLI, len(V)), T1(VE, len(V)), .5 + .5 * bruit(V, 3, 1)); m = k_ < n1; c = mx(c, T1(OR, len(V)), 1. * (m & (k_ % 3 == 2))); c = mx(c, T1(RG, len(V)), .8 * (m & (k_ % 3 == 2)) * lisse(.45, .15, u)); c = mx(c, T1(CRE, len(V)), .5 * (m & (k_ % 3 == 1)) * lisse(.3, .7, bruit(V, 9, 3))); c = mx(c, T1(BL, len(V)), .6 * (m & (k_ % 3 == 0)) * lisse(.6, .95, u)); return mx(mx(c, T1(OR * .9, len(V)), 1. * ((k_ >= n1) & (k_ < n2))), T1(RG, len(V)), .75 * (k_ >= n2))
        s.T.pose(L, coul); PL_, S0, S1 = [], [], []
        for i in range(5):   # pléopodes : rames rouges qui battent sous l'abdomen
            for c in (-1, 1): b = .5 * math.sin(5.5 * t - .9 * i); h = at(2.32 + .29 * i, c * .22, -.13); e = h + V3(c * .16, .12 + .16 * b, -.20); PL_.append(([tuple(h), tuple((h + e) / 2 + V3(c * .03, 0, 0)), tuple(e)], ([0, .25, .7, 1], [.03, .075, .085, .02]), (1, .3)))
        s.PL.pose(PL_, lambda V, u, k_: mx(T1(RG, len(V)), T1(OR, len(V)), u)); RG_ = np.random.default_rng(4)
        for x_ in PL_:
            for w in np.linspace(.35, 1, 9): S0.append(V3(*x_[0][0]) * (1 - w) + V3(*x_[0][2]) * w); S1.append(V3(.5 * np.sign(x_[0][2][0] - 0) * RG_.random(), .7, -.6))
        for j in range(n2 + 2, len(L), 3):
            for w in range(9): S0.append(V3(*L[j][0][1])); S1.append(RG_.normal(size=3) * V3(1, .6, 1) + V3(0, -.7, .1))
        S0, S1 = np.array(S0), np.array(S1); S1 /= np.linalg.norm(S1, axis=1, keepdims=True); lg = np.r_[np.full(90, .16), np.full(len(S0) - 90, .09)][:, None, None]; uu = np.linspace(0, 1, 5)[None, :, None]
        if s.sa is None: s.sa = soies(s.r, S0, S1, np.full(len(S0), .1), .0048, M_SR)
        bouge_soies(s.sa, S0[:, None] + S1[:, None] * lg * uu); return at(0)
# ---------------------------------------------------------------- récif : sable corallien, coraux, éponges, eau bleue
rq = np.random.default_rng(PC['s']); TR = PC.get('tr', (60, 60))
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); P = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); d = np.hypot(x - TR[0], y - TR[1]); return (.045 * bruit(P, 1.0, 3) + .015 * bruit(P, 3.5, 5)).reshape(np.shape(x)) + .20 * np.exp(-((d - .95) / .34) ** 2) - 2.4 * np.exp(-(d / .72) ** 5) + .10 * lisse(3.5, 9, y)
zs = lambda x, y: float(relief(x, y)); M_SA = matiere_attr('sable_c', .85, Specular_IOR_Level=.2); realiste(M_SA, 5, 55, 210, .30, .55, rug=.85); brume(M_SA); gr = np.random.default_rng(3); sol(relief, 46, 300, lambda V: mx(T1((.150, .118, .080), len(V)), T1((.37, .305, .215), len(V)), np.clip(.55 * (.5 + .5 * bruit(V, 1.8, 1)) + .5 * gr.random(len(V)), 0, 1)), M_SA, 3., 1.9)
M_DB = [mat_nu(m_mele(f'deb{i}', a, b), .75) for i, (a, b) in enumerate((((.42, .36, .28), (.72, .66, .55)), ((.30, .12, .14), (.52, .28, .28)), ((.12, .11, .09), (.26, .23, .18))))]; [grain(m, 18, .8) for m in M_DB]; RY = np.hypot
for i in range(150 if LEG else 900): x, y = PC['c'][0] + rq.normal() * 3.4, PC['c'][1] + rq.normal() * 3.4; k = .010 + .085 * rq.random() ** 3.6; (k < .024 or (libre(x, y, k) and np.hypot(x - TR[0], y - TR[1]) > .75)) and rocher(x, y, zs(x, y) + k * .25, k, M_DB[rq.choice(3, p=[.6, .2, .2])], i, (1.3, 1, .7))
def branche(rq, P, D, r, prof_): 
    out = []; Q = P + D * r * (5.5 + 3 * rq.random()); out.append((P, Q, r))
    if prof_: 
        for _ in range(2 + (rq.random() < .45)): d = D + rq.normal(size=3) * .42 + V3(0, 0, .15); out += branche(rq, Q, d / np.linalg.norm(d), r * .84, prof_ - 1)
    return out
def corail_b(rq, teinte, bout, r=.085, prof_=4):   # corail branchu (acropore)
    S = []
    for i in range(6): a = 6.28 * rq.random(); S += branche(rq, V3(.12 * math.cos(a), .12 * math.sin(a), -.1), (lambda d: d / np.linalg.norm(d))(V3(.55 * math.cos(a), .55 * math.sin(a), .9)), r, prof_)
    VV, FF_, CC = [], [], []; ft = np.array(f_tuyau(9, 9))
    for i, (p, q, r_) in enumerate(S): v = tuyau([tuple(p), tuple((p + q) / 2), tuple(q + (q - p) * .08)], ([0, .1, .9, 1], [r_ * 1.05, r_ * 1.08, r_ * .92, r_ * .6]), 9, 9); v = v + .10 * r_ * bruit(v, 9 / r_ * .09, i)[:, None]; VV.append(v); FF_.append(ft + i * 81); h_ = np.repeat(np.linspace(0, 1, 9), 9) * (r_ < r * .55); CC.append(mx(T1(teinte, 81), T1(bout, 81), h_))
    return maille_c('acropore', np.concatenate(VV), np.concatenate(FF_), np.concatenate(CC), M_CB)
M_CB = matiere_attr('corail', .60, Subsurface_Weight=.4, Subsurface_Radius=(.10, .06, .05), Subsurface_Scale=.5); grain(M_CB, 34, .9); brume(M_CB); CB = [corail_b(rq, a, b) for a, b in (((.30, .13, .045), (.72, .48, .24)), ((.16, .060, .25), (.50, .30, .64)), ((.05, .15, .08), (.36, .55, .20)), ((.38, .10, .10), (.80, .42, .34)))]; dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c'])
M_RC = realiste(matiere_attr('roche_r', .85), 1.4, 7, 9, .5, 1.); brume(M_RC)
for i in range(9 if LEG else 26):   # patates de corail et rochers encroûtés
    q = 6.5 + 17 * rq.random(); w = ((i % 9) / 8 - .5 + .07 * rq.normal()) * (8 + q * 1.0); p = C0 + dc * q + la * w; k = .7 + 1.5 * rq.random(); W, FF = sphere_q(70, 90); W = W * (1 + .28 * bruit(W, 1.7, i) + .10 * bruit(W, 5, i))[:, None] * k * A3(1.2, 1, .95) + V3(p[0], p[1], zs(p[0], p[1]) + .1 * k); n = len(W); c = mx(T1((.10, .075, .060), n), T1((.24, .17, .12), n), .5 + .5 * bruit(W, 2.2, 2)); c = mx(c, T1([(.34, .10, .16), (.42, .22, .06), (.20, .24, .10)][i % 3], n), .8 * lisse(.0, .4, bruit(W, 1.1, 30 + i))); peau('patate', W, FF, c, None, M_RC)
    for j in range(5): a = 6.28 * rq.random(); r_ = .75 * k * rq.random(); inst(CB[rq.integers(4)], (p[0] + r_ * math.cos(a), p[1] + r_ * math.sin(a), zs(p[0], p[1]) + .75 * k * (1.1 - (r_ / k) ** 2)), (.3 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), .55 + .6 * rq.random())
for i in range(9): q = 3.6 + 3.5 * rq.random(); w = (-1) ** i * (2.2 + 2.6 * rq.random()); p = C0 + dc * q + la * w; inst(CB[i % 4], (p[0], p[1], zs(p[0], p[1])), (.1, .1, 6.28 * rq.random()), .45 + .5 * rq.random())
if PLAN == 'r_crabe':   # aucun rameau de corail sur le passage de Rocky
    for o in bpy.data.objects:
        if o.type == 'MESH' and 'acropore' in (o.name + o.data.name) and math.hypot(o.location[0] + .55, o.location[1] - 3.6) < 2.2: x_, y_ = o.location[0] - 1.15, o.location[1] + 1.2; o.location = (x_, y_, zs(x_, y_))
M_EV = m_vegetal('eventail', .6, .3); FR = [fronde(M_EV, rq, [(.42, .12, .22), (.52, .22, .08), (.34, .12, .34)], 34, 1., .34, .10) for _ in range(3)]
for i in range(16): q = 6 + 9 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (6 + q); inst(FR[i % 3], (p[0], p[1], zs(p[0], p[1]) + .1), (1.35 + .15 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), (1.4 + 1.6 * rq.random()) * .5)
class Banc:   # petits poissons du récif, au loin
    def __init__(s, n=22): g = np.random.default_rng(8); s.P = g.random((n, 4)); M = [matiere(f'pf{i}', c, .35, Subsurface_Weight=.2) for i, c in enumerate(((.85, .30, .06), (.10, .25, .75), (.80, .62, .10)))]; s.O = [bosse('poisson', (.045, .17, .075), M[i % 3], None, (0, 0, 0), extra=lambda W: np.c_[W[:, 0], W[:, 1] + .35 * (W[:, 1] > .8), W[:, 2] * (1 - .75 * np.exp(-((W[:, 1] - .72) / .22) ** 2))]) for i in range(n)]
    def pose(s, t):
        for o, p in zip(s.O, s.P): d = .35 * t; o.location = tuple(C0 + dc * (6 + 6 * p[0]) + la * ((p[1] - .5) * 11 + d * (1 if p[3] > .5 else -1)) + V3(0, 0, 1.2 + 2.6 * p[2] + .08 * math.sin(3 * t + 9 * p[3]))); a = math.atan2(la[1], la[0]) + math.pi / 2 + (0 if p[3] > .5 else math.pi); o.rotation_euler = (0, 0, a + .18 * math.sin(14 * t + 9 * p[0]))
SC = PC['sc']; LARGE = PLAN == 'r_large'
for i in range(26 if SC == 'terrier' else 0):   # couronne de débris de corail au bord du terrier
    a = 6.283 * (i + .5 * rq.random()) / 26; d = .92 + .30 * rq.random(); x, y = TR[0] + d * math.cos(a), TR[1] + d * math.sin(a); k = .05 + .13 * rq.random() ** 1.6
    if y < 1.75 and abs(x) < .62: k *= .35
    rocher(x, y, zs(x, y) + k * .3, k, M_DB[rq.choice(3, p=[.55, .25, .2])], 50 + i, (1.35, 1, .75))
neige(60 if LEG else 300, (11, 12, 6), (-5.5, -6, .1), .003, .010, (.30, .48, .50), rq); ciel((.052, .286, .39), (.10, .46, .62), .75); soleil_eau(1.35, (.85, 1, .97), (.35, -.38, 0), 1.5, .55, 2.5); cy_ = PC['c'][1] + 1.05
lampe((-4.2, cy_ - 6, 5), (0, cy_ - .3, .8), 2.4, 250, (1, .95, .86)); lampe((3.4, cy_ + 3.6, 4.6), (0, cy_, .8), 1.6, 330, (.70, .95, 1)); PC['p'][0] > 0 and lampe((4.6, cy_ - 5.5, 4.4), (0, cy_, .7), 2.4, 200, (1, .95, .86)); camera(PC, (1.4, 17)); CD = PC.get('cd', dict(r_marche=[(1.18, -1.12, 2)], r_face=[(1.2, -1.15, 2)], r_sort=[(-1.2, -1.15, 2)], r_large=[(1.15, -1.15, 2)], r_menace=[(1.2, -1.15, 2)]).get(PLAN)); CD and cadre(FR, rq, PC['f'], CD, .5)
# ---------------------------------------------------------------- les proies
M_CR = carapace('carapace_c', .34, .40, .30, .55, 6, 34, 70, Subsurface_Weight=.12, Subsurface_Radius=(.05, .03, .02)); M_ON = matiere('oeil_n', (.010, .010, .014), .08, Coat_Weight=1.); M_CH = matiere_attr('chair', .30, Subsurface_Weight=.5, Subsurface_Radius=(.10, .06, .04), Coat_Weight=.5, Coat_Roughness=.2); realiste(M_CH, 6, 34, 80, .3, .35, rug=.3)
class Crabe:
    """petit crabe de récif : carapace large et bosselée, pinces, quatre paires de pattes ; marche de côté ; avant = -Y"""
    def __init__(s):
        s.r = vide('crabe'); W, F = sphere_q(110, 170); a = np.arctan2(W[:, 0], -W[:, 1]); ho = np.hypot(W[:, 0], W[:, 1]); av = lisse(.2, .9, -W[:, 1]); V = W * A3(.56, .42, .27); V[:, 0] *= 1 + .10 * lisse(-.6, .4, -W[:, 1]) - .16 * lisse(.1, 1, W[:, 1]); V[:, 2] = np.where(V[:, 2] < 0, V[:, 2] * .62, V[:, 2])
        dent = np.maximum(0, np.sin(np.abs(a) * 11.5 - 1.2)) ** 2 * lisse(.45, .75, np.abs(a)) * lisse(1.75, 1.5, np.abs(a)) * np.exp(-(W[:, 2] / .22) ** 2); front = np.maximum(0, np.cos(a * 9)) * lisse(.42, .30, np.abs(a)) * np.exp(-(W[:, 2] / .2) ** 2); V[:, :2] += W[:, :2] * (.075 * dent + .045 * front)[:, None]
        reg = np.exp(-((np.abs(V[:, 0]) - .13) / .035) ** 2) * lisse(.30, .05, np.abs(V[:, 1])) * (W[:, 2] > 0) + np.exp(-((V[:, 1] - .10 - .3 * V[:, 0] ** 2) / .03) ** 2) * lisse(.42, .2, np.abs(V[:, 0])) * (W[:, 2] > 0); V[:, 2] += -.018 * reg + .016 * np.maximum(0, bruit(W, 9, 2)) * (W[:, 2] > .1) + .012 * np.maximum(0, bruit(W, 23, 5)) * (W[:, 2] > .1)
        n = len(V); s.c1, s.c2, s.c3 = A3(.235, .060, .030), A3(.46, .20, .085), A3(.70, .56, .38); c = mx(T1(s.c1, n), T1(s.c2, n), lisse(-.1, .6, bruit(W, 3.1, 3))); c = mx(c, T1(s.c3, n), .85 * lisse(.42, .62, bruit(W, 7.5, 6))); c = mx(c, c * .45, .8 * reg.clip(0, 1)); c = mx(c, T1(s.c3, n), .85 * lisse(-.15, -.45, W[:, 2])); c = mx(c, T1(s.c3, n), .7 * dent); s.B = peau('carap', V, F, c, s.r, M_CR); s.L = Tuyaux(s.r, M_CR, 32, 28); s.O = []
        for c_ in (-1, 1): o = bosse('oeilc', (.050, .050, .058), M_ON, s.r, (0, 0, 0)); s.O.append((o, c_))
        s.so = None
    def pose(s, t, pos, lacet=0., ph=0., garde=0., z=.29):   # ph : avancée des pattes ; garde : pinces levées
        q = qz(lacet); s.r.rotation_mode = 'QUATERNION'; s.r.rotation_quaternion = q; z0 = zs(pos[0], pos[1]); s.r.location = (pos[0], pos[1], z0 + z + .012 * math.sin(2.2 * t)); L = []; R = np.array(q.to_matrix()); Z = np.array(s.r.location)
        for i in range(4):
            for c in (-1, 1):
                h = V3(c * (.40 - .05 * abs(i - 1)), -.14 + .13 * i, -.07); a, lv = foulee(ph + .5 * ((i + (c > 0)) % 2), .15, .11); an = (-.42, -.08, .28, .72)[i]; w = V3(c * math.cos(an) * (.98 - .06 * i) + a, .02 + math.sin(an) * .95, 0) + V3(0, h[1] * .4, 0); g = R @ w + Z; p = V3(w[0], w[1], zs(g[0], g[1]) + .015 + lv - Z[2]); k = h * .58 + p * .42; k[2] = .20 + .5 * lv - .03 * i; m = k * .42 + p * .58; m[2] = .05 * (1 - i * .1) + .3 * lv - .02; L += segs([h, k, m, p], (.072, .058, .040), 1.05)
        n1 = len(L)
        for c in (-1, 1):
            h = V3(c * .34, -.24, -.06); e = V3(c * (.62 + .10 * garde), -.42, .0 + .22 * garde); w = V3(c * (.46 + .22 * garde), -.66 - .04 * garde, .02 + .30 * garde + .015 * math.sin(1.9 * t + c)); d = V3(-c * (.80 - .55 * garde), -.55, .05 + .55 * garde); d = d / np.linalg.norm(d); L += segs([h, e, w], (.085, .088)); up = V3(0, 0, 1.) - d * d[2]; up /= np.linalg.norm(up); mu = w + d * .30; ou = .05 + .05 * garde + .03 * math.sin(1.3 * t + 2 * c) ** 2
            L.append(([tuple(w - d * .03), tuple(w + d * .16 + up * .01), tuple(mu)], ([0, .12, .45, .8, 1], [.06, .118, .150, .125, .07]), (.72, 1))); L.append(([tuple(mu - up * .055 - d * .06), tuple(mu + d * .12 - up * .075), tuple(mu + d * .27 - up * .02)], ([0, .3, .8, 1], [.070, .058, .030, .008]), (.8, 1))); L.append(([tuple(mu + up * .070 - d * .06), tuple(mu + d * .12 + up * (.085 + ou)), tuple(mu + d * .26 + up * (.02 + ou))], ([0, .3, .8, 1], [.056, .052, .028, .007]), (.8, 1)))
        n2 = len(L)
        for i in range(4): c = -1 if i % 2 else 1; j = i // 2; b = V3(c * (.05 + .03 * j), -.38 + .02 * j, -.08); L.append(([tuple(b), tuple(b + V3(c * .015, -.05, -.07)), tuple(b + V3(-c * .02, -.03 - .02 * math.sin(5 * t + i), -.14))], ([0, .5, 1], [.030, .038, .012]), (.7, 1)))
        for c in (-1, 1): L.append(([(c * .13, -.36, .03), (c * .16, -.42, .07), (c * .175, -.445, .12)], ([0, .5, 1], [.030, .028, .034]), (1, 1)))
        for o, c in s.O: o.location = (c * .178, -.450, .150 + .006 * math.sin(2 * t + c)); o.rotation_euler = (.2, c * .25, 0)
        doigt = np.isin(np.arange(len(L)), [n1 + 5 * a_ + b_ for a_ in (0, 1) for b_ in (3, 4)])
        def coul(V, u, k_): n = len(V); c = mx(T1(s.c1, n), T1(s.c2, n), lisse(-.2, .5, bruit(V, 5, 3))); c = mx(c, T1(s.c3, n), .8 * lisse(.35, .6, bruit(V, 11, 6))); c = mx(c, T1(s.c3, n), .55 * (k_ < n1) * lisse(.80, .95, u)); return mx(c, T1((.035, .022, .018), n), .92 * doigt[k_] * lisse(.25, .55, u))
        s.L.pose(L, coul)
class Escargot:
    """escargot de mer : coquille en spirale (qui peut éclater), pied charnu et tentacules ; pointe vers +Y"""
    def __init__(s, eclats=False):
        nl, na = (900, 96) if eclats else (400, 48); L = np.linspace(0, .94, nl); th = L * 2 * math.pi * 5.2 - .9; R = .40 * (1 - L) ** 1.25 + .004; C = np.stack([R * .62 * np.cos(th), .78 * L ** .85 - .1, R * .62 * np.sin(th)], 1); a = np.linspace(0, 2 * np.pi, na, endpoint=False); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); A_ = np.cross(T_, [0, 1., 0]); A_ /= np.linalg.norm(A_, axis=1, keepdims=True); B_ = np.cross(A_, T_); cote = (1 + .12 * np.exp(-L * 90) + .05 * np.cos(th * 9))[:, None] + .035 * np.sin(a * 9)[None]; V = (C[:, None] + (R * .50)[:, None, None] * (A_[:, None] * np.cos(a)[None, :, None] + B_[:, None] * np.sin(a)[None, :, None]) * cote[..., None]).reshape(-1, 3); F = anneaux(nl, na); s.V = V
        c = mx(T1((.66, .53, .38), len(V)), T1((.30, .14, .07), len(V)), lisse(.05, .55, np.repeat(np.sin(th * 4), na) * .5 + .7 * bruit(V, 7, 1))); c = mx(c, T1((.80, .70, .56), len(V)), .7 * lisse(.35, .6, bruit(V, 15, 4))); c = mx(c, T1((.20, .24, .10), len(V)), .45 * lisse(.2, .6, bruit(V, 4, 8)) * lisse(-.1, .3, V[:, 2])); M_ = realiste(matiere_attr('coq', .38, Coat_Weight=.35), 5, 34, 110, .3, .20); s.r = vide('escargot'); s.r.rotation_mode = 'XYZ'; s.E = []; s.pi = None
        if eclats:   # la zone du choc est faite de morceaux qui s'emboîtent avant l'éclatement ; brise(point) les prépare
            s.F, s.c, s.M = F, c, M_; s.B0 = peau('intacte', V, F, c, s.r, M_)
        else: s.B = peau('coquille', V, F, c, s.r, M_)
        W, FF = sphere_q(50, 90); Vp = W * A3(.27, .46, .10); Vp[:, 2] = np.where(Vp[:, 2] < 0, Vp[:, 2] * .35, Vp[:, 2]); s.V0 = Vp + V3(.02, -.16, -.33); cp = mx(T1((.34, .25, .15), len(W)), T1((.10, .075, .05), len(W)), lisse(.0, .5, bruit(W, 9, 2))); s.P = peau('pied', s.V0, FF, mx(cp, T1((.62, .52, .36), len(W)), .6 * lisse(.35, .6, bruit(W, 16, 5))), s.r, M_CH); s.T = Tuyaux(s.r, M_CH, 32, 24); Vc = W * A3(.21, .30, .20) + V3(.0, .02, -.02); s.K = peau('corps_m', Vc, FF, mx(T1((.62, .30, .20) if eclats else (.30, .23, .14), len(W)), T1((.36, .13, .09) if eclats else (.09, .07, .05), len(W)), lisse(0, .5, bruit(W, 6, 2))), s.r, M_CH); s.K['dedans'] = 1
    def brise(s, pi, ray=.40, nb=26):   # pi : point du choc, repère de la coquille
        g = np.random.default_rng(12); s.pi = pi; Ce = s.V[s.F].mean(1); d = np.linalg.norm(Ce - pi, axis=1) + .05 * bruit(Ce, 9, 3); dedans = np.linalg.norm(Ce[:, [0, 2]], axis=1) < .17; z = (d < ray) & ~dedans; I = np.where(z)[0]; G = Ce[g.choice(I, nb, replace=False)]; q = np.argmin(np.linalg.norm(Ce[I][:, None] * 1. + .010 * np.stack([bruit(Ce[I], 17, k) for k in range(3)], 1)[:, None] - G[None], axis=2), 1)
        la_ = np.full(len(s.F), -1); la_[I] = q; ed_ = np.sort(np.concatenate([s.F[:, [a, (a + 1) % 4]] for a in range(4)]), 1); fa_ = np.tile(np.arange(len(s.F)), 4); o_ = np.lexsort((ed_[:, 1], ed_[:, 0])); ed_, fa_ = ed_[o_], fa_[o_]; m_ = np.where((ed_[1:] == ed_[:-1]).all(1) & (la_[fa_[1:]] != la_[fa_[:-1]]))[0]; b = ed_[m_]; b = np.concatenate([b, b[:, ::-1]]); s.V = s.V.copy()   # bords de cassure lissés
        for _ in range(14): so_ = np.zeros_like(s.V); nb_ = np.zeros(len(s.V)); np.add.at(so_, b[:, 0], s.V[b[:, 1]]); np.add.at(nb_, b[:, 0], 1); j = nb_ > 1; s.V[j] = .5 * s.V[j] + .5 * so_[j] / nb_[j, None]
        def bout(nom, fi, ep): f = s.F[fi]; u, inv = np.unique(f, return_inverse=True); V = s.V[u]; o_ = V.mean(0); o = peau(nom, V - o_, inv.reshape(-1, 4), s.c[u], s.r, s.M); m = o.modifiers.new('e', 'SOLIDIFY'); m.thickness = ep; m.offset = -1; o.location = o_; o.rotation_mode = 'XYZ'; return o, o_
        s.B, _ = bout('coquille', np.where(~z)[0], .035)
        for k in range(nb):
            fi = I[q == k]
            if len(fi) < 3: continue
            o, o_ = bout('eclat', fi, .032); n = o_ * A3(1, .25, 1); n /= np.linalg.norm(n) + 1e-9; de = o_ - pi; v = n * (.55 + .9 * g.random()) + de * 1.4 + g.normal(size=3) * .28; s.E.append((o, o_, v, g.normal(size=3) * 5, float(np.linalg.norm(de)), g.random()))
    def eclate(s, u, fend=0.):   # u : secondes depuis l'éclatement (< 0 : intact) ; fend : 0 à 1, fissures
        s.B0.hide_render = bool(fend > 0 or u > 0); s.B.hide_render = not s.B0.hide_render
        for o, o_, v, w, de, h in s.E:
            o.hide_render = s.B.hide_render; u_ = max(0., u - .10 * de - .05 * h); k = (1 - math.exp(-1.9 * u_)) / 1.9; n = o_ * A3(1, .3, 1); n = n / np.linalg.norm(n); p = o_ + n * .012 * fend * (.4 + h) + v * k * .95; M = np.array(s.r.matrix_world)[:3, :3]; tombe = -.10 * u_ ** 1.6; p = p + M.T @ V3(0, 0, tombe); o.location = tuple(p); o.rotation_euler = tuple(w * k * .55 + V3(.05, .03, .04) * fend * (h - .5)); 
    def pose(s, t, loc, rot, pied=1.):
        s.r.location = loc; s.r.rotation_euler = rot; s.P.hide_render = bool(pied <= 0)
        if pied > 0: on = s.V0.copy(); bo = np.hypot(on[:, 0] / .27, (on[:, 1] + .16) / .46); on[:, 2] += .012 * np.sin(on[:, 1] * 26 + 3.2 * t) * lisse(.6, 1, bo); on[:, 0] *= 1 + .05 * np.sin(1.4 * t + on[:, 1] * 5); maj(s.P, on)
        s.T.pose([([(c * .07, -.52, -.30), (c * .11, -.68, -.24 + .02 * math.sin(1.2 * t + c)), (c * (.15 + .03 * math.sin(1.6 * t + c)), -.86, -.20 + .04 * math.sin(1.1 * t + 2 * c))], ([0, .5, 1], [.034, .022, .008]), (1, 1)) for c in (-1, 1)] + [([(0, -.38, -.30), (.01, -.60, -.23), (.015 + .03 * math.sin(.9 * t), -.76, -.10)], ([0, .5, .92, 1], [.075, .050, .040, .028]), (1, 1)), ([(0, -.20, -.28), (0, -.44, -.29), (0, -.60, -.31)], ([0, .5, .85, 1], [.09, .10, .075, .02]), (1.1, 1))], lambda V, u, k_: mx(T1((.42, .30, .17), len(V)), T1((.10, .07, .05), len(V)), .5 + .5 * np.sign(np.sin(u * 34)))); s.T.o.hide_render = bool(pied <= 0)
M_BU = m_gelee('bulle', (.75, .93, 1.), (.62, .90, 1.), .05, .80, 1.9, .22); M_FL = bpy.data.materials.new('flash'); M_FL.use_nodes = True; n_ = M_FL.node_tree; em_ = n_.nodes.new('ShaderNodeEmission'); em_.inputs[0].default_value = (.75, .90, 1, 1); em_.inputs[1].default_value = 40; n_.links.new(em_.outputs[0], n_.nodes['Material Output'].inputs[0])
class Bulle:
    """bulle de cavitation : vide argenté aplati entre la massue et la coquille, écume autour, éclair minuscule, puis fines bulles qui montent"""
    def __init__(s):
        W, F = sphere_q(70, 100); s.W = W; s.B = peau('cavite', W * .01, F, T1((.8, .9, 1), len(W)), None, M_BU); g = np.random.default_rng(3); s.G = []; s.f = bosse('eclair', (1, 1, 1), M_FL, None, (0, 0, 0)); l = bpy.data.lights.new('eclair', 'POINT'); l.color = (.7, .88, 1); l.shadow_soft_size = .03; s.l = bpy.data.objects.new('eclair_l', l); col.objects.link(s.l)
        for i in range(24 if LEG else 90): d = g.normal(size=3); d /= np.linalg.norm(d); s.G.append((bosse('ecume', (1, 1, 1), M_BU, None, (0, 0, 0)), d, g.random(4)))
    def pose(s, t, p, r, ecl=0., apres=-1.):   # r : rayon ; ecl : éclair 0..1 ; apres : secondes depuis l'effondrement
        W = s.W; q = 1 + .10 * bruit(W, 2.3, 3 + 2.2 * t) + .05 * bruit(W, 6, 5 * t); maj(s.B, np.asarray(p) + W * A3(1.05, .72, 1.08) * (max(r, 1e-4) * q)[:, None]); s.B.hide_render = bool(r < .004); s.f.location = tuple(p); s.f.scale = (max(1e-4, .013 * ecl),) * 3; s.f.hide_render = bool(ecl <= 0); s.l.location = tuple(np.asarray(p) + V3(-.12, -.02, .05)); s.l.data.energy = 2.2 * ecl
        for o, d, h in s.G:
            if apres < 0: k = r * (1.0 + .22 * h[0]); x = np.asarray(p) + d * A3(1.05, .72, 1.08) * k; e = (.006 + .022 * h[1] ** 3) * min(1, r / .12) * (r > .02)
            else: e = (.005 + .020 * h[1] ** 3) * min(1, apres / .08) * max(0, 1 - apres / (1.6 + 2.5 * h[2])); w = (1 - math.exp(-3.5 * apres)) * (.12 + .45 * h[0]); x = np.asarray(p) + d * w + V3(.05 * math.sin(3 * apres + 6 * h[3]), 0, (.10 + .22 * h[1]) * apres)
            o.location = tuple(x); o.scale = (max(e, 1e-4),) * 3; o.hide_render = bool(e < 2e-4)
# ---------------------------------------------------------------- scènes
import base1
from scipy.interpolate import PchipInterpolator
def tuyau_d(P, ray, n=48, m=16, ecr=(1, 1), up=(0, .3, 1.)):   # membres arrondis : profil sans cassure, bouts bombés
    u = .5 - .5 * np.cos(np.pi * np.linspace(0, 1, n)); u = .5 * u + .5 * np.linspace(0, 1, n); C = bezier(P, 4 * n); w = np.linspace(0, 1, 4 * n); C = np.stack([np.interp(u, w, C[:, k]) for k in range(3)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; A = np.cross(T, np.array(up)); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T); r = PchipInterpolator(*ray)(u); e = .10; b = np.minimum(1, np.minimum(u, 1 - u) / e); r = np.maximum(r * np.sqrt(np.clip(1 - (1 - b) ** 2, 0, 1)), .0015); a = np.linspace(0, 2 * np.pi, m, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] * ecr[0] + B[:, None] * np.sin(a)[None, :, None] * ecr[1])).reshape(-1, 3)
base1.tuyau = tuyau_d
AVANT = set(o.name for o in bpy.data.objects); K_ = Mante() if PLAN not in ('r_crabeg', 'r_escargot') else None; BC = Banc() if LARGE else None; CR = Crabe() if SC == 'crabe' else None; ES = Escargot(SC in ('choc', 'mange')) if SC in ('choc', 'mange', 'escargot') else None; BU = Bulle() if SC == 'choc' else None
def sortie(avance):   # chemin du terrier : le corps suit la tête, du fond du trou jusqu'au sable
    y0, x0 = TR[1], TR[0]; Q = bezier([(x0, y0 + 2.2, -3.9), (x0, y0 + .75, -2.5), (x0, y0 + .22, -1.35), (x0, y0 - .02, -.55), (x0, y0 - .42, .22), (x0, y0 - 1.05, .46), (x0, y0 - 2.0, .36), (x0, y0 - 5., .34)], 900); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    def f(t, S): a = avance(t); u = a - S; P = np.stack([np.interp(u, l, Q[:, k]) for k in range(3)], 1); k = lisse(1.55, 0, S) * lisse(4.3, 6.0, a); P[:, 2] += .80 * k * lisse(-.9, .1, P[:, 2]); P[:, 0] += .05 * np.sin(1.1 * t + S * 1.2) * lisse(4.2, 5.5, u); return P
    return f
CY = {}
def temps(t):   # scène du choc : (massue 0..1, rayon de la bulle, éclair, secondes après l'effondrement, fissures, secondes d'éclatement, recul)
    if PLAN == 'r_frappe': c = E(t, (1.18, 0), (1.25, 1), (1.42, 1), (2.0, 0)); return c, .15 * E(t, (1.24, 0), (1.29, 1), (1.36, 1), (1.40, 0)), float(1.39 <= t < 1.43), t - 1.41, E(t, (1.24, 0), (1.26, 1)), t - 1.40, E(t, (1.25, 0), (2.0, 1))
    if PLAN == 'r_ralenti': c = E(t, (.7, 0), (3.2, 1)); return c, .10 * E(t, (3.2, 0), (4.0, 1)), 0., -1., E(t, (3.2, 0), (3.5, 1)), -1., 0.
    if PLAN == 'r_bulle': c = E(t, (-.4, .55), (.45, 1), (2.3, .86), (7., .74)); r = .175 * E(t, (.42, 0), (2.1, 1)) * (1 - E(t, (3.70, 0), (4.16, 1))); return c, r, float(4.13 <= t < 4.22), t - 4.19, E(t, (.42, 0), (.9, .5), (4.15, .5), (4.3, 1)), (t - 4.22) * .55, .25 * E(t, (4.2, 0), (6, 1))
    if PLAN == 'r_onde': c = E(t, (-1, .86), (.9, .84), (4.5, .5)); r = .175 * (1 - E(t, (.15, 0), (.62, 1))); return c, r, float(.60 <= t < .69), t - .66, 1., (t - .68) * .60, .5 * E(t, (.68, 0), (3.5, 1))
def pose(t):
    BC and BC.pose(t); z = zs(0, .6) + .02
    if SC == 'marche': v = .45; ph = (.55 if PLAN == 'r_dos' else .8) * t; K_.pose(t, (0, .75 - v * ph, z), qz(.03 * math.sin(.8 * t)), garde=.3 + .3 * math.sin(1.1 * t), pas=ph, regard=.8, dresse=.94 + .04 * math.sin(1.2 * t), sol_=zs)
    if SC == 'face': K_.pose(t, (0, .03 * math.sin(.9 * t), z), qz(.05 * math.sin(.7 * t + .5)), garde=.3 + (.45 if PLAN == 'r_sous' else .25) * math.sin(1.5 * t), pas=.05 * math.sin(.8 * t), regard=1.15 if PLAN == 'r_yeux' else .9, dresse=1. + .03 * math.sin(1.2 * t), sol_=zs)
    if SC == 'menace': c1 = E(t, (1.30, 0), (1.36, 1), (1.46, 1), (1.85, 0)); c2 = E(t, (2.05, 0), (2.11, 1), (2.21, 1), (2.6, 0)); e = E(t, (.1, .1), (.9, 1), (3.0, 1), (3.7, .35)); K_.pose(t, (0, -.08 * (c1 + c2) + .05 * math.sin(1.3 * t), z), qz(.06 * math.sin(1.0 * t)), coup=c1, coup2=c2, garde=.5 * e, ecart=e * (1 - .7 * max(c1, c2)), pas=.35 * math.sin(.9 * t), regard=.6, dresse=1. + .10 * e, sol_=zs)
    if SC == 'terrier':
        A_ = (lambda t: E(t, (.15, 3.75), (1.3, 4.95), (1.9, 5.05), (3.9, 7.35))) if PLAN == 'r_sort' else (lambda t: 5.15 + .16 * math.sin(.75 * t) + .10 * math.sin(1.7 * t + 1)); K_.chemin = sortie(A_); a = A_(t); K_.pose(t, garde=.2 + .25 * math.sin(1.2 * t), pas=a / .45 * .5, regard=.9, sol_=zs)
    if SC == 'crabe':
        if PLAN == 'r_crabe': x = E(t, (0, 0), (.45, .02), (3.0, 5.6)); f = E(t, (.0, .5), (.35, 1), (.8, .4)); CR.pose(t, (-.1 + x, -.5 + .25 * x * .3, 0), .10 - .1 * f, -x / .48 + .1 * t, f, .29 + .05 * f); K_.pose(t, (-.55, 4.3 - .30 * t, z), qz(.05), garde=.6, pas=.66 * t, regard=.8, dresse=1.02, sol_=zs)
        else: CR.pose(t, (.10 * math.sin(.55 * t), 0, 0), .35 + .05 * math.sin(.8 * t), -.2 * math.sin(.55 * t), .12 + .10 * math.sin(1.1 * t), .28)
    if SC == 'escargot': y = .22 - .085 * t; ES.pose(t, (0, y, zs(0, y) + .37 + .010 * math.sin(2.1 * t)), (.03 * math.sin(1.7 * t), .06 * math.sin(1.3 * t), .30))
    if SC == 'choc':
        c, r, fl, ap, fe, ec, re = temps(t); g = E(t, (.2, 0), (1.0, 1)) if PLAN == 'r_frappe' else 1.; K_.pose(t, (0, .10 - .14 * c, z), qz(0), coup=c, garde=g * (1 - c), pas=.05 * t if PLAN == 'r_frappe' else 0., regard=.4, dresse=.74, sol_=zs)
        L0 = V3(-.24, -2.56, zs(-.24, -2.56) + .43); R0 = V3(-.10, .10, 2.55)
        ES.pose(t, tuple(L0 + V3(0, -.30 * re, .03 * math.sin(math.pi * min(1, re)))), tuple(R0 + V3(.30 * re, .1 * re, .45 * re)), 0); bpy.context.view_layer.update()
        if ES.pi is None: ES.brise(V3(*(ES.r.matrix_world.inverted() @ Vector(PB_))))
        ES.eclate(ec, fe); BU.pose(t, PB_, r, fl, ap)
    if SC == 'mange':
        m = .5 + .5 * math.sin(2.4 * t); K_.pose(t, (0, .10 + .02 * math.sin(1.1 * t), z), qz(.03 * math.sin(.9 * t)), garde=.9 + .5 * m, pas=.02 * math.sin(t), regard=.8, dresse=.60 + .03 * math.sin(1.7 * t), sol_=zs)
        if ES.pi is None: ES.brise(PI_)
        ES.pose(t, (.02, -2.10 + .02 * m, zs(0, -2.1) + .36 + .02 * m), (.35 + .10 * m, .12 * math.sin(1.2 * t), 1.35 + .05 * math.sin(1.7 * t)), 0); bpy.context.view_layer.update(); ES.eclate(9., 1.)
        if not CY: CY['p'] = [(3 * rq.random() - 1.4, -2.9 + 1.2 * rq.random(), 6.28 * rq.random()) for _ in ES.E]
        M = ES.r.matrix_world.inverted()
        for (o, *_), (x, y, a) in zip(ES.E, CY['p']): o.location = M @ Vector((x * .5, y, zs(x * .5, y) + .03)); o.rotation_euler = (a, a * 2, a * 3)
PI_, PB_ = V3(-.05, .10, .36), V3(-.38, -2.17, .52)
if SC == 'choc' and 'SONDE' in os.environ: K_.pose(3., (0, -.04, zs(0, .6) + .02), qz(0), coup=1., dresse=.74, sol_=zs); print('SONDE Error massue', K_.po, zs(-.1, -2.86))
pose(0.); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
rendu(pose, ACTEURS, ombre=.6, marge=PC.get('marge', .10))
