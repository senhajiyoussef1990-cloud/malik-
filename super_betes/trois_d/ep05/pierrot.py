# Pierrot le pitohui bicolore (Pitohui dichrous), forêt de montagne de Nouvelle-Guinée : python pierrot.py sortie/ plan mode images   (1 unité = 12 cm)
from oiseau_base import *
from arthro import soies
studio.BR = (.27, .36, .27)
PLANS = dict(
 pose=dict(cl='moyen', p=(-4.4, -8.2, 2.65), c=(.10, 0, 2.62), f=84, d=.062, fl=(0, -.2, 2.7), s=3),
 gros=dict(cl='gros', p=(-4.2, -6.0, 2.75), c=(.05, -.26, 2.86), f=122, d=.055, fl=(0, -.45, 2.95), s=4),
 chant=dict(cl='moyen', p=(-6.8, -5.6, 2.45), c=(.0, -.10, 2.66), f=88, d=.060, fl=(0, -.3, 2.8), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); OR, OF, NO = A3(.46, .135, .022), A3(.27, .070, .014), A3(.0085, .0070, .0065)
def tc(P, t, u, W): c = LI(P, OR, OF, .30 + .4 * bruit(P, 3, 1) + .35 * lisse(.75, .95, t)); k = lisse(-.30, -.40, P[:, 1] - .30 * np.clip(-P[:, 2] - .02, -.12, .3) + .03 * bruit(P, 9, 2)); return mx(c, T1(NO, len(P)), k)
def tt(P, t, u, W): return LI(P, NO, NO * 2.2, .3 + .5 * lisse(.7, .95, t))
te = uni(NO * 1.6, NO * 3.2, .8); teo = uni(NO * 1.5, NO * 3, .8)
SP = espece(tc, tt, te, teo, uni(NO * 1.4, NO * 2.6, .85), queue=(.74, .08, 10, .068), leve=.05, leve_t=.09, fond=(.16, .045, .010), fond_t=(.006, .005, .005), nc=5600, rt=.195, bec=dict(p=(0, -.200, -.020), L=.215, l=.072, h=.082, crochet=.20, fuse=.72, coul=((.020, .018, .018), (.035, .030, .028)), mat=realiste(matiere_attr('bec_p', .34, Coat_Weight=.2), 9, 40, 60, .15, .2)), oeil=((.106, -.112, .034), .042), **duo_yeux('p', (.20, .045, .020), (.07, .016, .008), .50, (.012, .010, .010), (.014, .012, .011)), **pattes_z((.030, .026, .026), (.02, .018, .016), 'p'))
# ---------------------------------------------------------------- forêt de nuages : branche moussue, orchidées, fougères, brume
dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); M_EL = realiste(matiere_attr('ecorce_l', .85), 3, 16, 24, .45, 1.); brume(M_EL); M_VG = m_vegetal('vg', .40, .38)
def branche(P, r0, r1, n=260, m=30): V = tuyau(P, ([0, 1], [r0, r1]), n, m); C = np.repeat(bezier(P, n), m, 0); V = C + (V - C) * (1 + .12 * bruit(V, 6, 1) + .07 * bruit(V, 17, 2))[:, None]; mo = lisse(-.2, .5, bruit(V, 2.2, 5) + .8 * ((V - C)[:, 2] / r0)); return V, mx(LI(V, (.055, .040, .026), (.19, .15, .10), .5 + .5 * bruit(V, 6, 3)), T1((.060, .095, .022), len(V)), .85 * mo), mo, (V - C) / r0
BP = [(-4.6, 1.0, 1.55), (-2.0, .30, 2.02), (-.6, .02, 2.14), (.6, -.02, 2.18), (2.0, .15, 2.36), (4.6, .9, 3.1)]; V, c, mo, N = branche(BP, .125, .085); peau('branche', V, np.array(f_tuyau(260, 30)), c, None, M_EL); bz = bezier(BP, 260); pied = lambda x: tuple(bz[int(np.argmin(np.abs(bz[:, 0] - x)))] + V3(0, 0, .108)); q = rq.choice(len(V), 9000, p=mo / mo.sum()); q = q[(np.abs(V[q][:, 0]) > .30) | (N[q][:, 2] < -.2)]; soies(None, V[q], N[q] + rq.normal(size=(len(q), 3)) * .5, .04 + .07 * rq.random(len(q)), .0045, matiere('mousse_p', (.085, .150, .025), .7), .3)
TA = [(.035, .095, .020), (.060, .135, .030), (.105, .175, .045)]; RA = [rameau(M_VG, rq, TA, 12, 1., (.30, .085), (.11, .08, .05), .28, .95) for _ in range(5)]; FO = [fronde(M_VG, rq, TA, 28, 1., .22) for _ in range(4)]
for x in (-2.5, 1.75, 3.1): p = pied(x); fougere(p[0], p[1] + .05, p[2] - .04, .75, FO, rq, 8)
for x in (-3.4, 2.6, 3.8): [pose_r(RA[rq.integers(5)], pied(x), (rq.normal(), rq.normal(), .8), .8 + .5 * rq.random(), rq) for _ in range(3)]
for i in range(15): q = 7 + 20 * rq.random(); p = C0 + dc * q + la * ((i % 8) / 7 - .5 + .06 * rq.normal()) * q * 1.2; r_ = .18 + .35 * rq.random(); P_ = [(p[0], p[1], -6), (p[0] + .3 * rq.normal(), p[1], 3), (p[0] + 1.3 * rq.normal(), p[1], 13)]; V = tuyau(P_, ([0, 1], [r_ * 1.2, r_ * .9]), 80, 24); V = V + .06 * bruit(V, 1.6, i)[:, None]; peau('tronc', V, np.array(f_tuyau(80, 24)), mx(LI(V, (.06, .05, .035), (.19, .16, .11), .5 + .5 * bruit(V, 2.5, 3)), T1((.055, .090, .025), len(V)), lisse(-.1, .4, bruit(V, .9, 5)) * .8), None, M_EL)
for i in range(130): q = 6 + 22 * rq.random() ** 1.1; p = C0 + dc * q + la * (rq.random() - .5) * (4 + q * 1.3); buisson(p[0], p[1], -4 + 11 * rq.random(), 1.8, 1.7, RA, rq, 15, 1.5 + .05 * q)
for i in range(16): q = 9 + 12 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.2; H = 1 + 3 * rq.random(); tronc_([(p[0], p[1], -6), (p[0], p[1], H)], .16, .14, M_EL, 20, 10, .2); fougere(p[0], p[1], H, 2.6, FO, rq, 15)
ciel((.10, .15, .10), (.86, .95, .92), .95); lampe((-4.4, -6.0, 6.2), (0, -.2, 2.7), 2.2, 640, (1, .96, .88)); lampe((3.8, 3.8, 5.2), (0, 0, 2.7), 1.6, 900, (1, .93, .74)); lampe((-4.5, -1.5, 1.2), (0, 0, 2.7), 2.2, 110, (.85, .95, 1)); camera(PC, (5, 38)); cadre(RA, rq, PC['f'], dict(pose=[(-1.18, 1.12, 4)], gros=[(1.2, -1.15, 3)], chant=[(1.18, 1.1, 4)])[PLAN], .6)
AVANT = set(o.name for o in bpy.data.objects); O_ = Oiseau(SP); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    sa = lambda a, b: E(t, (a, 0), (a + .10, 1), (b, 1), (b + .10, 0)); tr = .50 * sa(.6, 1.3) - .45 * sa(1.8, 2.6); lac = .55 if PLAN != 'chant' else .15; base = V3(*pied(0)) + V3(0, .03, .40); av = V3(.25, -.97, 0); P = [(pied(x), av, (0, 0, 1)) for x in (-.11, .13)]
    if PLAN == 'chant': k = E(t, (.25, 0), (.45, 1), (2.6, 1), (2.8, 0)); s = k * max(0, math.sin(2 * math.pi * 2.3 * t)) ** .6; O_.pose(t, qz(lac) @ qx(-.62 - .06 * k), tuple(base), tete=((0, 0, .02 * k), (.42 - .42 * k - .06 * s, 0, .10 * math.sin(1.7 * t))), bec=.05 + .55 * s, gonfle=.05 * k + .04 * s, queue=(.02 + .05 * s, .05, 0), perchoir=P, clig=cli(t, 1.6)); return
    O_.pose(t, qz(lac) @ qx(-.44), tuple(base), tete=((0, 0, .01), (.30, .14 * tr, tr)), queue=(.03, .04 + .04 * math.sin(1.9 * t), 0), perchoir=P, clig=cli(t, 1.1, 2.3))
rendu(pose, ACTEURS)
