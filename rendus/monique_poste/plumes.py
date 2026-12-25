# Plumage réaliste : chaque plume est faite d'un rachis et de barbes fines (courbes), posées sur la lame d'origine qui sert de doublure
import oiseaux
from oiseaux import *
import studio
KB = dict(gros=34, moyen=20, large=9)
def m_barbe(nom='barbe'):   # brin mat, un peu traversé par la lumière, plus sombre à la racine (ombre entre les plumes)
    m = matiere_attr(nom, .6, Specular_IOR_Level=.22); poil_doux(m); n = m.node_tree
    r = [x for x in n.nodes if x.type == 'MAP_RANGE'][0]; r.inputs[2].default_value = .6; r.inputs[3].default_value = .72; r.inputs[4].default_value = 1.06; [x for x in n.nodes if x.type == 'MIX_SHADER'][0].inputs[0].default_value = .22
    a = n.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'nrm'; v = n.nodes.new('ShaderNodeVectorTransform'); v.vector_type = 'NORMAL'; v.convert_from = 'OBJECT'; v.convert_to = 'WORLD'; g = n.nodes.new('ShaderNodeNewGeometry'); x = n.nodes.new('ShaderNodeMix'); x.data_type = 'VECTOR'; x.inputs[0].default_value = .74; no = n.nodes.new('ShaderNodeVectorMath'); no.operation = 'NORMALIZE'; L = n.links.new   # la lumière suit la surface de la plume, pas chaque brin
    L(a.outputs['Vector'], v.inputs[0]); L(g.outputs['Normal'], x.inputs[4]); L(v.outputs[0], x.inputs[5]); L(x.outputs[1], no.inputs[0]); L(no.outputs[0], n.nodes['Principled BSDF'].inputs['Normal']); return m
def normale_brins(h, N): a = h.attributes.get('nrm') or h.attributes.new('nrm', 'FLOAT_VECTOR', 'CURVE'); a.data.foreach_set('vector', N.ravel().astype(np.float32))
M_BARBE = m_barbe()
def gabarit(K, T, U, ouvre, fin=.98):   # barbes dans le repère (t, u) d'une plume ; poids sur la grille T x U de la lame
    s = np.linspace(0, 1, 5); t0 = np.linspace(.04, fin - .05, K); B = []
    for c in (-1, 1):
        for q in t0: e = ouvre * (1 - .35 * q); B.append(np.c_[np.minimum(q + e * s ** 1.15, fin + .03 * (1 - s) + .02 * math.sin(40 * q)), c * s ** .9 * .99])
    B.append(np.c_[np.linspace(.0, fin, 5), 0 * s]); B = np.array(B)   # (barbes, 5, 2), la dernière est le rachis
    def poids(x, G): i = np.clip(np.searchsorted(G, x) - 1, 0, len(G) - 2); f = (x - G[i]) / (G[i + 1] - G[i]); W = np.zeros(x.shape + (len(G),)); np.put_along_axis(W, i[..., None], (1 - f)[..., None], -1); np.put_along_axis(W, i[..., None] + 1, f[..., None], -1); return W
    return B, np.einsum('...i,...j->...ij', poids(B[..., 0], T), poids(B[..., 1], U)).reshape(B.shape[0], 5, -1).astype(np.float32)
def brins(nom, n, K, parent, mat):
    h = bpy.data.hair_curves.new(nom); h.add_curves([5] * (n * K)); o = bpy.data.objects.new(nom, h); col.objects.link(o); o.parent = parent; h.materials.append(mat); return h, o
def teinte_pts(h, c): a = h.attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(len(c))].ravel().astype(np.float32))
class PlumageB(oiseaux.Plumage):
    def __init__(s, nom, V, F, mat, teinte, *a, **k):
        s.pret = False; super().__init__(nom, V, F, mat, teinte, *a, **k); n = s.n; Kb = KB[ETAT['cl']]; Kb = Kb if 'corps' in nom else max(6, int(Kb * .5)); s.B, s.Wg = gabarit(Kb, CT, CU, .55); K = len(s.B); s.hb, s.ohb = brins(nom + '_barbes', n, K, s.obj.parent, M_BARBE)
        s.jit = (rng.normal(size=(n, K, 1, 3)) * np.array([0, .15, .4, .75, 1.])[None, None, :, None] * .034).astype(np.float32); pas = float(np.median(s.L)) / Kb; r = np.tile(pas * .50 * np.array([1.1, 1., .82, .50, .14]), (K, 1)); r[-1] = pas * .30 * np.array([1, .9, .8, .6, .3]); s.hb.points.foreach_set('radius', np.tile(r.ravel(), n).astype(np.float32))
        idx = np.repeat(np.arange(n), K * 5); t = np.tile(s.B[..., 0].ravel(), n); u = np.tile(s.B[..., 1].ravel(), n); s.pret = True; s.pose(V); P = np.empty(n * K * 15, np.float32); s.hb.position_data.foreach_get('vector', P)
        c = teinte(s.R0[idx], np.clip(t, 0, 1), u, P.reshape(-1, 3)); g = (.93 + .14 * rng.random(n))[idx] * np.repeat(.90 + .20 * rng.random(n * K), 5); teinte_pts(s.hb, c * g[:, None])
        s.ob.scale = (1, 1, 1); s.etroit = .72
    def normes(s, V, N):
        M = normales(V, s.F); m = (M[s.F[s.tri]] * s.bar[..., None]).sum(1); m /= np.linalg.norm(m, axis=1, keepdims=True); N = N * np.sign((N * m).sum(1, keepdims=True)); r = m * .86 + N * .14 + rng.normal(size=m.shape) * .05; return r / np.linalg.norm(r, axis=1, keepdims=True)
    def pose(s, V, gonfle=0):
        super().pose(V, gonfle)
        if not s.pret: return
        q = np.empty(s.n * 75, np.float32); s.ob.data.vertices.foreach_get('co', q); q = q.reshape(s.n, 25, 3); N = np.cross(q[:, 22] - q[:, 2], q[:, 14] - q[:, 10]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N *= np.sign((N * (q[:, 12] - 0)).sum(1, keepdims=True) + 1e-9) if 0 else 1
        L = s.L[:, None, None, None].astype(np.float32); X = np.einsum('kpg,ngd->nkpd', s.Wg, q) + s.jit * L; X -= N[:, None, None] * 0; s.hb.position_data.foreach_set('vector', X.ravel().astype(np.float32)); s.nn = getattr(s, 'nn', None); (s.nn is None) and normale_brins(s.hb, np.repeat(s.normes(V, N), len(s.B), 0)); s.nn = 1; s.hb.update_tag()
        c = q.reshape(s.n, 5, 5, 3); m = c[:, :, 2:3]; e = m + (c - m) * .70; ax = e[:, :1]; e = ax + (e - ax) * .86; e -= .02 * L * 0; s.ob.data.vertices.foreach_set('co', e.ravel()); s.ob.data.update()   # doublure plus étroite que les barbes
class LamesB(oiseaux.Lames):
    def __init__(s, nom, mat, defs, parent=None):
        super().__init__(nom, mat, defs, parent); Kb = KB[ETAT['cl']] * 3; T = np.linspace(0, 1, NL); s.B, s.Wg = gabarit(Kb, T, np.array([-1, -.55, 0, .55, 1.]), .16, .995); K = len(s.B); n = len(defs); s.hb, s.ohb = brins(nom + '_barbes', n, K, parent, M_BARBE); C = []; R = []; s.jit = (rng.normal(size=(n, K, 1, 3)) * np.array([0, .1, .3, .6, 1.])[None, None, :, None] * .0045).astype(np.float32)
        for la, fo, asy, cou_, te in defs: c = te(np.clip(s.B[..., 0].ravel(), 0, 1), s.B[..., 1].ravel()) * (.92 + .16 * rng.random()) * np.repeat(.92 + .16 * rng.random(K), 5)[:, None]; c[-5:] *= .55; C.append(c); r = np.tile(.36 / Kb * np.array([1.1, 1.05, .95, .8, .35]), (K, 1)); r[-1] = .0052 * np.array([1.2, 1, .8, .5, .25]); R.append(r)
        s.R = np.array(R); teinte_pts(s.hb, np.concatenate(C)); s.lg = False
    def pose(s, B):
        super().pose(B); n = len(B); q = np.empty(n * NL * 15, np.float32); s.o.data.vertices.foreach_get('co', q); q = q.reshape(n, NL * 5, 3)
        if not s.lg: s.lg = True; L = np.array([b[3] for b in B]); r = s.R * np.where(np.arange(len(s.B)) < len(s.B) - 1, 1, 0)[None, :, None] * L[:, None, None]; r[:, -1] = s.R[:, -1]; s.hb.points.foreach_set('radius', r.ravel().astype(np.float32))
        N = np.array([b[2] - b[1] * np.dot(b[2], b[1]) / np.dot(b[1], b[1]) for b in B]); N /= np.linalg.norm(N, axis=1, keepdims=True); X = np.einsum('kpg,ngd->nkpd', s.Wg, q) + s.jit + (N * .0022)[:, None, None]; normale_brins(s.hb, np.repeat(N, len(s.B), 0)); s.hb.position_data.foreach_set('vector', X.ravel().astype(np.float32)); s.hb.update_tag()
        c = q.reshape(n, NL, 5, 3); m = c[:, :, 2:3]; e = m + (c - m) * .90; s.o.data.vertices.foreach_set('co', e.ravel()); s.o.data.update()
def branche(M): M['PlumageB'] = PlumageB
oiseaux.Plumage = PlumageB; oiseaux.Lames = LamesB
def plis_fins(s):   # aile repliée plus plate : marches fines, plumes de l'épaule qui recouvrent le haut
    A = s.sp['aile']; R, B = [], []; np_, ns = A['np'], A['ns']; r_ = math.radians; y0 = A.get('y0', -.30); h = A.get('h0', .020); av = lambda b, t, n, L: (b, (t - b) / np.linalg.norm(t - b), n, L)
    for j in range(np_): f = j / (np_ - 1); L = A['Lp'](f); b, n = s.surf(y0 + .26 + .10 * f, r_(80 + 12 * f), h * .4 + .0016 * (np_ - j)); t, n2 = s.surf(b[1] + L * .97, r_(36 + 14 * f), h * .5 + .0016 * (np_ - j)); R.append(av(b, t, n + n2, L))
    for j in range(ns): f = j / (ns - 1); L = A['Ls'](f); b, n = s.surf(y0 + .08 + .16 * f, r_(26 + 54 * f), h + .0022 * (ns - j)); t, n2 = s.surf(b[1] + L * .97, r_(15 + 23 * f), h * 1.1 + .0022 * (ns - j)); R.append(av(b, t, n + n2, L))
    nc = len(A['couv']) // 2
    for q in range(2):
        for j in range(nc): f = j / (nc - 1); L = A['Lc'] * (.60 + .32 * q); b, n = s.surf(y0 - .11 + .12 * q + .10 * f, r_(24 + 72 * f), h * (.9 + .5 * (1 - q)) + .0012 * (nc - j)); t, n2 = s.surf(b[1] + L * .97, r_(22 + 54 * f), h * 1.5 + .010 * (1 - q) + .0012 * (nc - j)); B.append(av(b, t, n + n2, L))
    s.pli = (R, B)
oiseaux.Oiseau.plis = plis_fins

_init = oiseaux.Oiseau.__init__; _pose = oiseaux.Oiseau.pose
def init_(s, sp):   # + scapulaires : plumes de l'épaule qui recouvrent l'attache de l'aile
    _init(s, sp); V, F = s.Vc, s.C.F; N = normales(V, F); e = sp.get('epaule', dict(y=(-.44, -.12), h=.052)); y0, y1 = e['y']; an = np.arctan2(np.abs(V[:, 0]), V[:, 2] - sp.get('zc', .02)); bosse_ = lisse(y0 - .06, y0 + .10, V[:, 1]) * lisse(1.95, 1.55, an); s.Ve = V + N * (e['h'] * bosse_ - .004)[:, None]; s.ne = (N * (e['h'] * bosse_ - .004)[:, None])
    def hors(P): a = np.arctan2(np.abs(P[:, 0]), P[:, 2] - sp.get('zc', .02)); return (P[:, 1] < y0) | (P[:, 1] > y1 - .16 * np.clip((a - .5) / 1.2, 0, 1)) | (a > 1.85)
    for pl_, V_, te_, y_ in ((s.C, s.Vc, sp['tc'], None), (s.H, s.Vt, sp['tt'], sp['oeil'])):   # peau à la couleur des plumes voisines (un peu plus sombre) : aucun trou noir entre deux plumes ; autour de l'œil elle reste nue et sombre
        c_ = np.clip(np.asarray(te_(V_, np.full(len(V_), .6), np.full(len(V_), .4), V_), float).reshape(len(V_), 3) * .80, 0, 1)
        if y_: d_ = np.linalg.norm(np.c_[np.abs(V_[:, 0]) - y_[0][0], V_[:, 1] - y_[0][1], V_[:, 2] - y_[0][2]], axis=1); k_ = lisse(1.22 * y_[1], 1.36 * y_[1], d_)[:, None]; c_ = c_ * k_ + np.array(sp['fond_t']) * (1 - k_)
        couleurs(pl_.obj, c_)
    s.S = PlumageB('corps_epaule', s.Ve, F, sp['mat'], sp.get('te_', sp['tc']), int(sp['nc'] * 1.5), sp['Lc'] if 'Le' not in sp else sp['Le'], sp['lc'], s.C.sens, s.r, chauve=hors, dessous=sp['fond'], leve=.02); s.S.obj.hide_render = True
def pose_(s, *a, aile=0., **k):
    _pose(s, *a, aile=aile, **k); g = aile < .3; s.S.ob.hide_render = s.S.ohb.hide_render = not g
    if g: s.S.pose(s.Ve)
oiseaux.Oiseau.__init__ = init_; oiseaux.Oiseau.pose = pose_
