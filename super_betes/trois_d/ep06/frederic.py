# Frédéric le faucon pèlerin (Falco peregrinus) sur la gargouille d'une cathédrale : python frederic.py sortie/ plan mode images   (1 unité = 25 cm)
from oiseau_base import *
from ville import ville
from arthro import sphere_q
studio.BR = (.56, .70, .84); PIQ = PLAN == 'pique'
PLANS = dict(
 perche=dict(cl='moyen', p=(-4.6, -8.0, 3.35), c=(.05, -.05, 2.50), f=74, d=.060, fl=(0, -.2, 2.9), s=3),
 gros=dict(cl='gros', p=(-4.3, -5.8, 3.15), c=(.02, -.24, 3.06), f=125, d=.055, fl=(0, -.45, 3.2), s=4),
 pique=dict(cl='moyen', p=(-8.8, -1.6, 4.6), c=(0, .0, 3.0), f=74, d=.045, fl=(0, 0, 3), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); ARD, ARF, CRE, NO = A3(.120, .150, .190), A3(.040, .050, .068), A3(.66, .59, .47), A3(.014, .015, .019)
def tc(P, t, u, W):
    dos = lisse(.03, .12, P[:, 2]); hau = lisse(-.22, -.42, P[:, 1] + .4 * P[:, 2]); d = LI(P, ARD, ARF, .85 * np.maximum(np.exp(-((t - .55) / .10) ** 2), np.exp(-((t - .88) / .08) ** 2)) + .25 * lisse(-.2, -.5, P[:, 1])); v = T1(CRE, len(P)); v = mx(v, T1(NO * 1.6, len(P)), .92 * (1 - hau) * np.maximum(np.exp(-((t - .60) / .085) ** 2), np.exp(-((t - .92) / .06) ** 2)))
    v = mx(v, T1(NO * 2, len(P)), .8 * hau * lisse(.22, .10, np.abs(u)) * lisse(.62, .80, t) * lisse(-.62, -.48, P[:, 1])); return mx(v, d, dos)
def tt(P, t, u, W):
    x = np.abs(P[:, 0]); mo = lisse(.080, .052, np.abs(P[:, 1] + .100 + .10 * np.clip(-P[:, 2], 0, .3))) * lisse(-.215, -.16, P[:, 2]) * lisse(.025, .055, x); cap = lisse(-.012, .022, P[:, 2] - .04 * lisse(.0, .12, P[:, 1]) * lisse(.16, .06, P[:, 2]) + .06 * lisse(-.12, -.2, P[:, 1])); return mx(T1(CRE * 1.05, len(P)), LI(P, NO * 1.3, ARF, .5 * lisse(.0, .2, P[:, 1])), np.maximum(np.maximum(cap, mo), lisse(.055, .115, P[:, 1])))
def te(t, u): n = len(t); c = T1(ARF * .9, n) * (1 + .3 * t)[:, None]; b = lisse(.2, .6, np.sin(t * 40)) * lisse(.15, .4, u) * .45; c = mx(c, T1(ARD * 1.5, n), b); return mx(c, T1(ARD * 1.8, n), .8 * np.maximum(lisse(.90, 1., np.abs(u)), lisse(.965, .995, t)))
def teo(t, u): n = len(t); c = mx(T1(ARD, n), T1(ARF, n), .55 * lisse(.0, .7, np.sin(t * 24))); return mx(c, T1(ARD * 1.35, n), .6 * np.maximum(lisse(.86, .98, np.abs(u)), lisse(.94, .99, t)))
def teq(t, u): n = len(t); c = mx(T1(ARD * 1.1, n), T1(NO * 2, n), .85 * lisse(-.1, .5, np.sin(t * 52))); c = mx(c, T1(NO * 1.5, n), lisse(.80, .86, t)); return mx(c, T1(CRE, n), lisse(.955, .975, t))
SP = espece(tc, tt, te, teo, teq, larg=.066, queue=(.74, .07, 12, .070), nc=6200, leve=.035, lc=.40, fond=(.10, .09, .08), fond_t=(.02, .02, .025), f=lambda P: smin(smin(ell(P, (0, .0, .0), (.290, .52, .285)), ell(P, (0, -.32, .08), (.265, .32, .245)), .16), ell(P, (0, .46, .03), (.145, .38, .115)), .14), cou=(0, -.57, .25), rt=.20, ft=lambda P: smin(smin(ell(P, (0, .02, .0), (.172, .205, .158)), ell(P, (0, -.13, -.02), (.10, .13, .085)), .08), ell(P, (0, .14, -.13), (.155, .18, .17)), .1),
 oeil=((.116, -.098, .030), .046), lacet=1.0, bec=dict(p=(0, -.185, -.014), L=.118, l=.062, h=.080, crochet=.50, fuse=.50, coul=((.62, .42, .05), (.075, .085, .105)), mat=realiste(matiere_attr('bec_f', .32, Coat_Weight=.3), 9, 40, 60, .15, .2)), aile=dict(plie=((.22, -.36, .13), (.31, .04, .02), (.30, -.30, -.03), (.31, -.10, -.05)), ouvert=((.18, -.30, .14), (.52, -.24, .18), (.86, -.42, .18), (1.12, -.22, .16)), ev=(.10, 1.05), Lp=lambda f: .62 + .42 * math.sin(math.pi * min(1, f * .75 + .12)), Ls=lambda f: .52 + .06 * f, Lc=.30),
 bout_nu=.78, hanche=(.115, .10, -.20), tarse=.028, doigts=((-.42, .19), (0, .24), (.42, .19), (math.pi, .16)), gr=.85, **{k: v for k, v in duo_yeux('f', (.030, .016, .010), (.012, .008, .006), .62, (.72, .50, .05), (.34, .25, .06)).items()}, **pattes_z((.70, .48, .06), (.012, .011, .011), 'f'))
# ---------------------------------------------------------------- gargouille de pierre au-dessus de la ville
dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); M_PI = realiste(matiere_attr('pierre', .88), 1.6, 9, 26, .42, 1.); pied = lambda c: (c * .115, .0, 2.0)
if not PIQ:
    def f(P):   # cou tendu, tête de bête, oreilles, gueule ouverte ; vers -X (gauche de l'image) depuis le mur à droite
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; d = smin(ell(P, (1.35, 0, 1.35), (1.6, .40, .40)), ell(P, (-.05, 0, 1.62), (.62, .40, .37)), .25); d = smin(d, ell(P, (-.80, 0, 1.50), (.42, .24, .20)), .16); d = smin(d, ell(P, (-.72, 0, 1.16), (.40, .19, .10)), .10); d = np.maximum(d, -ell(P, (-1.05, 0, 1.31), (.50, .15, .085)))
        for c in (-1, 1): Q = P * A3(1, c, 1); d = smin(d, ell(Q, (.18, .34, 1.86), (.20, .07, .16)), .06); d = smin(d, ell(Q, (-.42, .20, 1.80), (.17, .11, .085)), .06); d = np.maximum(d, -ell(Q, (-.50, .30, 1.72), (.065, .06, .055))); d = smin(d, ell(Q, (-1.13, .10, 1.62), (.07, .06, .05)), .05); d = smin(d, ell(Q, (.75, .36, 1.05), (.34, .13, .30)), .12); d = smin(d, ell(Q, (.40, .38, .80), (.22, .11, .13)), .08)
        return np.maximum(d + .020 * np.sin(9 * x + 3 * np.sin(4 * y)) * lisse(.3, 1.0, x) , z - 1.985) - .012 * bruit(P.reshape(-1, 3), 6, 2).reshape(x.shape)
    V, F = sculpte(f, (-1.5, -.7, .4), (3.1, .7, 2.2), .028); k_ = studio.normales(V, studio.oriente(V, F)); c = LI(V, (.23, .205, .165), (.46, .42, .34), .5 + .5 * bruit(V, 2.2, 1)); c = mx(c, T1((.055, .052, .045), len(V)), .75 * lisse(.1, -.7, k_[:, 2] + .5 * bruit(V, 3, 4))); c = mx(c, LI(V, (.42, .33, .06), (.30, .33, .20), .5 + .5 * bruit(V, 5, 9)), .75 * lisse(.35, .55, bruit(V, 4.5, 7)) * lisse(-.2, .5, k_[:, 2])); peau('gargouille', V, F, c, None, M_PI); pied = lambda c: (c * .115 + .02, .02, 1.995)
    def bloc(a, b, g): n = 60; W, FF = sphere_q(n, 80); W = np.sign(W) * np.abs(W) ** .18; W = W / np.abs(W).max(0); V = (V3(*a) + V3(*b)) / 2 + W * (V3(*b) - V3(*a)) / 2; V = V + .015 * bruit(V, 5, g)[:, None]; c = LI(V, (.24, .215, .175), (.45, .41, .335), .5 + .5 * bruit(V, 1.8, g)); peau('bloc', V, FF, mx(c, T1((.075, .07, .06), len(V)), .6 * lisse(.0, .7, bruit(V * A3(1, 1, .3), 2, g + 3))), None, M_PI)
    for i in range(3): bloc((2.1 + i * 1.62, -.9, .3), (3.7 + i * 1.62, .9, 1.45), i)
    for i in range(3): bloc((2.0 + i * 1.75, -1.05, 1.47), (3.73 + i * 1.75, 1.0, 1.86), i + 5)
    for i in range(2): bloc((2.6 + i * 2.0, -.45, 1.88), (3.5 + i * 2.0, .45, 4.2), i + 9)
ville(C0, dc, la, -22 if not PIQ else -26, rq, 16 if not PIQ else 4, 120 if not PIQ else 110, 330, 3.0, 1.35, (62, -17 if PLAN == 'perche' else 14, 24) if not PIQ else (58, 10, 24))
M_VG = m_vegetal('col', .6, .3); o = maille('colline', *(lambda g: (np.array([(x, y, -23. if not PIQ else -27.) for x in g for y in g]), [(i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + j + 1, i * 40 + j + 1) for i in range(39) for j in range(39)]))(np.linspace(-320, 320, 40)), (lambda m: (brume(m), m)[1])(mat_nu(m_mele('champ', (.12, .15, .07), (.22, .22, .11)), .95)))
ciel((.60, .74, .88), (.14, .34, .74), .95); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.0; so.color = (1, .90, .74); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (.75, 0, -.85); lampe((3.8, 3.4, 5.4), (0, 0, 2.7), 1.6, 380, (.80, .90, 1)); lampe((-4, -5, 1.0), (0, 0, 2.7), 2.4, 90, (1, .92, .80)); camera(PC, (20, 420))
AVANT = set(o.name for o in bpy.data.objects); O_ = Oiseau(SP); 
if PIQ:
    for ta, D_, G, c in O_.P: [setattr(x, 'hide_render', True) for x in [ta] + D_ + G]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    sa = lambda a, b: E(t, (a, 0), (a + .09, 1), (b, 1), (b + .09, 0))
    if PIQ: v = .015 * math.sin(26 * t); O_.pose(t, qz(-.10) @ qx(1.12 + .03 * math.sin(2 * t)) @ qy(.10 * math.sin(1.3 * t)), (0, .15 * math.sin(.8 * t), 3.0 + .05 * math.sin(1.7 * t)), tete=((0, .04, -.05), (-.10, 0, 0)), aile=.20 + v, batt=-.10, bout=-.05, queue=(-.08, .0, 0)); return
    lac = .72; tr = .50 * sa(.6, 1.4) - .55 * sa(1.8, 2.7); bas = .20 * sa(.7, 1.3); av = V3(.35, -.94, 0); av /= np.linalg.norm(av); pp = lambda c: (c * .115 + .02, .02 + c * .04, 1.995); O_.pose(t, qz(lac) @ qx(-.92), (.02, .14, 2.60), tete=((0, -.085, .045), (.80 + bas, .12 * tr, tr)), queue=(.02, .05 + .02 * math.sin(2 * t), 0), gonfle=.02, perchoir=[(pp(c), tuple(av), (0, 0, 1)) for c in (-1, 1)], clig=cli(t, 1.5, 2.9))
rendu(pose, ACTEURS)
