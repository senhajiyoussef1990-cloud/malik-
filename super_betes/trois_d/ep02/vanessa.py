# Vanessa la luciole Photuris, un mâle, l'araignée : python vanessa.py sortie/ plan mode images  (prairie, la nuit)
from oiseaux import *
from nature import *
from vraipeau import *
import studio
studio.BR = (.020, .045, .070)
PLANS = dict(
 pose=dict(cl='moyen', p=(-2.0, -7.9, 4.6), c=(.0, 0, 2.28), f=96, d=.05, fl=(-.05, -.3, 2.45), s=3),
 gros=dict(cl='gros', p=(-3.3, -4.9, 3.35), c=(-.42, -.28, 2.38), f=125, d=.04, fl=(-.45, -.45, 2.4), s=4),
 vol=dict(cl='moyen', p=(-.8, -9.2, 2.4), c=(0, 0, 2.80), f=84, d=.05, fl=(0, -.2, 2.8), s=5),
 araignee=dict(cl='moyen', p=(-.7, -8.2, 3.9), c=(-.08, 0, 2.38), f=80, d=.045, fl=(0, -.3, 2.5), s=6))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(41); A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]; fz = np.array; T1 = lambda c, n: np.tile(np.asarray(c, float), (n, 1))
M_CH = matiere_attr('chitine', .38, Coat_Weight=.35, Coat_Roughness=.22, Sheen_Weight=.15); realiste(M_CH, 9, 55, 110, .34, .50, rug=.42); M_PT = matiere('patte_l', (.105, .058, .026), .38, Coat_Weight=.2)
def peau(nom, V, F, c, parent=None, mat=None): o = maille_np(nom, np.asarray(V, float), np.asarray(F), mat or M_CH, parent); couleurs(o, c); return repos(o, V)
def lueur(nom):   # lanterne : cire pâle qui s'allume en vert-jaune
    m = matiere_attr(nom, .35, Subsurface_Weight=.3, Subsurface_Radius=(.05, .05, .02)); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (.55, 1., .10, 1); return m, b.inputs['Emission Strength']
FT = f_tuyau(30, 12); FT3 = np.array([g for a in FT if len(a) == 4 for g in ((a[0], a[1], a[2]), (a[0], a[2], a[3]))]); BRUN, CREM, ROU, ORA = A3(.050, .030, .020), A3(.62, .47, .22), A3(.42, .055, .025), A3(.62, .24, .04)
class Luciole:
    """élytres souples brun-noir bordés de jaune, bouclier (pronotum) jaune à tache rouge et noire qui cache la tête, deux derniers segments lumineux ; avant = -Y"""
    def __init__(s, k=1.):
        r = s.r = vide('luciole'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k
        # abdomen segmenté
        fa = lambda P: ell(P, (0, .36, -.035), (.185, .56, .105)) * (1 + .06 * np.cos(P[..., 1] * 46)); V, F = sculpte(fa, (-.35, -.35, -.25), (.35, 1.05, .2), .020); lum = lisse(.50, .53, V[:, 1]) * lisse(.03, -.01, V[:, 2] ); c = mx(T1(BRUN * 1.1, len(V)), T1(CREM * .7, len(V)), lisse(.75, .98, np.cos(V[:, 1] * 46)) * .5); s.ML, s.em = lueur('lanterne'); tri = np.asarray(F); g = lum[tri].mean(1) > .5; peau('abd', V, tri[~g], c, r); s.LA = peau('lanterne', V, tri[g], T1((.80, .82, .50), len(V)), r, s.ML)
        V, F = sculpte(lambda P: ell(P, (0, -.18, -.03), (.16, .22, .10)), (-.3, -.5, -.2), (.3, .15, .2), .02); peau('thorax', V, F, T1(BRUN * 1.6, len(V)), r)
        # élytres
        s.E = []; n, m = 34, 17
        for c in (-1, 1):
            V, C = [], []
            for i in range(n):
                t = i / (n - 1); w = .205 * (np.clip(1 - np.clip((t - .72) / .28, 0, 1) ** 2.2, 0, 1) ** .5) * (.86 + .30 * math.sin(math.pi * min(1, t * .9 + .05))) + .002
                for j in range(m): u = j / (m - 1); x = c * w * u; h = .125 * (1 - (u * .96) ** 2.6) * (.75 + .35 * math.sin(math.pi * min(1, t + .12))) - .02 * t; h = h * (.62 + .38 * min(1, t / .16) ** .7) - .050 * u ** 3; V.append((x, 1.12 * t - .11 * (1 - t) ** 3, h + .006 * math.cos(u * 21) * (1 - u)))
            V = fz(V); t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(0, 1, m), n); co = T1(BRUN, len(V)) * (1 + .25 * np.cos(u * 21))[:, None]; b = np.maximum(lisse(.88, .95, u), lisse(.10, .03, u)); st = lisse(.05, .02, np.abs(u - (.62 - .32 * t))) * lisse(.02, .1, t) * lisse(.78, .62, t); co = mx(co, T1(CREM, len(V)), np.maximum(b * .9, st * .75)); e = vide('elytre', r); e.location = (0, -.24, .055); o = peau('elytre', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], co, e); o.modifiers.new('e', 'SOLIDIFY').thickness = .014; s.E.append((e, c))
        n_ = 3200; u = D.random(n_); t = D.random(n_)   # fin duvet doré
        # bouclier
        V, F = sculpte(lambda P: np.maximum(ell(P, (0, -.40, .065), (.235, .215, .070)), -ell(P, (0, -.40, -.02), (.19, .17, .055))), (-.35, -.7, -.1), (.35, 0, .25), .014); q = np.linalg.norm((V[:, :2] - A3(0, -.36)) * A3(1, .8), axis=1); c = T1(A3(.66, .46, .17), len(V)); c = mx(c, T1(ROU, len(V)), lisse(.135, .075, q)); c = mx(c, T1(BRUN * .5, len(V)), lisse(.036, .020, np.abs(V[:, 0])) * lisse(-.56, -.50, V[:, 1])); peau('bouclier', V, F, c, r)
        # tête : gros yeux noirs, antennes en fil, mandibules
        T = s.T = vide('tete_l', r); T.location = (0, -.50, .005); V, F = sculpte(lambda P: smin(ell(P, (0, -.03, 0), (.095, .085, .070)), ell(P, (0, -.095, -.025), (.045, .05, .035)), .03), (-.2, -.25, -.15), (.2, .15, .15), .010); peau('tete', V, F, T1(ORA * .55, len(V)), T); MO = matiere('oeil_l', (.012, .010, .010), .12, Coat_Weight=.9); s.AN = []
        for c in (-1, 1):
            bosse('oeil', (.060, .066, .068), MO, T, (c * .088, -.030, .008)); tube('mand', [(c * .030, -.125, -.030), (c * .036, -.165, -.036), (c * .006, -.190, -.040)], .007, matiere('md', (.09, .025, .01), .3), T); tube('palpe', [(c * .035, -.115, -.05), (c * .055, -.15, -.085), (c * .045, -.19, -.10)], .007, M_PT, T)
            a = maille('antenne', tuyau([(0, 0, 0), (0, 0, .1), (0, 0, .2)], ([0, 1], [.01, .01]), 60, 10), f_tuyau(60, 10), M_PT, T); s.AN.append((a, c))
        s.P = [[maille('p', tuyau([(0, 0, 0), (0, 0, .1), (0, 0, .2)], ([0, 1], [.02, .02]), 30, 12), FT, M_PT, r) for _ in range(3)] + [c, k_] for c in (-1, 1) for k_ in range(3)]
        MW = matiere('aile_l', (.30, .25, .20), .2, Alpha=.30, Specular_IOR_Level=.6); MV = matiere('nerv_l', (.10, .06, .04), .4); s.W = []
        for c in (-1, 1):
            e = vide('aile', r); e.location = (c * .10, -.12, .055); n = 26; t = np.linspace(0, 1, n); w = .27 * np.sin(np.pi * np.clip(t * .80 + .10, 0, 1)) ** .8; V = np.stack([np.c_[c * t * 1.18, -w * .35, .02 * np.sin(t * 9)], np.c_[c * t * 1.10, w * 1.1, .02 * np.sin(t * 9 + 1)]], 1).reshape(-1, 3); X = [maille('aile', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], MW, e)]
            for f0, f1, rr in ((-.35, -.3, .010), (-.1, .15, .005), (.2, .6, .005), (.5, 1.0, .004)): X.append(tube('nv', [(0, 0, 0), (c * .55, w[12] * f0, 0), (c * 1.05, w[-4] * f1, 0)], rr, MV, e))
            s.W.append((e, c, X))
        l = bpy.data.lights.new('lueur', 'POINT'); l.color = (.55, 1., .12); l.shadow_soft_size = .16; s.lu = bpy.data.objects.new('lueur', l); col.objects.link(s.lu); s.lu.parent = r; s.lu.location = (0, .72, -.26); s.l = l
    def pose(s, t, q, pos, prises, feu=1., tete=(0, 0, 0), vol=0):   # prises : dict (cote, rang) -> point du monde
        r = s.r; r.rotation_quaternion = q; r.location = pos; I = (Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4() @ Matrix.Scale(s.k, 4)).inverted(); s.em.default_value = .05 + 5.5 * feu; s.l.energy = 26 * feu * s.k ** 2; s.T.rotation_euler = tete
        for e, c in s.E: e.rotation_euler = (.55 * vol, -c * .55 * vol, -c * (.012 + 1.05 * vol))
        for e, c, X in s.W:
            b = math.sin(2 * math.pi * 9.7 * t); e.rotation_euler = (.2 * b, -c * (.15 + .75 * b), -c * .05)
            for o in X: o.hide_render = not vol
        for a, c in s.AN: w = .05 * math.sin(3.1 * t + c); bouge(a, tuyau([(c * .030, -.085, .035), (c * .16, -.24, .13 + w), (c * .34, -.34, .13 + w), (c * .56, -.36 + w, .05)], ([0, 1], [.013, .007]), 60, 10) * 1.0)
        for f_, ti, ta, c, k in s.P:
            h = V3(c * .09, (-.30, -.14, .06)[k], -.10)
            if vol: p = V3(c * (.20 + .05 * k), (-.42, -.05, .34)[k], -.34); g = (h + p) / 2 + V3(c * .14, 0, .02)
            else: p = fz(I @ Vector(prises[c, k])); g = (h + p) / 2 + V3(c * .15, (-.09, .0, .10)[k], .13)
            bouge(f_, tuyau([h, (h + g) / 2 + V3(0, 0, .015), g], ([0, .5, 1], [.022, .030, .018]), 30, 12)); bouge(ti, tuyau([g, (g + p) / 2 + V3(c * .012, 0, 0), p], ([0, .5, 1], [.016, .015, .013]), 30, 12)); fw = V3(c * .12, (-1, -.6, 1)[k], .0); fw /= np.linalg.norm(fw); bouge(ta, tuyau([p, p + fw * .06, p + fw * .13], ([0, .5, 1], [.013, .013, .007]), 30, 12))
class Araignee:   # épeire : gros abdomen feuillu, pattes annelées
    def __init__(s):
        r = s.r = vide('araignee'); r.rotation_mode = 'QUATERNION'; tA = lambda P: mx(mx(T1((.26, .155, .070), len(P)) * (1 + .5 * bruit(P, 8))[:, None], T1((.07, .035, .020), len(P)), lisse(.10, .04, np.abs(np.abs(P[:, 0]) - .15 - .035 * np.sin(P[:, 1] * 26)))), T1((.66, .52, .32), len(P)), lisse(.045, .02, np.abs(P[:, 0]) + .06 * np.abs(np.sin(P[:, 1] * 13))) * lisse(.0, .1, P[:, 2]))
        V, F = sculpte(lambda P: ell(P, (0, .38, .06), (.31, .38, .28)), (-.5, -.2, -.4), (.5, .9, .5), .026); Piece('abd', V, F, tA, 12000, .045, (0, 1, 0), r, ray=.0030); V, F = sculpte(lambda P: smin(ell(P, (0, -.14, 0), (.17, .22, .11)), ell(P, (0, -.30, .015), (.095, .10, .085)), .06), (-.35, -.5, -.25), (.35, .2, .25), .018); Piece('ceph', V, F, lambda P: T1((.20, .115, .055), len(P)) * (1 + .4 * bruit(P, 9))[:, None], 7000, .04, (0, -.5, .2), r, ray=.0028)
        MO = matiere('oa', (.006, .005, .006), .08, Coat_Weight=1.); MC = matiere('chel', (.10, .045, .025), .35)
        for x, y, z, k in ((.030, -.395, .045, .021), (.034, -.380, .085, .018), (.080, -.355, .055, .016), (.088, -.330, .085, .015)):
            for c in (-1, 1): bosse('oeil', (k,) * 3, MO, r, (c * x, y, z))
        for c in (-1, 1): bosse('chel', (.042, .05, .095), MC, r, (c * .045, -.375, -.075), (.2, 0, 0)); tube('croc', [(c * .045, -.39, -.155), (c * .035, -.40, -.19), (c * .012, -.385, -.21)], .009, MO, r); tube('pal', [(c * .09, -.33, -.03), (c * .13, -.46, .02), (c * .10, -.52, -.12)], .017, MC, r)
        def tp(P): return T1((.24, .145, .070), len(P))
        s.P = []
        for c in (-1, 1):
            for k in range(4):
                X = []
                for q, (r0, r1) in enumerate(((.034, .026), (.026, .017), (.015, .008))):
                    o = Piece('pat', tuyau([(0, 0, 0), (0, 0, .15), (0, 0, .3)], ([0, 1], [r0, r1]), 30, 12), FT3, lambda P: mx(T1((.27, .165, .080), len(P)), T1((.050, .028, .018), len(P)), lisse(.35, .7, np.cos(P[:, 2] * 45))), 1500, .035, (0, 0, 1), r, ray=.0026); X.append((o, r0, r1))
                s.P.append((X, c, k))
    def pose(s, t, q, pos, prises, leve=0):
        s.r.rotation_quaternion = q; s.r.location = pos; I = (Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4()).inverted()
        for X, c, k in s.P:
            a = (-.95, -.35, .30, .95)[k]; h = V3(c * .12, -.14 + .09 * (k - 1.5), .0); p = fz(I @ Vector(prises[c, k]));
            if k == 0 and leve: p = p + V3(0, -.08, .30 + .05 * math.sin(5 * t + c)) * leve
            m = V3(c * math.cos(a), math.sin(a), 0); g1 = h + m * .36 + V3(0, 0, .27); g2 = g1 * .42 + p * .58 + V3(0, 0, .12) + m * .08; Z = [(h, g1), (g1, g2), (g2, p)]
            for (o, r0, r1), (x, y) in zip(X, Z): o.pose(tuyau([x, (x + y) / 2 + V3(0, 0, .015), y], ([0, .15, .5, 1], [r0 * .8, r0 * 1.15, r0, r1]), 30, 12))
# ---------------------------------------------------------------- prairie la nuit : brins d'herbe géants, rosée, lune, lucioles au loin
M_HB = [matiere(f'hb{i}', c, .42, Subsurface_Weight=.15, Subsurface_Radius=(.05, .08, .02)) for i, c in enumerate(((.045, .13, .025), (.07, .18, .035), (.11, .20, .05), (.16, .19, .07)))]; [brume(m) for m in M_HB]; M_TG = matiere_attr('tige_n', .5); M_RO = matiere('rosee', (1, 1, 1), .02, Transmission_Weight=1., IOR=1.33)
def ruban(P, w, mat, n=24, pli=.35):
    C = bezier(P, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.cross(T, V3(.10, -1, .25)); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-6; N = np.cross(S, T); t = np.linspace(0, 1, n); q = (w * np.minimum(1, t * 6 + .5) * (1 - t ** 2.6))[:, None] + .001; V = np.stack([C - S * q + N * q * pli, C - S * q * .5 + N * q * pli * .35, C, C + S * q * .5 + N * q * pli * .35, C + S * q + N * q * pli], 1).reshape(-1, 3); return maille('brin', V, [(i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j) for i in range(n - 1) for j in range(4)], mat), C, N
for i in range(190): y = 1.4 + 11 * D.random() ** 1.3; x = (D.random() - .5) * (6 + y * 1.1); H = 2.4 + 3.2 * D.random(); a = D.normal() * 1.1; ruban([(x, y, -1.5), (x + .2 * a, y, H * .55), (x + a, y + .3 * D.normal(), H)], .07 + .09 * D.random(), M_HB[D.integers(4)])
PF = [(-3.4, .30, .4), (-1.7, .06, 1.75), (-.5, .0, 2.08), (.6, .0, 2.12), (1.7, .05, 1.95), (3.0, .1, 1.2)]   # la grande feuille où elle se pose
CF = bezier(PF, 90); tf_ = np.gradient(CF, axis=0); tf_ /= np.linalg.norm(tf_, axis=1, keepdims=True); nf = np.stack([-tf_[:, 2], tf_[:, 0] * 0, tf_[:, 0]], 1); m = 21; V = []; q_ = np.linspace(0, 1, 90); wf = .62 * np.minimum(1, .45 + q_ * 1.6) * (1 - q_ ** 5)
for i in range(90):
    for j in range(m): u = j / (m - 1) * 2 - 1; V.append(CF[i] + V3(0, 1, 0) * wf[i] * u + nf[i] * (.13 * abs(u) ** 1.3 * wf[i] / .62 + .006 * math.cos(u * 40)))
V = fz(V); u = np.tile(np.linspace(-1, 1, m), 90); M_FE = matiere_attr('feuille_n', .36, Subsurface_Weight=.2, Subsurface_Radius=(.05, .08, .02), Coat_Weight=.15); peau('feuille', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(89) for j in range(m - 1)], mx(T1((.075, .19, .035), len(V)) * (1 + .22 * np.cos(u * 40) + .3 * bruit(V, 3, 2))[:, None], T1((.22, .33, .10), len(V)), lisse(.09, .02, np.abs(u))), None, M_FE).modifiers.new('e', 'SOLIDIFY').thickness = .012
def sol(x, y): i = int(np.argmin(np.abs(CF[:, 0] - x))); u = np.clip(y / wf[i], -1, 1); return CF[i] * V3(1, 0, 1) + V3(0, y, 0) + nf[i] * (.13 * abs(u) ** 1.3 * wf[i] / .62 + .012)
for i in range(70):
    x = -2.4 + 4.6 * D.random(); y = (D.random() - .5) * 1.0
    if abs(x) > .95: k = .012 + .032 * D.random() ** 2; bosse('goutte', (k, k, k * .8), M_RO, None, sol(x, y) + V3(0, 0, k * .5))
rq = np.random.default_rng(9); M_VG = m_vegetal('vg', .4, .3); TA = [(.05, .13, .03), (.09, .19, .045), (.13, .20, .06)]; RA = [rameau(M_VG, rq, TA, 13, 1., (.26, .075), (.10, .12, .04), .25, .95) for _ in range(4)]
for i in range(70): y = 3 + 9 * rq.random(); buisson((rq.random() - .5) * (5 + y), y, -.6 + 1.8 * rq.random(), .55, .7, RA, rq, 12, .75)
for i in range(46):   # épis de graminées et ombelles
    x, y = (rq.random() - .5) * 11, 2.4 + 8 * rq.random(); H = 2.6 + 2.6 * rq.random(); a = rq.normal() * .5; P = [(x, y, -1), (x + .1 * a, y, H * .6), (x + a, y, H)]; o = maille('tige_e', tuyau(P, ([0, 1], [.020, .010]), 24, 6), f_tuyau(24, 6), M_HB[1]); nb = 26
    for k in range(nb): f = k / nb; q = V3(x + a, y, H) + V3(a * .12, 0, -.05) * f * 4 * .3 + V3(rq.normal() * .035, rq.normal() * .035, .60 * f - .1); bosse('grain', (.020, .020, .050), M_HB[3], None, tuple(q), (rq.normal() * .5, rq.normal() * .5, 0))
M_LL = matiere('loin', (0, 0, 0), .5); b_ = M_LL.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.60, 1, .15, 1); b_.inputs['Emission Strength'].default_value = 14
for i in range(34): y = 3.5 + 12 * D.random(); bosse('loin', (.030,) * 3, M_LL, None, ((D.random() - .5) * (5 + y), y, .6 + 4.6 * D.random()))
ciel((.006, .016, .024), (.030, .060, .115), .9); lampe((-3.5, 4.5, 7.5), (0, 0, 2.4), 1.3, 900, (.55, .74, 1)); lampe((-4.5, -5, 6), (0, 0, 2.4), 2.4, 170, (.62, .78, 1)); lampe((5, 2, 4), (0, 0, 2.4), 1.8, 210, (.45, .68, 1)); lampe((-1.5, -4.5, 6), (-.8, 0, 2.5), 1.6, 420 if PLAN == 'araignee' else 120, (.75, .86, 1)); camera(PC, (1.4, 12)); cadre(RA, rq, PC['f'], dict(pose=[(-1.1, -1.05, 4), (1.12, .95, 3)], gros=[(1.12, -1.1, 3)], vol=[(1.1, -1.05, 5)], araignee=[(-1.12, .98, 4)])[PLAN], .55)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); L_ = Luciole(); A_ = Araignee() if PLAN == 'araignee' else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
def appuis(x0, cap, ecart, ys):   # points d'appui sur la feuille autour du corps
    d = {}; f = V3(math.sin(cap), -math.cos(cap), 0); l = V3(math.cos(cap), math.sin(cap), 0)
    for c in (-1, 1):
        for k, y in enumerate(ys): q = V3(x0, 0, 0) - f * y + l * c * (ecart[k] if hasattr(ecart, '__len__') else ecart); d[c, k] = sol(q[0], np.clip(q[1], -.56, .56))
    return d
eclat = lambda t: max(E(t, (a, .04), (a + .10, 1), (a + .30, .9), (a + .55, .04)) for a in (.10, .95, 1.8, 2.65, 3.5))   # rythme de clignotement
def pose(t):
    f = eclat(t); re = .006 * math.sin(2 * math.pi * t / .9)
    if PLAN == 'vol': w = 2 * math.pi * t / 1.4; L_.pose(t, qzz(-1.15 + .08 * math.sin(w)) @ qx(-.60), (-.15 + .15 * t, 0, 2.95 + .10 * math.sin(w)), None, feu=f, vol=1); return
    if PLAN == 'araignee':
        L_.pose(t, qzz(-1.35) @ qx(-.05), sol(.98, 0) + V3(.0, 0, .20 + re), appuis(.98, -1.35, .27, (-.50, -.08, .32)), feu=f, tete=(.1 * math.sin(3 * t), 0, .1 * math.sin(2 * t)))
        x0 = -.88; A_.pose(t, qzz(1.45) @ qx(-.12), sol(x0, 0) + V3(0, 0, .24 + re), appuis(x0, 1.45, (.36, .40, .40, .34), (-.70, -.32, .22, .72)), leve=E(t, (.5, 0), (.8, 1), (1.8, 1), (2.2, 0))); return
    L_.pose(t, qzz(-1.02) @ qx(-.07), sol(.05, 0) + V3(0, 0, .205 + re), appuis(.05, -1.02, .29, (-.50, -.08, .32)), feu=f, tete=(.12 * math.sin(2.6 * t), 0, .15 * math.sin(1.7 * t)))
rendu(pose, ACTEURS)
