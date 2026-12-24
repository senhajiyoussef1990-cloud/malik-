# Papy Jean-Claude, requin du Groenland, version documentaire : python jeanclaude_nature.py sortie/ plan mode images
import studio, sys
from studio import np
MIL = dict(   # eau : (dessous, horizon = voile, dessus) ; voile : distances absolues de début et de fin
 abysse=((.0010, .0040, .0055), (.0030, .0130, .0170), (.0060, .0300, .0380)),
 fjord=((.0040, .0160, .0190), (.0110, .0460, .0540), (.0300, .1500, .1750)),
 glace=((.0015, .0080, .0130), (.0100, .0480, .0640), (.0700, .2600, .3100)))
PLANS = dict(
 jc_surgit=dict(cl='large', m='abysse', p=(-1.7, -5.2, 1.75), c=(.05, 2., 2.0), f=40, d=.03, fl=(0, -1.5, 2.), s=11, v=(2.0, 12.5, 1.), plein=1, sol=1, clef=4200, contre=900),
 jc_passe=dict(cl='moyen', m='fjord', p=(-8.8, -1.2, 1.75), c=(0, -.05, 1.80), f=46, d=.035, fl=(-.4, -1.0, 2.), s=12, v=(8.6, 30, .94), plein=1, sol=1, sol_k=.72, algues=1, clef=1100, contre=800),
 jc_large=dict(cl='large', m='fjord', p=(-13.5, -8.0, 1.55), c=(.6, .1, 2.45), f=38, sol_k=.62, d=.03, fl=(0, -1., 2.6), s=13, v=(10., 38, .94), sol=1, algues=1, dense=46, clef=1100, contre=1300),
 jc_face=dict(cl='moyen', m='abysse', p=(-1.15, -8.1, 1.0), c=(.0, -2., 1.88), f=62, d=.045, fl=(0, -3.3, 2.), s=14, v=(4.5, 17, .97), sol=1, clef=4200, contre=2200),
 jc_dessous=dict(cl='moyen', m='glace', p=(-1.9, -2.6, -3.4), c=(.0, -.10, 2.0), f=29, d=.02, fl=(0, -.5, 1.8), s=15, v=(4., 24, .90), H=7.5, clef=1900, contre=60),
 jc_banquise=dict(cl='large', m='glace', p=(-10.5, -5.6, .9), c=(.0, .1, 3.05), f=29, d=.02, fl=(0, -1., 2.6), s=16, v=(7., 34, 1.), H=5.6, sol=0, clef=2600, contre=600, rq=2.),
 jc_dessus=dict(cl='moyen', m='fjord', p=(-3.0, 1.0, 9.8), c=(-.05, .15, 1.6), f=38, d=.04, fl=(0, -.5, 2.3), s=17, v=(6., 24, .90), sol=1, sol_k=.27, clef=2100, contre=900),
 jc_queue=dict(cl='gros', m='abysse', p=(-2.7, 6.1, 2.45), c=(.0, 1.35, 1.98), f=50, d=.05, lat=.62, fl=(0, 1.9, 2.1), s=18, v=(3.2, 14, .97), sol=1, clef=3200, contre=1600),
 jc_oeil=dict(cl='gros', m='abysse', p=(-2.75, -3.05, 2.35), c=(-.32, -2.085, 2.085), f=165, d=.022, fl=(-.345, -2.13, 2.09), s=19, v=(2.4, 12, .97), sol=1, clef=1900, contre=500, suit=1),
 jc_parasite=dict(cl='gros', m='abysse', p=(-2.45, -1.15, 1.85), c=(-.375, -2.085, 2.065), f=235, d=.013, fl=(-.375, -2.10, 2.07), s=20, v=(2.2, 12, .97), sol=1, clef=1900, contre=500, suit=1),
 jc_branchies=dict(cl='gros', m='abysse', p=(-4.7, -2.75, 1.55), c=(-.35, -1.30, 1.86), f=92, d=.04, fl=(-.44, -1.45, 1.9), s=21, v=(4., 15, .97), sol=1, clef=2300, contre=900, suit=1),
 jc_gros=dict(cl='gros', m='fjord', p=(-4.3, -6.0, 1.75), c=(-.02, -1.80, 1.98), f=74, d=.045, fl=(-.25, -2.2, 2.), s=22, v=(6.2, 26, .94), plein=1, sol=1, clef=1500, contre=900),
 jc_jeune=dict(cl='moyen', m='fjord', p=(-9.6, -3.4, 1.75), c=(-.2, .0, 1.72), f=43, d=.035, fl=(-1., -1., 1.7), s=23, v=(9., 30, .93), sol_k=.68, sol=1, algues=1, clef=1300, contre=900),
 jc_bouche=dict(cl='gros', m='glace', p=(-1.25, -4.9, .55), c=(-.02, -2.06, 1.86), f=62, d=.03, fl=(0, -2.3, 1.75), s=24, v=(4.8, 22, .92), H=8., clef=1500, contre=300, suit=1),
 jc_proie=dict(cl='moyen', m='abysse', p=(-6.6, -7.0, .95), c=(.0, -2.75, 1.05), f=47, d=.04, fl=(-.2, -3.4, 1.), s=25, v=(5.0, 17, .97), sol=1, sol_k=.42, clef=3800, contre=2200, g=(0, -2.5, 0)),
 jc_loin=dict(cl='large', m='abysse', p=(-1.9, 5.6, 2.55), c=(.10, -3., 1.95), f=40, d=.03, lat=.55, fl=(0, .5, 2.), s=26, v=(3.2, 12.5, 1.), sol=1, clef=3400, contre=1200))
studio.BR = MIL[PLANS[sys.argv[2]]['m']][1]
from morue_n import *
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(PC['s']); MI = PC['m']; P0, C0 = V3(*PC['p']), V3(*PC['c']); dc = C0 - P0; dc /= np.linalg.norm(dc); la = np.cross(dc, V3(0, 0, 1)); la /= np.linalg.norm(la); PLEIN = True   # toutes les images sont calculées en entier : ombres jamais coupées, neige et algues vivantes
monde(*MIL[MI])
if PC.get('sol'): fond(PC, rq)
if 'H' in PC: glace(PC, PC['H'], rq); rais(PC, PC['H'] - .3, rq, 7, .10)
if MI == 'fjord': rais(PC, 14., rq, 6, .042, lg=6.)
# lumière : projecteur de tournage légèrement chaud, contre-jour bleu, jour filtré par la surface ou la glace
W0 = PC.get('clef', 760); W0 *= .85 if MI == 'fjord' else .50; FL = V3(*PC['fl']); di = np.linalg.norm(FL - P0); sg = PC.get('cote', -1)
if MI == 'fjord': soleil_eau(1.9, (.55, .93, 1), (.30, -.35, 0), 1.15, .35, 2.4)
if MI == 'glace': soleil_eau(1.6, (.50, .90, 1), (.22, -.30, 0), .8, .4, 2.2)
L1 = lampe(tuple(P0 + (FL - P0) * .28 + la * sg * -di * PC.get('lat', .34) + V3(0, 0, di * .30)), tuple(FL), .16 * di, W0 * (di / 8) ** 2 * .55, (1, .955, .88)); L2 = lampe(tuple(P0 + (FL - P0) * .15 + la * sg * di * .30 + V3(0, 0, -.02 * di)), tuple(FL), .2 * di, W0 * (.09 if MI == 'fjord' else .16) * (di / 8) ** 2, (.80, .95, 1)); L3 = lampe(tuple(FL + dc * di * .42 * V3(1, 1, 0) + la * sg * di * .30 + V3(0, 0, 3.2)), tuple(FL), 1.6, PC.get('contre', 500), (.42, .84, 1))
for l_, a_ in ((L1, 1.15), (L2, .95)): l_.data.spread = a_   # faisceaux dirigés sur l'animal : le sol proche reste sombre
co = camera(PC); v0, v1, vm = PC['v']
for b_ in BRUMES: b_.inputs[1].default_value, b_.inputs[2].default_value, b_.inputs[4].default_value = v0, v1, vm
NB = Neige(400 if not LEG else 60, tuple(P0 + dc * di * .55), tuple(V3(1, 1, .75) * di * 1.05), .0009 * di ** .5, .0029 * di ** .5, (.15, .21, .22) if MI != 'abysse' else (.13, .145, .14), rq, .10 if MI == 'abysse' else .30)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); fi = .45 if LEG else 1.
R_ = Requin(1., fin=fi); JE = Requin(.40, True, fin=.6 * fi, f=.42, amp=1.1) if PLAN == 'jc_jeune' else None; MO_ = Morue(1.2) if PLAN == 'jc_proie' else None; PLAN != 'jc_bouche' and [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('dents')]; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT and o.name.split('.')[0] not in ()]
if PLEIN:   # travelling : l'image est calculée en entier (cadre invisible collé à la caméra)
    g_ = np.linspace(-1, 1, 24); w_ = 1.5 * 18 / PC['f'] * 1.3; CA = maille('cadre', np.array([(x * w_, y * w_ * .62, -1.5) for x in g_ for y in g_]), grille(24, 24), matiere('cadre')); CA.parent = co
    for k_ in ('camera', 'diffuse', 'glossy', 'transmission', 'volume_scatter', 'shadow'): setattr(CA, 'visible_' + k_, False)
    ACTEURS += [CA] + NB.O
def cam(p, c, fl=None):   # caméra mobile (plans calculés en entier) ; les projecteurs suivent
    co.location = tuple(p); co.rotation_euler = (Vector(tuple(c)) - Vector(tuple(p))).to_track_quat('-Z', 'Y').to_euler(); sc.camera.data.dof.focus_distance = float(np.linalg.norm(V3(*(fl if fl is not None else c)) - p))
LP = [(o, V3(*o.location)) for o in (L1, L2, L3)]
def suit(d):
    for o, p in LP: o.location = tuple(p + d)
Z0 = 2.0
def nage(t, v=.30, y=0., z=Z0, cap=0., tang=0., x=0., **k):
    q = qz(cap + .025 * math.sin(2 * math.pi * R_.f * t + 1.2)) @ qx(tang) @ qy(.035 * math.sin(2 * math.pi * R_.f * t + .4)); R_.pose(t, q, (x + v * t * math.sin(cap), y - v * t * math.cos(cap), z + .018 * math.sin(.9 * t) - v * t * math.sin(tang)), **k)
def pose(t): globals()['_' + PLAN[3:]](t); NB.pose(t); ondule(t)
def _surgit(t): d = V3(0, .30 * t, .02 * t); suit(d); cam(P0 + d, C0 + V3(0, -.52 * t, 0), (0, 5.4 - .84 * t - 2.4, 2.)); nage(t, .84, 5.6, 2.0, .05, ph=.4, ouvre=.15)
def _passe(t): d = V3(0, -.42 * t, 0); suit(d); cam(P0 + d * 1.25 + V3(.12 * t, 0, 0), C0 + d * 1.15, (-.45, -1.2 - .42 * t, 1.9)); nage(t, .42, .12, 1.95, ph=2.2)
def _large(t): nage(t, .55, 1.6, 2.75, -.10, ph=.8)
def _face(t): nage(t, .55, .7, 1.95, -.04, ph=1.2)
def _dessous(t): nage(t, .30, .62, 2.0, .16, ph=2.8)
def _banquise(t): nage(t, .50, 1.3, 2.75, -.08, ph=.2, tang=-.03)
def _dessus(t): nage(t, .30, .75, 2.0, .42, ph=1.6)
def _queue(t): nage(t, .30, -.15, 2.0, .05, ph=3.6)
def _oeil(t): nage(t, 0., 0, 2.0, reg=(.25 * E(t, (0, -.5), (.9, -.5), (1.25, .7), (2.4, .7), (2.75, 0)), .10 * math.sin(.8 * t)), ph=.6)
def _parasite(t): nage(t, 0., 0, 2.0, reg=(.10 * math.sin(.9 * t), .05), ph=2.)
def _branchies(t): nage(t, .02, 0, 2.0, ph=1.1, souffle=1.5)
def _gros(t): d = V3(0, -.36 * t, 0); suit(d); cam(P0 + d * .85, C0 + d, V3(-.25, -2.3, 2.) + d); nage(t, .36, 0, 2.0, ph=2.0, ouvre=.12, reg=(.2 * math.sin(.7 * t), 0))
def _jeune(t):
    nage(t, .34, 1.05, 2.45, x=.5, ph=1.4); w = 2 * math.pi * JE.f * t; JE.pose(t, qz(.06 + .05 * math.sin(w + 1)) @ qy(.05 * math.sin(w)), (-2.3, -.55 - .44 * t, 1.42 + .03 * math.sin(1.3 * t)), ph=.7)
def _bouche(t): nage(t, .04, 0, 2.0, .06, ph=.9, ouvre=.35 + .55 * E(t, (.3, 0), (1.3, 1), (1.7, 1), (2.3, 0)))
def _proie(t):   # il fonce… à un kilomètre à l'heure ; la morue s'en va sans se presser
    nage(t, .30, .95, 1.42, .0, tang=.045, ph=.5, ouvre=.7 * E(t, (1.2, 0), (4.6, 1))); k = max(0, t - 3.1); f_ = lisse(3.1, 4.0, t); a = f_ * k; ph = 2 * math.pi * (.5 * t + 1.1 * a); cap = -.50 + .22 * f_; d = .62 * a; zf = .80
    MO_.pose(t, qz(cap) @ qx(-.05 * f_), (-1.45 - .35 * d, -3.95 - d, zf + .012 * math.sin(1.7 * t) + .16 * a), amp=.25 + .75 * f_, ph=ph)
def _loin(t): nage(t, .92, .1, 2.0, -.05, ph=2.4)
rendu(pose, ACTEURS, marge=.06)
