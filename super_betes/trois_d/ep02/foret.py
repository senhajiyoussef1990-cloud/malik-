# Sous-bois de feuillus d'Amérique du Nord (réalisme maximal) : écorces sculptées, litière de chêne et d'érable, soleil filtré par la canopée.
# foret.decor(PC, lieu='bois'|'route', moment='jour'|'matin'|'soir'|'nuit', couloir=[(x, y, rayon)])   1 unité = 20 cm
from peaux import *
from scipy.spatial import cKDTree
W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1)
LEG = 'LEGER' in os.environ   # aperçu de mouvement : décor réduit
MO = dict(jour=dict(br=(.40, .45, .27), ciel=((.10, .12, .06), (.72, .84, .80), .80), sol=5.6, cs=(1, .87, .66), el=.86, az=.62, clef=(230, (1, .96, .88)), contre=(420, (1, .90, .70)), voile=(2.2, 30)),
          matin=dict(br=(.52, .55, .50), ciel=((.14, .15, .13), (.80, .88, .95), 1.0), sol=4.2, cs=(1, .82, .60), el=1.12, az=.75, clef=(240, (.95, .97, 1)), contre=(420, (1, .88, .70)), voile=(1.4, 21)),
          soir=dict(br=(.46, .27, .13), ciel=((.09, .065, .05), (.62, .50, .52), .62), sol=5.8, cs=(1, .56, .25), el=1.24, az=.70, clef=(200, (1, .88, .74)), contre=(420, (1, .62, .34)), voile=(2.0, 28)),
          nuit=dict(br=(.010, .015, .024), ciel=((.004, .006, .010), (.020, .032, .058), .75), sol=.16, cs=(.55, .70, 1), el=.80, az=.55, clef=(250, (1, .94, .84)), contre=(560, (.52, .68, 1)), voile=(2.5, 20)))
def limbe_f(genre, rq):   # contour d'une vraie feuille : (V, F, nervure 0..1, u)
    if genre == 'erable':   # palmée, cinq lobes pointus
        na, nr = 120, 9; a = np.linspace(-np.pi * .93, np.pi * .93, na); r = np.zeros(na)
        for c, l, w in ((0, 1., .30), (.95, .86, .27), (-.95, .86, .27), (1.95, .52, .26), (-1.95, .52, .26)): r = np.maximum(r, l * np.clip(1 - np.abs(a - c) / (w * 2.1), 0, 1) ** .62)
        r = np.maximum(r, .34 + .06 * np.cos(a)) * (1 + .07 * np.sin(a * 23) + .04 * np.sin(a * 41 + 1)); s = np.linspace(0, 1, nr) ** .85; R, A = np.meshgrid(s, np.arange(na), indexing='ij'); x = (R * r[A.astype(int)] * np.sin(a[A.astype(int)])) * .55; y = (R * r[A.astype(int)] * np.cos(a[A.astype(int)])) * .62 + .30
        nv = np.zeros_like(x)
        for c in (0, .95, -.95, 1.95, -1.95): dx, dy = math.sin(c) * .55, math.cos(c) * .62; L = math.hypot(dx, dy); q = (x * dx + (y - .30) * dy) / L; d = np.abs(x * dy - (y - .30) * dx) / L; nv = np.maximum(nv, np.exp(-(d / .012) ** 2) * (q > 0)); nv = np.maximum(nv, .55 * np.exp(-(((q - d * 1.1) * 9 % 1 - .5) / .13) ** 2) * (d < .16) * (q > 0))
        n, m = nr, na
    else:
        n, m = (74, 13) if genre == 'chene' else (52, 11); t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); e = np.sin(np.pi * np.clip(t * .97 + .02, 0, 1))
        if genre == 'chene': la = .27 * e ** .55 * (.62 + .38 * np.sin(np.pi * (t * 4.3 + .15)) ** 2 * lisse(0, .12, t)) * (1.1 - .25 * np.abs(t - .6)); av = .34
        else: la = .22 * e ** .72 * (1 + .045 * (t * 26 % 1)); av = .22
        x = la[:, None] * u[None]; y = t[:, None] + av * np.abs(x); q = (y - np.abs(x) * 1.25) * (8.6 if genre == 'chene' else 13); nv = np.maximum(np.exp(-(x / .009) ** 2), .6 * np.exp(-((q % 1 - .5) / .10) ** 2))
    g = rq.random(6) * 6.28; cu, cv, tw = .9 * rq.normal() + .5, .9 * rq.normal(), .8 * rq.normal(); z = cu * x ** 2 * 1.9 + cv * (y - .5) ** 2 * .55 + tw * x * (y - .5) + .022 * np.sin(8 * x + 7 * y + g[1]) + .014 * np.sin(21 * y + 9 * x + g[2]) - .008 * nv; z = z + .05 * np.sin(5 * y + g[3]) * np.abs(x) / .25
    V = np.stack([x, y - .5, z], -1).reshape(-1, 3); F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; return V, F, nv.ravel()
def feuille(rq, genre, coul, mat, vive=False):
    V, F, nv = limbe_f(genre, rq); nl = len(V); y0 = V[:, 1].min(); T = tuyau([(.02 * rq.normal(), y0 - .22, .05), (0, y0 - .08, .02), (0, y0 + .06 + (.30 if genre == 'erable' else 0), .0)], ([0, 1], [.010, .007]), 6, 5); F = F + [tuple(k + nl for k in f) for f in f_tuyau(6, 5)]; V = np.r_[V, T]; g = rq.random(4) * 6; c = np.array(coul)[None] * (1 + .35 * bruit(V, 4, g[0]) + .16 * bruit(V, 17, g[1]))[:, None]
    if not vive: c = mx(c, T1((.050, .030, .018), len(V)), .65 * lisse(.30, .75, bruit(V, 9, g[2])) + .30 * lisse(.45, .9, bruit(V, 26, g[3])))
    c[:nl] = c[:nl] * (1 + (.38 if not vive else .55) * nv)[:, None]; c[nl:] = np.array(coul) * .55; return maille_c('feuille', V, F, np.clip(c, 0, 1), mat)
def tronc_ecorce(k, H=15., n=460 if not LEG else 60, m=230 if not LEG else 30):   # fût d'un mètre de tour : plaques d'écorce allongées, crevasses, mousse au pied, lichen ; rayon 1, base évasée
    rq = np.random.default_rng(70 + k); z = np.linspace(-.7, H, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); Z, A = np.meshgrid(z, a, indexing='ij'); Z, A = Z.ravel(), A.ravel(); el = (.30, .20, .38)[k % 3]
    R = (1 + .75 * np.exp(-np.clip(Z, 0, 99) / .8) * (.6 + .4 * np.cos(A * 5 + k))) * (1 + .035 * np.sin(A * 3 + Z * .3 + k)) * (1 - Z / 60); P = np.c_[np.cos(A), np.sin(A), Z]; Q = P * A3(1, 1, el); Q = Q + .055 * np.c_[bruit(P * A3(1, 1, .4), 4, k), bruit(P * A3(1, 1, .4), 4, k + 3), bruit(P, 3, k + 5)]
    S = np.c_[np.cos(b := rq.random(2600) * 6.283), np.sin(b), -.4 + (H * el + .6) * rq.random(2600)]; d, i = cKDTree(S).query(Q, k=2); e = d[:, 1] - d[:, 0]; cr = lisse(.050, .0, e); g = rq.random(len(S))[i[:, 0]]; R = R + .055 * (1 - cr) * (.6 + .7 * g) + .012 * bruit(P * A3(1, 1, .5), 26, 2) + .006 * bruit(P, 60, 4)
    V = np.c_[R * np.cos(A) + .12 * np.sin(Z * .3 + k), R * np.sin(A) + .12 * np.cos(Z * .27 + k), Z]; lum = [((.105, .080, .058), (.250, .205, .160)), ((.085, .075, .065), (.230, .215, .195)), ((.075, .055, .040), (.190, .150, .112))][k % 3]; c = LI(P, *lum, .25 + .55 * g + .30 * bruit(P, 14, 1)); c = mx(c, T1((.022, .016, .012), len(P)), .88 * cr)
    c = mx(c, LI(P, (.040, .075, .016), (.110, .160, .040), .5 + .6 * bruit(P, 12, 6)), .90 * lisse(.05, .45, .85 * np.exp(-np.clip(Z, 0, 99) / 1.7) + .45 * bruit(P * A3(1, 1, .5), 1.8, k) + .22 * np.sin(A + k) - .12)); c = mx(c, T1((.33, .36, .29), len(P)), .75 * lisse(.50, .72, bruit(P * A3(1, 1, .8), 3.6, k + 9))); return V, anneaux(n, m), c
def decor(PC, lieu, moment, couloir, relief, rq, ouvert=False):
    m = MO[moment]; studio.BR = m['br']; nuit = moment == 'nuit'; dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0]); YR = 1.15 if lieu == 'route' else -99; dq = lambda x, y: (np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1]
    def libre(x, y, k=1.): return all(((x - a) / (r * k)) ** 2 + ((y - b) / (r * .62 * k)) ** 2 > 1 for a, b, r in couloir)
    # sol : humus, terre, mousse par plaques
    M_HU = realiste(matiere_attr('humus', .96, Specular_IOR_Level=.2), 2.2, 14, 30, .42, 1.2); brume(M_HU)
    def cs(V):
        c = LI(V, (.030, .021, .013), (.100, .070, .043), .5 + .5 * bruit(V, 2.1, 1)); c = mx(c, LI(V, (.035, .065, .014), (.085, .125, .030), .5 + .5 * bruit(V, 7, 3)), .75 * lisse(.25, .6, bruit(V, .8, 7)))
        if lieu == 'route': c = mx(c, LI(V, (.020, .021, .023), (.050, .050, .050), .5 + .5 * bruit(V, 9, 2) + .3 * bruit(V, 31, 5)), lisse(YR + .12, YR - .06, V[:, 1] + .10 * bruit(V, 2.2, 4)))
        return c
    sol(relief, 62, 440 if not LEG else 90, cs, M_HU, 2., 2.1)
    if lieu == 'route':   # asphalte humide : film d'eau par plaques, gravillons, ligne usée
        M_AS = realiste(matiere_attr('asphalte', .50, Coat_Weight=.55, Coat_Roughness=.10), 1.2, 60, 120, .3, .9, rug=.5); brume(M_AS); n = 340; gx = np.linspace(-1, 1, n); gx = np.sign(gx) * np.abs(gx) ** 1.8 * 40; gy = np.linspace(-26, YR, 260); X, Y = np.meshgrid(gx, gy, indexing='ij'); B = W2(X, Y); V = np.c_[B[:, :2], .006 + .010 * bruit(B, 1.1, 3) + .0035 * bruit(B, 17, 5) + .0025 * bruit(B, 41, 6)]; li = np.exp(-(((V[:, 1] - .50) / .115) ** 8)) * lisse(-.55, .1, bruit(V, 5, 8) + .5 * bruit(V, 19, 3)); c = mx(LI(V, (.013, .014, .016), (.042, .042, .044), .45 + .5 * bruit(V, 33, 2) + .35 * bruit(V, 1.3, 4)), T1((.46, .45, .41), len(V)), .86 * li); F = np.array([(i * 260 + j, (i + 1) * 260 + j, (i + 1) * 260 + j + 1, i * 260 + j + 1) for i in range(n - 1) for j in range(259)]); peau('asphalte', V, F, c, None, M_AS)
    M_MT = realiste(matiere_attr('motte', .85), 3, 16, 40, .4, 1.1); brume(M_MT); mottes(2400 if not LEG else 200, (0, 0), .4, 9, .012, .075, relief if lieu != 'route' else (lambda x, y: np.where(np.asarray(y) > YR + .2, relief(x, y), -3.)), [(.050, .034, .021), (.100, .070, .044), (.17, .14, .11), (.24, .22, .19)], [.4, .35, .17, .08], M_MT, rq, .9)
    if lieu == 'route': mottes(2200 if not LEG else 200, (0, YR), .0, 14, .006, .028, lambda x, y: np.where(np.abs(np.asarray(y) - YR) < .55 + .5 * np.abs(np.sin(np.asarray(x) * 1.7)), relief(x, y), -3.), [(.20, .19, .17), (.10, .10, .10), (.30, .28, .25)], [.4, .35, .25], M_MT, rq, 1.0)
    # litière
    M_FS = m_vegetal('feuille_s', .62, .22); TS = [(.27, .135, .050), (.34, .20, .085), (.19, .095, .042), (.40, .26, .12), (.30, .105, .035), (.44, .30, .10), (.23, .13, .07)]; FS = [feuille(rq, ('chene', 'erable', 'hetre')[i % 3], TS[i % 7], M_FS) for i in range(21)]; n = (5200 if lieu != 'route' else 3000) // (12 if LEG else 1); ds = 15 * rq.random(n) ** .72; an = 6.283 * rq.random(n); X, Y = C0[0] * .5 + ds * np.cos(an) * 1.25, ds * np.sin(an) + 1.2; loc = bruit(W2(X, Y), .75, 5)
    for x, y, b in zip(X, Y, loc):
        q = dq(x, y); route = y < YR
        if (route and rq.random() < .955) or q < -6.3 or (b < -.25 and rq.random() < .72): continue
        f = libre(x, y); k = (.36 + .34 * rq.random()) * (1 if f else .85); pl = (.30 if f else .10); inst(FS[rq.integers(21)], (x, y, zs(x, y) + (.03 + .07 * rq.random() if f else .012)), (pl * rq.normal(), pl * rq.normal(), 6.28 * rq.random()), (k, k, k * (1 if f else .22)))
    # brindilles, bois mort moussu
    M_BR = realiste(matiere_attr('brindille', .85), 3, 20, 40, .4, .8); brume(M_BR)
    def bois(P, r0, r1, nn=40, mm=10, mousse=0., rg=.12): V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2, r1]), nn, mm); C = np.repeat(bezier(P, nn), mm, 0); V = C + (V - C) * (1 + rg * bruit(V, 2.2 / max(r0, .03) ** .6, r0 * 77) * 1.7 + rg * .6 * bruit(V, 7 / max(r0, .03) ** .5, 3))[:, None]; c = LI(V, (.060, .043, .030), (.20, .155, .115), .5 + .6 * bruit(V, 6, 2)); up = lisse(-.1, .8, (V - C)[:, 2] / max(r0, 1e-3)); return peau('bois', V, np.array(f_tuyau(nn, mm)), mx(c, LI(V, (.045, .085, .016), (.12, .175, .040), .5 + .6 * bruit(V, 9, 5)), mousse * np.clip(up + .5 * bruit(V, 3, 8), 0, 1)), None, M_BR)
    for i in range(110 if not LEG else 10):
        x, y = rq.normal() * 5, 1.4 + rq.normal() * 4; a = 6.28 * rq.random(); l = .25 + 1.1 * rq.random() ** 2; r = .010 + .022 * rq.random()
        if libre(x, y, 1.15) and y > YR + .3 and dq(x, y) > -5: z = zs(x, y); bois([(x - l * math.cos(a), y - l * math.sin(a), z + .04), (x + .10 * rq.normal(), y + .1 * rq.normal(), z + .09), (x + l * math.cos(a), y + l * math.sin(a), z + .05)], r, r * .5, 16, 7, .3)
    p = C0 + dc * 4.6 - la * 3.4; bois([tuple(p - la * 3.4 + dc * .8 + V3(0, 0, zs(*(p - la * 3.4)[:2]) + .32 - C0[2])), tuple(p + V3(0, 0, zs(*p[:2]) + .40 - C0[2])), tuple(p + la * 3.0 + dc * .3 + V3(0, 0, zs(*(p + la * 3)[:2]) + .16 - C0[2]))], .46, .30, 200, 70, .95, .16)
    # arbres : quelques fûts détaillés proches, d'autres dans la brume
    M_EC = realiste(matiere_attr('ecorce', .92, Specular_IOR_Level=.2), 3, 18, 40, .3, .8); brume(M_EC); TR = []
    for k in range(3): V, F, c = tronc_ecorce(k); o = peau('fut', V, F, c, None, M_EC); o.location = (0, 120, -40); TR.append(o.data)
    pos = [(7.2, -5.4, .92), (8.6, 3.6, 1.1), (11.5, -.8, .85), (13, 8.4, 1.2), (13.5, -11, 1.1)] + [(15 + 32 * rq.random() ** .9, None, .5 + .9 * rq.random()) for _ in range(44)]
    for q, w, r in pos: w = (rq.random() - .5) * (8 + 1.35 * q) if w is None else w; p = C0 + dc * (q + (2.2 if ouvert else 0)) + la * w; inst(TR[rq.integers(3)], (p[0], p[1], zs(p[0], p[1])), (.03 * rq.normal(), .03 * rq.normal(), 6.28 * rq.random()), (r, r, 1.15))
    # sous-étage : fougères, jeunes érables, buissons, herbe des bois
    M_VG = m_vegetal('vg', .42, .46); TV = [(.052, .092, .024), (.078, .122, .032), (.115, .150, .045)]; TA = TV + [(.19, .17, .045), (.25, .15, .040)]; FO = [fronde(M_VG, rq, TV, 30, 1., .26) for _ in range(5)]; RA = [rameau(M_VG, rq, TA, 15, 1., (.23, .075), (.11, .08, .05), .25, .95) for _ in range(6)]
    FV = [feuille(rq, ('erable', 'hetre', 'chene')[i % 3], TA[i % 5], M_VG, True) for i in range(9)]
    for i in range(34 if not LEG else 8): q = 2.8 + 13 * rq.random(); w = (rq.random() - .5) * (8 + 1.2 * q); p = C0 + dc * q + la * w; p[1] > YR + .8 and fougere(p[0], p[1], zs(p[0], p[1]), 1.15 + 1.1 * rq.random(), FO, rq, 11)
    for i in range(44 if not LEG else 0): q = 5.5 + 22 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (9 + 1.3 * q); buisson(p[0], p[1], zs(p[0], p[1]), 1.5 + .9 * rq.random(), 1.5 + 1.9 * rq.random(), RA, rq, 46, 1.25)
    for i in range(1500 if not LEG else 0): q = 7 + 26 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (10 + 1.3 * q); inst(FV[rq.integers(9)], (p[0], p[1], 4.2 + 9 * rq.random()), rq.random(3) * 6.28, .7 + .8 * rq.random())
    n = 46000 if not LEG else 2500; nt = 620; dt = 1.3 + 11 * rq.random(nt) ** .75; at = 6.283 * rq.random(nt); k = rq.integers(nt, size=n); x = (C0[0] * .5 + dt * np.cos(at) * 1.2)[k] + rq.normal(size=n) * .13; y = (dt * np.sin(at) + 1.)[k] + rq.normal(size=n) * .13; d_ = dq(x, y); g = (y > YR + .25) & (d_ > -5.6); g &= np.array([libre(a_, b_, .95) for a_, b_ in zip(x, y)]); L = (.16 + .46 * rq.random(n) ** 1.6) * np.where(d_ < -1.2, .55, 1); herbes(x[g], y[g], relief(x[g], y[g]) - .02, L[g], TV + [(.26, .23, .085)], M_VG, rq, .0072, .75)
    n = 26000 if not LEG else 900; nt = 150; dt = .8 + 8 * rq.random(nt) ** .8; at = 6.283 * rq.random(nt); k = rq.integers(nt, size=n); x = (dt * np.cos(at) * 1.3)[k] + rq.normal(size=n) * .20; y = (dt * np.sin(at) + 1)[k] + rq.normal(size=n) * .20; g = y > YR + .2; herbes(x[g], y[g], relief(x[g], y[g]) - .01, .035 + .055 * rq.random(g.sum()), TV, M_VG, rq, .0055, .6, 'mousse')
    # lumière : ciel, soleil rasant à travers la canopée (feuilles hors champ qui tachent le sol), appoint doux
    ciel(*m['ciel']); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = m['sol']; so.color = m['cs']; so.angle = .012; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); sg = 1 if PC.get('contre', 1) > 0 else -1; D = (dc * math.cos(m['az']) + la * sg * math.sin(m['az'])) * math.sin(m['el']) + V3(0, 0, math.cos(m['el'])); ob.rotation_euler = Vector(tuple(D)).to_track_quat('Z', 'Y').to_euler(); e1 = np.cross(D, V3(0, 0, 1)); e1 /= np.linalg.norm(e1); e2 = np.cross(D, e1); ce = V3(C0[0], C0[1], .6)
    for i in range(0 if LEG else 620 if moment != 'nuit' else 60):
        u, v = 17 * (rq.random(2) - .5) * 1.5
        if bruit(np.array([[u, v, 0.]]), .42, 6)[0] > .16 or (u * u + v * v < 1.7 ** 2 and rq.random() < .8): continue
        inst(FV[rq.integers(9)], tuple(ce + D * (21 + 5 * rq.random()) + e1 * u + e2 * v), rq.random(3) * 6.28, .9 + 1.3 * rq.random())
    P0 = V3(*PC['p']); cl = ce + (P0 - ce) * .62 - la * sg * 3.4 + V3(0, 0, 3.6); lampe(tuple(cl), tuple(ce), 2.6 if nuit else 4.2, m['clef'][0], m['clef'][1]); lp_ = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'AREA'][-1]; lp_.visible_glossy = lieu != 'route'; lampe(tuple(ce + dc * 4.4 - la * sg * 3.4 + V3(0, 0, 4.4)), tuple(ce), 1.5, m['contre'][0] * .55, (.80, .92, 1.) if not nuit else m['contre'][1]); lampe(tuple(ce + dc * 4.6 + la * sg * 3.6 + V3(0, 0, 5.4)), tuple(ce), 1.3, m['contre'][0], m['contre'][1])
    for o in bpy.data.objects:   # pas de reflet de projecteur sur la route mouillée, en plan large
        if lieu == 'route' and PC['f'] < 60 and o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_glossy = False
    camera(PC, m['voile']); return FV, FO, RA, dc, la, C0
