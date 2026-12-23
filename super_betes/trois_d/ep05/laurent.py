# Laurent le loris lent (Nycticebus), forêt d'Asie du Sud-Est, la nuit : python laurent.py sortie/ plan mode images   (1 unité = 12 cm)
from arthro import *
studio.BR = (.012, .024, .030); LEVE = PLAN == 'bras'
PLANS = dict(
 branche=dict(cl='moyen', p=(-6.4, -5.6, 1.35), c=(0, .02, .62), f=88, d=.075, fl=(-.2, -.6, .8), s=3),
 gros=dict(cl='gros', p=(-2.6, -6.6, 1.15), c=(0, -.62, .84), f=125, d=.060, fl=(-.05, -.95, .86), s=4),
 bras=dict(cl='moyen', p=(-1.6, -8.2, 1.9), c=(0, 0, 1.05), f=70, d=.075, fl=(0, -.3, 1.4), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; FAU, BRU, PAL, SOM, GRI = A3(.300, .195, .115), A3(.175, .108, .062), A3(.56, .45, .335), A3(.060, .033, .018), A3(.33, .26, .19); LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1) * np.ones(len(P)))
def f_tete(P):
    d = ell(P, (0, .02, .02), (.270, .275, .240)); d = smin(d, ell(P, (0, -.235, -.075), (.085, .110, .070)), .085)
    for c in (-1, 1): d = smin(d, ell(P, (c * .135, -.10, -.085), (.115, .14, .10)), .08); d = np.maximum(d, -ell(P, (c * .122, -.300, .035), (.094, .10, .092))) if False else d
    return d
YO = np.array([.118, -.178, .036]); RY = .092; pres = lambda P, y: np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - np.array(y), axis=1)
def seg_(P, a, b): Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; a, b = V3(*a), V3(*b); u = np.clip((Q - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(Q - a - u[:, None] * (b - a), axis=1)
def t_tete(P):
    c = LI(P, FAU * 1.12, GRI, .5 + .5 * bruit(P, 5, 2)); c = mx(c, T1(PAL, len(P)), lisse(-.02, -.10, P[:, 2]) * .9); c = mx(c, T1(SOM, len(P)), .95 * np.maximum(lisse(RY * 1.75, RY * 1.35, pres(P, YO - A3(-.010, 0, -.004))), lisse(.062, .036, seg_(P, (.155, -.17, .10), (.045, .10, .27))) * .85)); return mx(c, T1(PAL * 1.35, len(P)), lisse(.042, .020, np.abs(P[:, 0])) * lisse(-.09, -.15, P[:, 1]) * lisse(-.09, -.03, P[:, 2]))
def t_corps(P):
    c = LI(P, FAU, BRU, .45 + .5 * bruit(P, 3, 1)); h = P[:, 2] if not LEVE else -P[:, 1]; c = mx(c, T1(PAL * .85, len(P)), (lisse(.45, .32, P[:, 2]) if not LEVE else lisse(.02, -.20, P[:, 1]) * lisse(.42, .2, np.abs(P[:, 0]))) * .85); dos = lisse(.070, .035, np.abs(P[:, 0])) * (lisse(.70, .80, P[:, 2]) if not LEVE else lisse(.10, .2, P[:, 1])); return mx(c, T1(SOM * 1.3, len(P)), .85 * dos)
M_MA = realiste(matiere_attr('main_l', .5, Subsurface_Weight=.25, Subsurface_Radius=(.03, .012, .006)), 8, 40, 60, .22, .7, rug=.5); RBR = .115
class Loris:
    """tête ronde, yeux immenses tournés vers l'avant cerclés de brun, laine épaisse, raie sombre sur le dos, mains en pince ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('loris'); r.rotation_mode = 'QUATERNION'
        if not LEVE: f = lambda P: smin(smin(ell(P, (0, .62, .60), (.345, .50, .335)), ell(P, (0, .05, .60), (.285, .46, .285)), .18), ell(P, (0, -.40, .70), (.20, .26, .20)), .14); B = ((-.6, -.85, .1), (.6, 1.35, 1.1)); sens = (0, 1, -.35)
        else: f = lambda P: smin(smin(ell(P, (0, .06, .42), (.385, .36, .42)), ell(P, (0, .02, .90), (.285, .265, .36)), .18), ell(P, (0, -.01, 1.20), (.19, .18, .18)), .14); B = ((-.6, -.6, -.15), (.6, .6, 1.5)); sens = lambda P: np.c_[.25 * P[:, 0], .30 * np.sign(P[:, 1]), -1. + 0 * P[:, 0]]
        s.Vc, F = sculpte(f, *B, .026); s.C = Piece('corps', s.Vc, F, t_corps, 100000, lambda P: .125 + .03 * bruit(P, 4, 7), sens, r, ray=.0027, meche=.9, couche=.55)
        T = s.T = vide('tete', r); s.Vt, F = sculpte(f_tete, (-.36, -.44, -.30), (.36, .40, .36), .0135); s.H = Piece('tete', s.Vt, F, t_tete, 80000, lambda P: .085 * (1 - .72 * lisse(-.06, -.26, P[:, 1])) * (1 - .55 * lisse(RY * 1.7, RY * 1.15, pres(P, YO))), lambda P: (P - V3(0, -.40, -.02)) + V3(0, .15, 0), T, chauve=lambda P: (pres(P, YO) < RY * 1.10) | (np.linalg.norm((P - V3(0, -.345, -.062)) / A3(1.15, 1, .9), axis=1) < .034), meche=.5, ray=.0022, couche=.6)
        V, F = sculpte(lambda P: np.maximum(np.maximum(smin(ell(P, (0, 0, 0), (.036, .026, .026)), ell(P, (0, .004, -.026), (.012, .018, .024)), .012), -ell(P, (.022, -.016, .001), (.009, .015, .007))), -ell(P, (-.022, -.016, .001), (.009, .015, .007))), (-.055, -.045, -.06), (.055, .04, .04), .0026); peau('nez', V, F, T1((.20, .085, .060), len(V)), T, realiste(matiere_attr('nez', .30, Coat_Weight=.7), 14, 70, 120, .2, .5)).location = (0, -.342, -.060)
        MI = m_iris('oeil_l', (.27, .115, .035), (.085, .032, .012), pup=.62, blanc=(.03, .016, .01)); s.Y = [oeil(T, (c * YO[0], YO[1], YO[2]), RY, MI, c, .36, (.045, .024, .014), 700, .009) for c in (-1, 1)]; s.O = []
        for c in (-1, 1):
            e = vide('oreille', T); e.location = (c * .235, .06, .115); e.rotation_euler = (.15, c * .35, c * .75); V, F = sculpte(lambda P: np.maximum(ell(P, (0, 0, .02), (.062, .026, .070)), -ell(P, (0, -.024, .024), (.044, .024, .050))), (-.09, -.06, -.08), (.09, .06, .12), .007); Piece('oreille', V, F, lambda P: T1(BRU * .9, len(P)), 3500, .040, (0, .2, .8), e, ray=.0016); s.O.append(e)
        tube('levre', [(-.062, -.285, -.112), (-.026, -.325, -.108), (0, -.336, -.098), (.026, -.325, -.108), (.062, -.285, -.112)], .0045, matiere('levre', (.055, .025, .02), .5), T); rv = np.random.default_rng(5); soies(T, [V3(c * (.03 + .03 * rv.random()), -.30 + .03 * rv.random(), -.075 - .03 * rv.random()) for c in (-1, 1) for _ in range(9)], [V3(c * 1., -.35 + .6 * rv.random(), -.35 + .6 * rv.random()) for c in (-1, 1) for _ in range(9)], np.full(18, .13), .0013, matiere('mou', (.05, .035, .025), .4), .3)
        s.M = [(k, c, Piece('patte', membre(*[(0, 0, i * .3) for i in range(3)] if False else s.os(k, c), s.R[k]), FM, lambda P: LI(P, FAU, GRI, .5 + bruit(P, 5)), 20000, .070, (0, .2, -1), r, ray=.0024)) for k in ('b', 'j') for c in (-1, 1)]; s.D = Tuyaux(r, M_MA, 12, 9)
    R = dict(b=([0, .3, .5, .8, 1], [.115, .080, .070, .055, .044]), j=([0, .3, .5, .8, 1], [.165, .115, .085, .062, .050]))
    def os(s, k, c, a=0., l=0., t=0.):
        if LEVE: return ((c * .21, 0, 1.06), (c * (.47 + .01 * math.sin(1.7 * t)), -.07, 1.42 + .02 * math.sin(1.3 * t)), (c * .085, -.13, 1.93 + .03 * math.sin(1.3 * t + .4))) if k == 'b' else ((c * .24, -.02, .28), (c * .50, -.36, .42), (c * .27, -.13, .12))
        return ((c * .19, -.20, .60), (c * .34, -.26 + .5 * a, .34 + .5 * l), (c * .10, -.52 + a, .175 + l)) if k == 'b' else ((c * .20, .72, .56), (c * .45, .46 + .5 * a, .38 + .4 * l), (c * .11, .82 + a, .175 + l))
    def main(s, p, D, c, serre=1., w=0.):   # pince qui enveloppe la branche : p au-dessus de l'axe, D direction de la branche
        D = V3(*D); La = np.cross(D, V3(0, 0, 1)); La /= np.linalg.norm(La); La = La * (1 if La @ V3(c, 0, 0) > 0 or abs(La[0]) < .3 else -1); ax = V3(p[0], p[1], p[2]) if False else V3(*s.axe(p)); R0 = RBR + .022; L = []
        for j in range(5):
            po = j == 0; sg = -1 if po else 1; av = (-.055 if po else (-.035 + .034 * (j - 1))); am = (1.6 if po else 2.05 - .12 * abs(j - 3)) * (.75 + .25 * serre); b = V3(*p) + D * av * .5; Q = [tuple(b)] + [tuple(ax + D * (av * 1.6) + (La * sg * math.sin(x) + V3(0, 0, math.cos(x))) * (R0 + .03 * (1 - serre))) for x in np.linspace(.35, am, 4)]; L.append((Q, ([0, .3, .8, .93, 1], [.030, .022, .019, .022, .010]), (1, 1)))
        return L
    axe = staticmethod(lambda p: (0, p[1], 0) if not LEVE else (p[0], 0, 0))
    def pose(s, t, tete=(0, 0, 0), clig=0, y=0., ph=None, regard_=(0, 0)):
        s.r.location = (0, y, 0); re = math.sin(2 * math.pi * t / 2.6); V = s.Vc.copy(); V[:, 0] *= 1 + .012 * re; V[:, 0] += .03 * math.sin(2 * math.pi * (ph or 0)) * np.sin(2.2 * V[:, 1] + 1.) * (0 if LEVE else 1); s.C.pose(V); s.T.location = (0, -.72, .86 + .006 * re) if not LEVE else (0, -.13, 1.40); s.T.rotation_euler = tete
        for i, e in enumerate(s.O): e.rotation_euler[0] = .15 + .2 * max(0, math.sin(1.4 * t + 2 * i)) ** 8
        for O in s.Y: regard(O, *regard_, .97 * (1 - clig), .86 * (1 - clig))
        L = []
        for k, c, p in s.M:
            a, l = (0, 0) if ph is None else foulee(ph + (.25 if k == 'b' else 0) + (.5 if c > 0 else 0), .17, .10); j = s.os(k, c, a, l, t); p.pose(membre(*j, s.R[k]))
            if LEVE and k == 'b':   # doigts joints au-dessus de la tête
                for i in range(5): h = V3(*j[2]); L.append(([tuple(h + V3(c * (.02 * (i - 2)), -.012 * i, 0)), tuple(h + V3(c * (.022 * (i - 2)) - c * .02, -.03, .075)), tuple(h + V3(c * (.012 * (i - 2)) - c * .075, -.045, .135))], ([0, .5, .85, 1], [.026, .020, .021, .010]), (1, 1)))
            else: L += s.main(j[2], (0, 1, 0) if not LEVE else (1, 0, 0), c if not LEVE else 1, 1 - min(1, l / .05))
        s.D.pose(L, lambda V, u, k_: LI(V, (.16, .085, .055), (.24, .15, .105), .5 + bruit(V, 10, 1)))
# ---------------------------------------------------------------- canopée la nuit : branche moussue, lianes, feuillage, clair de lune
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); M_EL = realiste(matiere_attr('ecorce_l', .85), 3, 16, 24, .45, 1.); brume(M_EL)
def branche(P, r0, r1, n=260, m=30): V = tuyau(P, ([0, 1], [r0, r1]), n, m); C = np.repeat(bezier(P, n), m, 0); V = C + (V - C) * (1 + .10 * bruit(V, 7, 1) + .06 * bruit(V, 19, 2))[:, None]; mo = lisse(-.1, .5, bruit(V, 2.2, 5) + .8 * ((V - C)[:, 2] / r0)); return V, mx(LI(V, (.055, .038, .024), (.16, .12, .08), .5 + .5 * bruit(V, 6, 3)), T1((.055, .080, .022), len(V)), .8 * mo), mo, (V - C) / r0
PB = [(0, -6.5, -.25), (0, -2.5, .0), (0, 0, 0), (0, 2.5, .0), (-.1, 6.5, .30)] if not LEVE else [(-6, .5, -.3), (-2, .0, .0), (0, 0, 0), (2, 0, .0), (6, .6, .4)]; V, c, mo, N = branche(PB, RBR, RBR); peau('branche', V, np.array(f_tuyau(260, 30)), c, None, M_EL); M_VG = m_vegetal('vg', .40, .30); q = rq.choice(len(V), 5200, p=mo / mo.sum()); g = np.hypot(V[q][:, 1 if not LEVE else 0] * .9, 0) > (.0 if False else 1.25); q = q[g]; soies(None, V[q], N[q] + rq.normal(size=(len(q), 3)) * .5, .025 + .05 * rq.random(len(q)), .0030, matiere('mousse_l', (.050, .085, .018), .7), .3)
TA = [(.020, .060, .016), (.034, .085, .022), (.055, .105, .030)]; RA = [rameau(M_VG, rq, TA, 12, 1., (.32, .115), (.10, .07, .045), .30, .95) for _ in range(5)]; FO = [fronde(M_VG, rq, TA, 26, 1., .24) for _ in range(3)]
for i, (y, h) in enumerate(((-2.2, .1), (-3.6, 0), (2.4, .1), (3.6, .1), (-4.6, 0), (4.8, .2))):
    p = (0, y, h) if not LEVE else (y, 0, h)
    for j in range(3 if abs(y) > 3 else 0): pose_r(RA[rq.integers(5)], p, (rq.normal(), rq.normal(), .7), .7 + .4 * rq.random(), rq)
p = (.0, 3.3, .1) if not LEVE else (3.0, .05, .08); fougere(*p, .8, FO, rq, 9)
for i in range(13): q = 5 + 15 * rq.random(); p = C0 + dc * q + la * ((i % 7) / 6 - .5 + .08 * rq.normal()) * q * 1.2; r_ = .15 + .45 * rq.random(); tronc_([(p[0], p[1], -8), (p[0] + .3 * rq.normal(), p[1], 1), (p[0] + 1.2 * rq.normal(), p[1], 10)], r_ * 1.15, r_, M_EL, 60, 22, .16)
for i in range(120): q = 3.2 + 15 * rq.random() ** 1.2; p = C0 + dc * q + la * (rq.random() - .5) * (3 + q * 1.3); buisson(p[0], p[1], -3.2 + 7.5 * rq.random(), 1.3, 1.2, RA, rq, 14, 1.3 + .05 * q)
for i in range(7): w = (rq.random() - .5) * 7; q = 1.2 + 4 * rq.random(); p = C0 + dc * q + la * w; tronc_([(p[0], p[1], 5), (p[0] + .3 * rq.normal(), p[1], 1), (p[0] + .5 * rq.normal(), p[1], -4)], .028, .022, M_EL, 60, 8, .2)
ciel((.004, .007, .010), (.085, .150, .220), .95); lampe((-3.6, -6.4, 4.4), tuple(C0), 1.6, 720 if not LEVE else 800, (1, .94, .84)); lampe((3.6, 4.6, 4.8), tuple(C0), 1.4, 1300, (.55, .74, 1)); lampe((-5.5, 3.5, 3.0), tuple(C0), 1.4, 520, (.50, .72, 1)); camera(PC, (3, 26)); cadre(RA, rq, PC['f'], dict(branche=[(1.15, 1.1, 4)], gros=[(1.2, -1.15, 3)], bras=[(1.22, 1.15, 3)])[PLAN], .75)
AVANT = set(o.name for o in bpy.data.objects); L_ = Loris(); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    k = E(t, (.8, 0), (1.7, 1), (2.9, 1), (3.6, 0)); ca = math.atan2(PC['p'][0], -PC['p'][1])
    if PLAN == 'branche': f = .16; ph = .1 + f * t; L_.pose(t, (.05, 0, -.75 * k - .12), cli(t, 2.2), .25 - 2 * .17 / .62 * f * t, ph, (0, 0)); return
    if PLAN == 'bras': L_.pose(t, (.10 + .05 * math.sin(1.1 * t), .06 * math.sin(.8 * t), -.14 + .10 * math.sin(.9 * t)), cli(t, 1.4)); return
    L_.pose(t, (.04 + .04 * math.sin(1.1 * t), .10 * math.sin(.9 * t), -.30 + .22 * (k - .5)), cli(t, 1.3, 3.1), 0, .15 + .02 * math.sin(t))
rendu(pose, ACTEURS)
