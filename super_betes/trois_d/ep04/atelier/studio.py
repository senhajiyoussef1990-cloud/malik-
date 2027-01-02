# Boîte à outils 3D commune à tous les animaux : sculpture, fourrure, yeux, membres, décor, lumière, rendu
# usage dans un script d'animal :  from studio import *   puis  regle(PLANS[PLAN])  ...  rendu(pose, zone, cacher)
import bpy, sys, math, os, time, numpy as np
from mathutils import Matrix, Vector, Euler
from skimage.measure import marching_cubes
OUT, PLAN, MODE, LISTE = sys.argv[1:5]; EC = float(os.environ.get('ECHELLE', 1)); LX, LY = int(1280 * EC), int(720 * EC); SPP = int(os.environ.get('SPP', 8)); DENS = float(os.environ.get('DENS', 1)); FPS = 24
os.makedirs(OUT, exist_ok=True); rng = np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
ETAT = dict(cl='large')   # finesse du poil : gros, moyen, large, marche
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
grain(M_TRUFFE, 95, .35); M_GRIFFE = matiere('griffe', (.022, .018, .016), .55, Specular_IOR_Level=.2); M_VIB = matiere('vibrisse', (.75, .72, .66), .3)
M_LEVRE = matiere('levre', (.02, .012, .014), .5)
M_BOUCHE = matiere('bouche', (.22, .03, .035), .4)
M_LANGUE = matiere('langue', (.75, .2, .22), .35, Subsurface_Weight=.3, Subsurface_Radius=(.05, .02, .02))
M_COUSSIN = matiere('coussin', (.23, .13, .14), .55, Subsurface_Weight=.2, Subsurface_Radius=(.05, .02, .02))
M_PAUP = matiere('paupiere', (.022, .02, .024), .6)
M_DENT = matiere('dent', (.9, .87, .78), .25)

# ------------------------------------------------------------ pièce à fourrure (maillage déformable + poils recalculés à chaque image)
NP = 5
FIN_D = dict(gros=1.5, moyen=1.4, large=1.25, marche=1.5)
class Piece:
    def __init__(s, nom, V, F, teinte, nb, long, sens, parent=None, chauve=None, couche=.75, ray=.0030, sale=0, meche=1., mat=None, fin=1.):
        F = oriente(V - V.mean(0), F); s.V0, s.F = V, F; s.couche, s.sens, s.long = couche, sens, long
        cv = teinte(V); s.obj = maille(nom, V, F, M_PEAU, parent); at = s.obj.data.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[cv * .55, np.ones(len(V))].ravel().astype(np.float32))
        A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); n = int(nb * DENS * FIN_D[ETAT['cl']] * fin)
        s.tri = rng.choice(len(F), n, p=A / A.sum()); u = rng.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); s.bar = np.c_[1 - u.sum(1), u]
        R = s.racines(V)[0]
        if chauve is not None: g = ~chauve(R); s.tri, s.bar, R = s.tri[g], s.bar[g], R[g]
        n = s.n = len(R); s.L = (long(R) if callable(long) else np.full(n, long)) * (.65 + .6 * rng.random(n)); s.sous = rng.random(n) < .55; s.L = s.L * np.where(s.sous, .62, 1.04); s.J = rng.normal(size=(n, 3)) * .22
        # mèches : chaque poil penche avec ses voisins
        s.M = np.stack([bruit(R, 9, 1), bruit(R, 9, 5), bruit(R, 9, 9)], 1) * .38 + np.stack([bruit(R, 26, 2), bruit(R, 26, 4), bruit(R, 26, 7)], 1) * .22
        s.M *= meche(R)[:, None] if callable(meche) else meche
        s.R0 = R; t = np.linspace(0, 1, NP); c = teinte(R + rng.normal(size=R.shape) * .012) * (.72 + .42 * rng.random((n, 1))); sale = np.clip(sale * (.6 + bruit(R, 3.1, 4)), 0, 1)[:, None]; c = c * (1 - sale * np.array([.06, .10, .17]))
        h = s.h = bpy.data.hair_curves.new(nom + '_poils'); h.add_curves([NP] * n); s.ho = bpy.data.objects.new(nom + '_poils', h); col.objects.link(s.ho); s.ho.parent = parent; h.materials.append(mat or M_POIL)
        rr = ray * (.86 if ETAT['cl'] in ('large', 'marche') else .64); h.points.foreach_set('radius', (np.where(s.sous, .85, 1.)[:, None] * rr * (1 - .90 * t ** 1.3)).ravel().astype(np.float32))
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

SPH = {}
def bosse(nom, r, mat, parent, loc, rot=(0, 0, 0), extra=None):
    k_ = nom == 'truffe'
    if k_ not in SPH: bpy.ops.mesh.primitive_uv_sphere_add(segments=(96 if k_ else 40), ring_count=(64 if k_ else 24), radius=1); o = bpy.context.object; SPH[k_] = o.data.copy()
    else: o = bpy.data.objects.new(nom, SPH[k_].copy()); col.objects.link(o)
    o.name = nom; V = np.array([v.co for v in o.data.vertices])
    if extra is not None: V = extra(V)
    V = V * np.array(r); o.data.vertices.foreach_set('co', V.ravel()); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.materials.append(mat); o.parent = parent; o.location = loc; o.rotation_euler = rot; return o
def tube(nom, pts, r, mat, parent):
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(nom, cu); col.objects.link(o); o.parent = parent; cu.materials.append(mat); return o
def griffe(parent=None):
    n1, n2 = 10, 9; V = [];
    for i in range(n2): t_ = i / (n2 - 1); rr = .018 * (1 - t_) ** .75 + .0015; an = t_ * 1.05; cy_, cz_ = -.058 * math.sin(an), .058 * (math.cos(an) - 1); V += [(rr * .72 * math.cos(b_), cy_ + rr * math.sin(b_) * math.sin(an) , cz_ + rr * math.sin(b_) * math.cos(an)) for b_ in np.linspace(0, 2 * np.pi, n1, endpoint=False)]
    F = [(i * n1 + j, i * n1 + (j + 1) % n1, (i + 1) * n1 + (j + 1) % n1, (i + 1) * n1 + j) for i in range(n2 - 1) for j in range(n1)]; return maille('griffe', np.array(V), F, M_GRIFFE, parent)   # pointe vers -Y, courbée vers le bas
def m_oeil():
    m = matiere('oeil', rug=.12, Coat_Weight=.55, Coat_Roughness=.02, Specular_IOR_Level=.3); n = m.node_tree; tc = n.nodes.new('ShaderNodeTexCoord'); no = n.nodes.new('ShaderNodeVectorMath'); no.operation = 'NORMALIZE'; sx = n.nodes.new('ShaderNodeSeparateXYZ'); ac = n.nodes.new('ShaderNodeMath'); ac.operation = 'ARCCOSINE'; mu = n.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = -1; r = n.nodes.new('ShaderNodeValToRGB')
    n.links.new(tc.outputs['Object'], no.inputs[0]); n.links.new(no.outputs[0], sx.inputs[0]); n.links.new(sx.outputs['Y'], mu.inputs[0]); n.links.new(mu.outputs[0], ac.inputs[0]); n.links.new(ac.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    E = r.color_ramp.elements; P = [(0, (.002, .002, .003)), (.42, (.002, .002, .003)), (.45, (.018, .007, .003)), (.68, (.060, .021, .007)), (.88, (.026, .009, .004)), (.94, (.006, .003, .002)), (.985, (.45, .40, .36)), (1, (.62, .56, .50))]
    E[0].position, E[0].color = P[0][0], (*P[0][1], 1); E[1].position, E[1].color = P[-1][0], (*P[-1][1], 1)
    for p, c in P[1:-1]: e = E.new(p); e.color = (*c, 1)
    return m
def calotte(rad, n1=40, n2=16, ang=math.pi / 2):
    V = []; F = []
    for i in range(n2 + 1):
        for j in range(n1): a, b = ang * i / n2, 2 * math.pi * j / n1; V.append((rad * math.sin(a) * math.cos(b), rad * math.sin(a) * math.sin(b), rad * math.cos(a)))
    for i in range(n2):
        for j in range(n1): a, b = i * n1 + j, i * n1 + (j + 1) % n1; F.append((a, a + n1, b + n1, b))
    return np.array(V), F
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
def m_mele(nom, c1, c2):
    m = matiere(nom, rug=.32, Coat_Weight=.3, Coat_Roughness=.25); n = m.node_tree; o = n.nodes.new('ShaderNodeTexCoord'); no = n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
    n.links.new(o.outputs['Object'], no.inputs[0]); n.links.new(no.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color']); return m
def brume(mat, d0, d1, coul, fmax=.85):
    n = mat.node_tree; cd = n.nodes.new('ShaderNodeCameraData'); mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[4].default_value = d0, d1, fmax; em = n.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*coul, 1); mx = n.nodes.new('ShaderNodeMixShader'); out = n.nodes['Material Output']; s = n.nodes['Principled BSDF'].outputs[0]
    n.links.new(cd.outputs['View Distance'], mr.inputs[0]); n.links.new(mr.outputs[0], mx.inputs[0]); n.links.new(s, mx.inputs[1]); n.links.new(em.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], out.inputs[0])
BR = (.27, .35, .23); BRUMES = []
_br = brume
def brume(mat, *_): _br(mat, 0, 1, BR, .88); BRUMES.append([n for n in mat.node_tree.nodes if n.type == 'MAP_RANGE'][-1])
def inst(me, p, rot, sc3): o = bpy.data.objects.new('i', me); col.objects.link(o); o.location = p; o.rotation_euler = rot; o.scale = sc3 if hasattr(sc3, '__len__') else (sc3,) * 3; return o
def planche(nom, l, p, h, loc, rot=(0, 0, 0), parent=None, mat=None):   # planche aux bords irréguliers
    o = maille(nom, np.array([(x * l / 2, y * p / 2, z * h / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]), [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat); o.data.polygons.foreach_set('use_smooth', [False] * 6); b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 2; o.location = loc; o.rotation_euler = rot; o.parent = parent; return o
def ecrit(txt, h, loc, rot, parent=None, mat=None):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = txt; c.size = h; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .004; c.offset = .004; c.materials.append(mat); o = bpy.data.objects.new('txt', c); col.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = parent; return o
def lampe(p, cible, taille, W, coul):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'DISK'; l.size = taille; l.energy = W; l.color = coul; o = bpy.data.objects.new('l', l); col.objects.link(o); o.location = p; o.rotation_euler = (Vector(cible) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
def E(t, *cles):   # interpolation douce entre (temps, valeur)
    for (a, x), (b, y) in zip(cles, cles[1:]):
        if t < a: return x
        if t < b: k = (t - a) / (b - a); k = k * k * (3 - 2 * k); return x + (y - x) * k
    return cles[-1][1]
V3 = lambda *a: np.array(a, float)
def cli(t, *b): return max(max(0, 1 - abs(t - x) / .11) for x in b)
# ------------------------------------------------------------ yeux paramétrables, tuyaux, feuilles
def m_iris(nom, iris, bord, pup=.42, blanc=(.62, .56, .50)):   # pup : taille de la pupille
    m = m_oeil(); m.name = nom; r = [n for n in m.node_tree.nodes if n.type == 'VALTORGB'][0]; E_ = r.color_ramp.elements
    for e, (p, c) in zip(E_, [(0, (.002, .002, .003)), (pup, (.002, .002, .003)), (pup + .03, tuple(x * .4 for x in iris)), ((pup + .88) / 2, iris), (.88, bord), (.94, (.006, .003, .002)), (.985, tuple(x * .72 for x in blanc)), (1, blanc)]): e.position = p; e.color = (*c, 1)
    return m
def oeil(parent, loc, rad, mat, c, lacet, teinte_p, nb=2600, long=.022):
    e = vide('orbite', parent); e.location = loc; e.rotation_euler = (0, 0, c * lacet); g = bosse('globe', (rad,) * 3, mat, e, (0, 0, 0)); LV = []; mp = matiere('paup', tuple(.7 * x for x in teinte_p), .8)
    for k in (1, -1):
        V, F = calotte(rad * 1.055); o = maille('paup', V, F, mp, e); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .012; LV.append(o)
        T3 = np.array([t for a_, b_, c_, d_ in F for t in ((a_, b_, c_), (a_, c_, d_))]); T3 = T3[np.linalg.norm(np.cross(V[T3[:, 1]] - V[T3[:, 0]], V[T3[:, 2]] - V[T3[:, 0]]), axis=1) > 1e-9]
        Piece('paup_f', V, T3, lambda P: np.tile(np.array(teinte_p), (len(P), 1)), nb, long, lambda P: np.c_[P[:, 0], np.full(len(P), .3), P[:, 2] * 0 - .6], o, chauve=lambda P: P[:, 2] < .012)
    return e, g, LV, c
def regard(O, lx, lz, haut, bas):   # haut / bas : angle d'ouverture des paupières (0 fermé .. 1 grand ouvert)
    e, g, (h, l), c = O; g.rotation_euler = (lz, 0, lx); h.rotation_euler = (.42 - 1.42 * haut, c * -.06, 0); l.rotation_euler = (math.pi + .30 + .52 * bas, 0, 0)
def bezier(P, n):   # courbe douce (Catmull-Rom) par les points P
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, len(P) - 1 - 1e-6, n); i = u.astype(int); f = (u - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def tuyau(P, ray, n=48, m=16, ecr=(1, 1), up=(0, .3, 1.)):   # tube de rayon variable ; ray = (abscisses, rayons)
    C = bezier(P, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; A = np.cross(T, np.array(up)); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T); u = np.linspace(0, 1, n); r = np.interp(u, *ray); r[0] = r[-1] = .002; a = np.linspace(0, 2 * np.pi, m, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] * ecr[0] + B[:, None] * np.sin(a)[None, :, None] * ecr[1])).reshape(-1, 3)
def f_tuyau(n=48, m=16): return [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]
def bouge(o, V): o.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); o.data.update()
def m_feuille(larg=.27, mat=None):   # feuille d'arbre ovale
    n, V, F = 9, [], []
    for i in range(n): t = i / (n - 1); w = larg * math.sin(math.pi * min(1, t * .95 + .04)) ** .75 * (1.12 - t * .5); V += [(-w, t, -.16 * t * t + .05), (0, t, -.16 * t * t), (w, t, -.16 * t * t + .05)]
    for i in range(n - 1):
        for j in range(2): a = i * 3 + j; F.append((a, a + 1, a + 4, a + 3))
    m = bpy.data.meshes.new('feuille'); m.from_pydata(V, [], F); m.polygons.foreach_set('use_smooth', [True] * len(F)); m.materials.append(mat); return m
def feuilles(mats, larg=.27): return [m_feuille(larg, m) for m in mats]
def mat_nu(m, rug): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rug; b.inputs['Coat Weight'].default_value = 0; return m
V3 = lambda *a: np.array(a, float)

# ------------------------------------------------------------ monde, caméra, rendu
def ciel(bas=(.10, .13, .07), haut=(.86, .95, .92), force=.85):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; bg = N.nodes['Background'] if 'Background' in N.nodes else N.nodes.new('ShaderNodeBackground')
    tc = N.nodes.new('ShaderNodeTexCoord'); sx = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = (*bas, 1); r.color_ramp.elements[1].position = .55; r.color_ramp.elements[1].color = (*haut, 1)
    N.links.new(tc.outputs['Generated'], sx.inputs[0]); N.links.new(sx.outputs['Z'], r.inputs[0]); N.links.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = force
    if not any(l.to_node.type == 'OUTPUT_WORLD' for l in N.links): N.links.new(bg.outputs[0], (N.nodes.get('World Output') or N.nodes.new('ShaderNodeOutputWorld')).inputs[0])
def camera(PC, voile=(1.2, 17)):
    global co
    cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); col.objects.link(co); sc.camera = co
    cam.lens = PC['f']; cam.dof.use_dof = True; cam.dof.aperture_fstop = PC['f'] / 1000 / PC['d']; co.location = PC['p']; co.rotation_euler = (Vector(PC['c']) - Vector(PC['p'])).to_track_quat('-Z', 'Y').to_euler(); DP = (Vector(PC['fl']) - Vector(PC['p'])).length; cam.dof.focus_distance = DP
    for n_ in BRUMES: n_.inputs[1].default_value, n_.inputs[2].default_value = DP + voile[0], DP + voile[1]
    bpy.context.view_layer.update(); return co
def devant(u, v, dist, n, R, t, mes, rq, f):   # feuillage flou au premier plan ; u, v dans l'image (-1..1)
    w = 18 / f * dist; c0 = co.matrix_world @ Vector((u * w, v * w * 9 / 16, -dist))
    for k in range(n): o = inst(mes[rq.integers(len(mes))], c0 + Vector(rq.normal(size=3) * R * w), rq.random(3) * 6.28, t * w * (.7 + .6 * rq.random())); o.visible_shadow = False
def rendu(pose, acteurs, ombre=.45, marge=.05):   # acteurs : objets recalculés à chaque image, absents du décor
    from bpy_extras.object_utils import world_to_camera_view
    sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SPP if MODE != 'decor' else int(os.environ.get('SPPD', 48)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = float(os.environ.get('SEUIL', .08)); cy.adaptive_min_samples = 6; cy.use_denoising = True
    try: cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.denoising_quality = 'BALANCED'
    except Exception as e: print('denoise', e)
    cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.transparent_max_bounces = 4; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
    r_ = sc.render; r_.use_persistent_data = True; r_.resolution_x, r_.resolution_y = LX, LY; r_.use_motion_blur = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('EXPO', .25)); r_.image_settings.file_format = 'PNG'; r_.image_settings.color_depth = os.environ.get('BITS', '8')
    try: sc.cycles_curves.shape = 'RIBBONS'; sc.cycles_curves.subdivisions = 2
    except Exception as e: print(e)
    if os.environ.get('QUALITE') == 'max':   # rendu final : plus de rebonds, poils en vrai volume, débruitage fin
        cy.denoising_quality = 'HIGH'; cy.max_bounces = 8; cy.diffuse_bounces = 4; cy.glossy_bounces = 4; cy.transmission_bounces = 6; cy.transparent_max_bounces = max(16, cy.transparent_max_bounces); cy.sample_clamp_indirect = 8; cy.adaptive_threshold = float(os.environ.get('SEUIL', .025)); cy.adaptive_min_samples = 16
        try: sc.cycles_curves.shape = 'THICK'; sc.cycles_curves.subdivisions = 3
        except Exception as e: print(e)
    if os.environ.get('QUALITE') == 'film':   # réglage du film : lumière indirecte simplifiée après un rebond, bruit stable d'une image à l'autre
        cy.denoising_quality = 'HIGH'; cy.use_fast_gi = True; cy.fast_gi_method = 'REPLACE'; cy.ao_bounces_render = 1; sc.world.light_settings.distance = 6; cy.use_animated_seed = False; cy.adaptive_min_samples = 4; cy.adaptive_threshold = float(os.environ.get('SEUIL', .05))
    if 'ESSAI' in os.environ:   # mesures de vitesse
        for z_ in os.environ['ESSAI'].split(','):
            if z_ == 'uni': bpy.context.view_layer.material_override = matiere('uni', (.4, .4, .4), .8)
            if z_ == 'gi': cy.use_fast_gi = True; cy.fast_gi_method = 'REPLACE'; cy.ao_bounces_render = 1; sc.world.light_settings.distance = 4
            if z_ == 'net': cam_ = sc.camera.data; cam_.dof.use_dof = False
            if z_ == 'tuile': cy.use_auto_tile = False
            if z_ == 'seul': [setattr(o, 'hide_render', True) for o in bpy.data.objects if o not in acteurs and o.type in ('MESH', 'CURVES')]
            if z_ == 'sansact': [setattr(o, 'hide_render', True) for o in acteurs]
            if z_ == 'plat': cy.max_bounces = cy.diffuse_bounces = cy.transmission_bounces = cy.glossy_bounces = 1
            if z_ == 'transp': cy.transparent_max_bounces = 2
    CALQUE = MODE == 'animal' and os.path.exists(os.environ.get('CALQUE', ''))   # vues larges : seuls les acteurs sont recalculés, puis posés sur le décor déjà fini
    if CALQUE:
        import cv2; FD = cv2.imread(os.environ['CALQUE'], cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32); FD = FD / 257 if FD.max() > 255 else FD
        r_.film_transparent = True; r_.image_settings.color_mode = 'RGBA'
        for o in bpy.data.objects:
            if o not in acteurs and o.type in ('MESH', 'CURVES', 'CURVE'): (setattr(o, 'is_holdout', True) if 'CACHE' in os.environ else setattr(o, 'visible_camera', False))
    mailles = [o for o in acteurs if o.type == 'MESH' and len(o.data.vertices)]
    def zone():
        X = []
        for o in mailles:
            if o.hide_render: continue
            V = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3)[::max(1, len(V) // 3 // 300)]; M = np.array(o.matrix_world); W = V @ M[:3, :3].T + M[:3, 3]; W = W[W[:, 2] > -1.5]; X.append(W)
        W = np.concatenate(X); g = W.copy(); g[:, 2] = 0; g[:, 0] += ombre * np.clip(W[:, 2], 0, 1.2); W = np.concatenate([W, g]); Mi = np.array(co.matrix_world.inverted()); C = W @ Mi[:3, :3].T + Mi[:3, 3]; C = C[C[:, 2] < -.5]; k = sc.camera.data.lens / 18; x = .5 + .5 * C[:, 0] / -C[:, 2] * k; y = .5 + .5 * C[:, 1] / -C[:, 2] * k * LX / LY
        e = marge * k / np.median(-C[:, 2]) * 1.6; return max(0, x.min() - e), min(1, x.max() + e), max(0, y.min() - e * 1.6), min(1, y.max() + e * 1.6)
    if MODE == 'animal': r_.use_border = r_.use_crop_to_border = True
    IM = []
    for m in LISTE.split(','): a = m.split('-'); IM += range(int(a[0]), int(a[-1]) + 1, int(a[1]) if len(a) == 3 else 1)
    for n in IM:
        f = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(f) and 'REFAIRE' not in os.environ: continue
        t0 = time.time(); pose(n / FPS); bpy.context.view_layer.update()
        if MODE == 'decor':
            for o in acteurs: o.hide_render = True
        if MODE == 'animal':
            z = zone(); mx, my = 16 / LX, 16 / LY; x0, y0 = min(max(z[0], 0), 1 - mx), min(max(z[2], 0), 1 - my)   # animal hors cadre : vignette minimale au bord
            z = (x0, min(1, max(z[1], x0 + mx)), y0, min(1, max(z[3], y0 + my))); z = (round(z[0] * LX) / LX, round(z[1] * LX) / LX, round(z[2] * LY) / LY, round(z[3] * LY) / LY); 
            if 'ZONES' in os.environ: print('ZONE', n, *z, flush=True); continue
            r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = z; open(f[:-3] + 'txt', 'w').write(' '.join(map(str, z)))
        t1 = time.time(); sc.render.filepath = f; bpy.ops.render.render(write_still=True)
        if CALQUE:
            A = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); al = A[..., 3:] / 255; h, w_ = A.shape[:2]; x0 = round(z[0] * LX); y0 = LY - round(z[2] * LY) - h; F_ = FD[y0:y0 + h, x0:x0 + w_]; cv2.imwrite(f, np.clip(A[..., :3] * al + F_ * (1 - al), 0, 255).round().astype(np.uint8))
        print(f'IMAGE {n} pose {t1 - t0:.1f}s rendu {time.time() - t1:.1f}s', flush=True)
