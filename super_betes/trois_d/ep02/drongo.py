# Dédé le drongo et les suricates, dans le Kalahari : python drongo.py sortie/ plan decor|animal|tout images
from oiseau_base import *
from peaux import *
from nature import *
import studio, sys as _s
exec(open('plume_fine.py').read())
BR_ = dict(perche=1); D2 = ((0, .2, 1.9),)
PLANS = dict(
 k_large=dict(BR_, m='matin', cl='large', p=(-2.6, -15.5, 1.75), c=(.35, 0, 1.75), f=50, d=.05, fl=(0, -.2, 2.9), co=((1.4, 1.2, 1.6), (3.2, 2.4, 1.6)), g=(.6, .5, 0), s=21, act='DQq'),
 k_portrait=dict(BR_, m='matin', cl='moyen', p=(-1.6, -9.0, 2.7), c=(.05, 0, 2.86), f=100, d=.06, fl=(0, -.2, 2.9), s=22, act='D'),
 k_cri=dict(BR_, m='jour', cl='moyen', p=(2.4, -8.6, 2.35), c=(.05, 0, 2.88), f=92, d=.06, fl=(0, -.2, 2.95), s=26, act='D', contre=-1),
 k_crig=dict(BR_, m='matin', cl='gros', p=(-6.2, -5.2, 3.05), c=(-.30, -.10, 3.24), f=165, d=.05, fl=(-.2, -.2, 3.3), s=27, act='D', recul=6),
 k_garde=dict(m='jour', cl='moyen', p=(-1.0, -9.6, 1.15), c=(.0, .0, 1.12), f=66, d=.07, fl=(0, -.2, 1.5), co=((0, 0, 1.7),), s=24, act='SZ'),
 k_profil=dict(BR_, m='matin', cl='moyen', p=(.4, -10.2, 2.75), c=(-.12, 0, 2.62), f=84, d=.06, fl=(0, 0, 2.9), s=28, act='D'),
 k_gros=dict(BR_, m='matin', cl='gros', p=(-4.6, -5.4, 3.28), c=(-.10, -.25, 3.28), f=175, d=.045, fl=(-.12, -.45, 3.35), s=29, act='D', recul=8),
 k_vol=dict(m='matin', cl='large', p=(0, -14, 1.9), c=(0, 0, 2.7), f=46, d=.05, fl=(0, 0, 3.0), s=30, act='D', recul=4),
 k_tete=dict(BR_, m='jour', cl='gros', p=(1.2, -7.6, 3.15), c=(-.02, -.1, 3.16), f=150, d=.045, fl=(0, -.4, 3.3), s=31, act='D'),
 k_creuse=dict(m='matin', cl='moyen', p=(-4.6, -7.6, 1.05), c=(.05, .1, .52), f=72, d=.07, fl=(-.1, -.4, .6), co=D2, s=23, act='Qj'),
 k_creuseg=dict(m='matin', cl='gros', p=(-2.9, -6.2, .85), c=(-.25, -.45, .44), f=105, d=.06, fl=(-.3, -.8, .5), co=D2, s=32, act='Qj'),
 k_dos=dict(BR_, m='jour', cl='moyen', p=(1.7, -5.4, 4.7), c=(.35, 3.0, 1.55), f=42, d=.05, fl=(0, .1, 3.0), co=((1.3, 6.6, 1.8), (3.0, 8.6, 1.8)), g=(1.4, 6.4, 0), s=33, act='DQq', recul=4),
 k_trouve=dict(m='matin', cl='gros', p=(-2.2, -7.6, 1.45), c=(-.02, -.15, 1.36), f=112, d=.06, fl=(0, -.35, 1.5), co=((0, 0, 1.7),), s=34, act='Sb'),
 k_alerte=dict(m='jour', cl='moyen', p=(1.6, -10.4, .95), c=(.05, 0, 1.10), f=64, d=.07, fl=(0, -.2, 1.5), co=((0, 0, 2.0),), s=35, act='SZQ'),
 k_fuite=dict(m='matin', cl='large', p=(-3.0, -10.4, 1.75), c=(.75, .2, .40), f=48, d=.05, fl=(0, 0, .4), co=((.5, 0, 2.0), (3.5, .2, 2.4)), tr=((-.7, .3, .66),), g=(.4, 0, 0), s=25, act='Qq'),
 k_descend=dict(m='matin', cl='moyen', p=(-2.4, -11.0, 1.25), c=(.25, 0, 1.05), f=56, d=.06, fl=(0, 0, .5), co=((0, 0, 1.8),), s=36, act='Db'),
 k_ramasse=dict(m='matin', cl='moyen', p=(-1.6, -8.4, .80), c=(-.12, 0, .72), f=80, d=.06, fl=(-.1, -.2, .5), co=((0, 0, 1.8),), s=37, act='Db'),
 k_tetes=dict(m='jour', cl='moyen', p=(-1.2, -8.0, 1.35), c=(0, 0, .42), f=84, d=.07, fl=(0, -.2, .7), co=((0, 0, 1.6),), tr=((0, 0, .70),), s=38, act='SZ'),
 k_mange=dict(BR_, m='jour', cl='gros', p=(-2.6, -7.4, 3.0), c=(-.10, -.05, 3.08), f=98, d=.055, fl=(-.05, -.3, 3.1), s=39, act='Db'),
 k_face=dict(m='matin', cl='gros', p=(.35, -6.6, 1.62), c=(.02, 0, 1.52), f=135, d=.05, fl=(0, -.35, 1.62), co=((0, 0, 1.7),), s=40, act='S'),
 k_lisse=dict(BR_, m='matin', cl='moyen', p=(1.6, -8.8, 3.0), c=(.0, 0, 2.90), f=98, d=.06, fl=(0, -.2, 2.95), s=41, act='D', contre=-1),
 k_loin=dict(BR_, m='soir', cl='large', p=(1.2, -13.5, 2.2), c=(0, 0, 2.75), f=48, d=.05, fl=(0, 0, 2.9), s=42, act='D', az=.55, recul=6))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ACT = PC['act']; D = np.random.default_rng(11)
import kalahari
relief = kalahari.terrain(PC); rq = np.random.default_rng(PC['s']); M_B, RA_, RB_, dc_, la_ = kalahari.decor(PC, relief, rq); zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0])
if PC.get('perche'):   # vieille branche morte, bout cassé, rameaux secs
    PB = [(-3.6, .9, 1.45), (-2.0, .35, 2.00), (-.75, .04, 2.22), (.5, 0, 2.30), (1.5, .14, 2.38), (2.35, .22, 2.62)]; B_ = lambda P, a, b, n=60, m=26, g=1: kalahari.bois_sec(P, a, b, n, m, M_B, g); B_(PB, .17, .062, 260 if not kalahari.LEG else 60, 40); B_([(-3.5, .95, -.4), (-3.75, 1.0, .6), (-3.6, .9, 1.5), (-3.9, 1.1, 2.6), (-3.7, 1.3, 3.9)], .30, .10, 200 if not kalahari.LEG else 50, 40, 2)
    B_([(-1.9, .33, 2.02), (-2.15, .6, 2.6), (-2.0, .9, 3.2)], .060, .014, 60, 14, 3); B_([(1.15, .10, 2.34), (1.4, .45, 2.75), (1.3, .75, 3.15), (1.55, .9, 3.5)], .040, .009, 60, 12, 4); B_([(1.36, .42, 2.70), (1.75, .5, 2.95), (2.05, .7, 3.0)], .022, .006, 40, 10, 5); B_([(-.2, .02, 2.22), (-.05, .35, 2.02), (.15, .7, 1.86)], .030, .007, 40, 10, 6); B_([(-3.7, 1.05, 2.4), (-3.1, 1.2, 3.0), (-2.6, 1.4, 3.3)], .07, .016, 50, 14, 7); Cb = bezier(PB, 400)
for u, v, d, n, R, t in PC.get('dev', ()): devant(u, v, d, n, R, t, RA_, rq, PC['f'])
AVANT = set(o.name for o in bpy.data.objects)
if 'D' in ACT: exec(open('dede_modele.py').read()); M_BARBE.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .20; M_BARBE.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .52; M_N.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .14; M_N.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .60; O_ = Oiseau(DEDE)
if any(c in ACT for c in 'SZQqR'): exec(open('suri_nature.py').read())
SA = Sentinelle(1.) if 'S' in ACT else None; SB = Sentinelle(.92) if 'Z' in ACT else None; QA = SuriQ(1.) if 'Q' in ACT else None; QB = SuriQ(.90) if ('q' in ACT or 'R' in ACT) else None
M_J = matiere_attr('sable_j', .95); JT = Jet(260, M_J, np.random.default_rng(3)) if 'j' in ACT else None
if 'b' in ACT: M_SC = matiere('chitine', (.010, .008, .009), .28, Coat_Weight=.5, Coat_Roughness=.12); SC, PA = kalahari.scarabee(M_SC, None, 1.0 if PLAN == 'k_trouve' else 1.25)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def patte(x): i = np.argmin(np.abs(Cb[:, 0] - x)); return Cb[i] + V3(0, 0, .095)
def perche(t, lac=-.75, tr=0., le=0., bec=0., x=0., inc=-.80, rem=0., pen=0., **k):   # posé sur la branche ; tr : tourne la tête, le : la lève, pen : la penche
    av = V3(.3 * math.sin(lac), -math.copysign(1, math.cos(lac)), 0); av /= np.linalg.norm(av); i = np.argmin(np.abs(Cb[:, 0] - x)); q = qz(lac) @ qx(inc - .10 * bec); pe = [(patte(x + d), av, (0, 0, 1)) for d in (-.11, .11)]; bal = .010 * math.sin(2.1 * t); O_.pose(t, q, (x + .02 - .10 * math.sin(lac), Cb[i][1] + .10 * math.cos(lac), Cb[i][2] + .52 + bal), tete=((0, .02, .02), (.74 - .25 * bec + le + .02 * math.sin(1.7 * t), .10 * tr + pen, tr)), bec=bec, queue=(.10 * bec + .05 + k.get('ev', 0), .02 + .16 * bec + rem, 0), perchoir=pe, gonfle=.05 * bec + k.get('gonfle', 0), clig=k.get('clig', cli(t, 1.72, 3.1)), regard_=k.get('regard_', (0, 0)))
def saut(t, *K):   # la tête d'un oiseau bouge par à-coups : (instant, valeur), atteinte en 0,09 s
    v = K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]): v = y * E(t, (b, 0), (b + .09, 1)) + v * (1 - E(t, (b, 0), (b + .09, 1)))
    return v
def coup(t, *I): return max(E(t, (a, 0), (a + .06, 1), (b - .07, .85), (b, 0)) for a, b in I)   # bec qui s'ouvre pendant chaque cri
def en_vol(t, pos, lac, tang=-.10, roul=0., f=5.2, amp=.62, haut=.16, **k): w = 2 * math.pi * f * t; b = math.sin(w); O_.pose(t, qz(lac) @ qy(roul) @ qx(tang), V3(*pos) + V3(0, 0, -.035 * b), tete=((0, -.02, -.02), (.10 - tang * .6, 0, 0)), aile=1, batt=haut + amp * b, bout=.34 * math.sin(w - .95), queue=(k.pop('ev', .10), k.pop('qu', -.02), 0), regard_=(0, 0), **k)
qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion()
def au_bec(rot=(0, 0, 1.57), av_=.0): bpy.context.view_layer.update(); M = O_.T.matrix_world; SC.location = M @ Vector((.01, -.455 - av_, -.075)); SC.rotation_mode = 'XYZ'; SC.rotation_euler = (M.to_3x3() @ Euler(rot).to_matrix()).to_euler()
def gigote(t, a=.25):
    for i, p in enumerate(PA): p.rotation_euler = (a * math.sin(9 * t + 2.1 * i), 0, a * math.sin(8 * t + 1.7 * i))
SZ_ = lambda x, y: (x, y, zs(x, y))
def pose(t):
    g = globals().get('_' + PLAN); g(t)
def _k_large(t): perche(t, -.55, saut(t, (0, .1), (.7, .75), (1.9, .35), (2.8, .8), (4.2, .5)), saut(t, (0, 0), (.7, .22), (2.8, .1)), x=-.6); QA.fouille(t, (1.6, 1.4), -1.9); QB.marche(t, (5.6, .2), -1.75, .42, rt=(.1, 0, 0))
def _k_portrait(t): perche(t, -.75, saut(t, (0, .35), (.8, -.1), (1.7, .5), (2.9, .15), (4.0, .55)), saut(t, (0, 0), (1.7, .16), (2.9, -.05)))
CRIS = ((.45, .62), (.72, .90), (1.0, 1.36), (1.75, 1.92), (2.02, 2.40), (2.85, 3.02), (3.12, 3.30), (3.40, 3.80))
def _k_cri(t): c = coup(t, *CRIS); perche(t, .80, saut(t, (0, -.3), (.3, .05), (1.55, -.35), (2.7, .1)), -.10 * c, c, ev=.10 * c)
def _k_crig(t): c = coup(t, *CRIS); perche(t, -.60, saut(t, (0, .1), (1.5, -.15), (2.65, .12)), -.12 * c, c, ev=.08 * c)
def _k_garde(t): SA.pose(t, SZ_(-.35, 0), -.2, (.04, 0, saut(t, (0, -.5), (.9, .45), (2.2, -.1), (3.4, .5))), .03 * math.sin(1.1 * t), clig=cli(t, 1.4)); SB.pose(t, SZ_(.62, .35), .35, (-.06, 0, saut(t, (0, .4), (1.4, -.5), (2.9, .2))), .04 * math.sin(.9 * t + 1), clig=cli(t, .5, 2.2), dt=.6)
def _k_profil(t): perche(t, -1.30, saut(t, (0, .1), (.9, .55), (2.0, -.15), (3.1, .3)), saut(t, (0, 0), (2.0, .12)), rem=.10 * E(t, (1.0, 0), (1.1, 1), (1.25, 0)) + .10 * E(t, (2.1, 0), (2.2, 1), (2.35, 0)))
def _k_gros(t): perche(t, -.68, saut(t, (0, .25), (1.1, -.02), (3.0, .16)), saut(t, (0, .10), (1.1, -.04)), pen=.22 * E(t, (1.9, 0), (2.02, 1), (3.0, 1), (3.1, 0)))
def _k_vol(t): x = 8.2 - 6.4 * t; en_vol(t, (x, .3 * t, 2.55 + .22 * math.sin(2.1 * t) + .10 * t), -1.50, -.12)
def _k_tete(t): perche(t, .12, saut(t, (0, -.35), (.8, .10), (3.3, -.25)), saut(t, (0, .1), (.8, 0)), pen=.42 * E(t, (1.5, 0), (1.62, 1), (2.6, 1), (2.7, -.75), (3.6, -.75), (3.7, 0)))
def _k_creuse(t): QA.fouille(t, (0, .25), -1.15); JT.pose(t, QA.W((0, -.1, .15)), V3(.80, .42, .75))
def _k_creuseg(t): QA.fouille(t, (0, .25), -.60); JT.pose(t, QA.W((0, -.1, .12)), V3(.50, .85, .75))
def _k_dos(t): perche(t, 2.75, saut(t, (0, .2), (.9, -.35), (2.0, .3)), saut(t, (0, .25), (.9, .15)), x=-.7); QA.fouille(t, (1.2, 6.6), -1.9); QB.fouille(t + .1, (3.1, 8.6), .9)
def _k_trouve(t):   # il croque son scarabée, jette un œil, reprend
    r = E(t, (2.2, 0), (2.4, 1), (3.3, 1), (3.5, 0)); SA.pose(t, SZ_(0, 0), -.35, (.30 - .30 * r + (1 - r) * .06 * math.sin(11 * t), 0, .45 * r), 0, clig=cli(t, 1.1, 4.), mains=(-.42, 1.375 + (1 - r) * .012 * math.sin(11 * t))); bpy.context.view_layer.update(); SC.location = SA.r.matrix_world @ Vector((.02, -.47, 1.375)); SC.rotation_euler = (.35, .25, -.35 + 1.35); gigote(t)
def _k_alerte(t): k = E(t, (.35, 0), (.47, 1)); SA.pose(t, SZ_(-.75, .1), -.1, (.10 - .55 * k, 0, .35 - .25 * k + .5 * E(t, (1.5, 0), (1.62, 1))), 0, clig=0); SB.pose(t, SZ_(.35, .5), .25, (.05 - .50 * k, 0, -.4 + .55 * k - .5 * E(t, (1.9, 0), (2.02, 1))), 0, clig=0, dt=.6); QA.pose(t, (2.35, 1.5), -1.05, [(0, 0, 0, 0)] * 4, tete=(0, -.84, .86 + .16 * k), rt=(.35 - .85 * k, 0, .3 * k), queue=(.10, 0))
TR0 = PC.get('tr', ((0, 0, 1),))[0]
def file_au_trou(S, t, x0, y0, v):   # il galope puis plonge tête la première dans le terrier
    dx, dy = TR0[0] - x0, TR0[1] - y0; L = math.hypot(dx, dy); cap = math.atan2(dx, -dy); s_ = v * max(t, 0); d = L - s_
    if d > 1.05: S.galop(max(t, 0), (x0, y0), cap, v); return
    k = min(1.6, (1.05 - d) / 1.05); u = V3(dx / L, dy / L, 0); P = V3(TR0[0], TR0[1], 0) - u * max(d, -.15); S.pose(t, (P[0], P[1], zs(TR0[0] - u[0] * 1.15, TR0[1] - u[1] * 1.15) - 1.75 * max(0, k - .12) ** 1.35), cap, [(0, -.15 * math.sin(40 * t + 2 * i), 0, 0) for i in range(4)], .06, 1.05 * E(k, (0, 0), (.7, 1)), 0, tete=(0, -.90, .78), queue=(.06, 0))
def _k_fuite(t):
    if t < .45: QA.fouille(t, (3.1, .4), -1.35) if t < .25 else QA.pose(t, (3.1, .4), -1.35, [(0, 0, 0, 0)] * 4, rt=(-.25, 0, 0), tete=(0, -.84, .98))
    else: file_au_trou(QA, t - .45, 3.1, .4, 5.4)
    file_au_trou(QB, t - .55, 7.4, -.35, 5.6)
def _k_descend(t):   # il pique, freine ailes ouvertes, se pose près du scarabée
    SC.location = V3(-.75, -.25, zs(-.75, -.25)); SC.rotation_euler = (0, 0, .9); gigote(t, .10); a = E(t, (0, 0), (1.25, 1)); P0, P1 = V3(5.2, 1.6, 4.6), V3(.28, 0, zs(.28, 0) + .66)
    if t < 1.30: u = min(1, t / 1.25); e = 1 - (1 - u) ** 1.7; P = P0 + (P1 - P0) * V3(e, e, 1 - (1 - e) ** 1.25); fr = lisse(.55, .95, u); en_vol(t, P, -1.35, -.22 * (1 - fr) - .75 * fr + .45 * (1 - fr) * (u < .5), f=5.2 + 2 * fr, amp=.35 + .40 * fr, haut=.38 - .05 * fr, ev=.10 + .28 * fr, qu=.25 * fr)
    else: k = E(t, (1.30, 1), (1.62, 0)); au_sol(O_, t, .28, 0, -1.25, .62 - .10 * k, zs, .56, aile=k, batt=.55 * k, bout=.1 * k, tete=((0, .02, .02), (.55 + .25 * E(t, (1.8, 0), (1.9, 1)), 0, saut(t, (0, 0), (1.75, .35), (2.1, 0)))), queue=(.05 + .25 * k, .05, 0))
def _k_ramasse(t):   # il saisit le scarabée, se redresse, regarde autour, s'envole avec
    pr = E(t, (.75, 0), (.95, 1), (1.08, 1), (1.30, 0)); tenu = t >= 1.02; vo = t - 2.55
    if vo < 0: x = .28 - .10 * E(t, (.25, 0), (.45, 1)); acc = E(t, (2.35, 0), (2.5, 1)); au_sol(O_, t, x, 0, -1.25, .62 - .86 * pr - .25 * acc, zs, .56 - .10 * pr - .08 * acc, tete=((0, .02 - .10 * pr, .02 - .04 * pr), (.62 + .35 * pr, 0, saut(t, (0, .2), (.5, 0), (1.5, .55), (2.0, -.2)))), bec=.55 * E(t, (.8, 0), (.95, 1), (1.02, .45)) if t < 1.02 else .42, queue=(.05, .02 + .3 * pr, 0))
    else: en_vol(vo + .05, V3(.18 - 2.6 * vo - 3.2 * vo ** 2, .4 * vo, zs(.18, 0) + .62 + 3.0 * vo), -1.35, -.62 + .30 * min(1, vo), f=6.2, amp=.80, haut=.22, ev=.2, bec=.42)
    if tenu: au_bec()
    else: bpy.context.view_layer.update(); SC.location = V3(-.50, -.16, zs(-.50, -.16)); SC.rotation_euler = (0, 0, .9)
    gigote(t, .3 if tenu else .1)
def _k_tetes(t):
    a, b = E(t, (.25, 1.95), (.75, 1.02)), E(t, (.9, 1.95), (1.35, 1.12)); SA.pose(t, (-.24, .02, .10), -.15, (.02, 0, saut(t, (0, 0), (1.0, -.55), (2.1, .5), (3.3, -.1), (4.2, .3))), 0, clig=cli(t, 1.6, 2.4), enf=a); SB.pose(t, (.26, .10, .10), .25, (-.04, 0, saut(t, (0, 0), (1.7, .5), (2.6, -.35), (3.8, .1))), 0, clig=cli(t, 2.0, 2.9), dt=.6, enf=b)
def _k_mange(t):   # il cogne sa proie sur la branche, la fait sauter et l'avale
    c = max(E(t, (a, 0), (a + .10, 1), (a + .20, 0)) for a in (.55, .90, 1.25)); av = E(t, (2.05, 0), (2.20, 1), (2.55, 1), (2.75, 0)); fini = t > 2.42; perche(t, -.95, saut(t, (0, .25), (1.7, 0), (3.0, .5)) , .55 * c - .75 * av, .42 if not fini else E(t, (2.42, .75), (2.62, 0), (3.2, 0)), rem=.05 * c, gonfle=.10 * E(t, (3.1, 0), (3.3, 1), (3.7, 0)))
    au_bec(av_=.0 if t < 2.30 else -(t - 2.30) * 1.9); gigote(t, .3); SC.scale = (1 - .9 * E(t, (2.30, 0), (2.44, 1)),) * 3
    for o in SC.children_recursive: o.hide_render = fini
def _k_face(t): SA.pose(t, SZ_(0, 0), .06, (.02 + .02 * math.sin(1.3 * t), .14 * E(t, (2.0, 0), (2.25, 1), (3.6, 1), (3.8, 0)), saut(t, (0, .55), (.7, .0), (4.2, -.4))), .02 * math.sin(.9 * t), clig=max(cli(t, 1.5, 9.), .45 * E(t, (2.3, 0), (2.6, 1), (3.6, 1), (3.8, 0))))
def _k_lisse(t): k = E(t, (.4, 0), (.62, 1), (3.4, 1), (3.6, 0)); w = math.sin(2 * math.pi * 3.4 * t) * k; perche(t, .55, .50 * k + .05 * w, .62 * k + .10 * w, .12 * k + .10 * max(0, w), pen=.18 * k, gonfle=.10 * k, rem=.02 * w, clig=max(.0, .5 * k))
def _k_loin(t):
    if t < 1.15: a = E(t, (.85, 0), (1.1, 1)); perche(t, 2.6, saut(t, (0, .5), (.55, 0)), .1, inc=-.80 + .35 * a)
    else: v = t - 1.15; en_vol(v, (.1 + .9 * v + .5 * v * v, .3 + 5.2 * v, Cb[200][2] + .55 + 1.15 * v - .10 * v * v), 2.85, -.42 + .30 * min(1, v), f=5.4, amp=.68, ev=.12)
rendu(pose, ACTEURS)
