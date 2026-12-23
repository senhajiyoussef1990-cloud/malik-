# Nadine l'araignée de Darwin (Caerostris darwini) sur sa toile au-dessus d'une rivière, Madagascar : python nadine.py sortie/ plan mode images   (1 unité = 1 cm)
from arthro import *
studio.BR = (.36, .46, .30)
PLANS = dict(
 toile=dict(cl='moyen', p=(-4.6, -9.6, .9), c=(0, 0, .42), f=76, d=.075, fl=(0, -.3, 0), s=3),
 gros=dict(cl='gros', p=(-3.4, -7.0, -1.2), c=(0, -.1, .22), f=108, d=.065, fl=(0, -.35, -.2), s=4),
 riviere=dict(cl='large', p=(-9.0, -48, 2.6), c=(1.5, 0, .3), f=50, d=.10, fl=(0, 0, 0), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; NO, BR_, BL, RX = A3(.022, .015, .011), A3(.110, .062, .034), A3(.52, .47, .40), A3(.21, .115, .055); M_CU = carapace('peau_a', .55, .12, .32, .6, 6, 34, 46, Specular_IOR_Level=.3); M_BL = matiere('soie_b', (.62, .57, .49), .5); M_NO = matiere('soie_n', (.045, .030, .020), .45)
class Araignee:
    """corps trapu couleur d'écorce, abdomen large à deux bosses, touffes blanches, pattes annelées et velues ; avant = -Y, dos = +Z"""
    def __init__(s):
        r = s.r = vide('araignee'); r.rotation_mode = 'QUATERNION'
        def f(P):
            d = ell(P, (0, -.60, .02), (.37, .44, .29)); d = smin(d, ell(P, (0, -.90, .04), (.22, .20, .20)), .10); a = ell(P, (0, .42, .20), (.70, .66, .46)); a = smin(a, ell(P, (0, .82, .10), (.42, .40, .34)), .15)
            for c in (-1, 1): a = smin(a, ell(P, (c * .40, .12, .56), (.150, .150, .23)), .12); a = smin(a, ell(P, (c * .56, .42, .42), (.10, .11, .13)), .08); a = smin(a, ell(P, (c * .27, .62, .56), (.085, .09, .11)), .07); a = smin(a, ell(P, (c * .15, .92, .34), (.08, .09, .09)), .06)
            return smin(d, a, .05)
        V, F = sculpte(f, (-.9, -1.3, -.5), (.9, 1.45, .95), .024); N = normales(V, F); n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; ab = lisse(-.22, -.14, y); V = V + N * (.022 * bruit(V, 5, 3) * ab + .010 * bruit(V, 14, 6))[:, None]; c = mx(T1(BR_, n), T1(NO, n), np.clip(.5 + .8 * bruit(V, 2.6, 1), 0, 1)); c = mx(c, T1(RX, n), .7 * lisse(.2, .6, bruit(V, 3.4, 4))); cl = lisse(.15, .45, bruit(V, 2.2, 9) + .5 * np.exp(-((y - .30) / .16) ** 2) * (x < .5) - .2) * ab * lisse(.05, .3, z); c = mx(c, T1(BL, n), .85 * cl); c = mx(c, T1(NO, n), .8 * np.exp(-((y + .17) / .05) ** 2)); s.B = peau('corps', V, F, c, r, M_CU); rq = np.random.default_rng(3)
        k = rq.choice(np.where(cl > .3)[0], 1100); soies(r, V[k], N[k] + np.array([0, .7, 0]) + rq.normal(size=(1100, 3)) * .3, .05 + .06 * rq.random(1100), .0036, M_BL, .1); k = rq.choice(n, 2600); soies(r, V[k], N[k] + np.array([0, .6, 0]) + rq.normal(size=(2600, 3)) * .3, .05 + .08 * rq.random(2600), .0030, M_NO, .1); k = rq.choice(np.where((y < -.35) & (z > .05))[0], 900); soies(r, V[k], N[k] + np.array([0, .8, 0]), .06 + .05 * rq.random(900), .0034, M_BL, .1)
        MO = matiere('oeil_a', (.004, .004, .005), .05, Coat_Weight=1.); [bosse('oeil', (k_,) * 3, MO, r, p) for p, k_ in [((c * a, b, h), k_) for c in (-1, 1) for a, b, h, k_ in ((.060, -1.085, .115, .042), (.072, -1.045, .185, .036), (.205, -.985, .100, .026), (.215, -.965, .140, .024))]]; [bosse('chelicere', (.090, .12, .17), M_CU, r, (c * .095, -1.06, -.10), (.35, 0, 0)) for c in (-1, 1)]; [couleurs(o, T1(NO * 1.4, len(o.data.vertices))) for o in r.children if o.name.startswith('chelicere')]; s.T = Tuyaux(r, M_CU, 18, 11); s.so = None; s.g = rq.random((900, 4)); s.gn = rq.normal(size=(900, 3))
    def pose(s, t, q, pos, jeu=1., pied=None):   # huit pattes posées sur les rayons de la toile
        s.r.rotation_quaternion = q; s.r.location = pos; L = []; X0, D0 = [], []
        for i, (a, R, xh, yh) in enumerate(((.42, 2.05, .20, -.80), (.86, 1.85, .27, -.68), (1.62, 1.25, .27, -.52), (2.52, 1.75, .22, -.38))):
            for c in (-1, 1):
                b = jeu * (.05 * math.sin(1.3 * t + 2 * i + c) + .12 * max(0, math.sin(.9 * t + 1.9 * i + 2.4 * c)) ** 10); an = a + b; h = V3(c * xh, yh, -.05); p = V3(c * math.sin(an) * R, -.55 - math.cos(an) * R, -.42 + 0 * b); d = p - h; g = h + d * .38 + V3(0, 0, .52 - .10 * (i == 2)); ti = h + d * .74 + V3(0, 0, .26); L += segs([h, h + d * .10 + V3(0, 0, .06), g, ti, p, p + d / np.linalg.norm(d) * .10 + V3(0, 0, -.03)], (.115, .118, .092, .060, .034), 1.06)
        s.T.pose(L, lambda V, u, k: mx(mx(T1(NO * 1.5, len(V)), T1(BR_, len(V)), .5 + .5 * bruit(V, 6, 1)), T1(BL * .8, len(V)), .85 * np.isin(k % 5, (1, 2, 3)) * (lisse(.10, .16, u) * lisse(.36, .30, u) + lisse(.60, .66, u) * lisse(.84, .78, u)))); S = [l for j, l in enumerate(L) if j % 5 in (1, 2, 3)]; P0 = np.array([[l[0][0], l[0][-1]] for l in S]); k = (s.g[:, 0] * len(S)).astype(int); w = s.g[:, 1:2]; b = P0[k, 0] * (1 - w) + P0[k, 1] * w; ax = P0[k, 1] - P0[k, 0]; ax /= np.linalg.norm(ax, axis=1, keepdims=True); d = s.gn - (s.gn * ax).sum(1, keepdims=True) * ax; d /= np.linalg.norm(d, axis=1, keepdims=True); D = d + ax * .8; D /= np.linalg.norm(D, axis=1, keepdims=True); uu = np.linspace(0, 1, 5)[None, :, None]
        if s.so is None: s.so = soies(s.r, b, D, np.full(900, .1), .0040, M_BL)
        bouge_soies(s.so, b[:, None] + d[:, None] * .05 + D[:, None] * (.10 + .10 * s.g[:, 2])[:, None, None] * uu)
# ---------------------------------------------------------------- toile géométrique verticale (plan XZ) et ses longs ponts de soie
rq = np.random.default_rng(9); M_FI = matiere('fil', (.88, .90, .88), .18, Specular_IOR_Level=.8, Transmission_Weight=.25, Emission_Color=(.9, .95, .9, 1), Emission_Strength=.10); GR = PLAN == 'riviere'; NR = 46 if GR else 34; RT = 14. if GR else 6.2
def courbes(L, r, nom):
    n = len(L); X = np.array(L, float); h = bpy.data.hair_curves.new(nom); h.add_curves([X.shape[1]] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', np.full(n * X.shape[1], r, np.float32)); h.materials.append(M_FI); o = bpy.data.objects.new(nom, h); col.objects.link(o); return o
an = np.sort((np.arange(NR) + .25 * rq.normal(size=NR)) / NR * 2 * np.pi); ex = RT * (1 + .06 * rq.normal(size=NR)); pt = lambda i, r: np.array([math.cos(an[i % NR]) * r, 0, math.sin(an[i % NR]) * r - .02 * r * math.sin(an[i % NR])]); ep = 2.2 if GR else 1.
courbes([[pt(i, .10), pt(i, ex[i] * .5), pt(i, ex[i])] for i in range(NR)], .0075 * ep, 'rayons'); L = []
for j in range(5):
    for i in range(NR): r = .28 + .11 * j; L.append([pt(i, r), (pt(i, r) + pt(i + 1, r + .02)) / 2, pt(i + 1, r + .02)])
for j in range(120 if GR else 46):
    r = 1.45 + .098 * j + .012 * rq.normal()
    for i in range(NR):
        if rq.random() < .02 or r > ex[i] * .97: continue
        a, b = pt(i, r + .098 * i / NR), pt(i + 1, r + .098 * (i + 1) / NR); L.append([a, (a + b) / 2 * .992 - V3(0, 0, .010 * r / 3), b])
courbes(L, .0042 * ep, 'spirale'); CA = [pt(i, ex[i]) for i in range(NR)]; courbes([[CA[i], (CA[i] + CA[(i + 1) % NR]) / 2 * .97, CA[(i + 1) % NR]] for i in range(NR)], .011 * ep, 'cadre'); AN = [(-32, 3, 17), (33, 4, 14), (-30, 0, -9), (31, 2, -8), (-34, 2, 4)]; courbes([[CA[k], (CA[k] + np.array(a)) / 2 - V3(0, 0, .5), np.array(a, float)] for a in AN for k in [int(np.argmin([np.linalg.norm(c_ - np.array(a)) for c_ in CA]))]], .016 * ep, 'ponts')
MG = matiere('rosee', (1, 1, 1), .02, Transmission_Weight=1., IOR=1.33)
for l in rq.choice(len(L), 90): p = L[l][1]; bosse('rosee', (.018 + .016 * rq.random(),) * 3, MG, None, tuple(p))
# rivière forestière qui s'enfonce dans l'image
dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); ZE = -13.; LR = 20.
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; w = (x - C0[0]) * la[0] + (y - C0[1]) * la[1]; W = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); b = bruit(W, .05, 2).reshape(np.shape(x)); m = 9 * np.sin(q * .022) * lisse(20, 90, q); return ZE - 3 + 6.5 * lisse(LR - 2, LR + 6, np.abs(w - m) + 5 * b) + 1.2 * b + 14 * lisse(110, 190, q)
zs = lambda x, y: float(relief(x, y)); M_SO = realiste(matiere_attr('berge', .95), .8, 5, 9, .4, 1.); brume(M_SO); sol(relief, 260, 240, lambda V: mx(T1((.05, .045, .02), len(V)), T1((.10, .13, .035), len(V)), .5 + .5 * bruit(V, .5, 1)), M_SO, 60., 1.5); M_EA = matiere('eau', (.045, .055, .028), .05, IOR=1.33, Specular_IOR_Level=.6); grain(M_EA, .9, .25); brume(M_EA); maille('eau', np.array([(-320, -120, ZE), (320, -120, ZE), (320, 420, ZE), (-320, 420, ZE)], float), [(0, 1, 2, 3)], M_EA)
M_VG = m_vegetal('vg', .36, .36); TA = [(.040, .105, .020), (.070, .150, .030), (.12, .20, .045), (.17, .22, .06)]; RA = [rameau(M_VG, rq, TA, 14, 1., (.26, .10), (.12, .09, .06), .25, 1.) for _ in range(5)]; PA = [fronde(M_VG, rq, TA[1:], 34, 1., .34, .62, True) for _ in range(3)]; M_EC = mat_nu(m_mele('ecorce', (.075, .060, .045), (.24, .20, .155)), .9); grain(M_EC, 1.6, .9); brume(M_EC); mea = lambda q: 9 * math.sin(q * .022) * float(lisse(20, 90, np.array(q)))
for i in range(64):   # lisière des deux rives, arbres penchés vers l'eau, palmiers
    q = 14 + 130 * (i / 63) ** 1.35; c = -1 if i % 2 else 1; w = mea(q) + c * (LR + 1 + 9 * rq.random()); p = C0 + dc * q + la * w; H = 20 + 16 * rq.random(); z0 = zs(p[0], p[1])
    if i % 5 == 2:
        t_ = (p[0] - c * la[0] * 3, p[1] - c * la[1] * 3, z0 + H * .75); tronc_([(p[0], p[1], z0 - 1), (p[0], p[1], z0 + H * .4), t_], .55, .40, M_EC, 24, 9, .06)
        for j in range(17): a = 6.283 * j / 17; e = .9 * rq.random(); pose_r(PA[j % 3], t_, (math.cos(a), math.sin(a), .75 - 1.0 * e), 8 + 3 * rq.random(), rq)
        continue
    t_ = V3(p[0], p[1], z0 + H) - la * c * 4; tronc_([(p[0], p[1], z0 - 1), (p[0] + .5 * rq.normal(), p[1], z0 + H * .5), tuple(t_)], .75, .28, M_EC, 26, 9, .08); [buisson(t_[0] + 3.5 * rq.normal(), t_[1] + 3.5 * rq.normal(), z0 + H * h, 5.5, 4.5, RA, rq, 46, 3.4) for h in (.45, .66, .82, .97)]
for i in range(120): q = 10 + 130 * rq.random() ** 1.5; c = -1 if i % 2 else 1; w = mea(q) + c * (LR - .5 + 5 * rq.random()); p = C0 + dc * q + la * w; buisson(p[0], p[1], max(ZE + .5, zs(p[0], p[1])), 3.2, 3.4, RA, rq, 34, 2.6)
for i in range(70): q = 150 + 50 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * 190; buisson(p[0], p[1], ZE + 2 + 30 * rq.random(), 10, 9, RA, rq, 22, 8)
so = (.6, 1, .75); ciel((.10, .14, .07), (.86, .95, .92), 1.0); lampe((-5, -7, 6), (0, 0, 0), 2.4, 520, (1, .95, .86)); lampe((5, 7, 6.5), (0, 0, 0), 2.6, 1100, (1, .90, .70)); camera(PC, (30, 190)); cadre(RA, rq, PC['f'], dict(toile=[(-1.14, 1.10, 4)], gros=[(1.2, 1.12, 3)], riviere=[(-1.10, 1.05, 6), (1.12, -1.10, 4)])[PLAN], .6)
AVANT = set(o.name for o in bpy.data.objects); N_ = Araignee(); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t): N_.pose(t, qx(math.pi / 2 + .03 * math.sin(1.1 * t)) @ qz(.06 * math.sin(.7 * t)), (0, -.44, .45))
rendu(pose, ACTEURS)
