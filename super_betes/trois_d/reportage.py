# Pascal façon reportage : [ECHELLE=1] python reportage.py sortie/ plan(large|moyen|gros) decor|animal|tout images
# Le décor de chaque plan est calculé une fois ; ensuite seule la zone de l'animal est recalculée (montage : montage_reportage.py)
import bpy, sys, math, os, time, numpy as np
from mathutils import Matrix, Vector, Euler
from skimage.measure import marching_cubes
OUT, PLAN, MODE, LISTE = sys.argv[1:5]; EC = float(os.environ.get('ECHELLE', 1)); LX, LY = int(1280 * EC), int(720 * EC); SPP = int(os.environ.get('SPP', 8)); DENS = float(os.environ.get('DENS', 1)); FPS = 24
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
M_PEAU = matiere_attr('peau', .8)
M_TRUFFE = matiere('truffe', (.018, .014, .016), .28, Coat_Weight=.6, Coat_Roughness=.12)
M_LEVRE = matiere('levre', (.02, .012, .014), .5)
M_BOUCHE = matiere('bouche', (.22, .03, .035), .4)
M_LANGUE = matiere('langue', (.75, .2, .22), .35, Subsurface_Weight=.3, Subsurface_Radius=(.05, .02, .02))
M_COUSSIN = matiere('coussin', (.23, .13, .14), .55, Subsurface_Weight=.2, Subsurface_Radius=(.05, .02, .02))
M_PAUP = matiere('paupiere', (.022, .02, .024), .6)
M_DENT = matiere('dent', (.9, .87, .78), .25)

# ------------------------------------------------------------ pièce à fourrure (maillage déformable + poils recalculés à chaque image)
NP = 5
class Piece:
    def __init__(s, nom, V, F, teinte, nb, long, sens, parent=None, chauve=None, couche=.75, ray=.0030):
        F = oriente(V - V.mean(0), F); s.V0, s.F = V, F; s.couche, s.sens, s.long = couche, sens, long
        cv = teinte(V); s.obj = maille(nom, V, F, M_PEAU, parent); at = s.obj.data.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[cv * .55, np.ones(len(V))].ravel().astype(np.float32))
        A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); n = int(nb * DENS)
        s.tri = rng.choice(len(F), n, p=A / A.sum()); u = rng.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); s.bar = np.c_[1 - u.sum(1), u]
        R = s.racines(V)[0]
        if chauve is not None: g = ~chauve(R); s.tri, s.bar, R = s.tri[g], s.bar[g], R[g]
        n = s.n = len(R); s.L = (long(R) if callable(long) else np.full(n, long)) * (.65 + .6 * rng.random(n)); s.J = rng.normal(size=(n, 3)) * .22
        # mèches : chaque poil penche avec ses voisins
        s.M = np.stack([bruit(R, 9, 1), bruit(R, 9, 5), bruit(R, 9, 9)], 1) * .38 + np.stack([bruit(R, 26, 2), bruit(R, 26, 4), bruit(R, 26, 7)], 1) * .22
        s.R0 = R; t = np.linspace(0, 1, NP); c = teinte(R + rng.normal(size=R.shape) * .012) * (.72 + .42 * rng.random((n, 1))); sale = np.clip(.30 + bruit(R, 3.1, 4) * .6 + (.35 if nom == 'corps_m' else 0) * lisse(.9, .2, R[:, 2]), 0, 1)[:, None]; c = c * (1 - sale * np.array([.07, .14, .26]))
        h = s.h = bpy.data.hair_curves.new(nom + '_poils'); h.add_curves([NP] * n); s.ho = bpy.data.objects.new(nom + '_poils', h); col.objects.link(s.ho); s.ho.parent = parent; h.materials.append(M_POIL)
        h.points.foreach_set('radius', np.tile(ray * (1 - .82 * t ** 1.4), n).astype(np.float32))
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
def sens_tete(P): d = P * np.array([1.0, .2, .8]) + np.array([0, .75, -.18]); d[:, 0] += np.sign(P[:, 0]) * .1; return d / np.linalg.norm(d, axis=1, keepdims=True)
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
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=1); o = bpy.context.object; o.name = nom; V = np.array([v.co for v in o.data.vertices])
    if extra is not None: V = extra(V)
    V = V * np.array(r); o.data.vertices.foreach_set('co', V.ravel()); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.materials.append(mat); o.parent = parent; o.location = loc; o.rotation_euler = rot; return o
def f_truffe(V): V = V.copy(); V[:, 0] *= 1 + .28 * V[:, 2]; V[:, 2] += .12 * np.abs(V[:, 0]) * (V[:, 2] > 0); V[:, 2] -= .12 * np.exp(-(V[:, 0] / .18) ** 2) * (V[:, 2] < 0); return V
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
LEVRES = tube('philtrum', [(0, -.812, -.145), (0, -.812, -.185), (0, -.802, -.222)], .0085, M_LEVRE, tete), tube('sourire', [(-.225, -.60, -.185), (-.180, -.69, -.215), (-.10, -.775, -.238), (0, -.802, -.222), (.10, -.775, -.238), (.180, -.69, -.215), (.225, -.60, -.185)], .0095, M_LEVRE, tete)
# yeux
def m_oeil():
    m = matiere('oeil', rug=.12, Coat_Weight=.55, Coat_Roughness=.02, Specular_IOR_Level=.3); n = m.node_tree; tc = n.nodes.new('ShaderNodeTexCoord'); no = n.nodes.new('ShaderNodeVectorMath'); no.operation = 'NORMALIZE'; sx = n.nodes.new('ShaderNodeSeparateXYZ'); ac = n.nodes.new('ShaderNodeMath'); ac.operation = 'ARCCOSINE'; mu = n.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = -1; r = n.nodes.new('ShaderNodeValToRGB')
    n.links.new(tc.outputs['Object'], no.inputs[0]); n.links.new(no.outputs[0], sx.inputs[0]); n.links.new(sx.outputs['Y'], mu.inputs[0]); n.links.new(mu.outputs[0], ac.inputs[0]); n.links.new(ac.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    E = r.color_ramp.elements; P = [(0, (.002, .002, .003)), (.42, (.002, .002, .003)), (.45, (.035, .012, .004)), (.66, (.10, .036, .010)), (.86, (.05, .016, .005)), (.92, (.010, .005, .003)), (.96, (.75, .72, .68)), (1, (.86, .83, .8))]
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
JAMBES, PIEDS = [], []
for c in (-1, 1):
    JAMBES.append(Piece('jambe', membre((c * .40, -.15, .34), (c * .62, -.62, .33), (c * .70, -1.02, .27), RJ), FM, tout_noir, 16000, .07, (0, -.3, -.7), racine))
    pi = vide('pied', racine); pi.location = (c * .72, -1.06, .31); pi.rotation_euler = (-.22, c * .10, c * .16); PIEDS.append((pi, c))
    pads = [((0, -.135, -.055), .135, .105)] + [((x, -.13 - .0 * abs(x), .125 - 1.1 * x * x), .048, .05) for x in (-.155, -.055, .055, .155)]
    V, F = sculpte(lambda P: ell(P, (0, 0, .02), (.245, .15, .275)), (-.35, -.3, -.4), (.35, .3, .4), .025)
    sous = lambda P: np.any([((P[:, 0] - p[0]) / a) ** 2 + ((P[:, 2] - p[2]) / b) ** 2 < 1.0 for p, a, b in pads], axis=0) & (P[:, 1] < -.03)
    Piece('pied_m', V, F, tout_noir, 13000, .05, lambda P: np.c_[P[:, 0] * 2, np.full(len(P), .3), P[:, 2] * 2], pi, chauve=sous)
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

# ------------------------------------------------------------ DÉCOR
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
for x, y, n, R, h in ((-1.75, .7, 90, .55, .9), (1.8, 1.1, 110, .7, 1.1), (-2.9, 2.2, 130, .8, 1.3), (3.1, 2.4, 130, .9, 1.4), (.6, 2.6, 120, .9, 1.0), (-1.2, 3.2, 120, .9, 1.2), (-4.6, 1.5, 120, .9, 1.4), (4.9, .8, 120, .9, 1.2), (2.6, -.9, 60, .45, .45), (-2.5, -1.0, 60, .45, .5), (1.4, 4.6, 120, 1.1, 1.5), (-3.6, 5.2, 120, 1.2, 1.6), (5.4, 4.8, 120, 1.2, 1.6), (-6.4, 4.0, 120, 1.2, 1.6)): buisson(x, y, n, R, h)
GN = 160; GX = np.linspace(-11, 11, GN); GY = np.linspace(-9, 18, GN); X, Y = np.meshgrid(GX, GY, indexing='ij')
Vs = np.c_[X.ravel(), Y.ravel(), relief(X, Y).ravel()]; Fs = [(i * GN + j, (i + 1) * GN + j, (i + 1) * GN + j + 1, i * GN + j + 1) for i in range(GN - 1) for j in range(GN - 1)]
M_SOL = m_bambou('sol', (.030, .022, .011), (.045, .060, .016)); M_SOL.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .95; M_SOL.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; brume(M_SOL); maille('sol', Vs, Fs, M_SOL)
for i in range(7500):   # litière de feuilles mortes
    y = -6 + 15 * D.random() ** 1.25; x = (D.random() - .5) * (8 + max(0, y)); inst(MFM[D.integers(4)] if D.random() < .93 else MFV[3], (x, y, relief(x, y) + .012 + .03 * D.random()), (D.normal() * .28, D.normal() * .35, D.random() * 6.28), (.16 + D.random() * .16, .16 + D.random() * .2, .2))
M_ROC = m_bambou('roc', (.045, .07, .018), (.13, .125, .105)); M_ROC.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .9; M_ROC.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; brume(M_ROC)
for x, y, a_, h in ((-1.95, -.55, .42, .30), (-2.35, -.2, .28, .22), (2.25, .35, .55, .42), (3.5, -1.4, .4, .25), (-4.2, .1, .6, .5)): bosse('roc', (a_, a_ * .8, h), M_ROC, None, (x, y, relief(x, y) + h * .25), extra=lambda V, g=x: V * (1 + .16 * bruit(V, 2.2, g) + .06 * bruit(V, 6, g))[:, None])
M_HER = matiere_attr('herbe', .6, Specular_IOR_Level=.3); brume(M_HER)
n = 46000; y = -5 + 14 * D.random(n) ** 1.3; x = (D.random(n) - .5) * (8 + np.clip(y, 0, 9)); touffe = bruit(np.c_[x, y, x * 0], 1.0, 3); g = touffe + D.normal(size=n) * .12 > .05; x, y = x[g], y[g]; n = len(x); L = (.10 + .24 * D.random(n) ** 1.6); a = D.random(n) * 6.28; b = L * (.4 + .8 * D.random(n)); t = np.linspace(0, 1, 4)
dans = (np.hypot(x / .95, (y + .1) / .95) < .9) | (np.hypot((np.abs(x) - .72) / .3, (y + 1.0) / .3) < .8); L[dans] = .01
q = np.stack([x[:, None] + np.cos(a)[:, None] * b[:, None] * t ** 2, y[:, None] + np.sin(a)[:, None] * b[:, None] * t ** 2, relief(x, y)[:, None] + L[:, None] * t], -1)
h = bpy.data.hair_curves.new('herbe'); h.add_curves([4] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.0075 * (1 - .9 * t ** 1.5), n).astype(np.float32)); k = D.random((n, 1)) ** 1.5; ch = np.array([.030, .085, .012]) * (1 - k) + np.array([.15, .17, .045]) * k
at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[ch, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_HER); o = bpy.data.objects.new('herbe', h); col.objects.link(o)

# ------------------------------------------------------------ LUMIÈRE, CAMÉRA
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; bg = N.nodes['Background'] if 'Background' in N.nodes else N.nodes.new('ShaderNodeBackground')
tc = N.nodes.new('ShaderNodeTexCoord'); sx = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = (.10, .13, .07, 1); r.color_ramp.elements[1].position = .55; r.color_ramp.elements[1].color = (.86, .95, .92, 1)
N.links.new(tc.outputs['Generated'], sx.inputs[0]); N.links.new(sx.outputs['Z'], r.inputs[0]); N.links.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .85
if not any(l.to_node.type == 'OUTPUT_WORLD' for l in N.links): N.links.new(bg.outputs[0], (N.nodes.get('World Output') or N.nodes.new('ShaderNodeOutputWorld')).inputs[0])
def lampe(p, cible, taille, W, coul):
    l = bpy.data.lights.new('l', 'AREA'); l.size = taille; l.energy = W; l.color = coul; o = bpy.data.objects.new('l', l); col.objects.link(o); o.location = p; o.rotation_euler = (Vector(cible) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
lampe((-3.6, -3.4, 6.5), (0, 0, 1.2), 3.6, 420, (1, .97, .90)); lampe((3.0, 3.4, 6.0), (0, 0, 1.6), 1.1, 900, (1, .90, .70)); lampe((-3.4, 2.8, 4.6), (0, 0, 1.6), 1.4, 260, (.90, .97, .92))
cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); col.objects.link(co); sc.camera = co; PL = dict(large=dict(p=(3.9, -11.5, 1.35), c=(-1.0, .4, 1.55), f=46, d=.075, fl=(0, -.4, 1.4)), moyen=dict(p=(-2.9, -9.2, 1.15), c=(.22, -.3, 1.50), f=80, d=.10, fl=(-.1, -.75, 1.8)), gros=dict(p=(1.3, -9.6, 1.75), c=(.14, -.4, 1.90), f=150, d=.105, fl=(.05, -.75, 1.95)))[PLAN]
cam.lens = PL['f']; cam.dof.use_dof = True; cam.dof.aperture_fstop = PL['f'] / 1000 / PL['d']; co.location = PL['p']; co.rotation_euler = (Vector(PL['c']) - Vector(PL['p'])).to_track_quat('-Z', 'Y').to_euler(); DP = (Vector(PL['fl']) - Vector(PL['p'])).length; cam.dof.focus_distance = DP
for n_ in BRUMES: n_.inputs[1].default_value, n_.inputs[2].default_value = DP + 1.2, DP + 17
# feuillage flou au premier plan : l'équipe filme cachée derrière
bpy.context.view_layer.update(); MC = co.matrix_world.copy(); rq = np.random.default_rng(dict(large=4, moyen=8, gros=21)[PLAN])
def devant(u, v, dist, n, R, t):   # u, v dans l'image (-1..1)
    w = 18 / PL['f'] * dist; c0 = MC @ Vector((u * w, v * w * 9 / 16, -dist))
    for k in range(n): o = inst(MFV[rq.integers(4)], c0 + Vector(rq.normal(size=3) * R * w), rq.random(3) * 6.28, t * w * (.7 + .6 * rq.random())); o.visible_shadow = False
for a_ in dict(large=((-1.0, -.75, 3.2, 26, .22, .75), (.95, -.95, 2.6, 22, .22, .8), (.98, .85, 3.0, 12, .16, .7)), moyen=((1.02, -.8, 3.0, 20, .17, .75), (-1.05, .8, 2.6, 9, .13, .7)), gros=((-1.12, -.95, 3.2, 12, .13, .75), (1.1, .7, 2.8, 7, .1, .7)))[PLAN]: devant(*a_)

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
        ep = V3(c * .50, -.06, 1.40 + .01 * resp); mil = (ep + m) / 2 + V3(c * .30, .10, -.20); f = m - ep; f /= np.linalg.norm(f); BRAS[i].pose(membre(ep, mil, m + f * .07 + V3(0, -.015, 0), RB))
    for o2, c in PIEDS: o2.rotation_euler = (-.22 + .05 * math.sin(t * 2.4 + c), c * .10, c * (.16 + .16 * E(t, (2.2, 0), (2.6, 1), (4.1, 1), (4.25, 0), (5.2, 0), (5.5, 1)) * math.sin(t * 5.2 + (c > 0) * .6)))
    miettes(t)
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
ZONE = dict(large=(.41, .715, .14, .80), moyen=(.19, .77, 0, 1), gros=(.05, .85, 0, 1))[PLAN]
if MODE == 'animal': r_ = sc.render; r_.use_border = r_.use_crop_to_border = True; r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = ZONE
IM = []
for m in LISTE.split(','):
    a = m.split('-'); IM += range(int(a[0]), int(a[-1]) + 1, int(a[1]) if len(a) == 3 else 1)
for n in IM:
    f = os.path.join(OUT, f'{n:04d}.png')
    if os.path.exists(f) and 'REFAIRE' not in os.environ: continue
    t0 = time.time(); pose(n / FPS + dict(large=0, moyen=0, gros=3.15)[PLAN]); t1 = time.time(); sc.render.filepath = f; bpy.ops.render.render(write_still=True); print(f'IMAGE {n} pose {t1 - t0:.1f}s rendu {time.time() - t1:.1f}s', flush=True)
