# Fabrice, fourmi des bois à dôme, version documentaire : python fabrice_nature.py sortie/ plan mode images   (1 unité = 2 mm)
import studio, sys, os
studio.BR = (.33, .38, .17)
from fourmi_n import *
from scipy.ndimage import maximum_filter, gaussian_filter, map_coordinates
LEG = 'LEGER' in os.environ; PI = math.pi; H_ = PI / 2
PLANS = dict(
 f_marche=dict(cl='moyen', p=(-1.6, -9.6, 2.0), c=(.1, 0, .55), f=62, d=0.109, fl=(0, -.2, .5), s=11, dec='dos'),
 f_toilette=dict(cl='gros', p=(5.2, -5.6, 1.7), c=(.75, 0, .72), f=112, d=0.072, fl=(1.05, -.15, .7), s=12, dec='dos'),
 f_miette=dict(cl='moyen', p=(1.2, -8.2, 1.35), c=(.88, 0, .70), f=74, d=0.080, fl=(.9, -.15, .5), s=13, dec='dos'),
 f_porte=dict(cl='moyen', p=(.8, -9.4, 1.5), c=(.35, 0, .72), f=66, d=0.094, fl=(.3, -.2, .6), s=14, dec='dos'),
 f_gros=dict(cl='gros', p=(6.4, -4.2, 1.55), c=(1.05, -.02, .72), f=128, d=0.061, fl=(1.15, -.2, .7), s=15, dec='dos'),
 f_dome=dict(cl='large', p=(-10, -56, 15), c=(1, 14, 11.5), f=33, d=0.160, fl=(0, 2, 13), s=16, dec='dome'),
 f_colonne=dict(cl='large', p=(-5.5, -11.5, 5.2), c=(.2, 1.7, .3), f=58, d=0.102, fl=(0, .3, .5), s=17, dec='dos'),
 f_face=dict(cl='moyen', p=(-1.5, -8.6, 1.05), c=(.25, .3, .72), f=78, d=0.080, fl=(0, -1.0, .6), s=18, dec='dos'),
 f_rencontre=dict(cl='moyen', p=(.4, -7.6, 1.55), c=(0, 0, .66), f=62, d=0.072, fl=(0, -.15, .6), s=19, dec='dos'),
 f_leve=dict(cl='moyen', p=(-4.2, -8.4, 2.3), c=(.75, 0, .85), f=60, d=0.087, fl=(.5, -.2, .7), s=20, dec='dos'),
 f_feuille=dict(cl='moyen', p=(-2.8, -9.0, 1.4), c=(.2, 0, .98), f=66, d=0.094, fl=(.3, -.2, .7), s=21, dec='dos'),
 f_insecte=dict(cl='moyen', p=(1.4, -10.4, 2.7), c=(.25, 0, .50), f=50, d=0.109, fl=(0, -.3, .5), s=22, dec='dos'),
 f_tire=dict(cl='moyen', p=(-1.5, -8.8, 1.45), c=(-.12, 0, .60), f=68, d=0.080, fl=(-.4, -.2, .5), s=23, dec='dos'),
 f_cou=dict(cl='gros', p=(1.35, -4.5, 2.65), c=(.80, 0, .68), f=150, d=0.038, fl=(.82, -.10, .64), s=24, dec='dos'),
 f_cou2=dict(cl='gros', p=(-2.3, -3.9, 3.3), c=(.95, 0, .72), f=118, d=0.043, fl=(.82, -.05, .72), s=25, dec='dos'),
 f_pendu=dict(cl='moyen', p=(-5.8, -7.6, .2), c=(0, -.1, .52), f=43, d=0.130, fl=(0, -.2, .2), s=26, dec='tige'),
 f_suspend=dict(cl='gros', p=(5.6, -5.4, -.9), c=(0, -.1, -.05), f=66, d=0.116, fl=(0, -.2, -.1), s=27, dec='tige'),
 f_rentre=dict(cl='moyen', p=(-3.4, -9.6, 4.0), c=(.35, .55, .15), f=60, d=0.102, fl=(.2, .3, .4), s=28, dec='trou'))
PC = PLANS[PLAN]; DEC = PC['dec']; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(PC['s'])
# ---------------------------------------------------------------- surface du dôme : aiguilles d'épicéa et brindilles à la vraie échelle
BE = .62; UD = V3(math.cos(BE), math.sin(BE), 0); VD = V3(-UD[1], UD[0], 0); TR = V3(1.1, .9, 0)   # entrée de la fourmilière : axe, position
def creux(x, y): u = (x - TR[0]) * UD[0] + (y - TR[1]) * UD[1]; v = (x - TR[0]) * VD[0] + (y - TR[1]) * VD[1]; return 3.0 * lisse(-2.5, 1.6, u) * np.exp(-(np.abs(v) / 1.30) ** 4) * (1 - lisse(7.0, 7.6, u))
def relief(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); P = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1)
    if DEC == 'dome': r = np.hypot(x, y - 24) / 34; return 23 * np.clip(1 - r ** 2, 0, 1) ** .85 + (.8 * bruit(P, .16, 3) + .35 * bruit(P, .5, 5)).reshape(np.shape(x)) - 1. * lisse(1., 1.2, r)
    z = .13 * y + .012 * np.clip(y, 0, 9) ** 1.6 - .42 * np.clip(y - 8.5, 0, 60) ** 1.05 + .10 * bruit(P, .55, PC['s']).reshape(np.shape(x)) + .05 * bruit(P, 1.6, 3).reshape(np.shape(x))
    if DEC == 'tige': return z - 5.5
    return z - creux(x, y) if DEC == 'trou' else z
def batons(X, D, L, R, cour, prof, m=6):   # n bâtonnets : milieu, direction, longueur, rayon, courbure
    n, k = len(X), len(prof); u = np.linspace(-.5, .5, k) if prof[0] else np.r_[-.5, np.linspace(-.5, .5, k - 2), .5]; D = D / np.linalg.norm(D, axis=1, keepdims=True); A = np.cross(D, V3(.13, .21, 1)); A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(A, D); C = X[:, None] + D[:, None] * (L[:, None] * u)[..., None] + (A * cour[:, :1] + B * cour[:, 1:])[:, None] * (L[:, None] * (1 - 4 * u ** 2))[..., None]; a = np.linspace(0, 2 * PI, m, endpoint=False)
    V = C[:, :, None] + (R[:, None] * np.array(prof))[..., None, None] * (A[:, None, None] * np.cos(a)[None, None, :, None] + B[:, None, None] * np.sin(a)[None, None, :, None] * .8); f = np.array([(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(k - 1) for j in range(m)]); return V.reshape(-1, 3), (f[None] + (np.arange(n) * k * m)[:, None, None]).reshape(-1, 4), C
RES = .05; X0, Y0, NX, NY = -10., -9., 400, 460
def grille_h(C, R):   # carte des hauteurs : dessus des aiguilles, pour poser les pattes
    gx, gy = np.meshgrid(X0 + RES * np.arange(NX), Y0 + RES * np.arange(NY), indexing='ij'); H = relief(gx, gy)
    for c, r in zip(C, R):
        q = max(8, int(np.linalg.norm(c[-1] - c[0]) / .04)); w = np.linspace(0, len(c) - 1, q); P = np.stack([np.interp(w, np.arange(len(c)), c[:, i]) for i in range(3)], 1)
        for o in np.linspace(-1, 1, max(3, int(r / .025))): d = c[-1] - c[0]; l = V3(-d[1], d[0], 0) / (math.hypot(d[0], d[1]) + 1e-9); i, j = np.round((P[:, 0] + l[0] * o * r - X0) / RES).astype(int), np.round((P[:, 1] + l[1] * o * r - Y0) / RES).astype(int); g = (i >= 0) & (i < NX) & (j >= 0) & (j < NY); np.maximum.at(H, (i[g], j[g]), P[g, 2] + r * .8 * math.sqrt(max(0, 1 - o * o)))
    return H
PAL = np.array([(.245, .125, .050), (.31, .175, .075), (.165, .082, .036), (.36, .235, .120), (.110, .062, .034), (.20, .13, .075), (.29, .26, .20)])
def m_leger(nom, rug, ech, det, contraste, relief_):   # une seule texture pour la couleur et le relief : trois fois plus rapide sur le sol, qui couvre toute l'image
    m = matiere_attr(nom, rug, Specular_IOR_Level=.4); n = m.node_tree; L, N = n.links.new, n.nodes.new; b = n.nodes['Principled BSDF']; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'; mp = N('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1, 1, 2); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = det; no.inputs['Roughness'].default_value = .72; mr = N('ShaderNodeMapRange'); [setattr(mr.inputs[i], 'default_value', v) for i, v in ((1, .30), (2, .70), (3, 1 - contraste), (4, 1 + contraste))]; mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = relief_; bp.inputs['Distance'].default_value = .02; L(r.outputs['Vector'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector']); L(no.outputs[0], mr.inputs[0]); L(at.outputs['Color'], mu.inputs[0]); L(mr.outputs[0], mu.inputs['Scale']); L(mu.outputs[0], b.inputs['Base Color']); L(no.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return m
M_BA = m_leger('batons', .60, 5.5, 4, .42, .50); studio.brume(M_BA); M_SO_ = realiste(matiere_attr('humus_f', .95), 3, 18, 30, .4, 1.)
def pile(n, boite, Lm, Rm, ep, incl_, prof, teintes, m=6, garde=None, ax=None):
    x0, x1, y0, y1 = boite; x, y = x0 + (x1 - x0) * rq.random(n), y0 + (y1 - y0) * rq.random(n); a = 2 * PI * rq.random(n) if ax is None else ax + .35 * rq.normal(size=n)
    if garde is not None: g = garde(x, y); x, y, a = x[g], y[g], a[g]
    n = len(x); L = Lm[0] + (Lm[1] - Lm[0]) * rq.random(n) ** 1.5; R = Rm[0] + (Rm[1] - Rm[0]) * rq.random(n) ** 1.8; dx, dy = np.cos(a), np.sin(a)
    if DEC == 'trou' and ax is None: q_ = np.stack([creux(x + dx * L * k_, y + dy * L * k_) for k_ in np.linspace(-.5, .5, 9)]); g = (q_.max(0) - q_.min(0) < .30) & ((q_.max(0) < .3) | (Lm[1] < 2)); x, y, L, R, dx, dy = [w_[g] for w_ in (x, y, L, R, dx, dy)]; n = len(x)
    z1, z0 = relief(x + dx * L / 2, y + dy * L / 2), relief(x - dx * L / 2, y - dy * L / 2); z = np.maximum((z0 + z1) / 2, relief(x, y)) + ep * rq.random(n) ** 1.4 + R * .5; D = np.c_[dx, dy, (z1 - z0) / L + incl_ * rq.normal(size=n)]; V, F, C = batons(np.c_[x, y, z], D, L, R, .035 * rq.normal(size=(n, 2)), prof, m); t = teintes[rq.integers(len(teintes), size=n)] * (.65 + .7 * rq.random((n, 1))); k = len(prof) * m; c = np.repeat(t, k, 0); e = np.tile(np.repeat(np.abs(np.linspace(-1, 1, len(prof))), m), n); c = c * (1 - .35 * lisse(.8, 1., e))[:, None]; return V, F, c, C, R
AIG = [.35, .85, 1, 1, .95, .75, .12]; BRI = [0, .80, 1, .93, 1.06, .95, 1.0, .74, 0]; AIF = [0, .55, .95, 1, .97, .80, .30, 0]; d_ = .5 if LEG else 1
if DEC == 'dome':
    BT = [pile(int(17000 * d_), (-36, 36, -12, 38), (3, 7.5), (.075, .15), .6, .09, AIF, PAL, 5, lambda x, y: np.hypot(x, y - 24) < 36), pile(int(900 * d_), (-36, 36, -12, 38), (5, 12), (.15, .32), .6, .06, BRI, PAL * .85, 6, lambda x, y: np.hypot(x, y - 24) < 35), pile(int(9000 * d_), (-60, 60, -52, 10), (3, 9), (.08, .2), .3, .06, AIF, PAL * .9, 5, lambda x, y: np.hypot(x, y - 24) > 33)]
elif DEC == 'tige': BT = [pile(400, (-10, 10, -6, 16), (3, 9), (.10, .2), .5, .08, AIG, PAL)]
else:
    lib = lambda x, y: np.hypot(x, y) > -1
    pg = (lambda x, y: creux(x, y) < .9) if DEC == 'trou' else lib; gb = (lambda x, y: creux(x, y) < .15) if DEC == 'trou' else lib
    BT = [pile(int(1900), (-11, 11, -7, 17), (3.2, 8.0), (.055, .110), .34, .045, AIF, PAL, 7, gb), pile(210, (-11, 11, -7, 17), (2.5, 8), (.11, .22), .22, .035, BRI, PAL * .8, 9, lambda x, y: gb(x, y) & (np.hypot(x, y) > .8)), pile(int(7000 * d_), (-9, 9, -6, 11), (.35, 1.7), (.018, .055), .40, .12, AIG, PAL * 1.15, 5, pg), pile(int(5000 * d_), (-6, 6, -5, 6), (.10, .40), (.02, .06), .40, .3, BRI, PAL, 5, pg)]
    if DEC == 'trou':   # linteau de brindilles au-dessus de l'entrée, parois tapissées
        n = 230; u_ = .55 + 7.6 * rq.random(n) ** 1.15; X = TR + UD * u_[:, None] + VD * (.3 * rq.normal(size=n))[:, None]; X[:, 2] = [float(.13 * y + .012 * max(y, 0) ** 1.6) for y in X[:, 1]]; X[:, 2] += .20 + .45 * np.exp(-(u_ - .55) / .7) + .42 * rq.random(n) * np.clip(u_, .4, 1.6); an = BE + H_ + .30 * rq.normal(size=n); D = np.c_[np.cos(an), np.sin(an), .13 * np.sin(an) + .05 * rq.normal(size=n)]; L, R = 4.2 + 3 * rq.random(n), .07 + .15 * rq.random(n) ** 2; V, F, C = batons(X, D, L, R, .03 * rq.normal(size=(n, 2)), AIF, 7); LINT = (V, F, np.repeat(PAL[rq.integers(7, size=n)] * (.6 + .6 * rq.random((n, 1))), 56, 0)); BT.append(pile(700, (-2, 6, -2, 5.5), (.8, 2.4), (.04, .10), .12, .05, AIG, PAL * .7, 6, lambda x, y: creux(x, y) > .3, BE))
if DEC in ('dos', 'trou'):
    HM = grille_h([c for b in BT for c in b[3]], [r for b in BT for r in b[4]]); HP = gaussian_filter(maximum_filter(HM, 3), 1.0); HL = gaussian_filter(maximum_filter(HM, 9), 9)
    ech = lambda G, x, y: float(map_coordinates(G, [[(x - X0) / RES], [(y - Y0) / RES]], order=1, mode='nearest')[0]); ZZ = ech(HL, 0, 0); haut = lambda x, y: ech(HP, x, y) - ZZ; lis_ = lambda x, y: ech(HL, x, y) - ZZ
    if DEC == 'trou': h0_, l0_ = haut, lis_; kt = lambda x, y: float(np.clip(creux(x, y) / .35, 0, 1)); haut = lambda x, y: h0_(x, y) * (1 - kt(x, y)) + (float(relief(x, y)) + .14 - ZZ) * kt(x, y); lis_ = lambda x, y: l0_(x, y) * (1 - kt(x, y)) + (float(relief(x, y)) + .20 - ZZ) * kt(x, y)
else: ZZ = 0.; haut = lis_ = lambda x, y: float(relief(x, y))
sol(lambda x, y: relief(x, y) - ZZ - .02, 130 if DEC == 'dome' else 40, 260, lambda V: mx(T1((.050, .030, .016), len(V)), T1((.110, .068, .036), len(V)), .5 + .5 * bruit(V, 3, 1)), M_SO_, 30. if DEC == 'dome' else 4., 1.2 if DEC == 'dome' else 1.8)
for V, F, c, C, R in BT: peau('batons', V - V3(0, 0, ZZ), F, c, None, M_BA)
if DEC == 'trou': peau('linteau', LINT[0] - V3(0, 0, ZZ), LINT[1], LINT[2], None, M_BA)
# ---------------------------------------------------------------- sous-bois clair : feuilles mortes, mousse, fougères, troncs, soleil au travers
EC_ = 12. if DEC == 'dome' else 1.; dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); PCc = V3(*PC['c']); gr = lambda p: float(relief(p[0], p[1])) - ZZ
M_FM = m_vegetal('fm', .75, .15); FMO = [feuille_morte(rq, [(.170, .085, .036), (.225, .130, .060), (.120, .064, .034)][i % 3], M_FM) for i in range(7)]; M_VG = m_vegetal('vg', .42, .42); TA = [(.060, .135, .022), (.10, .19, .035), (.16, .24, .05), (.045, .10, .02)]; FO = [fronde(M_VG, rq, TA, 26, 1., .25) for _ in range(4)]; RA = [rameau(M_VG, rq, TA, 13, 1., (.26, .085), (.10, .07, .04), .25, .95) for _ in range(4)]
if DEC != 'dome':
    for i in range(16): q, l = 5.2 + 11 * rq.random(), (rq.random() - .5) * 18; p = PCc + dc * q + la * l; inst(FMO[rq.integers(7)], (p[0], p[1], gr(p) + .45), (.25 * rq.normal(), .25 * rq.normal(), 6.28 * rq.random()), 2.2 + 2.2 * rq.random())
    n = int(1500 * d_); a = rq.normal(size=(n, 2)) * .9; ct = np.array([PCc + dc * (4.5 + 6 * rq.random()) + la * ((rq.random() - .5) * 13) for _ in range(9)])[rq.integers(9, size=n)]; x, y = ct[:, 0] + a[:, 0], ct[:, 1] + a[:, 1]; herbes(x, y, relief(x, y) - ZZ + .25, .35 + .5 * rq.random(n), [(.08, .15, .02), (.14, .22, .04), (.10, .13, .03)], M_VG, rq, .035, .5, 'mousse')
    n = 170; p = PCc[None] + dc[None] * (4.5 + 11 * rq.random(n))[:, None] + la[None] * ((rq.random(n) - .5) * 20)[:, None]; herbes(p[:, 0], p[:, 1], relief(p[:, 0], p[:, 1]) - ZZ, 3 + 6 * rq.random(n), [(.07, .14, .025), (.13, .19, .04), (.24, .21, .09)], M_VG, rq, .055, .6, 'brins')
EE = EC_; z_ = lambda p: gr(p) if DEC != 'tige' else -5.
M_EL = mat_nu(m_mele('tronc_b', (.060, .045, .032), (.20, .150, .105)), .95); grain(M_EL, 5 / EE, .9); studio.brume(M_EL)
Q0 = 48 if DEC == 'dome' else 9
for i in range(int(46 * d_)): q = Q0 + 10 * EE * rq.random(); p = PCc + dc * q + la * (rq.random() - .5) * (10 * EE + q * .9); fougere(p[0], p[1], z_(p) - .3 * EE, (3 + 3 * rq.random()) * EE, FO, rq, 10)
for i in range(9): q = (13 + 16 * rq.random()) * EE; p = PCc + dc * q + la * (rq.random() - .5) * q * 1.3; r_ = (.6 + .9 * rq.random()) * EE; tronc_([(p[0], p[1], -8 * EE), (p[0] + .1, p[1], 5 * EE), (p[0] + .6 * rq.normal() * EE, p[1], 22 * EE)], r_ * 1.2, r_, M_EL, 60, 24, .14)
for i in range(int(80 * d_)): q = (14 + 14 * rq.random()) * EE; p = PCc + dc * q + la * (rq.random() - .5) * q * 1.4; buisson(p[0], p[1], (-3 + 12 * rq.random()) * EE, 2 * EE, 2 * EE, RA, rq, 12, 2.4 * EE)
ciel((.16, .17, .08), (.90, .93, .78), .80)
def fond_doux():   # derrière tout : sous-bois flou, vert et or (vu par la caméra seulement)
    N = sc.world.node_tree; L = N.links.new; bg = N.nodes['Background']; ou = [n for n in N.nodes if n.type == 'OUTPUT_WORLD'][0]; tc = N.nodes.new('ShaderNodeTexCoord'); no = N.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 7; no.inputs['Detail'].default_value = 2; r = N.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .36, (.07, .10, .035, 1); e[1].position, e[1].color = .70, (.95, .90, .50, 1); k = e.new(.52); k.color = (.30, .37, .12, 1); b2 = N.nodes.new('ShaderNodeBackground'); lp = N.nodes.new('ShaderNodeLightPath'); mi = N.nodes.new('ShaderNodeMixShader'); L(tc.outputs['Generated'], no.inputs[0]); L(no.outputs[0], r.inputs[0]); L(r.outputs[0], b2.inputs[0]); L(lp.outputs['Is Camera Ray'], mi.inputs[0]); L(bg.outputs[0], mi.inputs[1]); L(b2.outputs[0], mi.inputs[2]); L(mi.outputs[0], ou.inputs[0])
fond_doux(); M_LU = bpy.data.materials.new('trouee'); M_LU.use_nodes = True; nt_ = M_LU.node_tree; em = nt_.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .92, .55, 1); em.inputs[1].default_value = 5.; nt_.links.new(em.outputs[0], nt_.nodes['Material Output'].inputs[0])
for i in range(46): q = (13 + 13 * rq.random()) * EE; p = PCc + dc * q + la * (rq.random() - .5) * q * 1.3; o = bosse('trouee', (.10 * EE * (.5 + rq.random()),) * 3, M_LU, None, (p[0], p[1], PCc[2] + (.5 + 7.5 * rq.random() ** 1.3) * EE)); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False
if DEC == 'dome': lampe((-80, -70, 115), (0, 12, 8), 16, 7.5e5, (1, .93, .80)); lampe((65, 85, 90), (0, 22, 14), 16, 9e5, (1, .84, .55))
else: lampe(tuple(PCc - dc * 5 - la * 4.5 + V3(0, 0, 7.5)), tuple(PCc), 2.2, 800, (1, .95, .86)); lampe(tuple(PCc + dc * 5.5 + la * 3.5 + V3(0, 0, 6)), tuple(PCc), 1.0, 2300, (1, .85, .55)); lampe(tuple(PCc + dc * 3.5 - la * 6 + V3(0, 0, 4)), tuple(PCc), 1.6, 420, (.85, .95, .80))
camera(PC, (30, 330) if DEC == 'dome' else (3.0, 40)); cadre(FO[:2] + RA, rq, PC['f'], dict(f_porte=[(-1.12, -1.06, 4)], f_marche=[(1.12, -1.05, 4)], f_colonne=[(-1.10, -1.08, 4), (1.1, 1.05, 3)], f_face=[(1.14, -1.06, 4)], f_insecte=[(-1.12, -1.1, 4)], f_pendu=[(1.1, -1.05, 4), (-1.1, 1.0, 3)], f_dome=[(-1.08, 1.02, 6), (1.08, -1.05, 5)], f_leve=[(1.12, -1.08, 4)]).get(PLAN, []), .55)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); FIN = dict(gros=.0085, moyen=.011, large=.013)[PC['cl']] * (1.6 if LEG else 1); PO = .25 if LEG else 1.; KF = dict(fin=FIN, poils=PO)
droit = lambda x0, y0, cap, co=0.: (lambda s: (x0 + s * math.sin(cap + co * s / 2), y0 - s * math.cos(cap + co * s / 2), cap + co * s))
def M(f, t, s, ch, **k): return marche(f, t, s, ch, haut, lis_, **k)
class Foule:   # figurantes : une fourmi complète figée à 12 phases de la marche, réutilisée partout
    NBP = 12
    def __init__(s, n, k, charges=(), fin=.026):
        s.me = []; s.k = k
        for ch in (None,) + tuple(charges):
            f = Fourmi(1., ch, fin=fin, poils=0, g=5); L = []
            for j in range(s.NBP): marche(f, j * .11, j / s.NBP * PAS_, droit(0, 0, 0), lambda x, y: 0., lambda x, y: 0., tete=(-.30 if ch else .06, .05 * math.sin(j), 0), mand=.45 if ch else .1); f.r.location = (0, 0, f.r.location[2]); bpy.context.view_layer.update(); L.append(s.fige(f, j / s.NBP * PAS_))
            s.me.append(L); D_ = [f.r]
            while D_: o = D_.pop(); D_ += list(o.children); bpy.data.objects.remove(o)
        s.o = [inst(s.me[0][0], (0, 0, 0), (0, 0, 0), 1.) for _ in range(n)]
        for o in s.o: o.rotation_mode = 'QUATERNION'
    def fige(s, f, dy):
        V, F, T_, R_, MI, ms = [], [], [], [], [], []; k = 0; D_ = [f.r]
        while D_:
            o = D_.pop(); D_ += list(o.children)
            if o.type != 'MESH': continue
            m = o.data; v = np.empty(3 * len(m.vertices), np.float32); m.vertices.foreach_get('co', v); W = np.array(o.matrix_world); v = v.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; a = m.color_attributes.get('teinte'); c = np.ones(4 * len(v), np.float32); a and a.data.foreach_get('color', c); r = m.attributes.get('repos'); q = np.zeros(3 * len(v), np.float32); r and r.data.foreach_get('vector', q); fs = [tuple(i + k for i in p.vertices) for p in m.polygons]; mt = m.materials[0]; mt in ms or ms.append(mt); V.append(v); T_.append(c.reshape(-1, 4)); R_.append(q); F += fs; MI += [ms.index(mt)] * len(fs); k += len(v)
        m = bpy.data.meshes.new('fig'); m.from_pydata(np.concatenate(V).tolist(), [], F); [m.materials.append(x) for x in ms]; m.polygons.foreach_set('material_index', MI); m.polygons.foreach_set('use_smooth', [True] * len(F)); a = m.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate(T_).ravel()); a = m.attributes.new('repos', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.concatenate(R_)); return m
    def pose(s, i, sg, ch, var=0, e=.8, g=.0):
        o = s.o[i]; k = s.k; x, y, cap = ch(sg); d = V3(math.sin(cap), -math.cos(cap), 0); l = V3(math.cos(cap), math.sin(cap), 0); e = e * k; zf, zb = lis_(x + d[0] * e, y + d[1] * e), lis_(x - d[0] * e, y - d[1] * e); zl, zr = lis_(x + l[0] * e, y + l[1] * e), lis_(x - l[0] * e, y - l[1] * e); f = V3(d[0] * 2 * e, d[1] * 2 * e, zf - zb); f /= np.linalg.norm(f); w = V3(l[0] * 2 * e, l[1] * 2 * e, zl - zr); u = np.cross(w, -f); u /= np.linalg.norm(u); u = u if u[2] > 0 else -u; w = np.cross(-f, u); R = Matrix(np.stack([w, -f, u], 1).tolist())
        o.data = s.me[var][int(sg / (PAS_ * k) * s.NBP) % s.NBP]; o.location = V3(x, y, (zf + zb) / 2) + u * g; o.rotation_quaternion = R.to_quaternion(); o.scale = (k * 1.0,) * 3
def corps_(c, sg, k=1.): x, y, cap = c(sg); return V3(x, y, 0)[:2] + np.linspace(-1.7, 1.75, 8)[:, None] * k * V3(math.sin(cap), -math.cos(cap), 0)[:2]   # la fourmi vue de dessus : huit points de l'abdomen à la tête
TS_ = np.arange(0, 3.3, .1) if PLAN == 'f_dome' else np.arange(0, 3.7, .1) if PLAN == 'f_colonne' else np.arange(0, 5.8, .12)
class Place:   # refuse un trajet qui traverserait une fourmi déjà placée
    def __init__(s, evite=None, ecart=.95, k=1.): s.L = [np.array([evite(t) for t in TS_])] if evite else []; s.ec, s.k = ecart, k
    def libre(s, c, v):
        A_ = np.array([corps_(c, v * t, s.k) for t in TS_])
        if any((((A_[:, :, None] - B[:, None]) ** 2).sum(-1) < s.ec ** 2).any() for B in s.L): return False
        s.L.append(A_); return True
def figurantes(n, k, boite, ch_=(), vit=(1.5, 2.6), axe=None, evite=None, pl=None):   # croisements derrière la vedette, sans jamais se traverser
    fo = Foule(n, k, ch_); x0, x1, y0, y1 = boite; P = []; pl = pl or Place(evite); r2 = np.random.default_rng(99 + n); NR = [0, 0]
    for i in range(n):
        sens = 1 if rq.random() < .5 else -1; y = y0 + (y1 - y0) * (i + .35 * rq.random()) / n; c = droit(x0 + (x1 - x0) * rq.random(), y, sens * H_ + (axe or 0) + .16 * rq.normal(), .03 * rq.normal()); v = vit[0] + (vit[1] - vit[0]) * rq.random(); va, ph = int(rq.integers(len(ch_) + 1)) if rq.random() < .45 else 0, 20 * rq.random()
        for e in range(400):
            if pl.libre(c, v): break
            NR[0] += e == 0; sens = 1 if r2.random() < .5 else -1; v = vit[0] + (vit[1] - vit[0]) * r2.random(); c = droit(x0 - 2 + (x1 - x0 + 4) * r2.random() - (sens * v * TS_[-1] / 2 if PLAN == 'f_colonne' else 0), y0 + (y1 - y0) * r2.random(), sens * H_ + (axe or 0) + .07 * r2.normal(), .01 * r2.normal())
        else: NR[1] += 1; c = droit(0, -400, 0)   # pas de place : hors champ
        P.append((c, v, va, ph))
    print('FOULE', PLAN, n, 'déplacées', NR[0], 'retirées', NR[1], flush=True)
    return lambda t: [fo.pose(i, v * t, c, va) for i, (c, v, va, _) in enumerate(P)]
def vedette(*L): return lambda t: np.concatenate([corps_(droit(x + vx * t, y, cap), 0, 1.12) for x, y, cap, vx in L])   # place occupée par les vedettes
_fin = lambda: None; FOU = None
if PLAN == 'f_marche':   # sans charge : elle court, s'arrête, tâte le terrain, repart
    F_ = Fourmi(1., None, **KF); FOU = figurantes(5, .95, (-4, 4, 2.6, 7.5), ('graine',)); S_ = lambda t: E_(t, (0, 0), (1.25, 2.7), (1.75, 2.85), (2.6, 2.95), (4.2, 7.2))
    def E_(t, *c): from scipy.interpolate import PchipInterpolator as Pi; return float(Pi([a for a, _ in c], [b for _, b in c])(min(t, c[-1][0])))
    def pose(t): a = E(t, (1.2, 0), (1.6, 1), (2.5, 1), (2.8, 0)); w = math.sin(9 * t); M(F_, t, S_(t), droit(-2.35, 0, H_ + .05), tete=(.10 + .18 * a, .22 * a * math.sin(2.6 * t), 0), abd=(.05 * a, 0), mand=.10, vif=1.6, ant=[(.12 - .22 * a + .16 * w, .45, 1.0, .1), (.12 - .22 * a - .16 * w, .45, 1.0, .1)] if a > .5 else None); FOU(t)
elif PLAN == 'f_toilette':   # elle se nettoie une antenne avec sa patte avant (le peigne du tibia)
    F_ = Fourmi(1., None, **KF); FOU = figurantes(3, .95, (-3, 5, 3.5, 7.5))
    def pose(t):
        w = .5 + .5 * math.sin(2 * PI * 1.25 * t); m = E(t, (0, .75), (.4, 1), (3.3, 1)); P = M(F_, t, 0, droit(-.1, 0, H_), tete=(.22, .10 + .04 * w, .16 * m), leve=0, mand=.12, abd=(.06, .03 * math.sin(t)), pre=True)
    _m = marche
    def M(f, t, s, ch, pre=False, **k):
        w = .5 + .5 * math.sin(2 * PI * 1.25 * t); fp = f.pose; j = 0   # j : patte avant du côté caméra
        def p2(t_, pos, q, P, **kk): P = list(P); P[0] = ('l', (-.20 - .16 * w, -1.52 - .10 * w, .02 - .16 * w), (-.45, -.25, 1.)); fp(t_, pos, q, P, **kk)
        f.pose = p2; r = _m(f, t, s, ch, haut, lis_, ant=[(-.10 - .10 * w, .30, .95 + .30 * w, .05), None], **k); f.pose = fp; FOU(t); return r
elif PLAN == 'f_miette':   # une miette, puis deux
    F_ = Fourmi(1., 'miettes', **KF); FOU = figurantes(4, .95, (-4, 5, 3.0, 8.0), ('graine',)); T1_, T2_ = .95, 3.0; A_, B_ = [o for o in F_.ch.children]; W0 = {}
    def corps(t): return dict(s=E(t, (0, -.55), (.6, 0), (2.0, 0), (2.7, .42)), pi=E(t, (.35, -.05), (.85, .42), (1.05, .42), (1.55, -.42), (2.1, -.42), (2.75, .36), (3.05, .36), (3.65, -.55), (5.6, -.50)), dz=E(t, (.35, 0), (.85, -.13), (1.05, -.13), (1.5, .05), (2.1, .05), (2.75, -.12), (3.05, -.12), (3.65, .10)), inc=E(t, (.35, 0), (.85, .10), (1.05, .10), (1.5, -.06), (2.1, -.06), (2.75, .08), (3.05, .08), (3.65, -.14)))
    def joue(t): c = corps(t); g = E(t, (0, .1), (.55, .55), (.9, .55), (T1_, .36)); tr = .012 * math.sin(38 * t) * E(t, (3.2, 0), (3.6, 1), (4.4, 0)); M(F_, t, c['s'], droit(-.25, 0, H_), tete=(c['pi'] + tr, .10 * E(t, (4.0, 0), (4.4, 1), (4.9, -1), (5.4, 0)), 0), dz=c['dz'], incl=c['inc'], mand=g, vif=1.3); bpy.context.view_layer.update()
    for o, tg in ((A_, T1_), (B_, T2_)): joue(tg); W0[o.name] = o.matrix_world.copy()
    for o in (A_, B_): V = np.array([W0[o.name] @ v.co for v in o.data.vertices]); i = np.argmin(V[:, 2]); W0[o.name] = Matrix.Translation((0, 0, min(0., haut(*V[i, :2]) - V[i, 2]) + .02)) @ W0[o.name]
    def pose(t):
        joue(t); FOU(t)
        for o, tg in ((A_, T1_), (B_, T2_)): o.matrix_parent_inverse = Matrix(); o.matrix_basis = F_.ch.matrix_world.inverted() @ W0[o.name] if t < tg else (F_.ch.matrix_world.inverted() @ W0[o.name]).lerp(Matrix(), 1.) if t > tg + .15 else (F_.ch.matrix_world.inverted() @ W0[o.name]).lerp(Matrix(), (t - tg) / .15)
elif PLAN in ('f_porte', 'f_gros', 'f_face', 'f_cou', 'f_cou2', 'f_feuille', 'f_colonne'):
    F_ = Fourmi(1., 'feuille' if PLAN == 'f_feuille' else 'graine', **KF); C_ = dict(f_porte=(-2.3, 0, H_ + .04, 1.02), f_gros=(-.35, 0, H_, .42), f_face=(.55, 2.9, .10, 1.10), f_cou=(-.12, 0, H_, .16), f_cou2=(-.25, 0, H_, .28), f_feuille=(-2.5, .1, H_ + .05, 1.70), f_colonne=(-3.0, .2, H_ + .1, 1.55))[PLAN]
    if PLAN == 'f_colonne': PL_ = Place(lambda t: corps_(droit(*C_[:3], .02), C_[3] * t, 1.12), .82); FO2 = figurantes(4, .95, (-7, 6, -4.2, -2.2), ('graine',), (1.5, 2.0), .1, pl=PL_); FOU = figurantes(84, .95, (-10, 10, 1.7, 11), ('graine', 'feuille'), (1.2, 1.8), .08, pl=PL_)
    elif PLAN not in ('f_cou', 'f_cou2'): FOU = figurantes(5, .95, (-5, 5, 2.4 if PLAN != 'f_face' else 5.5, 9), ('graine',), evite=lambda t: corps_(droit(*C_[:3], .02), C_[3] * t, 1.12))
    else: FOU = figurantes(3, .95, (-4, 5, 3.2, 8))
    def pose(t):
        v = C_[3]; gp = PLAN in ('f_cou', 'f_cou2', 'f_gros'); b = .035 * math.sin(4.2 * t) * (1 if not gp else .7); up = E(t, (.6, -.06), (1.5, -.34), (2.4, -.34), (3.3, -.10)) if PLAN == 'f_cou' else E(t, (.4, -.20), (1.3, -.40), (2.6, -.40), (3.6, -.22)) if PLAN == 'f_cou2' else -.30
        ya = .26 * math.sin(1.5 * t - .5) if PLAN == 'f_cou2' else .10 * math.sin(1.3 * t) if PLAN == 'f_cou' else .06 * math.sin(2.7 * t); M(F_, t, v * t, droit(*C_[:3], .02), tete=(up + b, ya, .06 * math.sin(2.1 * t)), abd=(.03 * math.sin(3 * t), .03 * math.sin(2 * t)), mand=.42, cou=(.030 + .025 * E(t, (.8, 0), (1.5, 1), (2.5, 1), (3.2, 0))) if gp else .012, vif=.75 if gp else 1.2); FOU(t); PLAN == 'f_colonne' and FO2(t)
elif PLAN == 'f_rencontre':   # deux collègues se reconnaissent du bout des antennes
    F_ = Fourmi(1., None, g=1, **KF); G_ = Fourmi(.94, None, g=2, **KF); FOU = figurantes(4, .95, (-5, 5, 2.6, 8), ('graine',), evite=vedette((-1.9, 0, H_, 0), (1.9, 0, H_, 0)))
    def tape(t, g): w = 2 * PI * 3.4 * t + g; m = E(t, (.35, 0), (.65, 1)); return [(.10 + .13 * math.sin(w + c * 1.4) * m, .26 - .10 * m, .75 + .22 * math.sin(w * .7 + c) * m, -.05) for c in (0, 1)]
    def pose(t): a = 1.95 - .30 * E(t, (0, 1), (.6, 0)) * -1; M(F_, t, -.45 * E(t, (0, 1), (.65, 0)), droit(-1.76, 0, H_), tete=(.05 + .05 * math.sin(3.1 * t), .10 * math.sin(2.3 * t), .10 * math.sin(1.7 * t)), abd=(.04 * math.sin(2 * t), 0), mand=.12, ant=tape(t, 0)); M(G_, t, -.40 * E(t, (0, 1), (.75, 0)), droit(1.72, .06, -H_ + .06), tete=(.02 + .05 * math.sin(2.7 * t + 1), .10 * math.sin(2 * t + 2), -.08 * math.sin(1.9 * t)), abd=(.04 * math.sin(2.2 * t + 1), 0), mand=.10, ant=tape(t, 2.1)); FOU(t)
elif PLAN == 'f_leve':   # une brindille deux fois plus longue qu'elle
    F_ = Fourmi(1., 'brindille', **KF); FOU = figurantes(4, .95, (-6, 4, 3.4, 9), ('graine',)); TL = .75
    def joue(t): m = E(t, (TL, 0), (TL + .95, 1)); tr = math.sin(41 * t) * (E(t, (TL, 0), (TL + .3, 1), (TL + 1.6, .35))); s = .75 * max(0, t - 2.7); M(F_, t, s, droit(-.35, 0, H_), tete=(.40 - .80 * m + .008 * tr, .05 * m * math.sin(2.2 * t), .06 * m * math.sin(1.7 * t)), dz=-.14 + .20 * m, incl=.10 - .22 * m, mand=.42, cou=.014 * m, abd=(-.10 * m, 0), vif=.9); bpy.context.view_layer.update()
    joue(TL); W0 = F_.ch.matrix_world.copy(); dz0 = .0
    def pose(t):
        joue(t); FOU(t); F_.ch.matrix_basis = Matrix.Translation(F_.ch.matrix_basis.translation)
elif PLAN == 'f_insecte':   # à deux : une chenille beaucoup plus lourde qu'elles
    F_ = Fourmi(1., None, g=1, **KF); G_ = Fourmi(.95, None, g=2, **KF); FOU = figurantes(5, .95, (-5, 5, 3.0, 9), evite=vedette((-4., 0, H_, .62), (-.75, 0, H_, .62), (2.6, 0, H_, .62))); M_CH = realiste(matiere_attr('chenille', .42, Coat_Weight=.15, Subsurface_Weight=.15, Subsurface_Radius=(.08, .10, .03)), 6, 30, 80, .32, .55); CH = vide('chenille'); n = 260; u = np.linspace(0, 1, n); an = np.abs(np.sin(PI * 12 * u)); ray = (.33 * np.sin(PI * np.clip(u * .90 + .05, 0, 1)) ** .42) * (.88 + .12 * an ** .5); XC = [(-1.75, 0, .10), (-.9, .05, -.02), (0, -.04, -.03), (.9, .03, .0), (1.75, 0, .12)]; V = tuyau(XC, (u, ray), n, 40, (1, .92)); a = np.tile(np.linspace(0, 2 * PI, 40, endpoint=False), n); uu = np.repeat(u, 40); c = mx(T1((.13, .23, .030), len(V)), T1((.24, .35, .060), len(V)), np.repeat(an, 40) * .6); c = mx(c, T1((.55, .50, .16), len(V)), .85 * np.exp(-((np.cos(a) ** 2 - .80) / .10) ** 2) * (np.sin(a) > -.6)); c = mx(c, T1((.16, .07, .03), len(V)), lisse(.955, .975, uu)); o = peau('chenille', V, np.array(f_tuyau(n, 40)), c, CH, M_CH); NN = normales(V, np.array([(a_, b_, c_) for a_, b_, c_, d_ in f_tuyau(n, 40)])); k_ = rq.choice(len(V), 260); soies(CH, V[k_], NN[k_], .05 + .08 * rq.random(260), .0032, M_SO, .1)
    for x in (-1.40, -1.16, -.92, .12, .42, .72, 1.02, 1.5): [peau('patte_ch', tuyau([(x, c_ * .10, -.10), (x, c_ * .17, -.28), (x + .02, c_ * .19, -.37)], ([0, .5, .8, 1], [.12, .085, .055, .05]) if x > 0 else ([0, .5, 1], [.08, .05, .02]), 8, 8), np.array(f_tuyau(8, 8)), T1((.17, .26, .05) if x > 0 else (.16, .08, .03), 64), CH, M_CH) for c_ in (-1, 1)]
    def pose(t): sg = .62 * t + .05 * math.sin(2 * PI * 1.1 * t); x = -.75 + sg; CH.location = (x, 0, lis_(x, 0) + .50 + .03 * math.sin(6 * t)); CH.rotation_euler = (.05 * math.sin(3 * t), .03 * math.sin(4 * t), .03 * math.sin(2.3 * t)); M(F_, t, -sg, droit(-.75 + 3.38, 0, -H_), tete=(-.05 + .05 * math.sin(6 * t), .04 * math.sin(3 * t), 0), incl=.05, mand=.62, cou=.012, vif=1.2); M(G_, t, sg, droit(-.75 - 3.32, 0, H_), tete=(-.03 + .05 * math.sin(6 * t + 1), .05 * math.sin(2.5 * t), 0), mand=.62, vif=1.2); FOU(t)
elif PLAN == 'f_tire':   # elle tire à reculons sur une brindille coincée : le cou est tendu
    F_ = Fourmi(1., None, **KF); FOU = figurantes(4, .95, (-5, 5, 3.0, 9), ('graine',)); M_B = realiste(matiere_attr('ecorce', .85), 5, 22, 46, .35, .9); TW = vide('brindille'); P = [(0, 0, 0), (-1.2, .02, -.14), (-2.4, -.05, -.42), (-4.2, .05, -1.0), (-6.5, 0, -1.9)]; V = tuyau(P, ([0, .02, .2, .6, 1], [.05, .085, .12, .16, .18]), 160, 18); C = np.repeat(bezier(P, 160), 18, 0); V = C + (V - C) * (1 + .15 * bruit(V * A3(.5, 2, 2), 6, 3) + .08 * np.sin(V[:, 0] * 8))[:, None]; peau('brindille', V, np.array(f_tuyau(160, 18)), mx(T1((.12, .072, .040), len(V)), T1((.29, .20, .12), len(V)), lisse(-.5, .7, bruit(V, 4, 2))), TW, M_B)
    def pose(t):
        g = [E(t, (a, 0), (a + .30, 1), (a + .75, 1), (a + 1.15, .25)) for a in (.20, 2.05, 3.65)]; e = max(g); r_ = E(t, (.35, 0), (.8, .12), (2.2, .12), (2.7, .36), (3.8, .36), (4.4, .72), (5.7, .85)); s = r_ + .05 * e; tr = .012 * math.sin(44 * t) * e; M(F_, t, -s, droit(.42, 0, -H_), tete=(.02 - .10 * e + tr, .05 * math.sin(7 * t) * e, .05 * math.sin(5 * t) * e), incl=-.05 - .12 * e, dz=-.05 - .07 * e, mand=.36, cou=.030 * e, abd=(-.14 * e, .04 * math.sin(6 * t)), vif=.8); bpy.context.view_layer.update(); q = F_.t.matrix_world @ Vector((0, -.70, -.05)); TW.location = q; TW.rotation_euler = (0, .02 * math.sin(6 * t) * e, .015 * math.sin(7 * t)); FOU(t)
elif DEC == 'tige':   # pendue par les pattes arrière à une tige, la graine au bout des mandibules
    M_TI = realiste(matiere_attr('tige', .55, Coat_Weight=.1), 4, 30, 60, .25, .4); P = [(-7, .5, 1.2), (-3.5, .1, 1.85), (0, 0, 2.02), (3.5, -.1, 2.0), (7, .3, 1.5)]; V = tuyau(P, ([0, 1], [.105, .075]), 220, 16); c = mx(T1((.20, .26, .075), len(V)), T1((.36, .29, .12), len(V)), lisse(-.6, .6, bruit(V, 1.2, 2))); peau('tige', V, np.array(f_tuyau(220, 16)), c, None, M_TI); [peau('noeud', tuyau([(x - .10, .0 - .03 * x, 2.0), (x, -.03 * x, 2.01), (x + .10, -.03 * x, 2.0)], ([0, .5, 1], [.08, .125, .08]), 12, 16), np.array(f_tuyau(12, 16)), T1((.30, .20, .08), 192), None, M_TI) for x in (-1.9, 1.7)]
    for x, d_x, L_ in ((-1.9, (-.5, -.3, .8), 3.2), (1.7, (.5, .4, .7), 2.8)): v_, f_ = limbe(1., .10, .3, .55, 16); o = maille_np('feuille_t', v_, np.array(f_), M_VG); couleurs(o, T1((.12, .19, .045), len(v_))); o.location = (x, -.03 * x, 2.03); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d_x).to_track_quat('Y', 'Z'); o.scale = (L_,) * 3; o.modifiers.new('l', 'SUBSURF').render_levels = 2
    F_ = Fourmi(1., 'graine', **KF); PIV = V3(0, 0, 2.02); LAC = -.25 if PLAN == 'f_pendu' else .30
    def pose(t):   # pendule autour de la tige ; f_pendu : le vent la secoue de plus en plus
        if PLAN == 'f_pendu': a = E(t, (0, .06), (4.2, .62)); ph = 2 * PI * (.55 * t + .11 * t * t); th = a * math.sin(ph); lag = a * .55 * math.sin(ph - .7); tw = .30 * a * math.sin(ph * .5)
        else: th = .07 * math.sin(2 * PI * .5 * t); lag = .06 * math.sin(2 * PI * .5 * t - .8); tw = .06 * math.sin(1.4 * t)
        q = qz(LAC + tw) @ qx(H_ + .06 + th); R = Q_(q); pos = PIV - R @ V3(0, 1.02, -.60); x = V3(1, 0, 0); P = []
        for i in range(3):
            for c in (-1, 1):
                if i == 0: w = 2.2 * t + c; P.append(('l', (c * (.42 + .07 * math.sin(w)), -1.02 + .12 * math.sin(1.3 * w), -.52 + .06 * math.cos(w)), (c * .7, 0, .8)))
                else: xf = c * (.52 if i == 1 else .24); u_ = PIV + x * xf + V3(0, -.03 * xf - .03, .085 - .0 * i); P.append(('l', tuple(R.T @ (u_ - pos)), tuple(R.T @ V3(c * .35, -1.0, .35))))
        F_.pose(t, tuple(pos), q, P, tete=(-.10 + lag * -.8, .10 * tw, .3 * tw), abd=(.10 + .25 * lag, 0), mand=.42, cou=.030, vif=1.1)
elif PLAN == 'f_rentre':
    F_ = Fourmi(1., 'graine', **KF); FOU = figurantes(4, .95, (-6, 6, 4.4, 10), ('graine',)); CAP = BE + H_; DEP = TR - UD * 4.6; FO_ = Foule(1, .95, ('graine',), .016); FO2 = lambda t: FO_.pose(0, 1.55 * t, droit(-9.9, -1.55, H_ + .12), 1)
    def pose(t): sg = E(t, (0, 0), (.01, .012)) + 1.06 * t; x, y, _ = droit(DEP[0], DEP[1], CAP)(sg); u_ = float(np.dot(V3(x, y, 0) - TR, UD)); M(F_, t, sg, droit(DEP[0], DEP[1], CAP), tete=(-.30 + .28 * float(lisse(-1.6, .2, u_)) + .03 * math.sin(4 * t), .05 * math.sin(2.7 * t), 0), mand=.42, vif=1.2); FOU(t); FO2(t)
elif PLAN == 'f_dome':
    n = 300 if not LEG else 120; fo = Foule(n, 1.2, ('graine', 'feuille'), .034); P = []; PL_ = Place(None, .72, 1.2); NE_ = 0
    while len(P) < n:
        a = 2 * PI * rq.random(); r = 38 * math.sqrt(rq.random()); x, y = r * math.cos(a), 24 + r * math.sin(a)
        c_ = (droit(x, y, 2 * PI * rq.random() if rq.random() < .5 else math.atan2(-x, y - 24) + PI * (rq.random() < .5) + .3 * rq.normal(), .05 * rq.normal()), 1.5 + 1.9 * rq.random(), int(rq.integers(1, 3)) if rq.random() < .3 else 0); NE_ += 1
        if NE_ > 40000: P.append((droit(0, -400, 0), 1., 0)); continue
        if y < 27 and PL_.libre(*c_[:2]): P.append(c_)
    print('FOULE', PLAN, len(PL_.L), 'placées, essais', NE_, flush=True)
    def pose(t): [fo.pose(i, v * t, c, va, 1.2, .55) for i, (c, v, va) in enumerate(P)]
if 'DIAG' in os.environ: sys.exit()
pose(0.); bpy.context.view_layer.update()   # crée tout de suite pattes, antennes et cou : ils doivent compter parmi les acteurs
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT and not (DEC == 'tige' and o.name.split('.')[0] in ('tige', 'noeud', 'feuille_t'))]
for m_ in bpy.data.materials: m_.cycles.emission_sampling = 'NONE'   # la brume n'éclaire pas : sans cela chaque triangle du décor compte comme une lampe
rendu(pose, ACTEURS, marge=.10)
