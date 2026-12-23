# Ginette la puce du chat (Ctenocephalides felis) dans le pelage : python ginette.py sortie/ plan mode images   (1 unité = 1 mm)
from arthro import *
studio.BR = (.21, .15, .10)
PLANS = dict(
 marche=dict(cl='moyen', p=(-7.6, -3.6, 1.5), c=(0, -.05, .86), f=92, d=.055, fl=(-.2, -.3, 1.05), s=3),
 gros=dict(cl='gros', p=(-5.6, -3.9, 1.35), c=(-.02, -.62, 1.10), f=122, d=.050, fl=(-.12, -.75, 1.1), s=4),
 saut=dict(cl='moyen', p=(-8.2, -4.0, 2.1), c=(0, -.5, 1.95), f=70, d=.050, fl=(-.2, -.3, 1.3), s=5))
M_SP = matiere('soie_p', (.30, .13, .045), .3)
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; M_CU = carapace('cuticule_p', .24, .55, .30, .30, 6, 40, 70, Subsurface_Weight=.30, Subsurface_Radius=(.12, .04, .015), Subsurface_Scale=.5); A1, A2, A0 = A3(.150, .044, .013), A3(.255, .090, .027), A3(.042, .013, .005)
class Puce:
    """corps très plat sur les côtés, plaques en tuiles, peignes noirs à la joue et au cou, soies couchées, énormes pattes arrière ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('puce'); r.rotation_mode = 'QUATERNION'
        def f(P): d = ell(P, (0, .30, .02), (.185, .72, .445)); d = smin(d, ell(P, (0, -.36, .03), (.160, .36, .315)), .12); d = smin(d, ell(P, (0, -.74, .0), (.125, .215, .215)), .07); return smin(d, ell(P, (0, -.80, -.10), (.095, .15, .15)), .05)
        V, F = sculpte(f, (-.3, -1.1, -.6), (.3, 1.15, .6), .0145); N = normales(V, F); y, z = V[:, 1], V[:, 2]; n = len(V); q = y + .16 * z * (y > -.5) + .55; pas = np.where(q < .45, .15, .185); u = np.mod(q, pas) / pas; de = (.024 * u ** 1.6 - .006) * lisse(-.62, -.52, y) * lisse(1.02, .92, y); V = V + N * de[:, None]; c = mx(T1(A1, n), T1(A2, n), .5 + .45 * bruit(V, 3, 2)); c = mx(c, T1(A0, n), .75 * lisse(.80, .97, u) * lisse(-.62, -.55, y)); c = mx(c, T1(A2 * 1.15, n), .55 * lisse(-.05, -.40, z)); c = mx(c, T1(A0, n), .45 * lisse(.22, .42, z)); s.B = peau('corps', V, F, c, r, M_CU)
        MO = matiere('oeil_p', (.004, .003, .003), .12, Coat_Weight=1.); MN = matiere('peigne', (.018, .007, .004), .25, Coat_Weight=.5); L = []
        for c_ in (-1, 1):
            bosse('oeil', (.020, .034, .034), MO, r, (c_ * .098, -.80, .035))
            for i in range(9): a = -.95 + 1.9 * i / 8; ph = 1.25 * a; zz, xx = .02 + .30 * math.sin(ph), c_ * (.052 + .115 * math.cos(ph)); L.append(tuyau([(xx, -.545, zz), (xx * 1.10, -.48, zz * 1.02), (xx * 1.08, -.395, zz * 1.03)], ([0, .6, 1], [.015, .012, .003]), 9, 6))   # peigne du cou
            for i in range(8): yy = -.93 + .042 * i; zz = -.165 - .020 * i; L.append(tuyau([(c_ * .075, yy, zz), (c_ * .092, yy + .03, zz - .045), (c_ * .088, yy + .075, zz - .085)], ([0, .6, 1], [.013, .010, .003]), 9, 6))   # peigne de la joue
            L.append(tuyau([(c_ * .045, -.90, -.20), (c_ * .055, -.95, -.33), (c_ * .050, -.90, -.44)], ([0, .5, 1], [.020, .018, .008]), 9, 6)); L.append(tuyau([(c_ * .11, -.70, .06), (c_ * .135, -.655, .09), (c_ * .135, -.61, .06)], ([0, .5, 1], [.018, .026, .014]), 9, 6))
        ft = np.array(f_tuyau(9, 6)); V2 = np.concatenate(L); peau('peignes', V2, np.concatenate([ft + k * 54 for k in range(len(L))]), T1((.018, .007, .004), len(V2)), r, MN); bosse('trompe', (.012, .02, .12), MN, r, (0, -.90, -.34))
        rq = np.random.default_rng(4); rim = np.where((u > .86) & (y > -.6) & (y < .95) & (np.abs(z) < .40))[0]; k = rq.choice(rim, 330); soies(r, V[k], N[k] * .30 + np.array([0, 1., -.05]) + rq.normal(size=(330, 3)) * .06, .10 + .09 * rq.random(330), .0058, M_SP); k = rq.choice(np.where((y < -.66) & (z > -.1))[0], 34); soies(r, V[k], N[k] * .5 + np.array([0, .8, 0]), .06 + .05 * rq.random(34), .0045, M_SP)
        s.T = Tuyaux(r, M_CU, 18, 11); s.so = None
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=None, plie=0., ext=0.):   # plie : ramassée avant le saut ; ext : pattes arrière détendues
        s.r.rotation_quaternion = q; s.r.location = pos; L = []; S0, S1 = [], []; H = -1.02 + .24 * plie
        for i, (y0, yp, x0, xp, rr) in enumerate(((-.62, -1.10, .075, .34, (.082, .070, .042, .026, .020)), (-.40, -.36, .09, .42, (.090, .078, .046, .028, .020)), (-.12, .52, .105, .40, (.135, .122, .066, .040, .028)))):
            for c in (-1, 1):
                a, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), .12, .10) if pas is not None else (0, 0); h = V3(c * x0, y0, -.22); p = V3(c * xp, yp + a, H + lv)
                if i == 2: p = p * (1 - ext) + V3(c * .16, 1.55, -.92) * ext; co = V3(c * .19, y0 + .10, -.58 + .16 * plie); ge = V3(c * .34, y0 - .28 - .08 * plie, -.50 + .30 * plie) * (1 - ext) + V3(c * .22, y0 + .55, -.70) * ext; ch = (ge * .30 + p * .70 + V3(c * .03, .14, .16)) * (1 - ext) + (ge * .4 + p * .6) * ext
                else: p = p * (1 - ext) + V3(c * .20, y0 + .40, -.72) * ext; co = V3(c * .17, y0 + .02, -.50); ge = V3(c * (xp - .06), y0 - (.16 if i == 0 else .10), -.56 + .10 * plie); ch = ge * .30 + p * .70 + V3(c * .02, .06 if i == 0 else -.06, .12)
                P = [h, co, ge, ch, p + V3(0, -.0, .02), p + V3(c * .02, (.20 if i else -.16) * (1 - 2 * ext * (i == 0)), .0)]; L += segs(P, rr, 1.1); S0 += [P[2] * (1 - w) + P[3] * w for w in np.linspace(.25, .95, 6)] + [P[3] * (1 - w) + P[4] * w for w in np.linspace(.2, .95, 4)]; S1 += [V3(c * .35, .8, -.35)] * 10
        s.T.pose(L, lambda V, u, k: mx(mx(T1(A1 * 1.15, len(V)), T1(A2 * 1.1, len(V)), .5 + .5 * bruit(V, 8, 1)), T1(A0, len(V)), .7 * lisse(.88, .98, u)))
        S0, S1 = np.array(S0), np.array(S1); S1 = S1 / np.linalg.norm(S1, axis=1, keepdims=True)
        if s.so is None: s.so = soies(s.r, S0, S1, np.full(len(S0), .13), .0060, M_SP, .1)
        u = np.linspace(0, 1, 5)[None, :, None]; bouge_soies(s.so, S0[:, None] + S1[:, None] * .13 * u)
# ---------------------------------------------------------------- pelage : une forêt de poils
rq = np.random.default_rng(9); M_PC = matiere_attr('poil_chat', .38, Specular_IOR_Level=.45); poil_doux(M_PC); M_PE = realiste(matiere_attr('peau_chat', .55, Subsurface_Weight=.4, Subsurface_Radius=(.3, .12, .08)), 1.2, 7, 14, .22, .5, rug=.6)
relief = lambda x, y: .10 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .7, 2).reshape(np.shape(x)); sol(relief, 40, 160, lambda V: T1((.42, .235, .185), len(V)) * (1 + .15 * bruit(V, 1.5, 3))[:, None], M_PE, 4.)
def pelage(n, x0, x1, y0, y1, ray, L0, L1, g=None):
    x, y = rq.uniform(x0, x1, n), rq.uniform(y0, y1, n); ok = g(x, y) if g else np.ones(n, bool); x, y = x[ok], y[ok]; n = len(x); L = rq.uniform(L0, L1, n); t = np.linspace(0, 1, 9); inc = .55 + .12 * rq.normal(size=n); la = .10 * rq.normal(size=n); cr = .10 * rq.normal(size=n); X = np.stack([x[:, None] + L[:, None] * (la[:, None] * t + cr[:, None] * t * t), y[:, None] + L[:, None] * inc[:, None] * t ** 1.35, relief(x, y)[:, None] - .05 + L[:, None] * t * (1 - .20 * t)], -1); h = bpy.data.hair_curves.new('pelage'); h.add_curves([9] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', (ray * (.7 + .6 * rq.random((n, 1))) * (1 - .75 * t[None] ** 3) * np.clip(t[None] * 9 + .75, 0, 1)).ravel().astype(np.float32)); te = np.array([(.42, .28, .155), (.24, .14, .072), (.58, .45, .30), (.10, .062, .038)]); c = te[rq.choice(4, n, p=[.4, .27, .2, .13])] * (.75 + .5 * rq.random((n, 1))); a = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[c, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_PC); col.objects.link(bpy.data.objects.new('pelage', h))
couloir = lambda x, y: ~((x > -9) & (x < .55) & (np.abs(y + (.1 if PLAN != 'gros' else .45) + (.52 if PLAN != 'gros' else .62) * np.clip(-x, 0, 9)) < (1.75 if PLAN != 'gros' else 3.0) - .02 * x)); pelage(5200, -9, 22, -11, 16, .060, 4.2, 8.5, couloir); pelage(3600, -6, 14, -9, 12, .026, 2.0, 4.8, couloir); pelage(26, -3.4, -1.6, -3.2, 2.2, .050, 3.5, 6., lambda x, y: (np.abs(y + .1 + .52 * -x) > 1.15))
for i in range(60): x, y = rq.normal() * 2.4, rq.normal() * 3; k = .02 + .06 * rq.random() ** 2; bosse('squame', (k * 1.6, k, k * .25), matiere('sq', (.62, .50, .40), .7) if i == 0 else bpy.data.materials['sq'], None, (x, y, float(relief(np.array(x), np.array(y))) + .015), (.3 * rq.normal(), .3 * rq.normal(), 6 * rq.random()))
ciel((.10, .06, .035), (.90, .74, .55), .75); cp = V3(*PC['p']); lampe(tuple(cp * .8 + V3(-.5, 1.6, 2.6)), (0, -.2, 1.), 2.2, 420, (1, .95, .87)); lampe(tuple(cp * .7 + V3(1.5, -2.5, .2)), (0, -.4, 1.), 1.6, 150, (1, .88, .74)); lampe((2.2, 1.6, 8.5), (0, 0, 1), 2.2, 2300, (1, .86, .62)); camera(PC, (1.2, 15))
AVANT = set(o.name for o in bpy.data.objects); P_ = Puce(); P_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if PLAN == 'saut':
        pl = E(t, (.25, 0), (.70, 1), (.76, 1), (.80, 0)); ex = E(t, (.76, 0), (.80, 1), (1.05, 1), (1.3, .4)); u = max(0, t - .77); P_.pose(t, qx(-.95 * E(t, (.70, 0), (.82, 1)) + 1.7 * u) if u < 1.5 else qx(0), (0, -1.0 * u, 1.05 - .24 * pl + 6.2 * u - 3.2 * u * u), plie=pl, ext=ex); return
    p = 1.15 * t; P_.pose(t, qz(.05 * math.sin(2 * math.pi * p)) @ qy(.04 * math.sin(2 * math.pi * p + 1)), (0, (.45 if PLAN == 'marche' else .12) - .387 * p * (1. if PLAN == 'marche' else .3), 1.06 + .015 * math.sin(4 * math.pi * p)), pas=p if PLAN == 'marche' else .3 * p)
rendu(pose, ACTEURS)
