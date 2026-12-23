# Martine le martinet noir (Apus apus) au-dessus des toits, un soir d'été : python martine.py sortie/ plan mode images   (1 unité = 10 cm)
from oiseau_base import *
from ville import ville
studio.BR = (.86, .62, .38)
PLANS = dict(
 vol=dict(cl='moyen', p=(-5.6, -7.4, 5.0), c=(.0, .05, 3.6), f=70, d=.050, fl=(0, 0, 3.6), s=3),
 gros=dict(cl='gros', p=(-4.6, -5.6, 4.15), c=(-.02, -.30, 3.62), f=92, d=.050, fl=(0, -.5, 3.65), s=4),
 bande=dict(cl='large', p=(-10.5, -9.0, 5.2), c=(0, .6, 3.8), f=54, d=.035, fl=(0, 0, 3.7), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); SU, SC, GO = A3(.018, .014, .011), A3(.045, .034, .026), A3(.44, .39, .32)
def tc(P, t, u, W): return LI(P, SU, SC, .25 + .55 * lisse(.72, .96, t) + .25 * bruit(P, 4, 1))
def tt(P, t, u, W): return mx(LI(P, SU, SC, .3 + .5 * lisse(.72, .96, t)), T1(GO, len(P)), .85 * lisse(-.055, -.10, P[:, 2]) * lisse(.09, -.02, P[:, 1]))
te = uni(SU * 1.1, SC * 1.3, .86); teo = uni(SU, SC * 1.4, .8)
SP = espece(tc, tt, te, teo, uni(SU, SC, .85), larg=.056, queue=(.60, -.16, 10, .050), ouv=.13, nc=4600, leve=.018, lc=.24, leve_t=.035, fond=(.02, .016, .012), fond_t=(.02, .016, .012), f=lambda P: smin(smin(ell(P, (0, -.05, 0), (.168, .52, .150)), ell(P, (0, -.36, .02), (.155, .28, .142)), .15), ell(P, (0, .42, .02), (.080, .40, .056)), .14), cou=(0, -.60, .04), rt=.155, ft=lambda P: smin(ell(P, (0, .02, 0), (.120, .160, .098)), ell(P, (0, -.10, -.010), (.092, .085, .055)), .07), oeil=((.090, -.064, .018), .040), lacet=1.0,
 bec=dict(p=(0, -.128, -.010), L=.082, l=.078, h=.030, crochet=.25, fuse=.8, coul=((.020, .017, .015), (.02, .017, .015)), mat=realiste(matiere_attr('bec_s', .4), 9, 40, 60, .15, .2)), aile=dict(ouvert=((.085, -.30, .10), (.13, -.34, .115), (.44, -.47, .12), (.80, -.30, .10)), ev=(.34, .93), np=10, ns=9, haut=.34, Lp=lambda f: .44 + 1.02 * f ** 1.1, Ls=lambda f: .40 + .04 * f, Lc=.25, rem=[(.074 if j < 10 else .066, 'pointe' if j > 6 and j < 10 else 'ronde', .12, .05, te) for j in range(19)], couv=[(.060, 'ronde', 0, 0, teo) for _ in range(36)]),
 hanche=(.07, .18, -.13), tarse=.012, doigts=((-.3, .05), (0, .06), (.3, .05), (.6, .05)), gr=.25, **duo_yeux('s', (.020, .012, .008), (.010, .007, .005), .6, (.03, .024, .018), (.035, .027, .020)), **pattes_z((.05, .035, .03), (.02, .015, .012), 's'))
dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); ville(C0, dc, la, -9.5, rq, 7, 90, 300, 2.6, 1.5, (46, -11 if PLAN != 'gros' else -7, 21))
o = maille('sol_v', *(lambda g: (np.array([(x, y, -10.) for x in g for y in g]), [(i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + j + 1, i * 40 + j + 1) for i in range(39) for j in range(39)]))(np.linspace(-320, 320, 40)), (lambda m: (brume(m), m)[1])(mat_nu(m_mele('rue', (.16, .15, .12), (.26, .24, .19)), .95)))
ciel((.92, .66, .41), (.26, .42, .76), .95); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.2; so.color = (1, .80, .54); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.05, 0, -.9); lampe((-4, -5, 7), (0, 0, 3.6), 2.4, 330, (1, .92, .80)); lampe((3.5, 4, 5.5), (0, 0, 3.6), 1.8, 110, (.80, .88, 1)); camera(PC, (12, 300))
AVANT = set(o.name for o in bpy.data.objects); O_ = [Oiseau(SP) for _ in range(5 if PLAN == 'bande' else 1)]; MO_ = matiere('moucheron', (.03, .025, .02), .5); MC = [bosse('moucheron', (.012, .022, .010), MO_, None, (0, 0, 0)) for _ in range(26)]
for o in O_:
    for ta, D_, G, c in o.P: [setattr(x, 'hide_render', True) for x in [ta] + D_ + G]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    for i, m in enumerate(MC): g = np.random.default_rng(i); a = g.random(3); y = ((a[1] * 8 + 3.2 * t) % 8) - 4.4; m.location = (.9 * (a[0] - .5) * 3 + .05 * math.sin(9 * t + i), y, 3.62 + 1.5 * (a[2] - .5) + .05 * math.sin(7 * t + 2 * i))
    for i, o in enumerate(O_):
        u = t + .37 * i; pl = E((u * .55) % 1, (.0, 1), (.42, 1), (.52, 0), (.93, 0), (1., 1)); b = math.sin(2 * math.pi * 7.5 * u); p = [(0, 0, 3.6), (-1.7, 1.4, 4.5), (1.9, 1.9, 3.3), (2.6, -.5, 4.6), (-2.3, -1.2, 3.1)][i]; ro = [-.95, .5, -1.0, .75, -.7][i] + .22 * math.sin(.9 * t + 1.7 * i + .6); q = qz(-.12 + .10 * math.sin(.7 * t + i)) @ qy(ro if PLAN != 'gros' else -.45) @ qx(-.03 + .05 * math.sin(1.1 * t + i)); go = E(t, (.6, 0), (.75, 1), (1.4, 1), (1.6, 0)) if PLAN == 'gros' else 0
        o.pose(u, q, (p[0] + .10 * math.sin(.8 * t + i), p[1] - .10 * math.sin(.6 * t + i), p[2] + .10 * math.sin(1.1 * t + 2 * i) - .03 * b * pl), tete=((0, 0, .01), (.02 - .10 * go, -ro * .5, .12 * math.sin(1.3 * t + i))), aile=1, batt=-.10 + pl * (.18 + .46 * b), bout=-.06 + pl * .30 * math.sin(2 * math.pi * 7.5 * u - .9), bec=.9 * go, queue=(.05 + .10 * abs(math.sin(.9 * t)), -.02, 0), respire=0)
rendu(pose, ACTEURS)
