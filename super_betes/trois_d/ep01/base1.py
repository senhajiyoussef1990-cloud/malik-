# Outils communs aux animaux à peau nue (épisode 1)
from oiseaux import *
from nature import *
import studio
A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]; T1 = lambda c, n: np.tile(np.asarray(c, float), (n, 1))
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
def peau(nom, V, F, c, parent=None, mat=None): o = maille_np(nom, np.asarray(V, float), np.asarray(F), mat, parent); couleurs(o, c); return o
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
