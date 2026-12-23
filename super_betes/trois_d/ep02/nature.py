# Milieux naturels communs à tous les épisodes : végétation dense, lumière qui traverse les feuilles, premier plan flou
from studio import *
import studio
def maille_c(nom, V, F, c, mat):   # maillage réutilisable (instances) avec couleur par sommet
    m = bpy.data.meshes.new(nom); m.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); m.polygons.foreach_set('use_smooth', [True] * len(F)); a = m.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(len(V))].ravel().astype(np.float32)); m.materials.append(mat); return m
def m_vegetal(nom, rug=.45, trans=.38, voile=True):   # feuille : la lumière passe au travers
    m = matiere_attr(nom, rug, Specular_IOR_Level=.35); n = m.node_tree; b = n.nodes['Principled BSDF']; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; tl = n.nodes.new('ShaderNodeBsdfTranslucent'); mx = n.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans; ga = n.nodes.new('ShaderNodeVectorMath'); ga.operation = 'MULTIPLY'; ga.inputs[1].default_value = (1.7, 1.9, .7); L = n.links.new; L(at.outputs['Color'], ga.inputs[0]); L(ga.outputs[0], tl.inputs[0]); L(tl.outputs[0], mx.inputs[2])
    if voile: studio.brume(m); f = [x for x in n.nodes if x.type == 'MIX_SHADER' and x != mx][0]; L(b.outputs[0], mx.inputs[1]); L(mx.outputs[0], f.inputs[1])
    else: L(b.outputs[0], mx.inputs[1]); L(mx.outputs[0], n.nodes['Material Output'].inputs[0])
    return m
def limbe(L, l, plie=.25, tombe=.25, n=6):   # une feuille : 3 sommets par rang, pointe effilée
    t = np.linspace(0, 1, n); w = l * np.sin(np.pi * np.clip(t * .93 + .05, 0, 1)) ** .8; V = np.stack([np.c_[-w, t * L, w * plie - tombe * L * t * t], np.c_[0 * t, t * L, -tombe * L * t * t], np.c_[w, t * L, w * plie - tombe * L * t * t]], 1).reshape(-1, 3); return V, [(i * 3 + j, i * 3 + j + 1, (i + 1) * 3 + j + 1, (i + 1) * 3 + j) for i in range(n - 1) for j in range(2)]
def rotz(V, a): c, s = math.cos(a), math.sin(a); return np.c_[V[:, 0] * c - V[:, 1] * s, V[:, 0] * s + V[:, 1] * c, V[:, 2]]
def rotx(V, a): c, s = math.cos(a), math.sin(a); return np.c_[V[:, 0], V[:, 1] * c - V[:, 2] * s, V[:, 1] * s + V[:, 2] * c]
def roty(V, a): c, s = math.cos(a), math.sin(a); return np.c_[V[:, 0] * c + V[:, 2] * s, V[:, 1], -V[:, 0] * s + V[:, 2] * c]
def rameau(mat, rq, teintes, n=15, L=1., feuille=(.24, .062), bois=(.16, .11, .07), retombe=.25, ouvre=.95):   # rameau feuillu, axe +Y, longueur L
    V, F, C = [], [], []; k = 0; ax = lambda t: np.array([.05 * math.sin(4 * t), L * t, -retombe * L * t * t]); te = np.array(teintes, float)
    P = np.array([ax(t) for t in np.linspace(0, 1, 9)]); T = tuyau(P, ([0, 1], [.012 * L, .003 * L]), 9, 5); F += f_tuyau(9, 5); V.append(T); C.append(np.tile(bois, (len(T), 1))); k = len(T)
    for i in range(n):
        t = .12 + .88 * i / (n - 1); s = 1 if i % 2 else -1; v, f = limbe(feuille[0] * (.75 + .5 * rq.random()), feuille[1] * (.8 + .4 * rq.random()), .30, .15 + .5 * rq.random()); v = roty(v, rq.normal() * .5); v = rotx(v, rq.normal() * .35 + .15); v = rotz(v, -s * (ouvre * (1 - .75 * (t > .97)) + .25 * rq.normal())) + ax(t); a, b = te[rq.integers(len(te))], te[rq.integers(len(te))]; q = rq.random(); c = (a * q + b * (1 - q)) * (.75 + .5 * rq.random()); V.append(v); C.append(np.tile(c, (len(v), 1)) * np.tile([.92, 1.18, .92], 6)[:, None]); F += [tuple(x + k for x in g) for g in f]; k += len(v)
    return maille_c('rameau', np.concatenate(V), F, np.concatenate(C), mat)
def fronde(mat, rq, teintes, n=24, L=1., l=.30, retombe=.55, palme=False):   # fougère ou palme, axe +Y qui se dresse puis retombe
    V, F, C = [], [], []; te = np.array(teintes, float); ax = lambda t: np.array([0, L * t * (1 - .15 * t), L * (.45 * t - retombe * t * t)]); P = np.array([ax(t) for t in np.linspace(0, 1, 10)]); T = tuyau(P, ([0, 1], [.010 * L, .003 * L]), 10, 5); V.append(T); F += f_tuyau(10, 5); C.append(np.tile([.12, .13, .04], (len(T), 1))); k = len(T); base = te[rq.integers(len(te))]
    for i in range(n):
        t = .10 + .89 * i / (n - 1); lg = l * L * math.sin(math.pi * min(1, .20 + .80 * t)) ** .7 * (1 if not palme else 1.5) + .02 * L
        for s in (-1, 1): v, f = limbe(lg, (.42 if not palme else .55) * L / n, .2, .25 if not palme else .5); v = rotz(v, -s * (1.25 - .55 * t if not palme else .85 - .4 * t)) + ax(t); c = base * (.8 + .4 * rq.random()); V.append(v); C.append(np.tile(c, (len(v), 1))); F += [tuple(x + k for x in g) for g in f]; k += len(v)
    return maille_c('fronde', np.concatenate(V), F, np.concatenate(C), mat)
def pose_r(me, p, d, ech, rq): q = Vector(d).to_track_quat('Y', 'Z').to_euler(); o = inst(me, p, q, ech); o.rotation_euler.rotate_axis('Y', rq.normal() * .5); return o
def tronc_(P, r0, r1, mat, n=26, m=12, rug=.10): V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2, r1]), n, m); C = np.repeat(bezier(P, n), m, 0); V = C + (V - C) * (1 + rug * bruit(V, 2.4 / max(r0, .1) ** .5, r0 * 77) * 1.6)[:, None]; return maille('tronc', V, f_tuyau(n, m), mat)
def arbre(x, y, z0, H, R, mes, mat, rq, n=260, plat=.38, r=.16, pleure=0., nb=7, ech=1.):   # tronc, charpentières, couronne de rameaux
    fx = rq.normal() * .16 * H; hb = H * (.30 + .10 * rq.random()); b = np.array([x + fx * .5, y, z0 + hb]); TR = [(x, y, z0 - .3), (x + fx * .05 + .1 * rq.normal(), y, z0 + hb * .5), b, tuple(b + np.array([fx * .3, 0, H * .28]))]; tronc_(TR, r, r * .42, mat, 30); ct = bezier(TR, 60); C = []
    for i in range(nb):
        a = 6.283 * i / nb + rq.normal() * .35; q = .40 + .55 * rq.random(); s0 = ct[int(24 + 34 * rq.random())]; e = np.array([x + fx + R * q * math.cos(a), y + R * q * math.sin(a), z0 + H * (.98 - .12 * rq.random()) - R * plat * .3 * q]); u_ = e - s0; p1 = s0 + u_ * .33 + rq.normal(size=3) * .07 * H + [0, 0, .02 * H]; p2 = s0 + u_ * .68 + rq.normal(size=3) * .08 * H + [0, 0, .05 * H]; tronc_([s0, p1, p2, e], r * .42, r * .07, mat, 20, 7, .2); C.append(e)
        for _ in range(2): s1 = (p1, p2)[_]; e2 = s1 + (e - s1) * .5 + rq.normal(size=3) * np.array([.22, .22, .10]) * R + [0, 0, .10 * H]; tronc_([s1, (s1 + e2) / 2 + rq.normal(size=3) * .04 * H, e2], r * .20, r * .05, mat, 10, 5, .2); C.append(e2)
    for i in range(n):
        c = C[rq.integers(len(C))]; d = rq.normal(size=3); d /= np.linalg.norm(d); d[2] = abs(d[2]) * .8 - .15; p = c + d * np.array([R * .42, R * .42, R * plat * .8]) * rq.random() ** .4; v = d * [1, 1, .5] + np.array([0, 0, .25 - 1.6 * pleure]) + rq.normal(size=3) * .3; pose_r(mes[rq.integers(len(mes))], tuple(p), v, ech * (.75 + .5 * rq.random()), rq)
def buisson(x, y, z0, R, H, mes, rq, n=70, ech=1., mat=None):
    for i in range(n):
        a = 6.283 * rq.random(); e = math.asin(rq.random() ** .8); d = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); p = np.array([x, y, z0]) + d * np.array([R, R, H]) * (.45 + .5 * rq.random()); pose_r(mes[rq.integers(len(mes))], tuple(p), d + np.array([0, 0, .35]) + rq.normal(size=3) * .25, ech * (.7 + .6 * rq.random()), rq)
        if mat and i < 7: tronc_([(x, y, z0 - .1), tuple((p + [x, y, z0]) / 2 + [0, 0, .1 * H]), tuple(p)], .035 * R, .010 * R, mat, 10, 5)
def fougere(x, y, z0, R, mes, rq, n=11):
    for i in range(n): a = 6.283 * (i + rq.random() * .6) / n; o = inst(mes[rq.integers(len(mes))], (x, y, z0), (.55 + .35 * rq.random(), 0, a), R * (.75 + .5 * rq.random()))
def herbes(x, y, z, L, teintes, mat, rq, ray=.010, pl=.45, nom='herbe'):   # brins courbés (x, y, z, L : tableaux)
    n = len(x); a = rq.random(n) * 6.283; b = L * (.15 + pl * rq.random(n)); t = np.linspace(0, 1, 5); q = np.stack([x[:, None] + np.cos(a)[:, None] * b[:, None] * t ** 1.8, y[:, None] + np.sin(a)[:, None] * b[:, None] * t ** 1.8, z[:, None] + L[:, None] * t * (1 - .16 * t)], -1); h = bpy.data.hair_curves.new(nom); h.add_curves([5] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', (np.tile(ray * (1 - .88 * t ** 1.4), n)).astype(np.float32)); te = np.array(teintes, float); k = rq.random((n, 1)); c = te[rq.integers(len(te), size=n)] * (1 - k) + te[rq.integers(len(te), size=n)] * k; at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[c * (.7 + .6 * rq.random((n, 1))), np.ones(n)].ravel().astype(np.float32)); h.materials.append(mat); col.objects.link(bpy.data.objects.new(nom, h))
def cadre(mes, rq, f, coins, t=.55, dist=2.6):   # premier plan flou, sur les bords de l'image : coins = [(u, v, nombre)]
    for u, v, n in coins: devant(u, v, dist, n, .13, t, mes, rq, f)
