# Pascal façon reportage : [ECHELLE=1] python reportage.py sortie/ plan(large|moyen|gros) decor|animal|tout images
# Le décor de chaque plan est calculé une fois ; ensuite seule la zone de l'animal est recalculée (montage : montage_reportage.py)
import bpy, sys, math, os, time, numpy as np
from mathutils import Matrix, Vector, Euler
from skimage.measure import marching_cubes
OUT, PLAN, MODE, LISTE = sys.argv[1:5]; EC = float(os.environ.get('ECHELLE', 1)); LX, LY = int(1280 * EC), int(720 * EC); SPP = int(os.environ.get('SPP', 8)); DENS = float(os.environ.get('DENS', 1)); MARCHE = PLAN == 'marche'; FPS = 24
os.makedirs(OUT, exist_ok=True); rng = np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection

# ------------------------------------------------------------ outils
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def ell(P, c, r): r = np.array(r, float); q = (P - np.array(c)) ; k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
def sculpte(f, lo, hi, pas):
    ax = [np.arange(l, h, pas) for l, h in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
    v, t, _, _ = marching_cubes(f(G), 0, spacing=(pas,) * 3); return v + np.array(lo), t[:, ::-1].copy()
def normales(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)
def oriente(V, F):   # faces tournées vers l'extérieur (volume signé positif)
    F = np.asarray(F); vol = np.einsum('ij,ij->i', V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])).sum(); return F if vol > 0 else F[:, ::-1].copy()
def bruit(P, s, g=0):
    a = np.array([[1.7, 2.9, -1.3], [-2.3, 1.1, 2.1], [1.9, -1.6, 2.7]]) * s
    return (np.sin(P @ a[0] + g) + np.sin(P @ a[1] + g * 2.1 + 1) + np.sin(P @ a[2] + 2)) / 3
def lisse(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def maille(nom, V, F, mat, parent=None):
    m = bpy.data.meshes.new(nom); m.from_pydata(V.tolist(), [], [list(map(int, f)) for f in F]); m.polygons.foreach_set('use_smooth', [True] * len(m.polygons)); m.update()
    o = bpy.data.objects.new(nom, m); col.objects.link(o); m.materials.append(mat); o.parent = parent; return o
def vide(nom, parent=None): o = bpy.data.objects.new(nom, None); col.objects.link(o); o.parent = parent; return o

# ------------------------------------------------------------ matières
def matiere(nom, coul=(.8, .8, .8), rug=.5, **k):
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*coul, 1); b.inputs['Roughness'].default_value = rug
    for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
    return m
def matiere_attr(nom, rug, **k):
    m = matiere(nom, rug=rug, **k); n = m.node_tree; a = n.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'teinte'; n.links.new(a.outputs['Color'], n.nodes['Principled BSDF'].inputs['Base Color']); return m
M_POIL = matiere_attr('poil', .55, Specular_IOR_Level=.25, Sheen_Weight=.10, Sheen_Roughness=.4)
def poil_doux(m):   # la lumière traverse le poil ; racines plus sombres
    n = m.node_tree; b = n.nodes['Principled BSDF']; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; hi = n.nodes.new('ShaderNodeHairInfo'); mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 0, .75, .50, 1.12
    sc_ = n.nodes.new('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; tl = n.nodes.new('ShaderNodeBsdfTranslucent'); mx = n.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .30; L = n.links.new
    L(hi.outputs['Intercept'], mr.inputs[0]); L(at.outputs['Color'], sc_.inputs[0]); L(mr.outputs[0], sc_.inputs['Scale']); L(sc_.outputs[0], b.inputs['Base Color']); L(sc_.outputs[0], tl.inputs[0]); L(b.outputs[0], mx.inputs[1]); L(tl.outputs[0], mx.inputs[2]); L(mx.outputs[0], n.nodes['Material Output'].inputs[0])
poil_doux(M_POIL)
M_PEAU = matiere_attr('peau', .8)
M_TRUFFE = matiere('truffe', (.018, .014, .016), .28, Coat_Weight=.6, Coat_Roughness=.12)
def grain(m, ech, force):
    n = m.node_tree; tc = n.nodes.new('ShaderNodeTexCoord'); v = n.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = ech; b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = force; b.inputs['Distance'].default_value = .01; n.links.new(tc.outputs['Object'], v.inputs['Vector']); n.links.new(v.outputs['Distance'], b.inputs['Height']); n.links.new(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
grain(M_TRUFFE, 95, .35); M_GRIFFE = matiere('griffe', (.055, .045, .038), .35, Coat_Weight=.3); M_VIB = matiere('vibrisse', (.75, .72, .66), .3)
M_LEVRE = matiere('levre', (.02, .012, .014), .5)
M_BOUCHE = matiere('bouche', (.22, .03, .035), .4)
M_LANGUE = matiere('langue', (.75, .2, .22), .35, Subsurface_Weight=.3, Subsurface_Radius=(.05, .02, .02))
M_COUSSIN = matiere('coussin', (.23, .13, .14), .55, Subsurface_Weight=.2, Subsurface_Radius=(.05, .02, .02))
M_PAUP = matiere('paupiere', (.022, .02, .024), .6)
M_DENT = matiere('dent', (.9, .87, .78), .25)

# ------------------------------------------------------------ pièce à fourrure (maillage déformable + poils recalculés à chaque image)
NP = 5
FIN = dict(gros=dict(tete_m=2.5, or_=1.6, mach=2.4, paup_f=2.0), moyen=dict(tete_m=1.9, mach=1.8, corps_m=1.5, bras=1.6, paup_f=1.4)).get(PLAN, {}); FIN_D = dict(gros=1.1, moyen=1.4, large=1.25, marche=1.5)[PLAN]
class Piece:
    def __init__(s, nom, V, F, teinte, nb, long, sens, parent=None, chauve=None, couche=.75, ray=.0030):
        F = oriente(V - V.mean(0), F); s.V0, s.F = V, F; s.couche, s.sens, s.long = couche, sens, long
        cv = teinte(V); s.obj = maille(nom, V, F, M_PEAU, parent); at = s.obj.data.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[cv * .55, np.ones(len(V))].ravel().astype(np.float32))
        A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); n = int(nb * DENS * FIN.get(nom, FIN_D))
        s.tri = rng.choice(len(F), n, p=A / A.sum()); u = rng.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); s.bar = np.c_[1 - u.sum(1), u]
        R = s.racines(V)[0]
        if chauve is not None: g = ~chauve(R); s.tri, s.bar, R = s.tri[g], s.bar[g], R[g]
        n = s.n = len(R); s.L = (long(R) if callable(long) else np.full(n, long)) * (.65 + .6 * rng.random(n)); s.sous = rng.random(n) < .55; s.L = s.L * np.where(s.sous, .62, 1.04); s.J = rng.normal(size=(n, 3)) * .22
        # mèches : chaque poil penche avec ses voisins
        s.M = np.stack([bruit(R, 9, 1), bruit(R, 9, 5), bruit(R, 9, 9)], 1) * .38 + np.stack([bruit(R, 26, 2), bruit(R, 26, 4), bruit(R, 26, 7)], 1) * .22
        if nom == 'tete_m': s.M *= (.35 + .65 * lisse(.25, .75, np.linalg.norm(R - np.array([0, -.62, .05]), axis=1)))[:, None]; s.J *= .75
        s.R0 = R; t = np.linspace(0, 1, NP); c = teinte(R + rng.normal(size=R.shape) * .012) * (.72 + .42 * rng.random((n, 1))); sale = np.clip(.30 + bruit(R, 3.1, 4) * .6 + (.35 if nom == 'corps_m' else 0) * lisse(.9, .2, R[:, 2]), 0, 1)[:, None]; c = c * (1 - sale * np.array([.07, .14, .26]))
        h = s.h = bpy.data.hair_curves.new(nom + '_poils'); h.add_curves([NP] * n); s.ho = bpy.data.objects.new(nom + '_poils', h); col.objects.link(s.ho); s.ho.parent = parent; h.materials.append(M_POIL)
        rr = ray * (.86 if PLAN in ('large', 'marche') else .64); h.points.foreach_set('radius', (np.where(s.sous, .85, 1.)[:, None] * rr * (1 - .90 * t ** 1.3)).ravel().astype(np.float32))
        a = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(n)].ravel().astype(np.float32)); s.pose(V)
    def racines(s, V, N=None):
        T = s.F[s.tri]; p = (V[T] * s.bar[..., None]).sum(1)
        if N is None: return p, None
        q = (N[T] * s.bar[..., None]).sum(1); return p, q / np.linalg.norm(q, axis=1, keepdims=True)
    def pose(s, V, vent=0):
        N = normales(V, s.F); p, n = s.racines(V, N); d = s.sens(s.R0) if callable(s.sens) else np.tile(np.array(s.sens, float), (s.n, 1))
        d = d + s.M + s.J * .8; d[:, 0] += vent * (1 + bruit(s.R0, 3, vent)); d -= (d * n).sum(1, keepdims=True) * n; d /= np.linalg.norm(d, axis=1, keepdims=True) + .25
        t = np.linspace(0, 1, NP)[None, :, None]; L = s.L[:, None, None]
        q = p[:, None] - n[:, None] * .006 + L * (n[:, None] * (t - s.couche * .62 * t ** 2) + d[:, None] * s.couche * t ** 1.6)
        s.h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); s.obj.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); s.obj.data.update(); s.h.update_tag()

BLANC, NOIR = np.array([.80, .755, .665]), np.array([.020, .016, .015])
def melange(k): k = np.clip(k, 0, 1)[:, None]; return BLANC * (1 - k) + NOIR * k

# ------------------------------------------------------------ TÊTE (repère local : regarde vers -Y)
YE = np.array([.225, -.488, .075]); RE = .108
def f_tete(P):
    A = np.abs(P[..., :1]); Q = np.concatenate([A, P[..., 1:]], -1)
    d = ell(P, (0, 0, 0), (.70, .58, .57)); d = smin(d, ell(Q, (.40, -.17, -.20), (.31, .33, .28)), .16)
    d = smin(d, ell(P, (0, -.53, -.17), (.255, .27, .168)), .10); d = smin(d, ell(Q, (.2, -.36, .26), (.2, .16, .12)), .14)
    d = np.maximum(d, -(np.linalg.norm(Q - YE, axis=-1) - RE * .93))
    return np.maximum(d, -np.maximum(ell(P, (0, -.60, -.30), (.215, .30, .16)), P[..., 2] + .232 - .9 * P[..., 0] ** 2))   # la bouche est creusée sous la lèvre
racine = vide('racine'); tete = vide('tete', racine)
Vt, Ft = sculpte(f_tete, (-.85, -.85, -.7), (.85, .7, .7), .024)
def tache(P):
    Q = P.copy(); Q[:, 0] = np.abs(Q[:, 0]); q = Q - (YE + np.array([.030, .0, -.045])); a = .55; x, z = q[:, 0] * math.cos(a) + q[:, 2] * math.sin(a), -q[:, 0] * math.sin(a) + q[:, 2] * math.cos(a)
    e = np.sqrt((x / .150) ** 2 + (z / .225) ** 2) + bruit(P, 14) * .05; return (1 - lisse(.93, 1.07, e)) * (P[:, 1] < -.1)
def t_tete(P): return melange(tache(P))
def sens_tete(P): q = P - np.array([0, -.80, -.06]); q /= np.linalg.norm(q, axis=1, keepdims=True); f = lisse(.75, .25, np.linalg.norm(P - np.array([0, -.62, .05]), axis=1))[:, None]; d = q * (1.0 + .9 * f) + (P * np.array([.6, .1, .3]) + np.array([0, .6, -.30])) * (1 - .75 * f); return d / np.linalg.norm(d, axis=1, keepdims=True)
def pres_oeil(P): Q = P.copy(); Q[:, 0] = np.abs(Q[:, 0]); return np.linalg.norm(Q - YE, axis=1)
def long_tete(P): m = lisse(.36, .16, np.linalg.norm(P - np.array([0, -.62, -.15]), axis=1)); e = lisse(.27, .12, pres_oeil(P)); j = lisse(.35, .62, np.abs(P[:, 0])) * lisse(.15, -.25, P[:, 2]); return .095 * (1 - .68 * np.maximum(m, e)) + .045 * j
TRUF = np.array([0, -.79, -.09])
TETE = Piece('tete_m', Vt, Ft, t_tete, 62000, long_tete, sens_tete, tete, chauve=lambda P: (pres_oeil(P) < RE * 1.03) | (np.linalg.norm((P - TRUF) / np.array([1.35, 1.4, 1]), axis=1) < .062))
# oreilles
OR = []
for c in (-1, 1):
    e = vide('oreille', tete); e.location = (c * .50, .06, .44)
    V, F = sculpte(lambda P: np.maximum(smin(ell(P, (0, 0, .08), (.215, .115, .205)), ell(P, (0, .02, -.08), (.16, .11, .12)), .06), -ell(P, (0, -.135, .10), (.125, .085, .12))), (-.3, -.3, -.3), (.3, .3, .4), .02)
    p = Piece('or', V, F, lambda P: melange(np.ones(len(P)) * .97), 8500, .075, lambda P: np.c_[P[:, 0] * 2, np.full(len(P), .5), P[:, 2] * 2 + .2], e); OR.append((e, c))
# truffe, bouche
def bosse(nom, r, mat, parent, loc, rot=(0, 0, 0), extra=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=(96 if nom == 'truffe' else 40), ring_count=(64 if nom == 'truffe' else 24), radius=1); o = bpy.context.object; o.name = nom; V = np.array([v.co for v in o.data.vertices])
    if extra is not None: V = extra(V)
    V = V * np.array(r); o.data.vertices.foreach_set('co', V.ravel()); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.materials.append(mat); o.parent = parent; o.location = loc; o.rotation_euler = rot; return o
def f_truffe(V): V = V.copy(); V[:, 0] *= 1 + .28 * V[:, 2]; V[:, 2] += .12 * np.abs(V[:, 0]) * (V[:, 2] > 0); V[:, 2] -= .12 * np.exp(-(V[:, 0] / .18) ** 2) * (V[:, 2] < 0); n_ = np.exp(-(((np.abs(V[:, 0]) - .50) / .17) ** 2 + ((V[:, 2] + .22 - .25 * (np.abs(V[:, 0]) - .5)) / .15) ** 2)) * (V[:, 1] < 0); V[:, 1] += .62 * n_; return V
truffe = bosse('truffe', (.098, .064, .064), M_TRUFFE, tete, TRUF, extra=f_truffe)
machoire = vide('machoire', tete); machoire.location = (0, -.22, -.17)
Vj, Fj = sculpte(lambda P: np.maximum(smin(ell(P, (0, -.285, -.095), (.200, .215, .105)), ell(P, (0, -.02, -.12), (.24, .24, .13)), .07), P[..., 2] + .050 - .9 * P[..., 0] ** 2), (-.35, -.5, -.35), (.35, .3, .1), .018)
def t_mach(P): k = lisse(-.092, -.066, P[:, 2] - .9 * P[:, 0] ** 2)[:, None]; return melange(np.zeros(len(P))) * (1 - k) + np.array([.20, .045, .045]) * k
MACH = Piece('mach', Vj, Fj, t_mach, 15000, .04, (0, .6, -.5), machoire, chauve=lambda P: P[:, 2] > -.064 + .9 * P[:, 0] ** 2)
gueule = bosse('gueule', (.175, .19, .085), M_BOUCHE, tete, (0, -.51, -.25)); langue = bosse('langue', (.095, .15, .028), M_LANGUE, machoire, (0, -.29, -.045))
def tube(nom, pts, r, mat, parent):
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(nom, cu); col.objects.link(o); o.parent = parent; cu.materials.append(mat); return o
LEVRES = tube('philtrum', [(0, -.812, -.145), (0, -.812, -.185), (0, -.802, -.222)], .0085, M_LEVRE, tete), tube('sourire', [(-.225, -.60, -.185), (-.180, -.69, -.215), (-.10, -.775, -.238), (0, -.802, -.222), (.10, -.775, -.238), (.180, -.69, -.215), (.225, -.60, -.185)], .0072, M_LEVRE, tete)
# moustaches
rv = np.random.default_rng(9)
for c in (-1, 1):
    for k in range(8): a0 = np.array([c * (.10 + .10 * rv.random()), -.73 + .05 * rv.random(), -.13 - .08 * rv.random()]); d0 = np.array([c * (.9 + .3 * rv.random()), -.30 + .3 * rv.random(), -.35 + .6 * rv.random()]); l0 = .16 + .17 * rv.random(); o_ = tube('vib', [a0, a0 + d0 * l0 * .5, a0 + d0 * l0 + np.array([0, .03, -.05])], .0008, M_VIB, tete)
def griffe(parent=None):
    n1, n2 = 10, 9; V = [];
    for i in range(n2): t_ = i / (n2 - 1); rr = .021 * (1 - t_) ** .75 + .0015; an = t_ * 1.05; cy_, cz_ = -.080 * math.sin(an), .080 * (math.cos(an) - 1); V += [(rr * .72 * math.cos(b_), cy_ + rr * math.sin(b_) * math.sin(an) , cz_ + rr * math.sin(b_) * math.cos(an)) for b_ in np.linspace(0, 2 * np.pi, n1, endpoint=False)]
    F = [(i * n1 + j, i * n1 + (j + 1) % n1, (i + 1) * n1 + (j + 1) % n1, (i + 1) * n1 + j) for i in range(n2 - 1) for j in range(n1)]; return maille('griffe', np.array(V), F, M_GRIFFE, parent)   # pointe vers -Y, courbée vers le bas
# yeux
def m_oeil():
    m = matiere('oeil', rug=.12, Coat_Weight=.55, Coat_Roughness=.02, Specular_IOR_Level=.3); n = m.node_tree; tc = n.nodes.new('ShaderNodeTexCoord'); no = n.nodes.new('ShaderNodeVectorMath'); no.operation = 'NORMALIZE'; sx = n.nodes.new('ShaderNodeSeparateXYZ'); ac = n.nodes.new('ShaderNodeMath'); ac.operation = 'ARCCOSINE'; mu = n.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = -1; r = n.nodes.new('ShaderNodeValToRGB')
    n.links.new(tc.outputs['Object'], no.inputs[0]); n.links.new(no.outputs[0], sx.inputs[0]); n.links.new(sx.outputs['Y'], mu.inputs[0]); n.links.new(mu.outputs[0], ac.inputs[0]); n.links.new(ac.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    E = r.color_ramp.elements; P = [(0, (.002, .002, .003)), (.42, (.002, .002, .003)), (.45, (.018, .007, .003)), (.68, (.060, .021, .007)), (.88, (.026, .009, .004)), (.94, (.006, .003, .002)), (.985, (.45, .40, .36)), (1, (.62, .56, .50))]
    E[0].position, E[0].color = P[0][0], (*P[0][1], 1); E[1].position, E[1].color = P[-1][0], (*P[-1][1], 1)
    for p, c in P[1:-1]: e = E.new(p); e.color = (*c, 1)
    return m
M_OEIL = m_oeil(); YEUX = []
def calotte(rad, n1=40, n2=16, ang=math.pi / 2):
    V = []; F = []
    for i in range(n2 + 1):
        for j in range(n1): a, b = ang * i / n2, 2 * math.pi * j / n1; V.append((rad * math.sin(a) * math.cos(b), rad * math.sin(a) * math.sin(b), rad * math.cos(a)))
    for i in range(n2):
        for j in range(n1): a, b = i * n1 + j, i * n1 + (j + 1) % n1; F.append((a, a + n1, b + n1, b))
    return np.array(V), F
for c in (-1, 1):
    e = vide('orbite', tete); e.location = (c * YE[0], YE[1], YE[2]); e.rotation_euler = (0, 0, c * .20); g = bosse('globe', (RE,) * 3, M_OEIL, e, (0, 0, 0))
    LV = []
    for k in (1, -1):
        V, F = calotte(RE * 1.055); o = maille('paup', V, F, M_PAUP, e); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .012; LV.append(o)
        T3 = np.array([t for a_, b_, c_, d_ in F for t in ((a_, b_, c_), (a_, c_, d_))]); T3 = T3[np.linalg.norm(np.cross(V[T3[:, 1]] - V[T3[:, 0]], V[T3[:, 2]] - V[T3[:, 0]]), axis=1) > 1e-9]
        Piece('paup_f', V, T3, lambda P: np.tile(np.array([.050, .044, .052]), (len(P), 1)), 5200, .026, lambda P: np.c_[P[:, 0], np.full(len(P), .3), P[:, 2] * 0 - .6], o, chauve=lambda P: P[:, 2] < .012)
    YEUX.append((e, g, LV, c))

# ------------------------------------------------------------ CORPS
AVANT_ASSIS = set(o.name for o in bpy.data.objects); _D = DENS; DENS = .002 if MARCHE else DENS
corps = vide('corps', racine)
Vc, Fc = sculpte(lambda P: smin(smin(ell(P, (0, .06, .62), (.86, .80, .68)), ell(P, (0, .05, 1.22), (.66, .56, .54)), .3), ell(P, (0, -.10, .72), (.66, .66, .52)), .2), (-1, -1, -.1), (1, 1, 1.9), .042)
def t_corps(P): z = P[:, 2] + bruit(P, 6) * .035 + .10 * np.abs(P[:, 0]) - .05 * (P[:, 1] < 0); return melange(lisse(1.13, 1.19, z))
CORPS = Piece('corps_m', Vc, Fc, t_corps, 62000, .135, lambda P: np.c_[P[:, 0] * .5, P[:, 1] * .3, np.full(len(P), -1.)], corps)
# membres : tubes le long d'une courbe, recalculés à chaque image
NU, NV = 34, 30
def f_membre():
    F = []
    for i in range(NU - 1):
        for j in range(NV): a, b = i * NV + j, i * NV + (j + 1) % NV; F += [(a, b, b + NV), (a, b + NV, a + NV)]
    return np.array(F)
FM = f_membre(); U = np.linspace(0, 1, NU)
def membre(p0, p1, p2, ray, ecr=(1, 1)):
    p0, p1, p2 = map(lambda x: np.array(x, float), (p0, p1, p2)); u = U[:, None]; pc = 2 * p1 - (p0 + p2) / 2; C = (1 - u) ** 2 * p0 + 2 * u * (1 - u) * pc + u * u * p2; T = np.gradient(C, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True); up = np.array([0, .3, 1.]); A = np.cross(T, up); A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(A, T); r = np.interp(U, *ray)
    b0 = np.sqrt(np.clip(1 - (np.clip(.06 - U, 0, 1) / .06) ** 2, 0, 1)); b1 = np.sqrt(np.clip(1 - (np.clip(U - .86, 0, 1) / .14) ** 2, 0, 1)); r = np.maximum(r * b0 * b1, .004); a = np.linspace(0, 2 * np.pi, NV, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] * ecr[0] + B[:, None] * np.sin(a)[None, :, None] * ecr[1])).reshape(-1, 3)
RB = ([0, .25, .55, .78, .9, 1], [.23, .215, .175, .18, .20, .20]); RJ = ([0, .4, .7, .85, 1], [.36, .33, .27, .27, .25])
tout_noir = lambda P: melange(np.full(len(P), .97))
BRAS = [Piece('bras', membre((c * .52, -.05, 1.38), (c * .80, -.45, 1.08), (c * .3, -.85, 1.2), RB), FM, tout_noir, 17000, .07, lambda P, c=c: np.c_[P[:, 0] * 0 - c * .3, np.full(len(P), -.5), np.full(len(P), -.6)], racine) for c in (-1, 1)]
GRIFFES = [[griffe(racine) for _ in range(5)] for c in (-1, 1)]
JAMBES, PIEDS = [], []
for c in (-1, 1):
    JAMBES.append(Piece('jambe', membre((c * .40, -.15, .34), (c * .62, -.62, .33), (c * .70, -1.02, .27), RJ), FM, tout_noir, 16000, .07, (0, -.3, -.7), racine))
    pi = vide('pied', racine); pi.location = (c * .72, -1.06, .31); pi.rotation_euler = (-.22, c * .10, c * .16); PIEDS.append((pi, c))
    pads = [((0, -.135, -.055), .135, .105)] + [((x, -.13 - .0 * abs(x), .125 - 1.1 * x * x), .048, .05) for x in (-.155, -.055, .055, .155)]
    V, F = sculpte(lambda P: ell(P, (0, 0, .02), (.245, .15, .275)), (-.35, -.3, -.4), (.35, .3, .4), .025)
    sous = lambda P: np.any([((P[:, 0] - p[0]) / a) ** 2 + ((P[:, 2] - p[2]) / b) ** 2 < 1.0 for p, a, b in pads], axis=0) & (P[:, 1] < -.03)
    Piece('pied_m', V, F, tout_noir, 13000, .05, lambda P: np.c_[P[:, 0] * 2, np.full(len(P), .3), P[:, 2] * 2], pi, chauve=sous)
    for x in (-.155, -.055, .055, .155): g_ = griffe(pi); g_.location = (x, -.10, .275 - 1.5 * x * x); g_.rotation_euler = (-.75, 0, -x * 1.2)
    for p, a, b in pads: bosse('pad', (a, .05, b), M_COUSSIN, pi, (p[0], p[1] + .012, p[2]))

# ------------------------------------------------------------ BAMBOU tenu en main
def m_bambou(nom, c1, c2):
    m = matiere(nom, rug=.32, Coat_Weight=.3, Coat_Roughness=.25); n = m.node_tree; o = n.nodes.new('ShaderNodeTexCoord'); no = n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
    n.links.new(o.outputs['Object'], no.inputs[0]); n.links.new(no.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color']); return m
M_BAM = m_bambou('bam', (.16, .38, .035), (.36, .55, .08)); M_FEU = matiere('feuille', (.11, .33, .03), .4, Transmission_Weight=0., Subsurface_Weight=.0); M_COUPE = matiere('coupe', (.75, .74, .42), .6)
def tige(nom, h, r, pas, mat, parent=None, n=20):
    zs, rs = [], []; z = 0
    while z < h - 1e-6:
        L = min(pas, h - z)
        for a, b in ((0, 1.13), (.02, 1.16), (.045, 1.04), (.07, 1.), (.5, .975), (.95, 1.0), (.985, 1.06)): zs.append(z + a * L); rs.append(r * b)
        z += L
    zs.append(h); rs.append(r); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = np.concatenate([np.c_[R * np.cos(a), R * np.sin(a), np.full(n, Z)] for Z, R in zip(zs, rs)]); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(zs) - 1) for j in range(n)]
    k = (len(zs) - 1) * n; F += [tuple(range(k, k + n)), tuple(range(n - 1, -1, -1))]; o = maille(nom, V, F, mat, parent); o.data.materials.append(M_COUPE); o.data.polygons[len(F) - 2].material_index = 1; o.data.polygons[len(F) - 1].material_index = 1; return o
def m_feuille():
    n, V, F = 9, [], []
    for i in range(n): t = i / (n - 1); w = .085 * math.sin(math.pi * min(1, t * .93 + .07)) ** .8 * (1 - t * .35); V += [(-w, t, -.12 * t * t + .02), (0, t, -.12 * t * t), (w, t, -.12 * t * t + .02)]
    for i in range(n - 1):
        for j in range(2): a = i * 3 + j; F.append((a, a + 1, a + 4, a + 3))
    m = bpy.data.meshes.new('feuille'); m.from_pydata(V, [], F); m.polygons.foreach_set('use_smooth', [True] * len(F)); m.materials.append(M_FEU); return m
MF = m_feuille()
def feuille(p, rot, s, parent=None): o = bpy.data.objects.new('f', MF); col.objects.link(o); o.parent = parent; o.location = p; o.rotation_euler = rot; o.scale = (s,) * 3; return o
baton = vide('baton', racine); stick = tige('stick', 1.35, .047, .32, M_BAM, baton)
for z, a, s in ((.30, 2.6, .34), (.33, -.6, .30), (.62, 1.2, .3), (.05, .5, .36), (.03, 3.3, .32), (.0, 1.9, .36), (.02, -1.0, .3)): feuille((0, 0, z), (-.5 if z > .2 else -1.0, 0, a), s, baton)

DENS = _D
if MARCHE:
    for o in bpy.data.objects:
        if o.name not in AVANT_ASSIS: o.hide_render = True
    AVANT_MARCHE = set(o.name for o in bpy.data.objects); quad = vide('quad', racine)
    def f_quad(P):
        Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
        d = smin(ell(P, (0, .12, 1.03), (.58, .92, .50)), ell(P, (0, -.58, 1.06), (.52, .46, .52)), .25); d = smin(d, ell(P, (0, .76, 1.0), (.57, .50, .52)), .25); d = smin(d, ell(P, (0, -1.02, 1.12), (.42, .42, .42)), .22)
        d = smin(d, ell(Q, (.34, -.60, .78), (.25, .27, .42)), .14); return smin(d, ell(Q, (.34, .80, .72), (.29, .33, .42)), .16)
    Vq, Fq = sculpte(f_quad, (-1, -1.7, .1), (1, 1.6, 1.8), .042)
    def t_quad(P):
        y = P[:, 1] + bruit(P, 5) * .05; e = lisse(-1.02, -.94, y) * lisse(-.26, -.36, y - .12 * (P[:, 2] - 1)); jb = lisse(.72, .60, P[:, 2] + bruit(P, 6) * .04) * np.maximum(lisse(-.25, -.35, y), lisse(.50, .62, y)); return melange(np.maximum(e, jb))
    QUAD = Piece('corps_m', Vq, Fq, t_quad, 80000, .125, lambda P: np.c_[P[:, 0] * .4, np.full(len(P), .75), -.55 - .3 * (P[:, 2] < .8)], quad)
    RAV = ([0, .3, .6, .85, 1], [.25, .22, .185, .185, .16]); RAR = ([0, .3, .6, .85, 1], [.29, .25, .19, .185, .16]); PATTES = []
    for nom_, x_, y_, z_, ph_ in (('ag', -.34, -.60, .80, .25), ('ad', .34, -.60, .80, .75), ('pg', -.35, .80, .74, 0), ('pd', .35, .80, .74, .5)):
        av_ = nom_[0] == 'a'; J = Piece('patte', membre((x_, y_, z_), (x_, y_ + (.07 if av_ else -.10), z_ * .5), (x_, y_ - .04, .10), RAV if av_ else RAR), FM, tout_noir, 12000, .075, (0, .35, -.7), quad)
        e_ = vide('pas', racine); V, F = sculpte(lambda P: np.maximum(smin(ell(P, (0, -.02, .085), (.175, .235, .115)), ell(P, (0, .06, .15), (.15, .16, .13)), .06), -P[..., 2]), (-.3, -.4, -.05), (.3, .4, .4), .022)
        Piece('pied_m', V, F, tout_noir, 8000, .055, (0, -.4, -.4), e_)
        for j_ in range(5): g_ = griffe(e_); x2 = (j_ - 2) * .062; g_.location = (x2, -.225 + 2.6 * x2 * x2, .075); g_.rotation_euler = (.1, 0, x2 * 1.5)
        PATTES.append((J, e_, x_, y_, z_, ph_, av_))
    V, F = sculpte(lambda P: ell(P, (0, 0, 0), (.10, .09, .13)), (-.2, -.2, -.2), (.2, .2, .2), .02); queue = vide('queue', quad); queue.location = (0, 1.27, .98); Piece('queue', V, F, lambda P: melange(np.zeros(len(P))), 3500, .09, (0, .3, -1), queue)
    VITESSE, CYCLE, APPUI = .80, 1.22, .66; CAP = math.radians(62); DIRM = np.array([math.sin(CAP), -math.cos(CAP), 0.]); DEP = np.array([-2.15, .95, 0.]); LONG_PAS = VITESSE * CYCLE
def monde(p, q0):  # repère de l'animal -> monde
    c_, s_ = math.cos(CAP), math.sin(CAP); return np.array([p[0] * c_ - p[1] * s_, p[0] * s_ + p[1] * c_, p[2]]) + q0
# ------------------------------------------------------------ DÉCOR
SENTIER = (np.array([-2.6, 1.2]), np.array([2.4, -1.5]))
def libre(x, y, marge):   # laisse passer l'animal
    if not MARCHE: return True
    a_, b_ = SENTIER; p_ = np.array([x, y]); k_ = np.clip(np.dot(p_ - a_, b_ - a_) / np.dot(b_ - a_, b_ - a_), 0, 1); return np.linalg.norm(p_ - a_ - k_ * (b_ - a_)) > marge
def brume(mat, d0, d1, coul, fmax=.85):
    n = mat.node_tree; cd = n.nodes.new('ShaderNodeCameraData'); mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[4].default_value = d0, d1, fmax; em = n.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*coul, 1); mx = n.nodes.new('ShaderNodeMixShader'); out = n.nodes['Material Output']; s = n.nodes['Principled BSDF'].outputs[0]
    n.links.new(cd.outputs['View Distance'], mr.inputs[0]); n.links.new(mr.outputs[0], mx.inputs[0]); n.links.new(s, mx.inputs[1]); n.links.new(em.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], out.inputs[0])
BR = (.27, .35, .23); BRUMES = []
_br = brume
def brume(mat, *_): _br(mat, 0, 1, BR, .88); BRUMES.append([n for n in mat.node_tree.nodes if n.type == 'MAP_RANGE'][0])
D = np.random.default_rng(11)
M_BD = [m_bambou(f'bd{i}', a, b) for i, (a, b) in enumerate((((.035, .085, .016), (.10, .17, .035)), ((.075, .13, .022), (.17, .21, .055)), ((.10, .10, .035), (.21, .19, .075)), ((.022, .055, .014), (.06, .11, .028))))]
M_FV = [matiere(f'fv{i}', c, .42) for i, c in enumerate(((.045, .13, .018), (.085, .19, .025), (.025, .080, .014), (.14, .20, .035)))]; M_FM = [matiere(f'fm{i}', c, .75) for i, c in enumerate(((.20, .125, .055), (.29, .20, .095), (.11, .065, .03), (.17, .15, .06)))]
for m in M_BD + M_FV + M_FM: brume(m)
for m in M_BD: m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .5; m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0
def feuilles(mats):
    L = []
    for m in mats: k = MF.copy(); k.materials.clear(); k.materials.append(m); L.append(k)
    return L
MFV, MFM = feuilles(M_FV), feuilles(M_FM)
def inst(me, p, rot, sc3): o = bpy.data.objects.new('i', me); col.objects.link(o); o.location = p; o.rotation_euler = rot; o.scale = sc3 if hasattr(sc3, '__len__') else (sc3,) * 3; return o
relief = lambda x, y: .07 * np.sin(x * .9 + y * .7) + .05 * np.sin(y * 1.9 - x * 1.1) + .025 * np.sin(x * 4.1 + 1) * np.sin(y * 3.7) - .07 + .10 * np.clip(y - 2, 0, 9)
proto = [tige(f'p{i}', 9, .085, .72, M_BD[i], n=14) for i in range(4)]
for p in proto: p.location = (0, 60, 0)
def tiges(n, y0, y1, larg, vide_c, feu=11):
    for i in range(n):
        y = y0 + (y1 - y0) * D.random() ** .9; x = (D.random() - .5) * (larg + max(0, y) * 1.3)
        if y < 5 and abs(x) < vide_c: x += vide_c * 1.2 * np.sign(x + 1e-6)
        s_ = .45 + D.random() ** 2 * .95; o = inst(proto[D.integers(4)].data, (x, y, relief(x, y) - .15), (D.normal() * .07, D.normal() * .09, D.random() * 6), (s_, s_, 1))
        for k in range(feu):
            z = .9 + D.random() ** .8 * 5; a = D.random() * 6.28; inst(MFV[D.integers(4)], (x + math.cos(a) * .1, y + math.sin(a) * .1, z), (-.3 - D.random() * .9, D.normal() * .4, a - 1.57), .30 + D.random() * .42)
tiges(120, 1.6, 15, 7, 1.5); tiges(80, 6, 16, 12, 0, 6)
def buisson(x, y, n, R, h, t=.34):
    for k in range(n):
        a = D.random() * 6.28; q = D.random() ** .6 * R; z = relief(x, y) + h * D.random() ** 1.1; inst(MFV[D.integers(3)], (x + q * math.cos(a), y + q * math.sin(a), z), (-.1 - D.random() * .9, D.normal() * .5, a - 1.57 + D.normal() * .5), t * (.6 + D.random() * .8))
for x, y, n, R, h in ((-1.75, .7, 90, .55, .9), (1.8, 1.1, 110, .7, 1.1), (-2.9, 2.2, 130, .8, 1.3), (3.1, 2.4, 130, .9, 1.4), (.6, 2.6, 120, .9, 1.0), (-1.2, 3.2, 120, .9, 1.2), (-4.6, 1.5, 120, .9, 1.4), (4.9, .8, 120, .9, 1.2), (2.6, -.9, 60, .45, .45), (-2.5, -1.0, 60, .45, .5), (1.4, 4.6, 120, 1.1, 1.5), (-3.6, 5.2, 120, 1.2, 1.6), (5.4, 4.8, 120, 1.2, 1.6), (-6.4, 4.0, 120, 1.2, 1.6)):
    if libre(x, y, 1.25): buisson(x, y, n, R, h)
GN = 160; GX = np.linspace(-11, 11, GN); GY = np.linspace(-9, 18, GN); X, Y = np.meshgrid(GX, GY, indexing='ij')
Vs = np.c_[X.ravel(), Y.ravel(), relief(X, Y).ravel()]; Fs = [(i * GN + j, (i + 1) * GN + j, (i + 1) * GN + j + 1, i * GN + j + 1) for i in range(GN - 1) for j in range(GN - 1)]
M_SOL = m_bambou('sol', (.030, .022, .011), (.045, .060, .016)); M_SOL.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .95; M_SOL.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; brume(M_SOL); maille('sol', Vs, Fs, M_SOL)
for i in range(7500):   # litière de feuilles mortes
    y = -6 + 15 * D.random() ** 1.25; x = (D.random() - .5) * (8 + max(0, y)); inst(MFM[D.integers(4)] if D.random() < .93 else MFV[3], (x, y, relief(x, y) + .012 + .03 * D.random()), (D.normal() * .28, D.normal() * .35, D.random() * 6.28), (.16 + D.random() * .16, .16 + D.random() * .2, .2))
M_ROC = m_bambou('roc', (.045, .07, .018), (.13, .125, .105)); M_ROC.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .9; M_ROC.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; brume(M_ROC)
for x, y, a_, h in ((-1.95, -.55, .42, .30), (-2.35, -.2, .28, .22), (2.25, .35, .55, .42), (3.5, -1.4, .4, .25), (-4.2, .1, .6, .5), (.9, -2.6, .34, .22), (-1.6, -2.2, .4, .26)):
    if libre(x, y, 1.05): bosse('roc', (a_, a_ * .8, h), M_ROC, None, (x, y, relief(x, y) + h * .25), extra=lambda V, g=x: V * (1 + .16 * bruit(V, 2.2, g) + .06 * bruit(V, 6, g))[:, None])
M_HER = matiere_attr('herbe', .6, Specular_IOR_Level=.3); brume(M_HER)
n = 46000; y = -5 + 14 * D.random(n) ** 1.3; x = (D.random(n) - .5) * (8 + np.clip(y, 0, 9)); touffe = bruit(np.c_[x, y, x * 0], 1.0, 3); g = touffe + D.normal(size=n) * .12 > .05; x, y = x[g], y[g]; n = len(x); L = (.10 + .24 * D.random(n) ** 1.6); a = D.random(n) * 6.28; b = L * (.4 + .8 * D.random(n)); t = np.linspace(0, 1, 4)
dans = (np.hypot(x / .95, (y + .1) / .95) < .9) | (np.hypot((np.abs(x) - .72) / .3, (y + 1.0) / .3) < .8); L[dans] = .01 if not MARCHE else L[dans]
q = np.stack([x[:, None] + np.cos(a)[:, None] * b[:, None] * t ** 2, y[:, None] + np.sin(a)[:, None] * b[:, None] * t ** 2, relief(x, y)[:, None] + L[:, None] * t], -1)
h = bpy.data.hair_curves.new('herbe'); h.add_curves([4] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.0075 * (1 - .9 * t ** 1.5), n).astype(np.float32)); k = D.random((n, 1)) ** 1.5; ch = np.array([.030, .085, .012]) * (1 - k) + np.array([.15, .17, .045]) * k
at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[ch, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_HER); o = bpy.data.objects.new('herbe', h); col.objects.link(o)

# ------------------------------------------------------------ LUMIÈRE, CAMÉRA
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; bg = N.nodes['Background'] if 'Background' in N.nodes else N.nodes.new('ShaderNodeBackground')
tc = N.nodes.new('ShaderNodeTexCoord'); sx = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = (.10, .13, .07, 1); r.color_ramp.elements[1].position = .55; r.color_ramp.elements[1].color = (.86, .95, .92, 1)
N.links.new(tc.outputs['Generated'], sx.inputs[0]); N.links.new(sx.outputs['Z'], r.inputs[0]); N.links.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .85
if not any(l.to_node.type == 'OUTPUT_WORLD' for l in N.links): N.links.new(bg.outputs[0], (N.nodes.get('World Output') or N.nodes.new('ShaderNodeOutputWorld')).inputs[0])
def lampe(p, cible, taille, W, coul):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'DISK'; l.size = taille; l.energy = W; l.color = coul; o = bpy.data.objects.new('l', l); col.objects.link(o); o.location = p; o.rotation_euler = (Vector(cible) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
lampe((-3.6, -3.4, 6.5), (0, 0, 1.2), 3.6, 420, (1, .97, .90)); lampe((3.0, 3.4, 6.0), (0, 0, 1.6), 1.1, 900, (1, .90, .70)); lampe((-3.4, 2.8, 4.6), (0, 0, 1.6), 1.4, 260, (.90, .97, .92))
cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); col.objects.link(co); sc.camera = co; PL = dict(marche=dict(p=(.35, -11.2, 1.15), c=(-.05, 0, 1.12), f=50, d=.085, fl=(0, -.5, 1.0)), large=dict(p=(3.9, -11.5, 1.35), c=(-1.0, .4, 1.55), f=46, d=.075, fl=(0, -.4, 1.4)), moyen=dict(p=(-2.9, -9.2, 1.15), c=(.22, -.3, 1.50), f=80, d=.10, fl=(-.1, -.75, 1.8)), gros=dict(p=(1.3, -9.6, 1.75), c=(.14, -.4, 1.90), f=150, d=.105, fl=(.05, -.75, 1.95)))[PLAN]
cam.lens = PL['f']; cam.dof.use_dof = True; cam.dof.aperture_fstop = PL['f'] / 1000 / PL['d']; co.location = PL['p']; co.rotation_euler = (Vector(PL['c']) - Vector(PL['p'])).to_track_quat('-Z', 'Y').to_euler(); DP = (Vector(PL['fl']) - Vector(PL['p'])).length; cam.dof.focus_distance = DP
for n_ in BRUMES: n_.inputs[1].default_value, n_.inputs[2].default_value = DP + 1.2, DP + 17
# feuillage flou au premier plan : l'équipe filme cachée derrière
bpy.context.view_layer.update(); MC = co.matrix_world.copy(); rq = np.random.default_rng(dict(marche=5, large=4, moyen=8, gros=21)[PLAN])
def devant(u, v, dist, n, R, t):   # u, v dans l'image (-1..1)
    w = 18 / PL['f'] * dist; c0 = MC @ Vector((u * w, v * w * 9 / 16, -dist))
    for k in range(n): o = inst(MFV[rq.integers(4)], c0 + Vector(rq.normal(size=3) * R * w), rq.random(3) * 6.28, t * w * (.7 + .6 * rq.random())); o.visible_shadow = False
for a_ in dict(marche=((-.95, -1.02, 2.4, 20, .2, .8), (1.0, -.98, 3.0, 22, .2, .7), (-.98, .92, 3.0, 10, .15, .7)), large=((-1.0, -.75, 3.2, 26, .22, .75), (.95, -.95, 2.6, 22, .22, .8), (.98, .85, 3.0, 12, .16, .7)), moyen=((1.02, -.8, 3.0, 20, .17, .75), (-1.05, .8, 2.6, 9, .13, .7)), gros=((-1.12, -.95, 3.2, 12, .13, .75), (1.1, .7, 2.8, 7, .1, .7)))[PLAN]: devant(*a_)

# ------------------------------------------------------------ JEU (tout dépend du temps t en secondes)
def E(t, *cles):   # interpolation douce entre (temps, valeur)
    for (a, x), (b, y) in zip(cles, cles[1:]):
        if t < a: return x
        if t < b: k = (t - a) / (b - a); k = k * k * (3 - 2 * k); return x + (y - x) * k
    return cles[-1][1]
V3 = lambda *a: np.array(a, float)
def pose(tv):
    t = tv if tv < 2.3 else 2.3 + (tv - 2.3) * 1.75 / 3.05 if tv < 5.35 else tv - 1.3
    if PLAN == 'large': t = 2.40 + tv * .37   # la mastication s'étire pour laisser parler le narrateur
    leve = E(t, (.5, 0), (.62, -.10), (1.15, 1.06), (1.3, 1), (1.75, 1), (2.25, 0)); ouvre = E(t, (.8, 0), (1.15, 1), (1.32, 1), (1.42, .12), (1.6, .05), (1.75, 0), (4.95, 0), (5.3, .52), (6.6, .46)); mord = 1 if t >= 1.42 else 0; choc = math.exp(-max(0, t - 1.42) * 9) * math.sin(max(0, t - 1.42) * 34) if t > 1.42 else 0
    mk = E(t, (1.7, 0), (1.95, 1), (4.1, 1), (4.25, 0), (5.0, 0), (6.4, 0)); ph = 2 * math.pi * 1.9 * tv; mach = mk * (.5 - .5 * math.cos(ph)); lat = mk * math.sin(ph / 1) * .5
    surprise = E(t, (4.15, 0), (4.3, 1), (4.75, .8), (5.1, 0)); joie = E(t, (2.3, 0), (2.7, .75), (3.7, .75), (4.1, 0), (4.95, 0), (5.25, 1)); resp = math.sin(t * 2.1)
    clig = max([max(0, 1 - abs(t - b) / .11) for b in (.35, 1.45, 3.15, 4.62, 4.84)]); ferme = max(clig, joie * .17 + .05 * mach * joie)
    rx = E(t, (0, .10), (.6, .14), (1.2, -.10), (1.45, -.02), (1.6, .10), (2.4, .02), (4.1, .03), (4.3, -.06), (5.2, .02)) + choc * .05 + mk * .012 * math.sin(ph); ry = E(t, (0, .05), (1.2, 0), (2.3, -.06), (3.2, .09), (4.1, .05), (4.3, 0), (4.9, 0), (5.35, -.17)); rz = E(t, (0, .22), (.7, .20), (1.2, .06), (2.4, .24), (3.3, -.10), (4.12, -.16), (4.32, .0), (5.3, .03))
    tete.location = (0, -.14, 1.96 + .012 * resp + .02 * surprise + choc * .012); tete.rotation_euler = (rx, ry, rz)
    # visage : joues, museau, sourcils
    V = Vt.copy(); s = np.sign(V[:, 0]); Q = np.abs(V[:, 0]); g = np.exp(-(((Q - .40) / .17) ** 2 + ((V[:, 1] + .33) / .2) ** 2 + ((V[:, 2] + .20) / .15) ** 2)); plein = mk * (.6 + .4 * math.sin(ph)); cote = np.where(V[:, 0] < 0, plein, mk * .55 * (1 - .5 * math.sin(ph)))
    V[:, 0] += s * g * (.075 * cote + .03 * joie); V[:, 2] += g * .055 * joie; V[:, 1] -= g * .03 * cote; mu = np.exp(-((V[:, 0] / .24) ** 2 + ((V[:, 1] + .62) / .2) ** 2 + ((V[:, 2] + .17) / .16) ** 2)); V[:, 0] += mu * .022 * lat; V[:, 2] += mu * (.018 * ouvre + .010 * mach)
    b = np.exp(-(((Q - .22) / .16) ** 2 + ((V[:, 2] - .27) / .1) ** 2)) * (V[:, 1] < -.2); V[:, 2] += b * (.05 * surprise + .02 * joie); TETE.pose(V)
    truffe.location = (TRUF[0] + .02 * lat, TRUF[1], TRUF[2] + .018 * ouvre + .010 * mach)
    machoire.rotation_euler = (.05 + ouvre * .50 + mach * .15, 0, lat * .06); machoire.location = (lat * .025, -.22, -.17 - .012 * mach); gueule.scale = (1, 1, .45 + ouvre * .9)
    for o, c in OR: k = E(t, (4.2, 0), (4.3, 1), (4.42, -.3), (4.55, .5), (4.7, 0)); o.rotation_euler = (.12 * k - .1 * choc, c * (.38 + .10 * k + .05 * joie), c * .15)
    lx = E(t, (0, .22), (.3, .22), (.45, -.05), (1.2, .0), (2.2, .05), (2.35, .30), (3.0, .28), (3.2, -.25), (3.95, -.22), (4.12, -.1), (4.22, 0)); lz = E(t, (0, -.20), (.5, -.22), (1.1, -.28), (1.6, -.15), (2.3, .06), (3.9, .05), (4.2, .02))
    for e, gl, (h, l), c in YEUX:
        gl.rotation_euler = (lz, 0, lx - c * .16 - rz * .35 * (t > 4)); h.rotation_euler = (-.86 + 1.28 * ferme - .14 * surprise, c * -.06, 0); l.rotation_euler = (math.pi + .72 - .42 * clig - .50 * joie * (1 - clig * .5) + .05 * surprise, 0, 0)
    # corps qui respire
    V = Vc.copy(); g = np.exp(-(((V[:, 2] - .75) / .4) ** 2)); V[:, :2] *= 1 + (.012 * resp * g)[:, None]; corps.rotation_euler = (.01 * resp + choc * .01, ry * .12, rz * .10); CORPS.pose(V)
    # bras + bambou : la main droite porte à la bouche
    tr = mk * .018 * math.sin(ph); hd = V3(-.37, -.93, 1.02 + tr) * (1 - leve) + V3(-.30, -1.02, 1.42) * leve; hg = V3(.36, -.86, .74 + tr) * (1 - leve) + V3(.38, -.98, 1.16) * leve
    ax = V3(-.66, -.10, .72) * (1 - leve) + V3(-.52, -.02, .30) * leve; ax = hd - hg if True else ax
    # bout supérieur du bambou vers la bouche
    bouche = V3(.0, -.82, 1.665); dirb = (V3(-.62, -.16, .80) * (1 - leve) + (V3(-.02, .10, 0) + V3(-.55, .16, .62)) * leve); dirb /= np.linalg.norm(dirb)
    if leve > 0: pass
    haut_repos = V3(-.62, -1.05, 1.55 + tr); haut = haut_repos * (1 - leve) + bouche * leve; bas = V3(.62, -.98, .52 + tr) * (1 - leve) + V3(-.52, -1.42, .72) * leve; d = haut - bas; d /= np.linalg.norm(d); Lg = 1.35 * (1 if not mord else .84)
    stick.scale = (1, 1, 1 if not mord else .84); o = haut - d * 1.35 if not mord else haut - d * 1.35
    baton.matrix_basis = Matrix.Translation(Vector(o)) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(.6, 4, 'Z')
    m1 = o + d * .92; m2 = o + d * .50
    for i, (c, m) in enumerate(((-1, m1), (1, m2))):
        ep = V3(c * .50, -.06, 1.40 + .01 * resp); mil = (ep + m) / 2 + V3(c * .30, .10, -.20); f = m - ep; f /= np.linalg.norm(f); fin_ = m + f * .07 + V3(0, -.015, 0); BRAS[i].pose(membre(ep, mil, fin_, RB)); av = fin_ - mil; av /= np.linalg.norm(av); cote_ = np.cross(av, V3(0, -.35, 1)); cote_ /= np.linalg.norm(cote_); dess = np.cross(cote_, av); dess *= np.sign(dess[1]) * -1 if abs(dess[1]) > .2 else 1
        for j_, g_ in enumerate(GRIFFES[i]):
            e_ = (j_ - 2) * .062; p_ = fin_ + av * (.035 - 3.2 * e_ * e_) + cote_ * e_ + dess * .115; R_ = Matrix((Vector(cote_), Vector(-(av * .55 - dess * .55)).normalized(), Vector(dess))).transposed(); R_ = (Vector(av * .75 - dess * .35)).to_track_quat('-Y', 'Z').to_matrix(); g_.matrix_basis = Matrix.Translation(Vector(p_)) @ R_.to_4x4()
    for o2, c in PIEDS: o2.rotation_euler = (-.22 + .05 * math.sin(t * 2.4 + c), c * .10, c * (.16 + .16 * E(t, (2.2, 0), (2.6, 1), (4.1, 1), (4.25, 0), (5.2, 0), (5.5, 1)) * math.sin(t * 5.2 + (c > 0) * .6)))
    miettes(t)
def pose_marche(t):
    q0 = DEP + DIRM * VITESSE * t; ph = t / CYCLE; w = 2 * math.pi * ph; sol = float(relief(q0[0], q0[1])); q0 = q0 + np.array([0, 0, sol + .10])
    regarde = E(t, (1.5, 0), (2.0, 1), (3.3, 1), (3.8, 0)); clig = max(max(0, 1 - abs(t - b) / .11) for b in (.7, 2.15, 3.45))
    haut = .022 * math.sin(2 * w + .6); roul = .055 * math.sin(w + .4); lacet = .045 * math.sin(w - .5)
    racine.location = (0, 0, 0); quad.location = q0 + np.array([0, 0, haut]); quad.rotation_euler = (.018 * math.sin(2 * w), roul, CAP + lacet)
    V = Vq.copy(); s_ = np.sin(w - V[:, 1] * 1.1); V[:, 0] += .045 * s_ * lisse(-1.2, 1.0, V[:, 1]); mou = lisse(1.05, .5, V[:, 2]) * np.exp(-((V[:, 1] - .15) / .6) ** 2); V[:, 2] += mou * .035 * math.sin(2 * w - .9); V[:, 0] += mou * .035 * math.sin(w - 1.2)
    for c, f_ in ((-1, .25), (1, .75)):   # l'omoplate roule sous la peau
        u_ = math.sin(2 * math.pi * (ph + f_)); g = np.exp(-(((V[:, 0] - c * .34) / .2) ** 2 + ((V[:, 1] + .58) / .26) ** 2 + ((V[:, 2] - 1.38) / .25) ** 2)); V[:, 2] += g * .05 * u_; V[:, 1] -= g * .05 * u_
    QUAD.pose(V); queue.rotation_euler = (.1, .22 * math.sin(w - 1), 0)
    cq, sq = math.cos(-CAP - lacet), math.sin(-CAP - lacet)
    for J, e_, x, y, z, f, av in PATTES:
        k = (ph + f) % 1; n_ = math.floor(ph + f); amp = LONG_PAS * APPUI
        # position posée au sol dans le monde : le pied ne glisse jamais pendant l'appui
        def pose_au_sol(nn): tp = (nn + APPUI / 2 - f) * CYCLE; return monde((x * .86, y - .05, 0), DEP + DIRM * VITESSE * tp)
        if k < APPUI: p = pose_au_sol(n_); lev = 0; bas = lisse(.80 * APPUI, APPUI, k) * .55
        else: u = (k - APPUI) / (1 - APPUI); m_ = u * u * (3 - 2 * u); p = pose_au_sol(n_) * (1 - m_) + pose_au_sol(n_ + 1) * m_; lev = math.sin(math.pi * u) ** .9 * (.17 if av else .13); bas = .55 * (1 - u) - .35 * math.sin(math.pi * u) * (1 - u) - .18 * u * (1 - u) * 4
        p = p + np.array([0, 0, float(relief(p[0], p[1])) + lev - .015 + .05 * bas]); e_.location = p; e_.rotation_euler = (bas, 0, CAP + (.16 if x < 0 else -.16) * (1 if av else .5))
        l = p - np.array(quad.location); lo = np.array([l[0] * cq - l[1] * sq, l[0] * sq + l[1] * cq, l[2]]) + np.array([0, .05, .13]); a = np.array([x, y, z]); fl = lev * 1.1; mil = (a + lo) / 2 + np.array([0, (.09 + fl) if av else -(.13 + fl), .02]); J.pose(membre(a, mil, lo, RAV if av else RAR))
    # tête basse qui se balance, puis se tourne vers la caméra
    cou = monde((.02 * math.sin(w), -1.36, 1.10 + .03 * math.sin(2 * w - .4)), q0 + np.array([0, 0, haut])); tete.location = cou; tete.scale = (.94,) * 3
    tete.rotation_euler = Euler((.16 + .035 * math.sin(2 * w - .8) - .10 * regarde, .05 * math.sin(w - .3), CAP * (1 - .72 * regarde) + .06 * math.sin(w)), 'XYZ')
    TETE.pose(Vt); machoire.rotation_euler = (.05 + .03 * math.sin(2 * w), 0, 0); gueule.scale = (1, 1, .45)
    for o, c in OR: o.rotation_euler = (.05 * math.sin(2 * w + c), c * (.38 + .04 * math.sin(2 * w)), c * .15)
    for e, gl, (h, l_), c in YEUX: gl.rotation_euler = (-.05, 0, .10 * regarde - c * .16); h.rotation_euler = (-.78 + 1.2 * clig, c * -.06, 0); l_.rotation_euler = (math.pi + .72 - .42 * clig, 0, 0)
MI = []; r2 = np.random.default_rng(5)
for i in range(16): o = bosse('miette', (.016 + .014 * r2.random(), .010, .022), M_COUPE if i % 2 else M_BAM, racine, (0, 0, -5)); MI.append((o, r2.normal(size=3) * V3(.55, .35, .5) + V3(0, -.55, .75), r2.normal(size=3) * 8))
def miettes(t):
    q = t - 1.42
    for o, v, r in MI:
        if q < 0: o.location = (0, 0, -5); continue
        p = V3(.02, -.86, 1.64) + v * q + V3(0, 0, -4.4) * q * q; o.location = p if p[2] > .05 else (p[0], p[1], -5); o.rotation_euler = r * q

# ------------------------------------------------------------ RENDU
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SPP if MODE != 'decor' else int(os.environ.get('SPPD', 48)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = float(os.environ.get('SEUIL', .08)); cy.adaptive_min_samples = 6; cy.use_denoising = True
try: cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.denoising_quality = 'BALANCED'
except Exception as e: print('denoise', e)
cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.transparent_max_bounces = 4; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
sc.render.use_persistent_data = True; sc.render.resolution_x, sc.render.resolution_y = LX, LY; sc.render.use_motion_blur = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('EXPO', .25))
try: sc.cycles_curves.shape = 'RIBBONS'; sc.cycles_curves.subdivisions = 2
except Exception as e: print(e)
sc.render.image_settings.file_format = 'PNG'
ZONE = dict(marche=None, large=(.41, .715, .14, .80), moyen=(.19, .77, 0, 1), gros=(.05, .85, 0, 1))[PLAN]
from bpy_extras.object_utils import world_to_camera_view
def zone_marche():   # rectangle de l'animal et de son ombre, dans l'image
    q = quad.matrix_world @ Vector((0, 0, 0)); P_ = [monde((x, y, z), np.array(q)) for x in (-.72, .72) for y in (-2.15, 1.5) for z in (-.12, 1.95)] + [monde((x + .3, y, -.05), np.array(q)) for x in (-.8, .8) for y in (-1.6, 1.6)]; C = [world_to_camera_view(sc, co, Vector(p)) for p in P_]
    return max(0, min(c.x for c in C) - .012), min(1, max(c.x for c in C) + .012), max(0, min(c.y for c in C) - .02), min(1, max(c.y for c in C) + .02)
if MODE == 'animal': r_ = sc.render; r_.use_border = r_.use_crop_to_border = True
def cadre(n):
    if MODE != 'animal': return
    z = ZONE or zone_marche(); z = (round(z[0] * LX) / LX, round(z[1] * LX) / LX, round(z[2] * LY) / LY, round(z[3] * LY) / LY); r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = z
    open(os.path.join(OUT, f'{n:04d}.txt'), 'w').write(' '.join(map(str, z)))
if MARCHE and MODE == 'decor':   # la forêt sans l'animal
    for o in bpy.data.objects:
        if o.name.split('.')[0] in ('corps_m', 'corps_m_poils', 'patte', 'patte_poils', 'pied_m', 'pied_m_poils', 'griffe', 'queue', 'queue_poils', 'vib') or any(p_ in (tete,) for p_ in (o.parent, o.parent and o.parent.parent, o.parent and o.parent.parent and o.parent.parent.parent)): o.hide_render = True
IM = []
for m in LISTE.split(','):
    a = m.split('-'); IM += range(int(a[0]), int(a[-1]) + 1, int(a[1]) if len(a) == 3 else 1)
for n in IM:
    f = os.path.join(OUT, f'{n:04d}.png')
    if os.path.exists(f) and 'REFAIRE' not in os.environ: continue
    t0 = time.time(); (pose_marche(n / FPS) if MARCHE else pose(n / FPS + dict(large=0, moyen=0, gros=2.2)[PLAN])); bpy.context.view_layer.update(); cadre(n); t1 = time.time(); sc.render.filepath = f; bpy.ops.render.render(write_still=True); print(f'IMAGE {n} pose {t1 - t0:.1f}s rendu {time.time() - t1:.1f}s', flush=True)
