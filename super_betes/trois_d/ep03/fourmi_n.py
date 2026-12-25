# Fourmi des bois à dôme (tête et thorax roux, abdomen noir), version documentaire : anatomie, marche sans glissement, charges   (1 unité = 2 mm ; avant = -Y)
from arthro import *
Q_ = lambda q: np.array(q.to_matrix()); G0 = {}
RX, RC, NR = A3(.300, .070, .020), A3(.430, .125, .034), A3(.020, .014, .012); BR_ = A3(.075, .030, .016)
def mat_(nom, f): return bpy.data.materials.get(nom) or f()
M_CU = carapace('cuticule_f', .38, .22, .32, .17, 5, 85, 210, Subsurface_Weight=.10, Subsurface_Radius=(.06, .02, .01), Sheen_Weight=.12, Sheen_Roughness=.45)
M_PA = carapace('pattes_f', .36, .20, .30, .14, 7, 70, 160, Sheen_Weight=.15)
M_CO = realiste(matiere_attr('cou_f', .45, Coat_Weight=.15, Subsurface_Weight=.25, Subsurface_Radius=(.05, .02, .01)), 14, 90, 230, .28, .45)
def m_oeil_f():   # œil composé : facettes
    m = matiere('oeil_f', (.010, .007, .006), .20, Coat_Weight=.5, Coat_Roughness=.10); grain(m, 165, .35); return m
M_OE = m_oeil_f(); M_SO = matiere('soie_f', (.62, .47, .27), .42); M_DU = matiere('duvet_f', (.42, .36, .27), .45); M_DE = matiere('dent_f', (.020, .010, .007), .28, Coat_Weight=.4)
def tete_v(pas):
    def f(P):
        ax = np.abs(P[..., 0]); Q = np.stack([ax, P[..., 1], P[..., 2]], -1)
        d = ell(P, (0, -1.10, .035), (.262, .235, .195)); d = smin(d, ell(Q, (.125, -1.02, .03), (.150, .165, .165)), .07); d = smin(d, ell(P, (0, -1.27, -.015), (.185, .150, .135)), .08); d = smin(d, ell(Q, (.12, -1.24, -.03), (.085, .13, .10)), .05); d = smin(d, ell(P, (0, -1.385, -.005), (.098, .055, .060)), .030)   # joues, clypéus
        d = smin(d, ell(P, (0, -.865, -.005), (.085, .060, .080)), .05); fo = ell(Q, (.088, -1.275, .118), (.030, .030, .024)); return np.maximum(d, -fo)
    V, F = sculpte(f, (-.34, -1.50, -.26), (.34, -.76, .30), pas); N = normales(V, F); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V)
    V = V - N * (.010 * np.exp(-(x / .008) ** 2) * lisse(.05, .12, z) * lisse(-1.0, -1.1, y) + .010 * np.exp(-((y + 1.335 - .25 * x) / .010) ** 2) * (z > -.03) * (x < .12))[:, None]
    c = mx(T1(RX, n), T1(RC, n), .5 + .45 * bruit(V, 4, 2)); c = mx(c, T1(BR_, n), .55 * lisse(.12, .22, z) * lisse(-1.2, -1.0, y) * lisse(-.6, .5, bruit(V, 3, 1) + .3)); c = mx(c, T1(RC * 1.1, n), .6 * lisse(-1.28, -1.36, y)); c = mx(c, T1(BR_, n), .7 * np.exp(-((y + 1.405) / .012) ** 2) * (np.abs(z) < .04)); return V, F, N, c
def corps_v(pas):   # pronotum, mésonotum, propodéum, pétiole en écaille
    def f(P):
        Q = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1)
        d = ell(P, (0, -.50, .075), (.170, .205, .150)); d = smin(d, ell(P, (0, -.64, .030), (.110, .125, .115)), .06); d = smin(d, ell(P, (0, -.55, -.05), (.115, .16, .11)), .05); t = ell(P, (0, -.25, .075), (.122, .170, .135)); t = smin(t, ell(P, (0, -.22, -.05), (.130, .20, .115)), .05); d = smin(d, t, .030); q = ell(P, (0, .065, .010), (.112, .165, .135)); q = smin(q, ell(P, (0, .08, -.07), (.120, .17, .10)), .05); d = smin(d, q, .028)
        p = smin(ell(P, (0, .315, .040), (.100, .046, .150)), smin(ell(P, (0, .30, -.075), (.062, .13, .062)), ell(P, (0, .42, -.055), (.050, .09, .050)), .04), .055); d = smin(d, p, .022); return d
    V, F = sculpte(f, (-.25, -.82, -.24), (.25, .50, .28), pas); N = normales(V, F); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V)
    su = lambda y0, pe, l=.008: np.exp(-((y - y0 - pe * z) / l) ** 2); s = np.clip(su(-.335, -.35) + su(-.075, .30) * .9 + su(-.42, .8, .006) * (z < .02) * .7 + su(.19, 0, .006) * .4, 0, 1); V = V - N * (.011 * s)[:, None]
    for y0, z0 in ((-.27, .02), (.10, .02)): r_ = np.hypot(y - y0, z - z0); V = V + N * (.006 * np.exp(-((r_ - .020) / .006) ** 2) * (x > .08))[:, None]; s = np.maximum(s, np.exp(-(r_ / .012) ** 2) * (x > .08))   # stigmates
    c = mx(T1(RX, n), T1(RC, n), .5 + .45 * bruit(V, 4, 5)); c = mx(c, T1(BR_, n), .75 * s); c = mx(c, T1(BR_, n), .45 * lisse(.12, .21, z) * lisse(.2, .8, bruit(V, 3, 1) + .4)); c = mx(c, T1(RX * .45, n), .5 * lisse(-.06, -.17, z)); return V, F, N, c
def gastre_v(pas):   # tergites qui se recouvrent, bord clair, pointe fine
    def f(P): return smin(smin(ell(P, (0, .87, .035), (.330, .440, .300)), ell(P, (0, 1.18, -.03), (.170, .260, .165)), .12), ell(P, (0, .47, -.05), (.10, .09, .10)), .08)
    V, F = sculpte(f, (-.42, .36, -.36), (.42, 1.52, .42), pas); N = normales(V, F); y, z = V[:, 1], V[:, 2]; n = len(V); yy = y + .10 * z; b = np.array([.36, .70, .95, 1.14, 1.28, 1.60]); i = np.clip(np.searchsorted(b, yy) - 1, 0, 4); u = np.clip((yy - b[i]) / (b[i + 1] - b[i]), 0, 1); V = V + N * (.020 * u ** 1.6 - .006 + .003 * bruit(V, 7, 2))[:, None]
    c = T1(NR, n) * (1 + .30 * bruit(V, 3, 4))[:, None]; c = mx(c, T1((.145, .090, .050), n), .85 * lisse(.93, .985, u) * (i < 4)); c = mx(c, T1(RX * .55, n), .85 * lisse(.60, .44, y + .18 * z)); return V, F, N, c
def branche_ik(h, a, L1, L2, bas, so):   # genou : longueurs constantes du fémur et du tibia
    d = a - h; D = np.linalg.norm(d); e = d / D; D_ = min(D, (L1 + L2) * .995); u = (L1 ** 2 - L2 ** 2 + D_ ** 2) / (2 * D_); H = math.sqrt(max(L1 ** 2 - u ** 2, .0004)); n = so - e * (so @ e); n = n / (np.linalg.norm(n) + 1e-9); return h + e * u * D / D_ + n * H
def frag(rg, n=22, m=13):   # morceau de feuille découpé
    t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); w = .62 * np.sin(np.pi * np.clip(t * .82 + .06, 0, 1)) ** .6 * (1 + .10 * np.sin(23 * t + 1) + .06 * np.sin(51 * t)); X = w[:, None] * u[None]; Y = np.tile(t[:, None] * 1.55, (1, m)); Z = .28 * X ** 2 + .16 * np.sin(2.2 * Y + 1) + .03 * np.sin(9 * X + 6 * Y) - .02 * np.exp(-(X / .03) ** 2); V = np.stack([X, Y, Z], -1).reshape(-1, 3); ne = np.abs(np.sin((Y - np.abs(X) * .9) * 11)).ravel(); V[:, 2] += .012 * ne; return V, np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]), ne, X.ravel()
def charge_(genre, par, g=0):
    s = vide('charge', par); s.location = (0, -.745, -.035)
    if genre == 'graine':   # graine striée à élaïosome (la partie claire que les fourmis recherchent)
        M_G = mat_('graine', lambda: realiste(matiere_attr('graine', .42, Coat_Weight=.18, Coat_Roughness=.25), 6, 34, 60, .30, .5)); V, F = sculpte(lambda P: ell(P, (0, -.40, .16), (.270, .430, .285)) - .012 * np.cos(np.arctan2(P[..., 0], P[..., 2] - .16) * 13), (-.5, -1.0, -.3), (.5, .15, .7), .016); an = np.arctan2(V[:, 0], V[:, 2] - .16) * 13; c = mx(T1((.36, .215, .090), len(V)), T1((.115, .058, .024), len(V)), lisse(.1, .9, np.cos(an))); c = c * (.80 + .35 * lisse(-.80, -.2, V[:, 1]) + .15 * bruit(V, 6, 3))[:, None]; peau('graine', V, F, c, s, M_G)
        M_E = mat_('elaio', lambda: realiste(matiere_attr('elaio', .40, Subsurface_Weight=.35, Subsurface_Radius=(.08, .05, .03), Coat_Weight=.2), 9, 40, 90, .15, .4)); V, F = sculpte(lambda P: smin(ell(P, (0, -.035, .035), (.085, .115, .080)), ell(P, (0, .03, .0), (.045, .07, .035)), .04) - .010 * bruit(P.reshape(-1, 3), 14, 2).reshape(P.shape[:-1]), (-.2, -.25, -.15), (.2, .2, .2), .010); peau('elaio', V, F, T1((.72, .60, .38), len(V)), s, M_E)
    if genre in ('miette', 'miettes'):   # une miette, puis une seconde collée à la première
        M_G = mat_('miette', lambda: realiste(matiere_attr('miette', .75, Subsurface_Weight=.25, Subsurface_Radius=(.06, .04, .02)), 6, 26, 40, .25, .9, True))

        for j in range(1 if genre == 'miette' else 2):
            o_, r_ = ((0, -.17, .04), (.20, .20, .17)) if j == 0 else ((.03, -.40, .19), (.18, .17, .16)); V, F = sculpte(lambda P: ell(P, o_, r_) - .060 * bruit(P.reshape(-1, 3), 7, 2 + 3 * j).reshape(P.shape[:-1]) - .022 * bruit(P.reshape(-1, 3), 19, 5).reshape(P.shape[:-1]), np.array(o_) - .36, np.array(o_) + .36, .012); peau('miette', V, F, mx(T1((.62, .43, .20), len(V)), T1((.30, .155, .055), len(V)), lisse(.0, .9, bruit(V, 5, j) + .4)), s, M_G)
    if genre == 'feuille':
        M_F = mat_('frag', lambda: m_vegetal('frag', .42, .45, False)); V, F, ne, X = frag(g); c = mx(T1((.10, .20, .030), len(V)), T1((.17, .29, .055), len(V)), ne * .7); c = mx(c, T1((.30, .34, .12), len(V)), .8 * np.exp(-(X / .022) ** 2)); c = mx(c, T1((.30, .20, .06), len(V)), lisse(.8, 1.0, np.abs(X) / .62 + .3 * bruit(V, 6, 1))); o = maille_np('frag', V, F, M_F, s); couleurs(o, np.clip(c, 0, 1)); o.modifiers.new('e', 'SOLIDIFY').thickness = .014; o.modifiers.new('l', 'SUBSURF').render_levels = 1; o.rotation_euler = (math.pi - .80, .45, .12); o.location = (0, .06, .0)
    if genre == 'brindille':   # brindille d'écorce, tenue par le milieu, bien plus longue que la fourmi
        M_B = mat_('ecorce', lambda: realiste(matiere_attr('ecorce', .85), 5, 22, 46, .35, .9)); P = [(-3.1, -.10, .10), (-1.6, -.13, .02), (0, -.12, 0), (1.5, -.10, .06), (2.9, -.02, .22)]; V = tuyau(P, ([0, .03, .5, .97, 1], [.09, .15, .135, .115, .07]), 150, 18); C = np.repeat(bezier(P, 150), 18, 0); V = C + (V - C) * (1 + .16 * bruit(V * A3(.5, 2, 2), 6, 3) + .10 * np.sin(V[:, 0] * 9))[:, None]; c = mx(T1((.115, .070, .040), len(V)), T1((.27, .185, .115), len(V)), lisse(-.5, .7, bruit(V, 4, 2))); c = mx(c, T1((.42, .30, .17), len(V)), lisse(2.75, 2.87, np.abs(V[:, 0]))); peau('brindille', V, np.array(f_tuyau(150, 18)), c, s, M_B)
        for x_, a_ in ((-1.9, 1), (.95, -1), (2.0, 1)): w = tuyau([(x_, -.10, .06), (x_ + .10, -.12 - .1 * a_, .26), (x_ + .14, -.2 - .14 * a_, .38)], ([0, .8, 1], [.055, .036, .02]), 16, 10); peau('ergot', w, np.array(f_tuyau(16, 10)), T1((.17, .11, .065), len(w)), s, M_B)
    return s
class Fourmi:
    def __init__(s, k=1., charge=None, fin=.0125, poils=1., g=0):
        cle = round(fin, 4)
        if cle not in G0: G0[cle] = tete_v(fin * .92), corps_v(fin * .92), gastre_v(fin * 1.1)
        (Vt, Ft, Nt, ct), (Vc, Fc, Nc, cc), (Vg, Fg, Ng, cg) = G0[cle]; r = s.r = vide('fourmi'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; rq = np.random.default_rng(3 + g); s.g = rq.random() * 9; tc = lambda c: c * (.88 + .22 * rq.random())
        s.t = vide('tete', r); s.t.rotation_mode = 'QUATERNION'; s.PT = V3(0, -.80, 0.); s.ab = vide('abdo', r); s.ab.rotation_mode = 'QUATERNION'; s.PA = V3(0, .43, -.06); s.ab.location = s.PA; peau('corps', Vc, Fc, tc(cc), r, M_CU); peau('tete', Vt - s.PT, Ft, tc(ct), s.t, M_CU); peau('gastre', Vg - s.PA, Fg, cg, s.ab, M_CU); s.M = []
        for c in (-1, 1):
            bosse('oeil', (.036, .080, .064), M_OE, s.t, tuple(V3(c * .226, -1.035, .098) - s.PT), (0, c * .42, -c * .16)); s.M.append((s.mandibule(c), c))
        for x, y in ((0, -.985), (-.045, -.935), (.045, -.935)): bosse('ocelle', (.012,) * 3, M_OE, s.t, tuple(V3(x, y, Vt[np.argmin(np.hypot(Vt[:, 0] - x, Vt[:, 1] - y) + 9 * (Vt[:, 2] < .05)), 2] - .003) - s.PT))
        def semis(V, N, n, L, dl, ray, par, piv, mat, couche, courbe=.15): k_ = rq.choice(len(V), int(n * poils)); D = N[k_] * (1 - couche) + couche * V3(0, 1, -.1) + .16 * rq.normal(size=(len(k_), 3)); soies(par, V[k_] - piv - N[k_] * .004, D, L + dl * rq.random(len(k_)), ray, mat, courbe)
        z0 = V3(0, 0, 0)
        if poils > 0:
            f = Vt[:, 1] < -.90; semis(Vt[f], Nt[f], 90, .030, .05, .0021, s.t, s.PT, M_SO, .15); semis(Vt[f], Nt[f], 2600, .022, .014, .0010, s.t, s.PT, M_DU, .82); f = Vc[:, 2] > -.05; semis(Vc[f], Nc[f], 120, .032, .045, .0021, r, z0, M_SO, .15); semis(Vc, Nc, 3000, .020, .014, .0010, r, z0, M_DU, .82); f = Vg[:, 1] > .50; semis(Vg[f], Ng[f], 330, .045, .045, .0024, s.ab, s.PA, M_SO, .45); semis(Vg[f], Ng[f], 15000, .028, .016, .0012, s.ab, s.PA, M_DU, .84)
        s.T, s.A, s.C, s.P, s.B = Tuyaux(r, M_PA, 16, 10), Tuyaux(s.t, M_PA, 74, 10), Tuyaux(r, M_CO, 40, 26), Tuyaux(s.t, M_PA, 12, 6), Tuyaux(r, M_SO, 4, 4) if poils > .5 else None; s.ch = charge_(charge, s.t, g) if charge else None
    def mandibule(s, c):   # lame triangulaire recourbée, bord denté
        e = vide('mand', s.t); e.location = V3(c * .118, -1.345, -.045) - s.PT; P = [(0, .05, 0), (c * .030, -.07, -.004), (c * .012, -.17, -.012), (-c * .060, -.255, -.022)]; w = tuyau(P, ([0, .25, .6, .85, 1], [.044, .056, .062, .038, .008]), 26, 14, (1, .50)); u = np.repeat(np.linspace(0, 1, 26), 14); peau('mand', w, np.array(f_tuyau(26, 14)), mx(T1(RC * .85, len(w)), T1(BR_ * .5, len(w)), lisse(.35, .95, u)), e, M_CU)
        for i in range(6): t = .42 + .10 * i; b = bezier(P, 60)[int(t * 59)]; q = V3(-c * (.92 - .1 * i), -.22 - .14 * i, 0); q /= np.linalg.norm(q); r0 = (.050, .054, .050, .042, .032, .020)[i]; a, l_ = b + q * r0 * .55, .036 - .001 * i; w = tuyau([tuple(a), tuple(a + q * l_ * .6 + V3(0, -.003, 0)), tuple(a + q * l_)], ([0, .5, 1], [.017, .012, .002]), 8, 7, (1, .7)); peau('dent', w, np.array(f_tuyau(8, 7)), T1(NR, len(w)), e, M_DE)
        return e
    HO = ((.62, -1.06), (.92, -.10), (.80, .98)); HA = ((.085, -.56, -.095), (.095, -.23, -.10), (.090, .07, -.10)); LO = ((.60, .56, .30), (.66, .62, .34), (.80, .80, .40)); CX = ((.045, -.035, -.150), (.060, .000, -.125), (.050, .050, -.120))
    def pose(s, t, pos, q, pieds, tete=(0, 0, 0), abd=(0, 0), mand=0., ant=None, vif=1., cou=0.):   # pieds : 6 (point au sol monde, ou ('l', point local)), ordre (patte, côté)
        r = s.r; r.location = pos; r.rotation_quaternion = q; R = Q_(q); po = np.array(pos, float); qt = qz(tete[1]) @ qx(tete[0]) @ qy(tete[2]); s.t.rotation_quaternion = qt; PT = s.PT + V3(0, -cou, 0); s.t.location = PT; s.ab.rotation_quaternion = qz(abd[1]) @ qx(abd[0]); L, Bp = [], []; j = 0
        for e, c in s.M: e.rotation_euler = (0, 0, c * (.10 - .55 * mand))
        for i in range(3):
            for c in (-1, 1):
                p = pieds[j]; j += 1; h0 = V3(c * s.HA[i][0], *s.HA[i][1:]); cx = V3(c * s.CX[i][0], *s.CX[i][1:]); h = h0 + cx; l1, l2, l3 = s.LO[i]
                if isinstance(p, tuple) and isinstance(p[0], str): p = V3(*p[1]); nl = V3(*p_) if (p_ := pieds[j - 1][2] if len(pieds[j - 1]) > 2 else None) is not None else V3(c * .3, 0, 1.)
                else: p = R.T @ (np.asarray(p, float) - po) / s.k; nl = V3(0, 0, 1.)
                d = p - h; d = d - nl * (d @ nl) / (nl @ nl); d /= np.linalg.norm(d) + 1e-9; nn = nl / np.linalg.norm(nl); a = p - d * l3 * .82 + nn * .115; g_ = branche_ik(h, a, l1, l2, None, nn + d * .25); mi = a * .45 + p * .55 + nn * .012; T1_ = p + nn * .018
                L += segs([h0 - cx * .25, h + cx * .04], (.074 - .008 * (i == 1),), 1.) + segs([h, h + (g_ - h) * .10, g_, a, mi * .5 + a * .5, mi, T1_ - d * .055, T1_], (.040, .050, .031, .0175, .0165, .0160, .0165), 1.08); la = np.cross(d, nn)
                L += [([tuple(T1_ - d * .01), tuple(T1_ + d * .030 + la * v_ * .020 + nn * .006), tuple(T1_ + d * .050 + la * v_ * .034 - nn * .020)], ([0, .6, 1], [.010, .007, .002]), (1, 1)) for v_ in (-1, 1)]; L += [([tuple(a), tuple(a + (p - a) * .10 - nn * .02 - d * .02), tuple(a + (p - a) * .20 - nn * .05 - d * .02)], ([0, 1], [.008, .003]), (1, 1))]
                if s.B:
                    for a0, b0, r0, n_ in ((h + (g_ - h) * .15, g_, .040, 9), (g_, a, .026, 11)):
                        w = (b0 - a0) / (np.linalg.norm(b0 - a0) + 1e-9); e1 = np.cross(w, V3(.3, .2, 1)); e1 /= np.linalg.norm(e1); e2 = np.cross(w, e1)
                        for m_ in range(n_): f_ = (m_ + .6) / n_; an = 2.4 * m_ + i + c; o_ = e1 * math.cos(an) + e2 * math.sin(an); b_ = a0 + (b0 - a0) * f_ + o_ * r0 * .75 * (1 - .35 * f_); l_ = .050 if r0 > .03 else .042; Bp.append(([tuple(b_), tuple(b_ + (o_ * .55 + w * .75) * l_ * .6), tuple(b_ + (o_ * .75 + w * 1.25) * l_)], ([0, 1], [.0032, .0015]), (1, 1)))
        def cp(V, u, k_): i_ = k_ % 12; c = mx(T1(RX * .42, len(V)), T1(BR_ * 1.1, len(V)), np.isin(i_, (3, 4, 5, 6, 7)) * .75 + .1); return mx(c, T1(RX * .85, len(V)), (i_ == 0) * .75)
        s.T.pose(L, cp); s.B and s.B.pose(Bp, lambda V, u, k_: T1((.6, .45, .26), len(V)))
        # cou : manchon annelé entre le pronotum et la tête (l'articulation qui porte tout)
        Rt = Q_(qt); a0, a1 = V3(0, -.660, .020), PT + Rt @ V3(0, -.090, -.005); m0, m1 = V3(0, -.745, .008), PT + Rt @ V3(0, -.015, -.002); u = np.linspace(0, 1, 60); ra = .062 + .040 * np.abs(2 * u - 1) ** 3.0 + .0052 * np.sin(2 * np.pi * 15 * u) * np.clip(1 - np.abs(2 * u - 1) * .9, 0, 1); s.C.pose([([tuple(a0), tuple(m0), tuple(m1), tuple(a1)], (u, ra), (1.08, .92))], lambda V, u, k_: mx(T1(RC * 1.05, len(V)), T1(RX * .55, len(V)), .5 + .5 * np.sin(2 * np.pi * 15 * u - 1.2) + .35 * np.abs(2 * u - 1)))
        A = []; Pl = []
        for c in (-1, 1):
            if ant is None or ant[(c + 1) // 2] is None: b = vif * 2.3 * t + c * 1.3 + s.g; a_ = (.30 + .14 * math.sin(b), .42 + .12 * math.sin(1.27 * b + c), .95 + .28 * math.sin(1.7 * b + 1), .1 * math.sin(2.1 * b))
            else: a_ = ant[(c + 1) // 2]   # (site du scape, écart, pli du fouet, écart du fouet)
            b0 = V3(c * .088, -1.275, .118) - s.PT; si, ec, pl, ef = a_; d1 = V3(c * math.sin(ec + .35) * math.cos(si + .25), -math.cos(ec + .35) * math.cos(si + .25), math.sin(si + .25)); e1 = b0 + d1 * .52; el = si + .25 - pl; d2 = V3(c * math.sin(ec + ef) * math.cos(el), -math.cos(ec + ef) * math.cos(el), math.sin(el)); el2 = el - .30; d3 = V3(c * math.sin(ec + ef - .15) * math.cos(el2), -math.cos(ec + ef - .15) * math.cos(el2), math.sin(el2)); e2 = e1 + d2 * .34; e3 = e2 + d3 * .40; u = np.linspace(0, 1, 74); r1 = np.interp(u, [0, .03, .07, .5, 1], [.024, .024, .0125, .0165, .0215]); w_ = (u * 11) % 1; r2 = np.interp(u, [0, .1, .9, 1], [.0135, .0165, .0215, .015]) * (1 - .30 * np.abs(2 * w_ - 1) ** 6)
            A += [([tuple(b0 - d1 * .02), tuple(b0 + d1 * .26 + V3(c * .012, 0, .018)), tuple(e1)], (u, r1), (1, 1)), ([tuple(e1), tuple(e1 + d2 * .17 + V3(0, 0, .006)), tuple(e2), tuple(e3)], (u, r2), (1, 1))]
            b1 = V3(c * .045, -1.33, -.115) - s.PT; w = math.sin(7 * t * vif + c) * .02; Pl += [([tuple(b1), tuple(b1 + V3(c * .05, .05, -.055 + w)), tuple(b1 + V3(c * .03, .15, -.075 + w))], ([0, .3, .5, .8, 1], [.010, .012, .009, .011, .006]), (1, 1)), ([tuple(b1 + V3(-c * .02, -.02, 0)), tuple(b1 + V3(-c * .01, -.05, -.05 - w)), tuple(b1 + V3(-c * .005, -.03, -.085 - w))], ([0, 1], [.009, .006]), (1, 1))]
        s.A.pose(A, lambda V, u, k_: mx(T1(RX * .62, len(V)), T1(BR_ * .75, len(V)), (k_ % 2) * lisse(0, .3, u))); s.P.pose(Pl, lambda V, u, k_: T1(RX * .6, len(V)))
# ---------------------------------------------------------------- marche : pieds posés au sol, sans glisser ; chemin(s) -> x, y, cap
PAS_ = .86; PAT = .60
def marche(f, t, s, chemin, haut, lisse_, H=.17, garde=.50, leve=1., incl=0., dz=0., **k):
    K = f.k; L = PAS_ * K
    def plante(s_, i, c): x, y, cap = chemin(s_); hx, hy = f.HO[i]; hx, hy = c * hx * K, hy * K; X, Y = x + hx * math.cos(cap) - hy * math.sin(cap), y + hx * math.sin(cap) + hy * math.cos(cap); return V3(X, Y, haut(X, Y) + .012)
    P = []
    for i in range(3):
        for c in (-1, 1):
            off = (.5 if (i + (c > 0)) % 2 else 0) + .05 * (i - 1) + .03 * c; ph = s / L + off; n = math.floor(ph); u = ph - n; a = plante((n - off + PAT / 2) * L, i, c)
            if u > PAT: w = (u - PAT) / (1 - PAT); w2 = w * w * (3 - 2 * w); b = plante((n + 1 - off + PAT / 2) * L, i, c); p = a * (1 - w2) + b * w2; p[2] = max(p[2], a[2] * (1 - w2) + b[2] * w2) + H * K * leve * math.sin(math.pi * w)
            else: p = a
            P.append(p)
    x, y, cap = chemin(s); d = V3(math.sin(cap), -math.cos(cap), 0); l = V3(math.cos(cap), math.sin(cap), 0); e = .75 * K; zf, zb = lisse_(x + d[0] * e, y + d[1] * e), lisse_(x - d[0] * e, y - d[1] * e); zl, zr = lisse_(x + l[0] * .5, y + l[1] * .5), lisse_(x - l[0] * .5, y - l[1] * .5); ph = 2 * math.pi * 2 * s / L
    f.pose(t, (x, y, (zf + zb) / 2 + (garde + .012 * math.sin(ph) + dz) * K), qz(cap + .02 * math.sin(ph / 2)) @ qx(-math.atan((zf - zb) / (2 * e)) + incl + .012 * math.sin(ph + 1)) @ qy(-.8 * math.atan((zl - zr)) + .02 * math.sin(ph / 2)), P, **k); return P
