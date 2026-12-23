# Jessica, mante orchidée, sous-bois tropical : python jessica_nature.py sortie/ plan mode images
import studio, sys
studio.BR = (.27, .40, .17) if 'j_loin' not in sys.argv else (.40, .34, .15)
from mante import *
J3 = 'J'; F0 = dict(cl='moyen', d=.17)
PLANS = dict(
 j_pre=dict(cl='large', p=(-.6, -15.5, 3.2), c=(.35, 0, 3.05), f=58, d=.17, fl=(.2, -.2, 2.9), s=70, act='J', x=.05),
 j_fleur=dict(cl='gros', p=(.3, -7.2, 3.35), c=(1.05, 0, 3.05), f=92, d=.10, fl=(1.62, -.30, 2.98), s=71, act='J', x=-.35),
 j_tourne=dict(cl='moyen', p=(-1.6, -9.4, 3.3), c=(.42, 0, 2.95), f=92, d=.13, fl=(-.1, -.3, 2.8), s=72, act='J', x=.05),
 j_portrait=dict(cl='moyen', p=(-3.6, -8.2, 3.35), c=(-.32, 0, 2.86), f=112, d=.12, fl=(-.45, -.4, 2.95), s=73, act='J', x=-.10),
 j_profil=dict(cl='moyen', p=(-.4, -9.8, 3.0), c=(.16, 0, 2.76), f=86, d=.13, fl=(0, -.25, 2.8), s=74, act='J', x=.0),
 j_patte=dict(cl='gros', p=(.9, -7.2, 2.75), c=(.10, 0, 2.52), f=140, d=.075, fl=(.12, -.25, 2.5), s=75, act='J', x=.05),
 j_gros=dict(cl='gros', p=(-4.4, -5.4, 3.35), c=(-.58, -.16, 3.02), f=172, d=.065, fl=(-.66, -.30, 3.04), s=76, act='J', x=-.05),
 j_face=dict(cl='gros', p=(-7.6, -1.5, 3.2), c=(-.35, 0, 2.90), f=142, d=.075, fl=(-.62, -.08, 2.98), s=77, act='J', x=-.05),
 j_marche=dict(cl='moyen', p=(-.8, -10.2, 3.15), c=(-.20, 0, 2.76), f=80, d=.13, fl=(0, -.25, 2.8), s=78, act='J', x=1.0),
 j_dos=dict(cl='moyen', p=(4.4, -7.4, 4.2), c=(.20, 0, 2.80), f=100, d=.12, fl=(.3, -.2, 2.9), s=79, act='J', x=.10),
 j_abeille=dict(cl='moyen', p=(.2, -10.0, 3.1), c=(-.42, 0, 2.95), f=84, d=.13, fl=(-.4, -.3, 2.9), s=80, act='JA', x=.10),
 j_butine=dict(cl='gros', p=(-.4, -7.0, 3.35), c=(1.30, 0, 3.00), f=98, d=.085, fl=(1.55, -.42, 2.95), s=81, act='JA', x=-.40),
 j_frappe=dict(cl='moyen', p=(-1.2, -8.6, 3.05), c=(-.42, 0, 2.82), f=98, d=.10, fl=(-.5, -.35, 2.85), s=82, act='JA', x=.15),
 j_mange=dict(cl='gros', p=(-3.8, -5.8, 3.25), c=(-.52, -.10, 2.94), f=142, d=.075, fl=(-.60, -.30, 2.98), s=83, act='JA', x=.0),
 j_mangep=dict(cl='moyen', p=(1.6, -9.2, 3.2), c=(.05, 0, 2.80), f=94, d=.12, fl=(-.2, -.25, 2.85), s=84, act='JA', x=.10),
 j_loin=dict(cl='large', p=(1.0, -14.5, 2.7), c=(.20, 0, 3.05), f=54, d=.17, fl=(.1, -.2, 2.9), s=85, act='JA', x=.05))
PC = PLANS[PLAN]; ACT = PC['act']; D = np.random.default_rng(PC['s']); LEG = 'LEGER' in os.environ; SOIR_ = PLAN in ('j_loin',)
BRA = Branche([(-5.2, 1.1, .9), (-3.2, .5, 1.62), (-1.7, .14, 1.98), (-.6, .02, 2.12), (.5, 0, 2.18), (1.6, .12, 2.36), (3.0, .5, 2.95), (5.0, 1.2, 4.0)], ([0, .5, 1], [.16, .105, .075])); ab = lambda x: BRA.abs(x)
# hampe florale et orchidées ; boutons au bout
M_HA = m_vegetal('hampe', .42, .1, False); TG = [(1.18, .16, 2.22), (1.42, .12, 2.75), (1.36, .06, 3.40), (.95, .0, 3.92), (.35, -.02, 4.10), (-.15, -.03, 4.02)]; V = tuyau(TG, ([0, .5, 1], [.034, .026, .014]), 160, 14); o = maille('hampe', V, f_tuyau(160, 14), M_HA); couleurs(o, np.clip(mx(T1((.13, .20, .055), len(V)), T1((.22, .11, .07), len(V)), lisse(0, .6, bruit(V, 3))), 0, 1))
FL = [((1.60, -.14, 2.96), (-.25, -1, .10), .56, .15), ((1.24, -.16, 3.56), (-.40, -1, .02), .52, -.2), ((.70, -.16, 3.92), (-.25, -1, -.12), .47, .25), ((2.06, .28, 3.44), (.35, -1, .08), .50, .4)]
if PLAN not in ('j_gros', 'j_face', 'j_patte', 'j_mange') : FL.append(((-2.15, .16, 2.52), (.35, -1, .15), .50, -.3)); FL.append(((-2.62, .30, 3.05), (.25, -1, .05), .46, .2))
for i, (p, ax, k, rz) in enumerate(FL): orchidee(p, ax, k, rz, i); pt = V3(*p) + V3(0, .05, 0); b = bezier(TG, 200) if p[0] > 0 else A3([-2.2, .3, 2.0]); j = b[np.argmin(np.linalg.norm(b - pt - V3(0, 0, .15), axis=1))]; tube('pedicelle', [tuple(j), tuple((j + pt) / 2 + V3(0, .05, .06)), tuple(pt)], .013, matiere('pdc', (.30, .30, .16), .45), None)
for i in range(5): f = 1 - .055 * i; p = bezier(TG, 200)[int(199 * f)]; V, F = sculpte(lambda P: ell(P, (0, 0, -.06), (.055 + .008 * i, .050 + .008 * i, .080 + .010 * i)), (-.2, -.2, -.3), (.2, .2, .2), .012); peau_('bouton', V + p + V3(0, -.03, -.03), F, mx(T1((.34, .36, .16), len(V)), T1((.72, .42, .48), len(V)), lisse(.0, -.12, V[:, 2])), None, M_CIR)
# grandes feuilles d'orchidée à la base, sous-bois flou et lumineux
M_FO = m_vegetal('feuille_or', .34, .14, False)
for i, (x, a, L) in enumerate(((1.25, .9, 1.5), (1.10, -.7, 1.2), (1.35, .1, 1.1), (-2.3, 2.4, 1.2), (-2.2, .6, 1.0))):
    n, m = 60, 31; t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(-1, 1, m), n); W = .24 * np.sin(np.pi * np.minimum(1, t * .72 + .16)) ** .8 * np.sqrt(np.clip(1 - np.clip((t - .85) / .15, 0, 1) ** 2, 0, 1)) + .01; V = np.c_[W * u, L * t, .34 * t - .95 * t * t * L * .6 + .10 * np.abs(u) * W / .24 + .010 * br_(np.c_[u * 2, t * 4, 0 * t + i], 1.)]; V = rotz(V, a) + A3(x, .28, 2.24 if x > 0 else 1.95); c = mx(T1((.055, .125, .025), len(V)), T1((.12, .20, .05), len(V)), lisse(.1, .02, np.abs(u))) * (1 + .22 * br_(np.c_[u * 3, t * 9, 0 * t], 1.))[:, None]; o = maille_np('feuille_or', V, np.array(grille(n, m)), M_FO); couleurs(o, np.clip(c, 0, 1)); o.modifiers.new('e', 'SOLIDIFY').thickness = .018
rq = np.random.default_rng(9 + PC['s']); M_VG = m_vegetal('vg', .32); TA = [(.035, .10, .018), (.06, .16, .03), (.11, .22, .05), (.16, .25, .06), (.025, .07, .016)]; RA = [rameau(M_VG, rq, TA, 11, 1., (.36, .105), (.10, .10, .04), .30, .95) for _ in range(5)]; FO = [fronde(M_VG, rq, TA, 26, 1., .26) for _ in range(4)]; PA_ = [fronde(M_VG, rq, TA, 22, 1., .30, .60, True) for _ in range(3)]; M_EL = mat_nu(m_mele('tronc_m', (.045, .055, .025), (.15, .135, .085)), .95); grain(M_EL, 9, .8); brume(M_EL)
for x, y, r_ in ((-3.4, 9.5, .34), (3.6, 11.0, .42), (.6, 15, .5), (-6.5, 14, .55), (7.2, 16, .6), (-2.6, 19, .6), (3.8, 21, .7), (-9, 21, .7)): x += rq.normal() * .8; tronc_([(x, y, -3), (x + .2 * rq.normal(), y, 3), (x + .5 * rq.normal(), y, 10)], r_ * 1.15, r_ * .85, M_EL, 60, 22, .16)
for i in range(170 if not LEG else 30): y = 6.5 + 15 * rq.random() ** 1.2; x = (rq.random() - .5) * (7 + y * 1.0); buisson(x, y, -1.8 + 8.2 * rq.random(), .8, .8, RA, rq, 15, .75 + .03 * y)
for i in range(50 if not LEG else 10): y = 5.5 + 10 * rq.random(); fougere((rq.random() - .5) * (6 + y), y, -.6 + 3.2 * rq.random(), 1.0 + .7 * rq.random(), FO, rq, 10)
for i in range(18 if not LEG else 4): y = 8 + 9 * rq.random(); fougere((rq.random() - .5) * (6 + y), y, 1 + 3.5 * rq.random(), 1.9 + rq.random(), PA_, rq, 8)
if not SOIR_: ciel((.12, .19, .08), (.80, .92, .74), .85); lampe((-4.5, -5.5, 8), (0, 0, 2.8), 1.3, 860, (1, .94, .84)); lampe((3.6, 4.2, 7.5), (0, 0, 3), .8, 2300, (1, .94, .74)); lampe((-4, 4, 4.5), (0, 0, 2.9), 1.6, 480, (.80, .95, .86))
else: ciel((.14, .15, .07), (.95, .78, .52), .80); lampe((-4.5, -5.5, 7), (0, 0, 2.8), 2.2, 420, (1, .86, .70)); lampe((5.2, 4.8, 5.2), (0, 0, 3), .8, 2100, (1, .72, .40)); lampe((-4, 4, 4.5), (0, 0, 2.9), 1.6, 380, (.85, .90, .80))
camera(PC, (3.2, 20)); cadre(RA, rq, PC['f'], {'j_pre': [(-1.05, -1.05, 5), (1.08, -.98, 4)], 'j_loin': [(-1.05, -1.0, 5), (1.05, 1.0, 4)], 'j_marche': [(-1.12, -1.05, 4)], 'j_profil': [(1.12, -1.05, 4)], 'j_abeille': [(1.1, -1.05, 4)], 'j_mangep': [(-1.1, -1.02, 4)]}.get(PLAN, []), .60)
for i in range(22 if not LEG else 6):
    x = -4 + 8 * D.random()
    if abs(x) > 1.75: p, _, _, n_ = BRA.rep(ab(x), .1 * D.normal()); pose_r((FO + RA)[D.integers(9)], tuple(p), (D.normal(), .4 + .5 * D.random(), .5), .34 + .25 * D.random(), D)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); J_ = Mante(); A_ = Abeille() if 'A' in ACT else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion(); X0 = PC['x']
def pose(t): globals()['_' + PLAN](t)
def vent(t, a=1.): w = 2 * math.pi * t / 2.7; return dict(bal=.030 * a * math.sin(w), roul=.045 * a * math.sin(w - .3), tang=-.42 + .012 * math.sin(.5 * w))   # elle se balance comme une fleur dans la brise
def J(t, x=None, a=1., **k): d = vent(t, a); d.update(k); J_.sur(t, BRA, ab(X0 if x is None else x), sens=-1, **d)
def _j_pre(t): J(t, psi=-.25)
def _j_fleur(t): J(t, psi=-.10)
def _j_tourne(t): k = E(t, (1.1, 0), (1.45, 1), (3.0, 1), (3.4, .4)); J(t, psi=-.30, tete=(.45 + .08 * k, .22 * k, .75 * k))
def _j_portrait(t): k = E(t, (.7, 0), (1.0, 1), (2.1, 1), (2.4, 0)); J(t, psi=-.20, tete=(.48 + .06 * math.sin(1.1 * t), .34 * k, .30 * k - .15 * E(t, (2.9, 0), (3.2, 1))))
def _j_profil(t): k = E(t, (1.2, 0), (1.5, 1), (2.8, 1), (3.2, 0)); J(t, tete=(.45, .05, .55 * k))
def _j_patte(t): J(t, a=1.3)
def _j_gros(t):   # elle se nettoie l'œil avec sa patte avant
    k = E(t, (.9, 0), (1.3, 1), (3.0, 1), (3.4, 0)); w = math.sin(2 * math.pi * 1.4 * t); J(t, a=.5, psi=-.15, tete=(.55 + .20 * k + .05 * w * k, .32 * k, .22 * k + .10 * math.sin(.9 * t) * (1 - k)), mand=k * (.4 + .4 * w), mains={-1: np.array([.62, .46 + .10 * w, .30 + .22 * w]) * k})
def _j_face(t): k = E(t, (1.0, 0), (1.3, 1), (2.2, 1), (2.5, -.8), (3.5, -.8), (3.8, 0)); J(t, a=.8, tete=(.46, .30 * k, .10 * k))
def _j_marche(t):   # marche hésitante, d'avant en arrière, comme une feuille
    d = .36 * t + .055 * math.sin(2 * math.pi * 1.5 * t); J_.sur(t, BRA, ab(X0) - d, sens=-1, d=d, bal=.03 * math.sin(2 * math.pi * .75 * t), roul=.05 * math.sin(2 * math.pi * .75 * t), tang=-.40, tete=(.42, .04 * math.sin(3 * t), .10 * math.sin(1.4 * t)))
def _j_dos(t): J(t, psi=-.1, a=1.1, tete=(.45, 0, -.85 * E(t, (1.3, 0), (1.7, 1), (3.0, 1), (3.4, .2))))
def abeille_vol(t, p, lac, tang=-.12): A_.pose(t, qzz(lac) @ qx(tang), A3(*p) + A3(.03 * math.sin(5.1 * t), .03 * math.sin(4.3 * t + 1), .035 * math.sin(6.7 * t)), 1, ab=.25)
def _j_abeille(t): u = lisse(0, 1.8, t); abeille_vol(t, (-2.6 + 1.05 * u + .10 * math.sin(1.3 * t), -.35 - .1 * u, 3.65 - .42 * u), 1.35 + .2 * math.sin(1.1 * t)); J(t, psi=-.15, a=.7, tete=(.42 - .05 * u, 0, .10 - .12 * u))
def _j_butine(t): p = A3(1.55, -.46, 2.90); w = math.sin(2 * math.pi * 1.7 * t); q = qzz(-2.55 + .08 * math.sin(1.1 * t)) @ qx(-.55); A_.pose(t, q, p + A3(.012 * w, 0, .010 * w), 0, {(c, j): p + A3(c * (.075 + .02 * j) * -.85, .10 - .02 * j, (.02, -.06, -.13)[j]) for c in (-1, 1) for j in range(3)}, ab=.22 + .10 * w, tete=(.15 + .12 * w, 0, .1 * math.sin(2.1 * t))); J(t, a=.8)
TF = 1.60   # instant de la frappe
def capture(t, tf): return E(t, (tf, 0), (tf + .075, 1)), E(t, (tf + .070, 0), (tf + .145, 1)), E(t, (tf + .50, 0), (tf + 1.15, 1))
def tenue(t, w=0., k=1.):   # l'abeille est serrée entre fémurs et tibias ; k : elle pivote de sa position de vol à celle du repas
    a, b = J_.prise; m = (a[0] + b[0]) / 2; M = J_.M; p = np.array(M @ Vector(m)) + A3(0, 0, .004 * w); A_.pose(t, (qzz(1.40) @ qx(-.12)).slerp(M.to_quaternion() @ qzz(1.62) @ qx(.10 + .05 * w), k), p, 0, None, ab=.35 + .08 * math.sin(9 * t) * (t < 99), tete=(.2, 0, 0))
def _j_frappe(t):
    x, g, m = capture(t, TF); J(t, a=.6 * (1 - x) + .1, psi=-.10, tang=-.42 + .16 * x * (1 - m), tete=(.42 - .20 * x * (1 - m) + .16 * m, 0, .06 * math.sin(2 * t) * (1 - x)), bras=(x, g, m), mand=m * (.5 + .5 * math.sin(12 * t)), ant=[(.55 + .3 * x, 1.0 + .35 * x), (.55 + .3 * x, 1.0 + .35 * x)] if x > .02 else None)
    if g < .5: u = min(1, t / (TF + .07)); p0, p1 = A3(-2.35, -.55, 3.45), np.array(J_.M @ Vector((0, -1.30, .20))) if x > 0 else A3(-1.22, -.10, 3.02); e = 1 - (1 - u) ** 1.6; abeille_vol(t, p0 + (p1 - p0) * e, 1.40)
    else: tenue(t, 0, .25 * E(t, (TF + .07, 0), (TF + .3, 1)) + .75 * m)
def _j_mange(t): w = math.sin(2 * math.pi * 2.1 * t); r = E(t, (2.3, 0), (2.55, 1), (3.2, 1), (3.5, 0)); J(t, a=.25, psi=-.15, tete=(.62 + .05 * w * (1 - r) - .15 * r, .06 * w * (1 - r), .28 * r), bras=(1, 1, 1), mand=(.5 + .5 * w) * (1 - r)); tenue(t, w)
def _j_mangep(t): w = math.sin(2 * math.pi * 2.1 * t); J(t, a=.35, tete=(.62 + .05 * w, .06 * w, .05), bras=(1, 1, 1), mand=.5 + .5 * w); tenue(t, w)
def _j_loin(t): J(t, a=1.2, psi=-.2, tete=(.45, 0, .5 * E(t, (2.6, 0), (3.0, 1)))); u = lisse(0, 3.6, t); abeille_vol(t, (3.6 - 2.2 * u, -.5, 4.6 - .75 * u + .10 * math.sin(2 * t)), -1.3)
rendu(pose, ACTEURS, marge=.10)
