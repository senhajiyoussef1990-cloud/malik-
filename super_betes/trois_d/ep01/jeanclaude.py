# Papy Jean-Claude, le requin du Groenland (Somniosus microcephalus) : python jeanclaude.py sortie/ plan mode images
from base1 import *
studio.BR = (.009, .038, .048)
PLANS = dict(
 passe=dict(cl='moyen', p=(-10.5, -9.5, 1.5), c=(.0, -.05, 1.95), f=66, d=.05, fl=(-.4, -1.0, 2.), s=3),
 gros=dict(cl='gros', p=(-4.4, -6.6, 1.75), c=(-.12, -1.95, 1.98), f=72, d=.045, fl=(-.35, -2.1, 2.0), s=4),
 dessous=dict(cl='moyen', p=(-4.2, -8.8, .55), c=(0, -.3, 2.75), f=38, d=.045, fl=(0, -1.2, 2.7), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ZN = 2.75 if PLAN == 'dessous' else 2.05
M_RQ = matiere_attr('peau_r', .62, Specular_IOR_Level=.30); realiste(M_RQ, 4.5, 30, 110, .38, .40, rug=.64)
G1, G2, G3 = A3(.072, .066, .058), A3(.165, .152, .132), A3(.36, .355, .34)
class Requin:
    """corps lourd en cigare, museau court et arrondi, toutes petites nageoires, peau grise marbrée et balafrée, oeil voilé avec son parasite ; avant = -Y, 5 unités"""
    def __init__(s):
        r = s.r = vide('requin'); r.rotation_mode = 'QUATERNION'
        s.yy = [-2.62, -2.52, -2.30, -1.95, -1.4, -.6, .2, 1.0, 1.55, 1.95, 2.25]; s.RR = [.10, .20, .305, .395, .465, .505, .475, .335, .205, .125, .100]
        def f(P):
            y = P[..., 1]; R = np.interp(y, s.yy, s.RR); z0 = np.interp(y, [-2.6, -1.8, 0, 2.2], [.02, -.02, -.02, .05]); d = (np.hypot(P[..., 0] * np.interp(y, [-2.6, -1.9, 1.4, 2.2], [.93, .98, 1.05, 1.3]), P[..., 2] - z0) - R) * .82; d = np.maximum(d, np.maximum(-2.60 - y, y - 2.27)); return smin(d, ell(P, (0, -2.43, .01), (.255, .235, .200)), .10)
        V, F = sculpte(f, (-.62, -2.78, -.66), (.62, 2.36, .66), .030); s.V0 = V; n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; s.N = normales(V, F); V += s.N * (.006 * bruit(V, 2.2, 4))[:, None]
        ma = .5 * bruit(V, 3.0, 2) + .3 * bruit(V, 7, 5) + .2 * bruit(V, 17, 3); c = mx(T1(G1, n), T1(G2, n), lisse(-.35, .45, ma)); c = mx(c, T1(G1 * .62, n), .55 * lisse(.05, .45, z) * lisse(-.2, .4, bruit(V, 1.6, 8))); c = mx(c, T1(G2 * 1.1, n), .4 * lisse(-.1, -.4, z)); c = c * (1 + .05 * np.sin(y * 95 + 6 * bruit(V, 3, 1)))[:, None]
        # balafres claires
        rq = np.random.default_rng(3)
        for _ in range(34): p = V[rq.integers(n)]; d = rq.normal(size=3) * A3(.2, 1, .5); d /= np.linalg.norm(d); q = V - p; a = q @ d; e = np.linalg.norm(q - a[:, None] * d, axis=1); L = .06 + .30 * rq.random() ** 2; k = lisse(.014, .005, e) * lisse(L, L * .7, np.abs(a)); c = mx(c, T1(G3, n), .7 * k)
        for _ in range(60): p = V[rq.integers(n)]; k = lisse(1, .5, np.linalg.norm(V - p, axis=1) / (.012 + .03 * rq.random())); c = mx(c, T1(G3 if rq.random() < .6 else G1 * .5, n), .7 * k)
        # bouche sous le museau, fentes des branchies, narines
        bo = np.exp(-((y - (-2.20 + .9 * x ** 1.5 * 1.2)) / .016) ** 2) * lisse(-.055, -.10, z) * lisse(.33, .28, x); V -= s.N * (.045 * bo)[:, None]; c = mx(c, T1((.02, .016, .015), n), .9 * bo)
        for i in range(5): yb = -1.52 + .105 * i; k = np.exp(-((y - yb - .10 * (z + .1)) / .013) ** 2) * lisse(-.30, -.24, z) * lisse(.10, .04, z) * (x > .2); V -= s.N * (.030 * k)[:, None]; c = mx(c, T1((.03, .026, .025), n), .85 * k)
        s.B = peau('corps', V, F, c, r, M_RQ); s.A = []
        def nag(nom, b, t, N, ep): W, Fw = aileron(b, t, N, ep, 34, 26); cw = mx(T1(G1, len(W)), T1(G2, len(W)), .5 + .5 * bruit(W, 5, 2)) * (1 - .18 * np.cos(np.repeat(np.linspace(0, 1, 34), 26) * 9))[:, None]; s.A.append((peau(nom, W, Fw, cw, r, M_RQ), W, nom))
        for c_ in (-1, 1): nag('pect', [(c_ * .30, -1.02, -.27), (c_ * .62, -.86, -.40), (c_ * .84, -.62, -.50)], [(c_ * .30, -.60, -.27), (c_ * .56, -.50, -.40), (c_ * .80, -.50, -.50)], (c_ * .35, 0, 1), .038); nag('pelv', [(c_ * .15, .92, -.24), (c_ * .33, 1.08, -.36), (c_ * .40, 1.24, -.41)], [(c_ * .15, 1.22, -.22), (c_ * .30, 1.29, -.33), (c_ * .38, 1.32, -.40)], (c_ * .6, 0, 1), .024)
        nag('dos1', [(0, -.15, .40), (0, .06, .56), (0, .24, .64)], [(0, .26, .37), (0, .30, .50), (0, .36, .61)], (1, 0, 0), .028); nag('dos2', [(0, 1.18, .24), (0, 1.32, .35), (0, 1.44, .40)], [(0, 1.46, .16), (0, 1.48, .27), (0, 1.54, .37)], (1, 0, 0), .020)
        nag('cauh', [(0, 2.02, .02), (0, 2.36, .28), (0, 2.68, .62)], [(0, 2.30, .02), (0, 2.58, .20), (0, 2.80, .54)], (1, 0, 0), .034); nag('caub', [(0, 2.02, .06), (0, 2.22, -.16), (0, 2.38, -.38)], [(0, 2.32, .10), (0, 2.42, -.08), (0, 2.46, -.32)], (1, 0, 0), .032)
        # oeil laiteux et copépode Ommatokoita accroché à la cornée
        MO = matiere('oeil_r', (.045, .075, .062), .16, Coat_Weight=.8, Subsurface_Weight=.2); MP = matiere('pup_r', (.010, .020, .022), .2, Coat_Weight=.6); MK = matiere('copepode', (.62, .56, .40), .5, Subsurface_Weight=.4, Subsurface_Radius=(.06, .05, .03)); MB = matiere('bord_r', (.035, .033, .032), .6); s.K = []
        for c_ in (-1, 1):
            xo = np.abs(V[(np.hypot(y + 2.18, z - .085) < .04)][:, 0]).max(); bosse('bord', (.020, .050, .041), MB, r, (c_ * (xo - .010), -2.18, .085), (0, 0, c_ * .25)); bosse('oeil', (.030, .040, .033), MO, r, (c_ * (xo - .006), -2.18, .085), (0, 0, c_ * .25)); bosse('pup', (.016, .020, .017), MP, r, (c_ * (xo + .013), -2.185, .086), (0, 0, c_ * .25)); bosse('event', (.012, .020, .014), MB, r, (c_ * (xo - .055), -1.95, .235))
            e = vide('cop', r); e.location = (c_ * (xo + .022), -2.176, .082); P = [(0, 0, 0), (c_ * .035, .05, -.02), (c_ * .040, .13, -.055), (c_ * .030, .20, -.075)]; w = tuyau(P, ([0, .2, .45, .7, 1], [.004, .007, .017, .020, .010]), 26, 9); peau('cop', w, np.array(f_tuyau(26, 9)), T1((.6, .55, .4), len(w)), e, MK)
            for sg in (-1, 1): w = tuyau([P[-1], (c_ * .032 + sg * .012, .27, -.10), (c_ * .03 + sg * .018, .36, -.13)], ([0, .3, 1], [.007, .010, .005]), 14, 7); peau('oeufs', w, np.array(f_tuyau(14, 7)), T1((.6, .55, .4), len(w)), e, MK)
            s.K.append((e, c_)); bosse('narine', (.018, .022, .010), MB, r, (c_ * .135, -2.545, -.055), (0, 0, c_ * .6))
    def pose(s, t, q=qz(0), pos=(0, 0, 0), f=.22):   # nage très lente : tout l'arrière ondule
        s.r.rotation_quaternion = q; s.r.location = pos
        def onde(V): W = V.copy(); k = np.clip((V[:, 1] + 1.9) / 4.5, 0, 1.2); W[:, 0] += .42 * k ** 1.9 * np.sin(2 * np.pi * f * t - 1.25 * V[:, 1]) - .035 * np.sin(2 * np.pi * f * t + 2.2); return W
        maj(s.B, onde(s.V0))
        for o, W0, nom in s.A:
            W = W0.copy()
            if nom == 'pect': W[:, 2] += (np.abs(W0[:, 0]) - .30).clip(0) * (.10 + .10 * math.sin(2 * math.pi * f * t + 1))
            maj(o, onde(W))
        for e, c in s.K: e.rotation_euler = (.10 * math.sin(2 * t + c), 0, c * (.12 + .10 * math.sin(1.4 * t)))
# ---------------------------------------------------------------- fond arctique
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); P = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); return (.38 * bruit(P, .33, 3) + .10 * bruit(P, 1.1, 5)).reshape(np.shape(x)) + .10 * np.clip(y - 5, 0, 20)
rq = np.random.default_rng(9); M_VA = matiere_attr('vase', .95); grain(M_VA, 22, .9); brume(M_VA); sol(relief, 48, 220, lambda V: mx(T1((.035, .038, .036), len(V)), T1((.130, .128, .115), len(V)), .5 + .35 * bruit(V, 1.5, 1) + .25 * bruit(V, 6, 4)), M_VA, 5.)
M_RC = mat_nu(m_mele('roche', (.030, .032, .032), (.125, .120, .110)), .95); grain(M_RC, 9, .9); brume(M_RC); RO = []
for i in range(60): x = (rq.random() - .5) * 26; y = -3 + 20 * rq.random(); k = .16 + .75 * rq.random() ** 2.4; z = float(relief(x, y)) + .1 * k; rocher(x, y, z, k, M_RC, i * 1.7); RO.append((x, y, z, k))
for i in range(420): x = (rq.random() - .5) * 18; y = -7 + 15 * rq.random(); k = .02 + .07 * rq.random() ** 2; bosse('caillou', (k * 1.3, k, k * .7), M_RC, None, (x, y, float(relief(x, y)) + .01), (0, 0, 6 * rq.random()))
# laminaires, coraux mous et ophiures
M_AL = m_vegetal('laminaire', .4, .35); TA = [(.075, .060, .015), (.12, .095, .025), (.055, .070, .020)]
def laminaire(rq): n, m = 34, 7; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); w = .085 * np.sin(np.pi * np.clip(t * .9 + .06, 0, 1)) ** .6; g = 6 * rq.random(); V = np.stack([w[:, None] * u, np.tile(t[:, None], (1, m)), .035 * np.sin(t[:, None] * 24 + g + u * 1.5) * np.abs(u) + .05 * np.sin(t[:, None] * 5 + g)], -1).reshape(-1, 3); c = np.tile(np.array(TA[rq.integers(3)]), (len(V), 1)) * (1 + .3 * bruit(V, 6, g))[:, None]; return maille_c('lam', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, M_AL)
LM = [laminaire(rq) for _ in range(6)]
for x, y, z, k in RO[:46]:
    if y > .8 or abs(x) > 3.5: [inst(LM[rq.integers(6)], (x + .6 * k * rq.normal(), y + .5 * k * rq.normal(), z + .45 * k), (.95 + .5 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), .8 + 1.3 * rq.random()) for _ in range(9)]
M_CO = matiere_attr('corail', .55, Subsurface_Weight=.35, Subsurface_Radius=(.06, .03, .03)); brume(M_CO)
for i in range(15):
    x, y = (rq.random() - .5) * 14, -3 + 11 * rq.random(); z = float(relief(x, y)); H = .16 + .26 * rq.random(); co_ = [(.26, .085, .055), (.28, .17, .11), (.25, .20, .13)][i % 3]; L = [tuyau([(x, y, z - .05), (x + .04, y, z + H * .5), (x, y, z + H)], ([0, .5, 1], [.045, .035, .02]), 12, 8)]
    for j in range(16): a = 6.28 * rq.random(); zz = z + H * (.35 + .6 * rq.random()); l = .10 + .14 * rq.random(); L.append(tuyau([(x, y, zz), (x + l * .6 * math.cos(a), y + l * .6 * math.sin(a), zz + .05), (x + l * math.cos(a), y + l * math.sin(a), zz + .13)], ([0, .6, 1], [.016, .022, .026]), 12, 8))
    f_ = np.array(f_tuyau(12, 8)); V = np.concatenate(L); peau('corail', V, np.concatenate([f_ + q * 96 for q in range(len(L))]), T1(co_, len(V)) * (1 + .3 * bruit(V, 30, 2))[:, None], None, M_CO)
neige(620, (16, 15, 7), (-9.5, -10, .1), .003, .011, (.20, .30, .32), rq); ciel((.003, .014, .020), (.035, .18, .23) if PLAN != 'dessous' else (.10, .42, .50), .95); soleil_eau(1.25, (.62, .95, 1), (.30, -.45, 0), .75); lampe((-5, -8, 6.5), (0, -1, 2), 3.4, 620, (.72, .95, 1)); lampe((4.5, 3.5, 6), (0, -.5, 2.2), 2.4, 900, (.45, .85, 1)); camera(PC, (1.5, 15)); cadre(LM, rq, PC['f'], dict(passe=[(1.12, -1.1, 6)], gros=[(1.15, -1.1, 5)], dessous=[(-1.12, -1.05, 6), (1.15, -1.1, 4)])[PLAN], .85)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); R_ = Requin(); R_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t): R_.pose(t, qz(.10 if PLAN != 'dessous' else .22) @ qy(.05 * math.sin(.7 * t)), (0, (.7 if PLAN == 'passe' else .15) - .30 * t, ZN + .03 * math.sin(.8 * t)))
rendu(pose, ACTEURS)
