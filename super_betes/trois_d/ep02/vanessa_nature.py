# Vanessa (Photuris) et ses proies, prairie d'Amérique du Nord la nuit : python vanessa_nature.py sortie/ plan mode images
import studio
studio.BR = (.010, .022, .034)
from luciole import *
PLANS = dict(
 v_pre=dict(cl='large', p=(-1.2, -15.5, 3.0), c=(.55, 0, 3.05), f=42, d=.05, fl=(0, 0, 2.3), s=50, act='V'),
 v_profil=dict(cl='moyen', p=(-1.2, -9.4, 3.5), c=(-.05, 0, 2.36), f=92, d=.085, fl=(0, -.25, 2.4), s=51, act='V'),
 v_gros=dict(cl='gros', p=(-3.9, -4.6, 3.10), c=(-.52, -.10, 2.43), f=128, d=.055, fl=(-.50, -.25, 2.45), s=52, act='V'),
 v_lanterne=dict(cl='gros', p=(3.9, -5.6, 2.55), c=(.55, 0, 2.30), f=128, d=.055, fl=(.62, -.12, 2.28), s=53, act='V'),
 v_face=dict(cl='gros', p=(-6.4, -1.5, 2.95), c=(-.60, 0, 2.44), f=150, d=.055, fl=(-.62, -.05, 2.42), s=54, act='V'),
 v_vol=dict(cl='moyen', p=(-.6, -10.4, 3.9), c=(0, 0, 4.35), f=80, d=.085, fl=(0, 0, 4.3), s=55, act='M', bas=.9),
 v_volp=dict(cl='large', p=(0, -12.5, 3.2), c=(0, 0, 3.7), f=56, d=.05, fl=(0, 0, 3.7), s=56, act='M', bas=.8),
 v_herbe=dict(cl='moyen', p=(-1.6, -9.0, 3.05), c=(.10, 0, 2.95), f=92, d=.085, fl=(0, -.3, 2.95), s=57, act='F', tige=1),
 v_monte=dict(cl='moyen', p=(1.9, -8.8, 2.75), c=(-.05, 0, 2.70), f=84, d=.085, fl=(0, -.3, 2.7), s=58, act='V', tige=1),
 v_deux=dict(cl='moyen', p=(-.2, -9.8, 4.1), c=(.10, 0, 2.34), f=74, d=.085, fl=(0, -.25, 2.4), s=59, act='VM'),
 v_repond=dict(cl='moyen', p=(2.6, -8.4, 3.0), c=(.12, 0, 2.42), f=98, d=.085, fl=(.2, -.2, 2.4), s=60, act='V'),
 v_descend=dict(cl='moyen', p=(1.2, -10.2, 3.1), c=(.12, 0, 2.86), f=70, d=.085, fl=(.9, -.15, 2.4), s=61, act='VM'),
 v_approche=dict(cl='moyen', p=(-.5, -9.4, 3.4), c=(-.10, 0, 2.42), f=80, d=.085, fl=(.2, -.25, 2.4), s=62, act='VM'),
 v_mange=dict(cl='gros', p=(-3.2, -5.6, 3.05), c=(-.50, -.05, 2.44), f=112, d=.055, fl=(-.55, -.28, 2.42), s=63, act='Vm'),
 v_mangep=dict(cl='moyen', p=(2.2, -8.6, 3.3), c=(-.25, 0, 2.40), f=100, d=.085, fl=(-.2, -.25, 2.4), s=64, act='Vm'),
 v_araignee=dict(cl='moyen', p=(-.4, -9.6, 3.6), c=(-.12, 0, 2.42), f=78, d=.085, fl=(0, -.3, 2.4), s=65, act='VA'),
 v_fuit=dict(cl='moyen', p=(2.9, -8.6, 3.2), c=(-.45, 0, 2.40), f=78, d=.085, fl=(-.7, -.3, 2.4), s=66, act='VA'),
 v_fin=dict(cl='large', p=(-1.4, -11.5, 1.35), c=(.35, 0, 3.05), f=56, d=.05, fl=(0, -.2, 2.4), s=67, act='V'))
PC = PLANS[PLAN]; ACT = PC['act']; D = np.random.default_rng(PC['s']); LEG = 'LEGER' in os.environ
# ---------------------------------------------------------------- herbe : nervures, lumière à travers, rosée
def m_herbe(nom, rug=.46, trans=.30): m = m_vegetal(nom, rug, trans); return m
M_HE = m_herbe('herbe_n'); M_TI = m_vegetal('tige_n', .5, .12); M_RO = matiere('rosee', (.42, .60, .50), .02, Transmission_Weight=.72, IOR=1.33, Coat_Weight=1., Coat_Roughness=.02); M_BR = m_vegetal('brin_n', .5, .42)
TE = [(.030, .078, .022), (.045, .105, .028), (.070, .120, .034), (.105, .120, .048), (.150, .130, .066)]
def brin(P, w, te, rq, n=30, m=9, pli=.35):   # brin d'herbe : gouttière, nervures, bout sec, quelques taches
    C = bezier(P, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); a = rq.normal() * .5; S = np.cross(T, V3(.10 + a, -1, .25)); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-6; N = np.cross(S, T); t = np.linspace(0, 1, n); q = (w * np.minimum(1, t * 6 + .5) * (1 - t ** 2.6))[:, None] + .001; u = np.linspace(-1, 1, m); V = (C[:, None] + S[:, None] * (q * u)[..., None] + N[:, None] * (q * pli * np.abs(u) ** 1.2)[..., None]).reshape(-1, 3); U = np.tile(u, n); Q = np.repeat(t, m); c = T1(te, len(U)) * (1 + .28 * np.cos(U * 12) + .30 * bruit(np.c_[U, Q * 7, 0 * U + rq.random() * 40], 1.3))[:, None]; c = mx(c, T1((.20, .15, .07), len(U)), lisse(.80, 1., Q) * .8 * (rq.random() < .5)); return V, c
def pousse(n, y0, y1, etale, H0, H1, w0, w1, rq, nb=10, mv=9):   # touffe : quelques brins modèles, réutilisés
    ME = []
    for i in range(nb if not LEG else 4): h = 1.; a = rq.normal() * .30; V, c = brin([(0, 0, 0), (.05 * a, .02, h * .5), (a * .55, .08 * rq.normal(), h * .88), (a, .12 * rq.normal(), h * (1.02 - .35 * abs(a)))], .030, TE[rq.integers(5)], rq, 34, mv); ME.append(maille_c('brin', V, grille(34, mv), np.clip(c, 0, 1), M_BR))
    for i in range(n if not LEG else n // 5): y = y0 + (y1 - y0) * rq.random() ** 1.4; x = (rq.random() - .5) * (etale + y * 1.15); H = H0 + (H1 - H0) * rq.random(); k = (w0 + (w1 - w0) * rq.random()) / .030; o = inst(ME[rq.integers(len(ME))], (x, y, -1.6), (rq.normal() * .08, rq.normal() * .10, rq.normal() * .9), (k, k, H + 1.6))
B0 = PC.get('bas', 0); LA_ = 16 if PC['cl'] == 'large' else 6; pousse(420 if LA_ < 9 else 800, 1.7, 7, LA_, 2.2, 5.0 - B0, .05, .13, D); pousse(520 if LA_ < 9 else 900, 6, 17, LA_, 2.0, 5.2 - B0, .06, .15, D)
for i in range(60 if not LEG else 12):   # graminées en épi et ombelles pâles
    x, y = (D.random() - .5) * 13, 2.6 + 11 * D.random(); H = 3.0 + 2.6 * D.random() - B0; a = D.normal() * .5; P = [(x, y, -1.5), (x + .1 * a, y, H * .6), (x + a, y, H)]; o = maille('tige_e', tuyau(P, ([0, 1], [.024, .010]), 24, 7), f_tuyau(24, 7), M_TI); couleurs(o, T1((.09, .12, .04), 168))
    if i == 0: gr = maille_c('grain', *(lambda W, F: (W * [.017, .017, .060], [tuple(f) for f in F], T1((.21, .17, .085), len(W)) * (1 + .3 * W[:, 2:3])))(*__import__('arthro').sphere_q(9, 8)), M_BR)
    for k in range(34): f = k / 34; q = V3(x + a, y, H) + V3(a * .4, 0, -.06) * f + V3(D.normal() * .030, D.normal() * .030, .75 * f - .12); inst(gr, tuple(q), (D.normal() * .45, D.normal() * .45, D.random() * 6), 1.15 - .5 * f)
# ---------------------------------------------------------------- support principal
if PC.get('tige'): SUP = Tige([(-.35, .25, -1.5), (-.12, .05, 1.0), (.02, 0, 2.6), (.05, 0, 4.0), (.35, .05, 6.4)], .085, M_TI, (.085, .145, .038), S=(-.5, .86, 0)); TOP = SUP
else: SUP = Feuille([(-4.6, .35, -.9), (-3.2, .22, .85), (-1.7, .06, 1.82), (-.5, .0, 2.12), (.6, .0, 2.16), (1.75, .04, 1.96), (3.1, .1, 1.15), (4.1, .1, .1)], .60, M_HE, bout=6)
for i in range(0 if PC.get('tige') else 90):   # rosée posée sur la feuille
    s_ = SUP.L * (.15 + .75 * D.random()); v_ = (D.random() - .5) * 1.0; p, _, _, n_ = SUP.rep(s_, v_)
    if abs(p[0]) > (1.0 if len(ACT) < 2 else 1.75): k = .010 + .034 * D.random() ** 2.4; bosse('goutte', (k, k, k * .80), M_RO, None, tuple(p + n_ * k * .5))
for i in range(5 if not PC.get('tige') else 3):   # voisines de la grande feuille, juste derrière
    x = (-3.6, 3.4, -2.2, 2.3, .6)[i]; y = .9 + .5 * i; h = 2.3 + 1.2 * D.random() - B0 * .6; a = D.normal() * .9; Feuille([(x, y, -1.5), (x + .1 * a, y, h * .45), (x + .4 * a, y, h * .85), (x + a, y + .2, h * (1.0 - .1 * abs(a)))], .16 + .12 * D.random(), M_HE, S=(1, .25 * D.normal(), 0), n=200, bout=3, m=31, rq=D)
RA = [rameau(M_BR, D, TE[:4], 13, 1., (.26, .075), (.10, .12, .04), .25, .95) for _ in range(3)]
ciel((.034, .066, .088), (.007, .016, .042), .95)   # reste de crépuscule à l'horizon
M_LI = matiere('lisiere', (.004, .008, .010), .9)   # lisière d'arbres au loin
bosse('terre', (60, 60, .5), matiere('terre_n', (.010, .012, .008), .95), None, (0, 20, -2.1))
for q_, (y, h0, dh, ti) in enumerate(((60, 7.5, 3.0, 2.6), (42, 4.2, 2.6, 1.6), (30, 2.4, 1.6, 1.))): M_LI = matiere('lisiere', (.010 * ti, .020 * ti, .028 * ti), .9); x = np.linspace(-40, 40, 900); X_ = D.random(60) * 80 - 40; R_ = 1.4 + 2.6 * D.random(60); H_ = h0 - 1 + dh * D.random(60); z = np.max([H_[i] + R_[i] * .9 * np.sqrt(np.clip(1 - ((x - X_[i]) / R_[i]) ** 2, 0, 1)) - 9 * (np.abs(x - X_[i]) > R_[i]) for i in range(60)] + [0 * x + h0 * .55], 0) + .18 * bruit(np.c_[x * 2.2, 0 * x + q_, 0 * x], 1.) + .10 * bruit(np.c_[x * 6, 0 * x + q_, 0 * x], 1.); maille('lisiere', np.concatenate([np.c_[x, 0 * x + y, z], np.c_[x, 0 * x + y, 0 * x - 9]]), [(i, i + 1, i + 901, i + 900) for i in range(899)], M_LI)
lampe((-4.5, 6.5, 9.5), (0, 0, 2.4), 1.0, 1150, (.60, .76, 1)); lampe((-5, -5, 8), (0, 0, 2.4), 2.6, 420, (.60, .78, 1)); lampe((5.5, 3, 5), (0, 0, 2.4), 2.0, 330, (.50, .70, 1)); lampe((1, 8, 12), (0, 7, 2), 5, 1500, (.45, .66, 1)); lampe((-1.6 if PC['p'][0] < 1 else 1.8, -3.6, 6.2), (0, 0, 2.4), 1.3, 330 if PC['cl'] != 'gros' else 170, (.78, .87, 1)); camera(PC, (2.2, 21))
if not LEG: [devant(u, v, 2.6, n, .13, .5, RA, D, PC['f']) for u, v, n in {'v_pre': [(-1.05, -1.0, 4), (1.05, -.95, 5)], 'v_volp': [(-1.05, -1.0, 5), (1.0, -1.05, 5)], 'v_fin': [(1.06, -1.0, 4)]}.get(PLAN, [])]
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects)
if 'V' in ACT: L_ = Luciole()
if 'M' in ACT or 'm' in ACT or 'F' in ACT: P_ = Luciole(.74, True)
if 'A' in ACT:
    fz = np.array; exec(open('araignee_n.py').read()); A_ = Araignee()
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def eclats(t, *I): return max([E(t, (a, 0), (a + .07, 1), (a + d * .55, .85), (a + d, 0)) for a, d in I] + [0.])   # flashs : (instant, durée)
def suite(d, T, n, d0=.1): return [(d0 + i * T, d) for i in range(n)]
ab = SUP.abs
def pose(t): globals()['_' + PLAN](t)
resp = lambda t: .004 * math.sin(2 * math.pi * t / 1.1)
def _v_pre(t): d = .42 * min(t, 2.2); L_.sur(t, SUP, ab(-.55) + d, 0, 1, d=d, h=.195 + resp(t), feu=eclats(t, *suite(.42, 1.35, 4, .5)))
def marche_a(t, *Z): return sum(v * max(0, min(t, b) - a) for a, b, v in Z)   # distance parcourue par morceaux (début, fin, vitesse)
def _v_profil(t): d = marche_a(t, (0, 1.7, .55), (2.6, 5, .50)); L_.sur(t, SUP, ab(.62) - d, 0, -1, d=d, h=.195 + resp(t), feu=eclats(t, *suite(.40, 1.15, 5, .35)), tete=(.10 * math.sin(2.1 * t), 0, .10 * math.sin(1.3 * t)))
def _v_gros(t):   # elle passe son antenne sous sa patte avant
    k = E(t, (1.0, 0), (1.35, 1), (3.0, 1), (3.3, 0)); w = math.sin(2 * math.pi * 1.5 * t); q = (-.17 - .05 * w, -.80 - .05 * w, .02 + .07 * w); L_.sur(t, SUP, ab(.05), 0, -1, psi=.10, h=.20 + resp(t), feu=.35 * eclats(t, *suite(.42, 1.3, 4, .3)), tete=(.12 * k, .10 * k, .16 * k + .06 * math.sin(1.7 * t) * (1 - k)), ant=[(.62 - .30 * k, .20 - .42 * k + .10 * w * k), L_.antennes(t)[1]], mand=.25 * k * (.5 + .5 * w), mains={(-1, 0): (q, k)})
def _v_lanterne(t): L_.sur(t, SUP, ab(.02), 0, -1, psi=-.12, h=.215 + resp(t) * 1.6, tang=-.05, feu=max(.06, eclats(t, *suite(.62, 1.15, 5, .30))))
def _v_face(t): L_.sur(t, SUP, ab(.06), 0, -1, h=.20 + resp(t), feu=.4 * eclats(t, (1.2, .5), (2.7, .5)), tete=(.05 * math.sin(1.3 * t), .16 * E(t, (1.6, 0), (1.9, 1), (3.1, 1), (3.4, 0)), .10 * math.sin(.9 * t)), mand=E(t, (2.0, 0), (2.25, 1), (2.6, .1), (2.85, .9), (3.2, 0)))
def traj_J(t, T=2.3):   # vol en « J » : descente puis remontée allumée, signature des lucioles
    u = (t % T) / T; return -.55 * math.sin(math.pi * min(1, u / .55)) if u < .55 else .40 * math.sin(math.pi * (u - .55) / .45)
def _v_vol(t): P_.vole(t, (-1.55 + .75 * t, .15 * math.sin(1.1 * t), 4.25 + .5 * traj_J(t) + .02 * math.sin(9 * t)), 1.25 + .10 * math.sin(1.7 * t), -.62 + .08 * math.sin(2.2 * t), .06 * math.sin(2.6 * t), feu=eclats(t, (1.0, .55), (3.3, .55)))
def _v_volp(t): P_.vole(t, (3.9 - 2.1 * t, .5 * math.sin(.8 * t), 3.75 + .75 * traj_J(t + .3, 2.0)), -1.35 + .1 * math.sin(2 * t), -.52, .08 * math.sin(3 * t), feu=eclats(t, (.75, .60), (2.75, .60)))
def _v_herbe(t): d = marche_a(t, (0, 1.2, .30)); P_.sur(t, SUP, 3.95 + d, -.03, 1, d=d, h=.19 + resp(t), tang=.05, feu=eclats(t, (2.0, .5), (3.6, .5)), tete=(0, 0, .15 * math.sin(1.1 * t)))
def _v_monte(t): d = marche_a(t, (0, 2.0, .62), (2.7, 5, .55)); L_.sur(t, SUP, 3.55 + d, .03, 1, d=d, h=.19 + resp(t), feu=eclats(t, (.5, .42), (2.1, .42), (3.5, .42)), tete=(-.10, 0, .12 * math.sin(1.4 * t)))
def _v_deux(t): d = marche_a(t, (.2, 5, .42)); L_.sur(t, SUP, ab(-.62), 0, 1, psi=.12, h=.20 + resp(t), feu=eclats(t, (1.9, .45)), tete=(0, 0, .12 * math.sin(1.5 * t)), mand=E(t, (2.4, 0), (2.6, .8), (2.9, 0))); P_.sur(t, SUP, ab(.72) + d, .05, 1, d=d, h=.195 + resp(t + .4), feu=eclats(t, (.6, .5), (2.9, .5)))
def _v_repond(t): L_.sur(t, SUP, ab(.05), 0, -1, psi=-.22 + .04 * math.sin(.9 * t), h=.205 + resp(t), tang=.07 * eclats(t, (1.2, .9), (3.3, .9)), roul=-.10, feu=eclats(t, (1.35, .40), (3.45, .40)), tete=(-.12, 0, .22 * math.sin(.8 * t)))
def _v_descend(t):   # il arrive en vol, ralentit, se pose
    L_.sur(t, SUP, ab(-.80), 0, 1, h=.20 + resp(t), feu=eclats(t, (.25, .42), (2.6, .42)), tete=(-.18 * E(t, (.6, 0), (1.1, 1)), 0, 0)); u = min(1, t / 2.1); e = 1 - (1 - u) ** 2; p1 = np.array(SUP.rep(ab(.98))[0]) + A3(0, 0, .20); p0 = A3(2.7, .6, 4.5)
    if t < 2.1: P_.vole(t, p0 + (p1 - p0) * A3(e, e, 1 - (1 - u) ** 1.5) + A3(0, 0, .05 * math.sin(7 * t) * (1 - u)), -1.35, -.70 + .55 * u ** 3, .08 * math.sin(4 * t) * (1 - u), feu=eclats(t, (.75, .5)))
    else: P_.sur(t, SUP, ab(.98), 0, -1, h=.195 + .05 * E(t, (2.1, 1), (2.35, 0)), feu=eclats(t, (3.3, .5))); k = E(t, (2.1, .8), (2.6, 0)); [setattr(e_, 'rotation_euler', (.72 * k, -c * .60 * k, -c * (.004 + 1.0 * k))) for e_, c in P_.E]
def _v_approche(t):   # il trottine vers elle ; elle ne bouge que les antennes, puis bondit
    d = marche_a(t, (0, 1.5, .36), (1.9, 2.9, .30)); b = E(t, (3.35, 0), (3.50, 1)); s1 = ab(1.02) - d; sv = ab(-.78) + .62 * b; L_.sur(t, SUP, sv, 0, 1, d=.62 * b, h=.20 + .10 * math.sin(math.pi * b), tang=-.10 * math.sin(math.pi * b), feu=eclats(t, (.6, .4)) * (1 - b), tete=(-.05, 0, .06 * math.sin(2 * t)), mand=E(t, (3.2, 0), (3.36, 1), (3.55, .5)), mains={(c, 0): ((c * .10, -.92, .10), b) for c in (-1, 1)}); P_.sur(t, SUP, s1, .02 + .10 * b, -1, d=d, h=.195 - .05 * b, roul=.35 * b, feu=eclats(t, (.15, .5), (2.2, .5)) * (1 - b) + .25 * b * (t < 3.7))
def repas(t, w):   # la proie est tenue sur le flanc par les pattes avant
    M = L_.M @ Matrix.Translation(Vector((.10, -.99 + .012 * w, .015 + .010 * w))) @ Matrix.Rotation(1.42, 4, 'Z') @ Matrix.Rotation(1.15 + .03 * w, 4, 'Y'); P_._pose(t, M, None, .10 + .08 * math.sin(2.3 * t) ** 2, (.35, 0, .2), [(.9, -.35), (.7, -.5)], 0, 0, {(c, k): ((c * (.13 - .03 * k), (-.38, -.14, .22)[k] + .02 * math.sin(2 * t + k), -.24), 1) for c in (-1, 1) for k in range(3)})
def _v_mange(t): w = math.sin(2 * math.pi * 1.9 * t); r = E(t, (2.4, 0), (2.7, 1), (3.5, 1), (3.8, 0)); L_.sur(t, SUP, ab(.08), 0, -1, psi=.05, h=.225 + resp(t), tang=.04, feu=0.02, tete=(.10 + .05 * w * (1 - r) - .12 * r, .05 * w * (1 - r), .10 * r), ant=[(.95 + .1 * math.sin(2 * t), .45), (.95 + .1 * math.sin(2.3 * t), .5)], mand=(.5 + .5 * w) * (1 - r) + .15 * r, mains={(-1, 0): ((-.12, -.86, -.02 + .01 * w), 1), (1, 0): ((.24, -.84, -.02 - .01 * w), 1)}); repas(t, w * (1 - r))
_v_mangep = _v_mange
def _v_araignee(t):   # l'araignée avance, tâte du bout de la patte, recule d'un coup
    L_.sur(t, SUP, ab(.86), 0, -1, h=.20 + resp(t), feu=eclats(t, (2.9, .6), (3.8, .6)), tete=(0, 0, .08 * math.sin(2 * t))); re = E(t, (3.15, 0), (3.40, 1)); d = marche_a(t, (0, 1.9, .33)) - .62 * re; A_.sur(t, SUP, ab(-1.42) + d, 0, 1, d=d, tate=E(t, (1.7, 0), (2.1, 1), (3.1, 1), (3.2, 0)), defense=E(t, (3.2, 0), (3.45, 1), (4.2, .3)))
def _v_fuit(t): L_.sur(t, SUP, ab(.95), 0, -1, h=.20 + resp(t), feu=eclats(t, *suite(.45, 1.3, 4, .5))); d = marche_a(t, (.2, 5, .50)); A_.sur(t, SUP, ab(-.55) - d, 0, -1, d=d)
def _v_fin(t): d = marche_a(t, (0, 1.3, .40)); L_.sur(t, SUP, ab(-.35) + d, 0, 1, d=d, h=.20 + resp(t), tang=-.04, feu=eclats(t, *suite(.50, 1.45, 5, .4)), tete=(-.15, 0, .10 * math.sin(t)))
rendu(pose, ACTEURS, marge=.32)
