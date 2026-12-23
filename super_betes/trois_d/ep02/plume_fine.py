# Plumage fin : chaque plume est faite de barbes (poils fins posés sur la surface de la plume). À exécuter après « from oiseaux import * » : exec(open('plume_fine.py').read())
import oiseaux as _O
def m_barbe(nom='barbe', rug=.46, spec=.28, reflet=None, sheen=0.):
    m = matiere_attr(nom, rug, Specular_IOR_Level=spec, Sheen_Weight=sheen)
    if reflet is not None:   # reflet métallique bleu-vert selon l'angle
        N = m.node_tree.nodes; K = m.node_tree.links; b = N['Principled BSDF']; b.inputs['Specular Tint'].default_value = (*reflet, 1)
    return m
M_BARBE = m_barbe(); REG_PL = dict(nb=36, ray=.0013, fuite=.62)
def _courbes(nom, n, np_, ray, mat, parent):
    h = bpy.data.hair_curves.new(nom); h.add_curves([np_] * n); o = bpy.data.objects.new(nom, h); col.objects.link(o); o.parent = parent; h.materials.append(mat); t = np.linspace(0, 1, np_); h.points.foreach_set('radius', (np.broadcast_to(np.asarray(ray, float).reshape(-1, 1), (n, 1)) * (1 - .82 * t ** 1.6)[None]).ravel().astype(np.float32)); return h, o
def _teinte_h(h, c): a = h.attributes.get('teinte') or h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 2), np.ones(len(c))].ravel().astype(np.float32))
def _barbes(n, k, g, fuite, np_=5):   # chemins (t, u) des barbes d'une plume : du rachis vers le bord, en remontant vers la pointe
    i = np.tile(np.arange(k), n); c = np.where(i % 2 == 0, 1., -1.); t0 = np.clip((i // 2 + g.random(n * k) * .9) / (k / 2) * .92, 0, .93); s = np.linspace(0, 1, np_)[None]; f = fuite * (.75 + .5 * g.random(n * k)); t = t0[:, None] + f[:, None] * s ** .9 * (1 - .70 * t0[:, None]); u = c[:, None] * (s ** 1.15) * (.82 + .34 * g.random((n * k, 1))); return np.minimum(t, 1.06), u
class PlumageFin(_O.Plumage):
    def __init__(s, nom, V, F, mat, teinte, nb, L, larg, sens, parent=None, **k):
        super().__init__(nom, V, F, mat, teinte, nb, L, larg, sens, parent, **k); g = np.random.default_rng(len(V)); K = max(8, int(REG_PL['nb'] * (.35 + .65 * min(1, DENS)))); s.K = K; s.tb, s.ub = _barbes(s.n, K, g, REG_PL['fuite']); s.idx = np.repeat(np.arange(s.n), K); s.jz = g.normal(size=(s.n * K, 1)) * .012; s.jl = g.normal(size=(s.n * K, 3)) * .05
        s.hb, s.hob = _courbes(nom + '_barbes', s.n * K, 5, REG_PL['ray'] * (.75 + .5 * g.random(s.n * K)), k.get('mat_barbe') or M_BARBE, parent); s.pose(V); q = s.dern; m = q[:, 2]
        c = teinte(s.R0[s.idx], np.clip(s.tb[:, 2], 0, 1), s.ub[:, 3], m); c = c * (.84 + .32 * np.random.default_rng(5).random(s.n))[s.idx][:, None] * (.82 + .36 * g.random((len(c), 1))); _teinte_h(s.hb, c)
    def pose(s, V, gonfle=0):
        super().pose(V, gonfle)
        if not hasattr(s, 'tb'): return
        N = normales(V, s.F); T = s.F[s.tri]; p = (V[T] * s.bar[..., None]).sum(1); n = (N[T] * s.bar[..., None]).sum(1); n /= np.linalg.norm(n, axis=1, keepdims=True); d = s.sens(s.R0) + s.J; d -= (d * n).sum(1, keepdims=True) * n; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-6; w = np.cross(n, d); I = s.idx
        t, u = s.tb, s.ub; l = s.L[I][:, None]; W = s.W[I][:, None]; lat = W * np.interp(np.clip(t, 0, 1), CT, CW) * u; x = l * t; z = (s.leve + gonfle) * l * (.25 + 1.5 * t) * (.7 + .6 * s.h[I][:, None]) - s.courbe * x * x - .275 * lat * lat / (W + 1e-6) + l * (.012 + s.jz * t)
        q = p[I][:, None] + d[I][:, None] * x[..., None] + w[I][:, None] * lat[..., None] + n[I][:, None] * z[..., None] + s.jl[:, None] * (l * np.linspace(0, 1, 5)[None] ** 2)[..., None]; s.dern = q; s.hb.position_data.foreach_set('vector', q.ravel().astype(np.float32)); s.hb.update_tag()
class LamesFines(_O.Lames):   # grandes plumes : barbes serrées et rachis
    def __init__(s, nom, mat, defs, parent=None):
        super().__init__(nom, mat, defs, parent); g = np.random.default_rng(len(defs)); n = len(defs); K = int(150 * (.35 + .65 * min(1, DENS))); s.K = K; t, u = _barbes(n, K, g, .13); s.idx = np.repeat(np.arange(n), K); t = np.minimum(t, .995); s.loc = np.empty((n * K, 5, 3)); C = np.empty((n * K, 3))
        for i, (la, fo, asy, cou_, te) in enumerate(defs):
            m = s.idx == i; G = s.G[i].reshape(NL, 5, 3); T_, U_ = t[m], np.clip(u[m], -1.04, 1.04); a = np.clip(T_ * (NL - 1), 0, NL - 1.001); i0 = a.astype(int); fa = (a - i0)[..., None]; b = np.clip(np.interp(U_, [-1.04, -1, -.55, 0, .55, 1, 1.04], [-.08, 0, 1, 2, 3, 4, 4.08]), 0, 3.999); j0 = b.astype(int); fb = (b - j0)[..., None]
            s.loc[m] = (G[i0, j0] * (1 - fa) + G[i0 + 1, j0] * fa) * (1 - fb) + (G[i0, j0 + 1] * (1 - fa) + G[i0 + 1, j0 + 1] * fa) * fb; s.loc[m, :, 2] += .0035; C[m] = te(T_[:, 2], U_[:, 3]) * (.80 + .40 * g.random((m.sum(), 1)))
        s.hb, s.hob = _courbes(nom + '_barbes', n * K, 5, REG_PL['ray'] * .95, M_BARBE, parent); _teinte_h(s.hb, C)
    def pose(s, B):
        super().pose(B); b, d, n, L = [np.array([np.asarray(x[k], float) for x in B]) for k in range(4)]; d = d / np.linalg.norm(d, axis=1, keepdims=True); n = n - d * (n * d).sum(1, keepdims=True); n /= np.linalg.norm(n, axis=1, keepdims=True); x = np.cross(d, n); I = s.idx; V = s.loc
        q = b[I][:, None] + x[I][:, None] * V[..., :1] + d[I][:, None] * (V[..., 1:2] * L[I][:, None, None]) + n[I][:, None] * V[..., 2:] * (L[I] ** .5)[:, None, None]; s.hb.position_data.foreach_set('vector', q.ravel().astype(np.float32)); s.hb.update_tag()
_O.Plumage, _O.Lames = PlumageFin, LamesFines
