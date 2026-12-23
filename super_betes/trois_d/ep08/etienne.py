# Étienne le condylure étoilé (Condylura cristata), marais d'Amérique du Nord : python etienne.py sortie/ plan mode images   (1 unité = 4 cm)
from peaux import *
EAU = PLAN == 'bulles'; studio.BR = (.105, .125, .055) if EAU else (.26, .31, .25)
PLANS = dict(
 pose=dict(cl='moyen', p=(-5.6, -6.6, 2.1), c=(.05, -.22, .40), f=72, d=.055, fl=(-.2, -1.2, .4), s=3),
 gros=dict(cl='gros', p=(-2.7, -6.4, 1.15), c=(.0, -1.55, .42), f=112, d=.050, fl=(-.02, -1.88, .38), s=4),
 bulles=dict(cl='moyen', p=(-7.2, -3.4, 1.9), c=(0, -.60, 1.32), f=66, d=.050, fl=(-.1, -1.4, 1.3), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; NOI, BRU, ROS, ROC, GRP = A3(.052, .041, .036), A3(.120, .092, .075), A3(.52, .155, .150), A3(.70, .32, .28), A3(.155, .110, .095)
M_ET = realiste(matiere_attr('etoile', .32, Subsurface_Weight=.45, Subsurface_Radius=(.05, .02, .015), Coat_Weight=.40, Coat_Roughness=.18), 5, 40, 62, .16, .9, rug=.32); M_PT = realiste(matiere_attr('patte_e', .48, Coat_Weight=.2), 5, 30, 34, .28, .9)
def f_corps(P): d = smin(ell(P, (0, .42, .47), (.46, .92, .42)), ell(P, (0, -.38, .44), (.43, .62, .40)), .22); d = smin(d, ell(P, (0, -1.02, .42), (.275, .48, .270)), .16); d = smin(d, ell(P, (0, -1.46, .385), (.135, .36, .125)), .12); return d
class Condylure:
    """petite taupe noire, corps en cylindre, vingt-deux rayons roses autour des narines, mains énormes tournées vers l'extérieur, queue épaisse ; avant = -Y"""
    LG = [.24, .28, .31, .33, .34, .33, .31, .28, .24, .17, .13]
    def __init__(s):
        r = s.r = vide('condylure'); r.rotation_mode = 'QUATERNION'; V, F = sculpte(f_corps, (-.6, -1.95, 0), (.6, 1.5, 1.), .026); s.V0 = V
        tc = lambda P: mx(LI(P, NOI, BRU, .35 + .6 * bruit(P, 5, 1)), T1(BRU * 1.5, len(P)), .6 * lisse(-1.35, -1.70, P[:, 1]))
        s.C = Piece('corps', V, F, tc, 230000, lambda P: .030 + .085 * lisse(-1.75, -.7, P[:, 1]), lambda P: np.c_[P[:, 0] * .2, np.ones(len(P)), -.35 * np.ones(len(P))], r, ray=.0030, meche=.75 if not EAU else 1.6, couche=.92, chauve=lambda P: P[:, 1] < -1.755)
        def fn(P): d = smin(ell(P, (0, .03, 0), (.112, .10, .102)), ell(P, (0, -.035, .0), (.088, .055, .070)), .04); return np.maximum(np.maximum(d, -ell(P, (.036, -.095, .004), (.018, .045, .021))), -ell(P, (-.036, -.095, .004), (.018, .045, .021)))
        n = s.n = vide('nez', r); V, F = sculpte(fn, (-.15, -.14, -.14), (.15, .18, .14), .0085); c = LI(V, ROS, ROC, .5 + .6 * bruit(V, 14, 1)); c = mx(c, T1((.08, .012, .010), len(V)), lisse(.030, .018, np.linalg.norm(np.c_[np.abs(V[:, 0]) - .036, (V[:, 1] + .06) * .4, V[:, 2] - .004], axis=1))); peau('truffe', V, F, c, n, M_ET); s.E = Tuyaux(n, M_ET, 34, 14)
        MO = matiere('oeil_c', (.004, .004, .005), .08, Coat_Weight=1.); [bosse('oeil', (.026,) * 3, MO, r, (c * .196, -1.17, .565)) for c in (-1, 1)]; rv = np.random.default_rng(5); n_ = 90; a = rv.random(n_) * 6.283; y = -1.72 + .34 * rv.random(n_); rr = np.interp(y, [-1.75, -1.4], [.10, .17]); soies(r, np.c_[rr * np.cos(a), y, .39 + rr * np.sin(a)], np.c_[np.cos(a), -.35 + .7 * rv.random(n_), np.sin(a)], .16 + .16 * rv.random(n_), .0022, matiere('vib', (.10, .08, .07), .4), .1)
        def main(P):   # large pelle : paume ronde, cinq doigts soudés
            d = ell(P, (0, -.02, .0), (.175, .205, .062))
            for j in range(5): a = -.85 + .42 * j; d = smin(d, ell(P, (.150 * math.sin(a), -.03 - .185 * math.cos(a), .0), (.048, .085, .046)), .035)
            return smin(d, ell(P, (0, .18, .02), (.10, .15, .075)), .08)
        s.M = []
        for c in (-1, 1):
            e = vide('main', r); V, F = sculpte(main, (-.32, -.36, -.12), (.32, .38, .14), .0125); K = semis(V, .036, 5); g_, i = plaques(V, K); V = V - normales(V, F) * (.006 * np.exp(-(g_ / .008) ** 2))[:, None]; c_ = LI(V, GRP, ROS * .55 + GRP * .4, .5 + .5 * np.random.default_rng(1).random(len(K))[i] - .3); peau('paume', V, F, c_ * (1 - .4 * np.exp(-(g_ / .010) ** 2))[:, None], e, M_PT); G = Tuyaux(e, realiste(matiere_attr('ongle_c', .35, Coat_Weight=.3), 5, 30, 60, .15, .2), 18, 10); L = []
            for j in range(5): a = -.85 + .42 * j; b = V3(.160 * math.sin(a), -.03 - .235 * math.cos(a), .008); d = V3(math.sin(a) * .8, -math.cos(a) - .15, 0); d /= np.linalg.norm(d); L.append(([tuple(b - d * .03), tuple(b + d * .10 + V3(0, 0, .012)), tuple(b + d * (.235 - .02 * abs(j - 2)) + V3(0, 0, -.030))], ([0, .2, .7, 1], [.034, .036, .024, .006]), (1.15, .75)))
            G.pose(L, lambda V, u, k: LI(V, (.52, .38, .28), (.74, .62, .48), u)); s.M.append((c, e))
        s.J = Tuyaux(r, M_PT, 26, 12); s.nq, s.mq = 120, 22; s.Q = None
    def pose(s, t, pos=(0, 0, 0), q=qz(0), nage=False, balaye=1.):
        s.r.location = pos; s.r.rotation_quaternion = q; V = s.V0.copy(); k = lisse(-.7, -1.7, V[:, 1]); fr = 2 * math.pi * 3.2; dx, dz = .055 * math.sin(fr * t * .5) * balaye, .035 * math.sin(fr * t) * balaye; V[:, 0] += dx * k ** 1.5; V[:, 2] += dz * k ** 1.5 + .010 * math.sin(2.2 * t) * np.exp(-((V[:, 1] - .3) / .6) ** 2); s.C.pose(V); s.n.location = (dx, -1.80, .385 + dz); L = []
        for c in (-1, 1):
            for j, lg in enumerate(s.LG):
                a = .13 + 2.84 * j / 10; d = V3(c * math.sin(a), 0, math.cos(a)); o = .30 + .24 * math.sin(fr * t + .7 * j + (0 if c > 0 else .5)) * (.35 + .65 * balaye) + .10 * math.sin(3.1 * j + 1.7 * t); f = V3(0, -1, 0); b = d * A3(.088, 1, .078) + V3(0, -.005, 0); m_ = b + d * lg * .50 + f * lg * (.10 + .30 * o); e = b + d * lg * (.98 - .25 * abs(o)) + f * lg * (.12 + 1.0 * o); L.append(([tuple(b - d * .035 + V3(0, .03, 0)), tuple(b + d * lg * .12), tuple(m_), tuple(e)], ([0, .15, .5, .85, .96, 1], [.022, .025, .028, .026, .020, .007]), (1, 1)))
        s.E.pose(L, lambda V, u, k: mx(LI(V, ROS, ROC, .30 + .55 * u + .3 * bruit(V, 16, 1)), T1(ROS * .72, len(V)), .5 * lisse(.2, .0, u)))
        for c, e in s.M:
            if nage: a = math.sin(2 * math.pi * 1.7 * t + (0 if c > 0 else math.pi)); e.location = (c * .60, -.70 - .28 * a, .30 + .05 * a); e.rotation_euler = (-.2 + .5 * a, c * 1.0, c * (1.0 - .5 * a))
            else: a = math.sin(2 * math.pi * .6 * t + (0 if c > 0 else 1.6)); e.location = (c * .535, -.93 - .05 * a, .115 + .02 * max(0, a)); e.rotation_euler = (.10, c * .42, c * .80)
        L = []
        for c in (-1, 1):
            hp = V3(c * .40, .98, .26)
            if nage: a = math.sin(2 * math.pi * 1.7 * t + (math.pi if c > 0 else 0)); an = V3(c * .55, 1.35 - .15 * a, .10); fo = an + V3(c * .18, .28 + .1 * a, -.10)
            else: an = V3(c * .56, 1.16, .075); fo = V3(c * .74, .84, .045)
            L.append(([tuple(hp), tuple((hp + an) / 2 + V3(c * .06, 0, .03)), tuple(an), tuple(fo)], ([0, .4, .7, 1], [.13, .085, .062, .075]), (1.1, .8)))
            for j in range(5): w = -.55 + .27 * j; d = (fo - an) / np.linalg.norm(fo - an); d = V3(d[0] * math.cos(w) - d[1] * math.sin(w), d[0] * math.sin(w) + d[1] * math.cos(w), d[2]); L.append(([tuple(fo - d * .03), tuple(fo + d * .10 + V3(0, 0, .014)), tuple(fo + d * .21 + V3(0, 0, -.018))], ([0, .4, .7, 1], [.034, .028, .018, .004]), (1, 1)))
        s.J.pose(L, lambda V, u, k: mx(LI(V, GRP, ROS * .5 + GRP * .4, .4 + .5 * bruit(V, 9, 1)), T1((.60, .48, .36), len(V)), .85 * lisse(.62, .70, u) * (k % 6 > 0)))
        w = math.sin(1.6 * t); P = [(0, 1.18, .44), (.02, 1.45, .34), (.10 + .04 * w, 1.90, .17), (.34 + .08 * w, 2.40, .11), (.72 + .12 * w, 2.78, .09)] if not nage else [(0, 1.18, .44), (.04 * w, 1.5, .42), (.16 * w, 2.0, .40), (.10 * w, 2.5, .44), (-.14 * w, 2.95, .50)]; C = bezier(P, s.nq); u = np.linspace(0, 1, s.nq); an = np.abs(np.sin(np.pi * u * 46)) ** .5; V, _ = gaine(C, np.interp(u, [0, .1, .35, .7, .95, 1], [.105, .105, .130, .080, .030, .004]) * (.93 + .08 * an), s.mq)
        if s.Q is None: ft = anneaux(s.nq, s.mq); ft = np.concatenate([ft[:, [0, 1, 2]], ft[:, [0, 2, 3]]]); s.Q = Piece('queue', V, ft, lambda P: LI(P, NOI * 1.4, GRP * .8, .5 + .5 * bruit(P, 9, 1)), 9000, .085, (.2, 1, -.1), s.r, ray=.0030, meche=.5, couche=.8)
        s.Q.pose(V)
# ---------------------------------------------------------------- berge de marais : boue noire, mousse, feuilles, joncs ; ou l'eau trouble
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); QL = lambda x, y: ((np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1], (np.asarray(x) - C0[0]) * la[0] + (np.asarray(y) - C0[1]) * la[1])
def relief(x, y): q, w = QL(x, y); B = W2(x, y); return -.03 + (.13 * bruit(B, .9, 3) + .05 * bruit(B, 3, 5)).reshape(np.shape(x)) * lisse(.9, 2.2, np.hypot(x, y - .1)) + .014 * bruit(B, 8, 2).reshape(np.shape(x)) - (.55 * lisse(2.2, 3.4, q + .5 * bruit(B, .45, 8).reshape(np.shape(x))) * lisse(26, 18, q) if not EAU else 0) + 1.6 * lisse(19, 30, q)
zs = lambda x, y: float(relief(x, y)); M_BU = realiste(matiere_attr('boue', .42 if not EAU else .9, Coat_Weight=.35 if not EAU else 0, Coat_Roughness=.25), 1.6, 10, 34, .40, 1.2); brume(M_BU); sol(relief, 46, 420, lambda V: LI(V, (.026, .018, .012), (.085, .058, .036), .5 + .5 * bruit(V, 1.7, 1)), M_BU, 8., 2.0); M_MO = realiste(matiere_attr('motte', .55, Coat_Weight=.25), 3, 14, 40, .4, 1.2); brume(M_MO); mottes(3600, (0, 0), .95, 6.5, .012, .085, relief, [(.030, .020, .013), (.060, .040, .025), (.10, .072, .048), (.15, .13, .11)], [.4, .35, .17, .08], M_MO, rq, 1.3)
M_FM = m_vegetal('fm', .55, .15); FM = [feuille_morte(rq, [(.17, .090, .038), (.24, .13, .050), (.11, .058, .028), (.30, .19, .08)][i % 4], M_FM) for i in range(10)]
for i in range(240 if not EAU else 120):
    x, y = rq.normal() * 3.8, rq.normal() * 3.8
    if math.hypot(x / 1.0, (y - .2) / 1.7) > 1.35: inst(FM[rq.integers(10)], (x, y, max(zs(x, y), -.18 if not EAU else -9) + .03), (.2 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), .45 + .6 * rq.random())
M_VG = m_vegetal('vg', .45, .4); TV = [(.085, .150, .030), (.13, .20, .045), (.065, .11, .028)]; TJ = [(.12, .18, .055), (.18, .21, .075), (.26, .23, .11)]
if not EAU:
    n = 90000; nt = 260; a = 6.283 * rq.random(nt); d = 1.25 + 4.5 * rq.random(nt) ** .8; k = rq.integers(nt, size=n); r_ = (.10 + .30 * rq.random(nt))[k] * rq.random(n) ** .5; b = 6.283 * rq.random(n); x, y = (d * np.cos(a))[k] + r_ * np.cos(b), (d * np.sin(a) * 1.2 + .1)[k] + r_ * np.sin(b); z = relief(x, y); g = (z > -.16) & (np.hypot(x, (y - .1) * .62) > .95); herbes(x[g], y[g], z[g] - .01, .07 + .10 * rq.random(g.sum()), TV, M_VG, rq, .0085, .5, 'mousse')
    ME = matiere('eau', (.010, .014, .010), .05, Specular_IOR_Level=.6); brume(ME); X = np.linspace(-60, 60, 160); GX, GY = np.meshgrid(X, X, indexing='ij'); maille('eau', np.c_[GX.ravel(), GY.ravel(), -.20 + .006 * bruit(np.c_[GX.ravel(), GY.ravel(), 0 * GX.ravel()], 1.4, 2)], np.array([(i * 160 + j, (i + 1) * 160 + j, (i + 1) * 160 + j + 1, i * 160 + j + 1) for i in range(159) for j in range(159)]), ME)
n = 15000 if not EAU else 5000; nt = 210 if not EAU else 70; q = (4.2 + 26 * rq.random(nt) ** 1.3) if not EAU else 4.5 + 10 * rq.random(nt); w = (rq.random(nt) - .5) * (7 + 1.5 * q); k = rq.integers(nt, size=n); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * .22; herbes(P[:, 0], P[:, 1], np.maximum(relief(P[:, 0], P[:, 1]), -.4 if not EAU else -9), (2.2 + 4.2 * rq.random(n)), TJ, M_VG, rq, .030, .30, 'joncs')
if not EAU:
    RA = [rameau(M_VG, rq, [(.07, .12, .035), (.11, .16, .05), (.15, .19, .06)], 18, 1., (.22, .07)) for _ in range(5)]
    for i in range(46): q = 22 + 22 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.5; buisson(p[0], p[1], 1 + 5 * rq.random(), 3.2, 3.0, RA, rq, 50, 2.6)
    ciel((.40, .46, .38), (.80, .88, .90), .55); lampe((-4.6, -5.4, 5.4), (0, -.6, .4), 2.0, 420, (1, .96, .88)); lampe((4, 3.6, 4.6), (0, 0, .4), 1.5, 1100, (.86, .95, 1)); lampe((-4.6, 3.2, 3.6), (0, -.2, .5), 1.4, 640, (.90, .97, 1)); camera(PC, (6, 46)); cadre([ruban(rq, TJ, M_VG, .03, 30, .05) for _ in range(4)], rq, PC['f'], dict(pose=[(1.2, -1.2, 3)], gros=[(1.25, -1.2, 2)])[PLAN], .9)
else: neige(420, (9, 9, 5), (-4.5, -6.5, .0), .003, .011, (.36, .34, .20), rq); ciel((.060, .070, .026), (.42, .52, .24), .85); soleil_eau(1.8, (.92, 1, .74), (.45, -.30, 0), 1.4, .5, 2.6); lampe((-5, -4, 6), (0, -.6, 1.3), 1.8, 420, (.96, 1, .86)); lampe((4, 3, 5.4), (0, 0, 1.3), 1.5, 900, (.80, 1, .74)); camera(PC, (3.5, 20))
AVANT = set(o.name for o in bpy.data.objects); C_ = Condylure(); BU = []
if EAU: M_BL = m_gelee('bulle', (.70, .82, .74), (.88, 1, .90), .06, .85, 1.6, .16); GB = np.random.default_rng(4).random((34, 5)); BU = [bosse('bulle', (1,) * 3, M_BL, None, (0, 0, 0)) for _ in GB]
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if not EAU: C_.pose(t); return
    bpy.context.scene.cycles.transparent_max_bounces = 24; p0 = V3(0, 0, .92 + .04 * math.sin(1.3 * t)); C_.pose(t, tuple(p0), qx(-.02) @ qy(.05 * math.sin(1.2 * t)), True, .5)
    for i, (o, g) in enumerate(zip(BU, GB)):   # soufflées puis ravalées ; quelques-unes remontent
        if i < 15: k = .5 + .5 * math.sin(2 * math.pi * 1.4 * t - .6 - .7 * g[3]); r = (.030 + .050 * g[0]) * (.45 + .55 * k); a = 6.283 * g[1]; x = p0 + V3(.13 * math.cos(a) * k * g[2], -1.93 - .22 * k * g[4], .385 + .13 * math.sin(a) * k * g[2])
        else: u = (g[3] + .45 * t) % 1; r = .018 + .045 * g[0]; x = p0 + V3(.22 * (g[1] - .5) + .05 * math.sin(9 * u + 6 * g[2]), -2.0 + .5 * u + .2 * (g[4] - .5), .5 + 2.1 * u)
        o.location = tuple(x); o.scale = (r, r, r * .92)
rendu(pose, ACTEURS)
