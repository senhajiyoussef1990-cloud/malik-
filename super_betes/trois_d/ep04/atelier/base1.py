# Outils communs aux animaux à peau nue (épisode 1)
from oiseaux import *
from plumes import *
from nature import *
import studio
from vraipeau import *
A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]; T1 = lambda c, n: np.tile(np.asarray(c, float), (n, 1))
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
def peau(nom, V, F, c, parent=None, mat=None):   # 'repos' : position au repos, pour que le grain de la peau suive les mouvements
    V = np.asarray(V, float); o = maille_np(nom, V, np.asarray(F), mat, parent); couleurs(o, c); repos(o, V); return o
def maj(o, V): o.data.vertices.foreach_set('co', np.asarray(V, float).ravel().astype(np.float32)); o.data.update()
def teinte(o, c): couleurs(o, c)
class Tuyaux:   # plusieurs tubes dans un seul maillage : membres et doigts, recalculés à chaque image
    def __init__(s, parent, mat, n=30, m=14): s.n, s.m, s.par, s.mat, s.o = n, m, parent, mat, None
    def pose(s, L, coul=None):   # L : liste de (points, (abscisses, rayons), écrasement)
        V = np.concatenate([tuyau(P, r, s.n, s.m, e) for P, r, e in L])
        if s.o is None:
            f = np.array(f_tuyau(s.n, s.m)); F = np.concatenate([f + k * s.n * s.m for k in range(len(L))]); s.u = np.tile(np.repeat(np.linspace(0, 1, s.n), s.m), len(L)); s.k = np.repeat(np.arange(len(L)), s.n * s.m); s.o = peau('membres', V, F, coul(V, s.u, s.k), s.par, s.mat)
        else: maj(s.o, V)
        return V
def melange(A, B, k): return [tuple(np.array(a) * (1 - k) + np.array(b) * k) for a, b in zip(A, B)]
def feuille_morte(rq, coul, mat):   # feuille sèche : limbe dense, bords lobés, nervures en relief, cintrée et recroquevillée
    n, m = 26, 9; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); g = rq.random(4) * 6.28; lob = rq.random() < .5; la = (.27 + .12 * rq.random()) * np.sin(np.pi * np.clip(t * .94 + .04, 0, 1)) ** (.75 if not lob else .62) * (1 + (.22 * np.sin(t * 21 + g[0]) if lob else .05 * np.sin(t * 60)))
    x = la[:, None] * u[None]; y = t[:, None] + (.16 if lob else .10) * np.abs(u[None]) * la[:, None] * 2; pl, cr, tw = .9 * rq.normal(), .8 * rq.normal(), .9 * rq.normal(); z = pl * x ** 2 * 1.6 + cr * (t[:, None] - .5) ** 2 * .7 + tw * x * (t[:, None] - .5) + .018 * np.sin(9 * x + 7 * y + g[1]) + .012 * np.sin(23 * y + g[2]) - .010 * np.exp(-(x / .012) ** 2); ne = np.abs(np.sin((y - np.abs(x) * .8) * 21)); z = z + .005 * ne
    v = np.stack([x, y, z], -1).reshape(-1, 3); f = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; V = np.r_[v, tuyau([(0, -.26, .05), (0, -.1, .02), (0, .05, z[1, m // 2])], ([0, 1], [.009, .010]), 6, 4)]; F = f + [tuple(k + len(v) for k in q) for q in f_tuyau(6, 4)]
    c = np.tile(np.array(coul) * (.75 + .5 * rq.random()), (len(V), 1)) * (1 + .30 * bruit(V, 5, g[3]))[:, None]; tc = lisse(.35, .6, bruit(V, 11, g[0]))[:, None]; c = c * (1 - .45 * tc); c[:len(v)] *= (.80 + .28 * lisse(0, .35, ne.ravel()))[:, None]; c[:len(v)] *= (1 + .35 * np.exp(-(x.ravel() / .010) ** 2))[:, None]; return maille_c('fmorte', V, F, c, mat)
def aileron(bord, fuite, N, ep, n=26, m=22):   # nageoire épaisse : bord d'attaque, bord de fuite, normale du plan
    s = np.linspace(0, 1, n); L, T = bezier(bord, n), bezier(fuite, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); ch = (1 - np.cos(a)) / 2; pr = 2.6 * np.sqrt(ch) * (1 - ch) ** 1.1 * np.sign(np.sin(a) + 1e-9); N = np.array(N, float) / np.linalg.norm(N); e = ep * (1 - .82 * s ** 1.3)
    V = L[:, None] * (1 - ch[None, :, None]) + T[:, None] * ch[None, :, None] + (e[:, None] * pr[None])[..., None] * N; V[-1] = V[-1].mean(0); return V.reshape(-1, 3), np.array([(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)])
def sol(f, ext, n, c, mat, y0=0., p=1.7):   # terrain plus fin près du centre
    g = np.linspace(-1, 1, n); g = np.sign(g) * np.abs(g) ** p * ext; X, Y = np.meshgrid(g, g + y0, indexing='ij'); V = np.c_[X.ravel(), Y.ravel(), np.ravel(f(X, Y))]; F = np.array([(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); return peau('sol', V, F, c(V), None, mat)
def rocher(x, y, z, k, mat, g, ecr=(1.3, 1, .8)): return bosse('roche', tuple(k * e for e in ecr), mat, None, (x, y, z), (0, 0, g), extra=lambda W: W * (1 + .28 * bruit(W, 1.8, g) + .12 * bruit(W, 4.6, g) + .05 * bruit(W, 11, g))[:, None])
def neige(n, boite, coin, r0, r1, coul, rq):   # particules en suspension
    M = matiere('susp', coul, .8); [bosse('susp', (r0 + (r1 - r0) * rq.random() ** 2,) * 3, M, None, tuple(rq.random(3) * A3(*boite) + A3(*coin))) for _ in range(n)]
def soleil_eau(force, coul, rot, ech=1.7, bas=.55, haut=2.6):   # soleil filtré par les vagues : taches de lumière qui dansent
    so = bpy.data.lights.new('soleil', 'SUN'); so.energy = force; so.color = coul; so.angle = .03; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = rot; so.use_nodes = True; N_ = so.node_tree; nn = N_.nodes.new; lk = N_.links.new; ge = nn('ShaderNodeNewGeometry'); mp = nn('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1, 1, 0); no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .8; ad = nn('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.7, .7, 0); vo = nn('ShaderNodeTexVoronoi'); vo.feature = 'SMOOTH_F1'; vo.inputs['Scale'].default_value = ech; vo.inputs['Smoothness'].default_value = .25; mr = nn('ShaderNodeMapRange'); [setattr(mr.inputs[k], 'default_value', v) for k, v in ((1, .25), (2, .75), (3, bas), (4, haut))]
    em = [x for x in N_.nodes if x.type == 'EMISSION'][0]; lk(ge.outputs['Position'], mp.inputs[0]); lk(mp.outputs[0], no.inputs['Vector']); lk(no.outputs['Color'], ad.inputs[0]); lk(mp.outputs[0], ad.inputs[2]); lk(ad.outputs[0], vo.inputs['Vector']); lk(vo.outputs['Distance'], mr.inputs[0]); lk(mr.outputs[0], em.inputs['Strength']); return ob
def ceratophylle(mat, rq, teintes, nv=44, br=9, l=.085):   # plante aquatique : tige et verticilles d'aiguilles fourchues
    P = [(0, 0, 0), (.03, .35, .02), (-.02, .7, .03), (.03, 1., .10)]; ax = bezier(P, 200); V = [tuyau(P, ([0, 1], [.0075, .004]), 30, 5)]; F = [np.array(f_tuyau(30, 5))]; te = np.array(teintes, float); C = [np.tile(te[0] * .7, (150, 1))]; k = 150; ff = np.array(f_tuyau(5, 3))
    for i in range(nv):
        t = (i + .5) / nv; b = ax[int((.05 + .95 * t ** .85) * 199)]; L = l * (1.15 - .75 * t ** 4) * (.8 + .3 * rq.random()); c0 = te[rq.integers(len(te))] * (.75 + .6 * t)
        for j in range(br): a = 6.283 * (j + rq.random() * .5) / br; d = np.array([math.cos(a), .35 + .5 * t, math.sin(a)]); w = tuyau([tuple(b), tuple(b + d * L * .55), tuple(b + d * L * np.array([1, 1.35, 1]))], ([0, .6, 1], [.0032, .0036, .0015]), 5, 3); V.append(w); F.append(ff + k); k += len(w); C.append(np.tile(c0 * (.8 + .4 * rq.random()), (len(w), 1)))
    return maille_c('cerato', np.concatenate(V), np.concatenate(F), np.concatenate(C), mat)
def m_gelee(nom, coul, bord, base=.03, force=.75, exp_=2.2, lueur=.25):   # gelée transparente : seul le contour accroche la lumière
    m = bpy.data.materials.new(nom); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*coul, 1); b.inputs['Roughness'].default_value = .12; b.inputs['Coat Weight'].default_value = .6; b.inputs['Emission Color'].default_value = (*bord, 1); b.inputs['Emission Strength'].default_value = lueur
    lw = n.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; p = n.nodes.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = exp_; a = n.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = force; a.inputs[2].default_value = base; t = n.nodes.new('ShaderNodeBsdfTransparent'); x = n.nodes.new('ShaderNodeMixShader'); L = n.links.new; L(lw.outputs['Facing'], p.inputs[0]); L(p.outputs[0], a.inputs[0]); L(a.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(b.outputs[0], x.inputs[2]); L(x.outputs[0], n.nodes['Material Output'].inputs[0]); return m
def ruban(rq, teintes, mat, larg=.085, n=34, onde=.035):   # longue feuille marine ondulante
    m = 7; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); w = larg * np.clip(t * 14, .5, 1) * np.clip((1 - t) * 16, 0, 1) ** .5; g = 6 * rq.random(); V = np.stack([w[:, None] * u, np.tile(t[:, None], (1, m)), onde * np.sin(t[:, None] * 9 + g + u * .6) + .08 * np.sin(t[:, None] * 4 + g)], -1).reshape(-1, 3); c = np.tile(np.array(teintes[rq.integers(len(teintes))]), (len(V), 1)) * (1 + .25 * bruit(V, 6, g))[:, None]; return maille_c('ruban', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, mat)
