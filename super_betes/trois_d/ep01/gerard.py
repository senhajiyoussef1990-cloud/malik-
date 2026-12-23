# Gérard le tardigrade sur une feuille de mousse mouillée : python gerard.py sortie/ plan mode images   (1 unité = 0,25 mm)
from base1 import *
SEC = PLAN == 'tonnelet'; studio.BR = (.20, .15, .075) if SEC else (.12, .21, .055)
PLANS = dict(
 marche=dict(cl='moyen', p=(-5.4, -6.6, 1.25), c=(.0, -.1, .62), f=88, d=.055, fl=(-.2, -.5, .6), s=3),
 gros=dict(cl='gros', p=(-2.5, -5.8, 1.15), c=(-.02, -.62, .58), f=108, d=.055, fl=(-.05, -1.0, .55), s=4),
 tonnelet=dict(cl='moyen', p=(-3.4, -6.6, 2.1), c=(0, 0, .34), f=108, d=.05, fl=(-.1, -.35, .35), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']
M_CU = matiere_attr('cuticule', .34, Subsurface_Weight=.45, Subsurface_Radius=(.13, .11, .075), Subsurface_Scale=.6, Coat_Weight=.30, Coat_Roughness=.25); realiste(M_CU, 8, 40, 60, .26, .32, rug=.40); M_GF = matiere('griffe_t', (.13, .070, .025), .25, Coat_Weight=.6)
CL, AM, BR_ = A3(.44, .375, .27), A3(.25, .185, .110), A3(.19, .115, .050)
class Tardigrade:
    """corps dodu plissé en segments, bouche en tuyau, deux points noirs pour yeux, huit pattes courtes à quatre griffes ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('tardigrade'); r.rotation_mode = 'QUATERNION'
        def f(P):
            d = ell(P, (0, -.78, -.02), (.255, .27, .235))
            for y, a, b, c in ((-.42, .335, .25, .300), (-.02, .385, .27, .345), (.38, .385, .27, .345), (.74, .315, .27, .290)): d = smin(d, ell(P, (0, y, 0), (a, b, c)), .085)
            d = smin(d, ell(P, (0, -1.02, -.05), (.125, .14, .115)), .09); d = smin(d, np.maximum(np.hypot(P[..., 0], P[..., 2] + .065) - .072 - .012 * np.cos((P[..., 1] + 1.17) * 60), np.maximum(-1.225 - P[..., 1], P[..., 1] + 1.)), .03); d = np.maximum(d, -(np.hypot(P[..., 0], P[..., 2] + .065) - .036 + .4 * np.maximum(0, P[..., 1] + 1.20)))
            for y, z in ((-.52, -.15), (-.10, -.18), (.32, -.18)):
                for c in (-1, 1): d = smin(d, ell(P, (c * .22, y, z), (.155, .145, .155)), .07)
            return d + .0075 * np.cos(P[..., 1] * 44 + 1.2 * np.sin(P[..., 2] * 6)) * lisse(-1.05, -.7, P[..., 1])
        s.V0, F = sculpte(f, (-.6, -1.3, -.5), (.6, 1.1, .5), .0165); V = s.V0; n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; s.N = normales(V, F); c = mx(T1(CL, n), T1(AM, n), .5 + .45 * bruit(V, 4.5, 2)); c = mx(c, T1(BR_, n), .5 * lisse(.25, .7, bruit(V, 9, 5)) * lisse(-.7, -.4, y)); c = mx(c, T1((.20, .23, .055), n), .55 * np.exp(-(((y - .15) / .55) ** 2 + ((z + .02) / .20) ** 2)) * lisse(.1, .3, x)); c = mx(c, T1(AM * .8, n), .55 * lisse(.2, .9, np.cos(y * 44 + 1.2 * np.sin(z * 6)))); c = mx(c, T1(BR_ * .5, n), lisse(.045, .03, np.hypot(V[:, 0], z + .065)) * lisse(-1.15, -1.19, y)); s.c = c if not SEC else mx(c, T1((.26, .150, .060), n), np.full(n, .72)); s.B = peau('corps', V, F, s.c, r, M_CU)
        MY = matiere('oeil_t', (.012, .008, .008), .3); s.Y = [bosse('oeil', (.020, .030, .030), MY, r, (c_ * .196, -.90, .085), (0, 0, c_ * .6)) for c_ in (-1, 1)]; s.T = Tuyaux(r, M_CU, 26, 16); s.G = Tuyaux(r, M_GF, 10, 7)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., tete=0., sec=0.):   # pas : phase de marche ; sec : contraction en tonnelet (0..1)
        s.r.rotation_quaternion = q; s.r.location = pos; V = s.V0.copy(); y = V[:, 1]; k = lisse(-.2, -1., y); V[:, 0] += .10 * math.sin(tete) * k + .022 * np.sin(2 * math.pi * pas + 2.2 * y); V[:, 2] += .05 * math.sin(tete * 1.7 + 1) * k + .012 * np.sin(4 * math.pi * pas + 3 * y)
        if sec: W = V.copy(); W[:, 1] = np.where(y < 0, -1, 1) * .52 * (np.abs(y) / 1.2) ** .82; e = np.sqrt(np.clip(1 - (W[:, 1] / .60) ** 2, .10, 1)); rr = np.hypot(V[:, 0], V[:, 2]) + 1e-6; W[:, 0] = V[:, 0] / rr * np.minimum(rr, .40) ** .5 * .56 * e; W[:, 2] = V[:, 2] / rr * np.minimum(rr, .36) ** .5 * .50 * e; W += s.N * (.030 * np.sin(y * 21 + 1.6 * bruit(V, 4, 3)) + .016 * bruit(V, 12, 5))[:, None]; V = V * (1 - sec) + W * sec
        maj(s.B, V); L, G = [], []; dx = lambda y_: .022 * math.sin(2 * math.pi * pas + 2.2 * y_)
        for o in s.Y: o.scale = (max(1e-3, 1 - 1.2 * sec),) * 3
        for i, (y0, z0) in enumerate(((-.52, -.17), (-.10, -.20), (.32, -.20), (.86, -.10))):
            for c in (-1, 1):
                ph = 2 * math.pi * (pas - .22 * i + (.5 if c > 0 else 0)); av = .085 * math.cos(ph); lev = max(0, .060 * math.sin(ph)); ar = i == 3; h = V3(c * (.17 if not ar else .12) + dx(y0), y0, z0); p = V3(c * (.37 if not ar else .20), y0 + (-.02 if not ar else .22) - av, -.545 + lev); h, p = h * (1 - .6 * sec), p * (1 - .62 * sec); m = (h + p) / 2 + V3(c * .045, .02 * ar, .03); L.append(([tuple(h), tuple(m), tuple(p)], ([0, .15, .35, .5, .62, .74, .86, .95, 1], [.140, .155, .130, .138, .110, .116, .100, .092, .070]), (1, 1)))
                for g in range(4): w = (g - 1.5) * .42; d = V3(c * .35 + .55 * math.sin(w) * 1.0, -math.cos(w) * (1 if not ar else -.8), 0); d /= np.linalg.norm(d); lg = .185 * (1 - sec) + .001; b = p + d * .050 + V3(0, 0, .012); G.append(([tuple(b), tuple(b + d * lg * .6 + V3(0, 0, .020)), tuple(b + d * lg + V3(0, 0, -.050))], ([0, .4, 1], [.018, .013, .003]), (1, 1)))
        s.T.pose(L, lambda V, u, k: mx(mx(T1(CL, len(V)), T1(AM, len(V)), .5 + .5 * np.cos(u * 44)), T1((.26, .150, .060), len(V)), np.full(len(V), .7 * SEC))); s.G.pose(G, lambda V, u, k: T1((.4, .26, .1), len(V)))
# ---------------------------------------------------------------- mousse géante : feuilles d'une seule couche de cellules
def m_cellules(nom, ech, trans):   # parois des cellules visibles
    m = m_vegetal(nom, .30, trans); n = m.node_tree; b = n.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value = .22 if not SEC else 0; b.inputs['Roughness'].default_value = .42 if not SEC else .8; tc = n.nodes.new('ShaderNodeTexCoord'); mp = n.nodes.new('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1.5, .8, 1); v = n.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; r = n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .0, .16, .42, 1.12; mu = n.nodes.new('ShaderNodeVectorMath'); mu.operation = 'SCALE'; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; L = n.links.new; L(tc.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], v.inputs['Vector']); L(v.outputs['Distance'], r.inputs[0]); L(at.outputs['Color'], mu.inputs[0]); L(r.outputs[0], mu.inputs['Scale'])
    for l in [l for l in n.links if l.from_node == at and l.to_node != mu]: q = l.to_socket; n.links.remove(l); L(mu.outputs[0], q)
    bp = n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .28; bp.inputs['Distance'].default_value = .03; L(r.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return m
rq = np.random.default_rng(9); M_MO = m_cellules('mousse', 6.5, .42); TA = [(.075, .175, .020), (.115, .225, .030), (.160, .245, .045)] if not SEC else [(.20, .125, .045), (.26, .175, .070), (.15, .105, .045)]
def fmousse(rq, L, l, tr, tm, coul):   # feuille en pointe, nervure centrale, creusée en gouttière
    n, m = 60, 17; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); w = l * np.clip(np.minimum(t * 5 + .35, 1.05 * (1 - t) ** .62), 0, 1); x = w[:, None] * u; z = tr * x ** 2 / l + tm * L * (t[:, None] - .15) ** 2 + .10 * l * np.exp(-(x / (.05 * l)) ** 2) * (1 - t[:, None]) + .03 * l * np.sin(9 * t[:, None] + 2 * u); V = np.stack([x, np.tile(L * t[:, None], (1, m)), z], -1).reshape(-1, 3); c = np.tile(np.array(coul, float), (len(V), 1)) * (1 + .22 * bruit(V, 1.2, rq.random() * 9))[:, None]; ne = np.exp(-(x.ravel() / (.06 * l)) ** 2)[:, None]; c = c * (1 - .35 * ne); return maille_c('fmousse', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, M_MO)
SOL_ = fmousse(rq, 17, 4.4, .035, -.012, TA[0]); o = inst(SOL_, (.5, -7.0, 0), (0, 0, .10), 1.); bpy.context.view_layer.update(); Mi = np.array(o.matrix_world); PS = np.array([v.co for v in SOL_.vertices]) @ Mi[:3, :3].T + Mi[:3, 3]
def zf(x, y): return float(PS[np.argmin((PS[:, 0] - x) ** 2 + (PS[:, 1] - y) ** 2), 2])
FE = [fmousse(rq, 11, 2.1, .5, .035 * (i % 3), TA[i % 3]) for i in range(6)]
for i in range(46):   # tiges voisines : feuilles en rosette autour d'axes dressés
    y = 5 + 24 * rq.random() ** 1.1; x = (rq.random() - .5) * (10 + y * 1.2); h = -4 + 9 * rq.random(); a = 6.28 * rq.random()
    for j in range(5): inst(FE[rq.integers(6)], (x, y, h + .7 * j), (.95 - .10 * j + .2 * rq.normal(), 0, a + 2.4 * j), .55 + .45 * rq.random())
for i in range(9): x, y = (-1) ** i * (3.3 + 2.5 * rq.random()), -2 + 7 * rq.random(); inst(FE[rq.integers(6)], (x, y, -2.4), (.8 + .4 * rq.random(), 0, 6.28 * rq.random()), .6)
bosse('fond', (60, 60, 1), matiere('terre', (.020, .016, .008), .9), None, (0, 10, -7))
if not SEC:   # gouttes et film d'eau
    M_GO = matiere('goutte', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33)
    for x, y, k in ((-1.35, .9, .30), (1.75, .75, .42), (1.05, 1.9, .24), (-2.2, 2.3, .5), (2.1, -1.6, .20), (-1.5, -1.9, .13), (.95, -1.5, .09), (-.9, 1.7, .10), (2.6, 2.4, .6), (-.95, -1.1, .06), (1.2, -.7, .07)): bosse('goutte', (k, k, k * .80), M_GO, None, (x, y, zf(x, y) + k * .55))
M_DB = mat_nu(m_mele('debris', (.10, .055, .025), (.30, .20, .10)), .8)
for i in range(70): x, y = rq.normal() * 1.9, rq.normal() * 2.4; k = .012 + .040 * rq.random() ** 2; (math.hypot(x, y) > .75) and rocher(x, y, zf(x, y) + k * .5, k, M_DB, i, (1.4, 1, .8))
neige(120, (9, 10, 5), (-4.5, -5, .4), .004, .012, (.45, .50, .30), rq); ciel((.030, .050, .012), (.62, .80, .40) if not SEC else (.80, .66, .44), .90); lampe((-3.5, -5, 5), (0, 0, .5), 2.2, 260, (1, .97, .86)); lampe((3, 4.2, 3.4), (0, 0, .5), 1.5, 420, (1, .97, .82)); lampe((0, 2, -4), (0, 0, 0), 3, 240, (.9, 1, .75)); camera(PC, (1.0, 19)); cadre(FE, rq, PC['f'], dict(marche=[(1.25, -1.25, 1)], gros=[(1.3, -1.2, 1)], tonnelet=[(-1.3, -1.25, 1)])[PLAN], .16)
AVANT = set(o.name for o in bpy.data.objects); T_ = Tardigrade(); T_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if PLAN == 'tonnelet': k = E(t, (.1, .0), (1.9, 1)); T_.pose(t, qz(.45), (0, 0, zf(0, 0) + .555 * (1 - k) + .30 * k), pas=.25 * min(t, .4), sec=k); return
    p = .62 * t; y = (.45 if PLAN == 'marche' else .10) - .17 * p * 1.0; T_.pose(t, qz(.05 if PLAN == 'gros' else .25), (0, y, zf(0, y) + .555 + .008 * math.sin(4 * math.pi * p)), pas=p, tete=1.6 * math.sin(1.1 * t))
rendu(pose, ACTEURS)
