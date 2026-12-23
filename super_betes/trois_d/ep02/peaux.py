# Écailles, plaques, yeux nus et paupières plissées, communs à l'épisode 8
from gaine import *
from scipy.spatial import cKDTree
def semis(V, ec, g=1, nmax=9000):   # centres de plaques, régulièrement espacés sur la surface
    q = np.random.default_rng(g); K = np.zeros((nmax, 3)); n = 0
    for p in V[q.choice(len(V), min(len(V), nmax), False)]:
        if n == 0 or ((K[:n] - p) ** 2).sum(1).min() > ec * ec: K[n] = p; n += 1
    return K[:n]
def detend(V, F, k=5):   # régularise le maillage (pas de facette minuscule qui se retourne)
    from scipy.sparse import coo_matrix
    E_ = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E_ = np.r_[E_, E_[:, ::-1]]; n = len(V); M = coo_matrix((np.ones(len(E_)), (E_[:, 0], E_[:, 1])), (n, n)).tocsr(); d = np.asarray(M.sum(1)).ravel()[:, None]
    for _ in range(k): V = .4 * V + .6 * (M @ V) / d
    return V
def plaques(V, K): d, i = cKDTree(K).query(V, k=2); return d[:, 1] - d[:, 0], i[:, 0]   # 0 sur le sillon entre deux plaques
def globe(parent, loc, R, lac, c, a, b, pup, mat):   # œil regardant (sin lac, -cos lac) ; pup : ('ronde', r) ou ('fente', larg)
    W, FF = sphere_q(); ax = V3(c * math.sin(lac), -math.cos(lac), 0); e1 = np.cross(V3(0, 0, 1), ax); h = np.cross(ax, e1); u = np.arccos(np.clip(W @ ax, -1, 1)); an = np.arctan2(W @ h, W @ e1); k = LI(W, a, b, .5 + .25 * np.sin(an * 26) + .35 * bruit(W, 5, 1)); k = mx(k, T1(np.array(a) * .3, len(W)), lisse(.86, .98, u)); k = mx(k, T1((.002, .002, .003), len(W)), lisse(pup[1] + .07, pup[1], u) if pup[0] == 'ronde' else lisse(1.15, .9, np.sqrt((W @ e1 / pup[1]) ** 2 + (W @ h / .70) ** 2)) * (u < 1.3)); o = peau('oeil', W * R, FF, k, parent, mat); o.location = tuple(loc); return o
def paupieres(parent, loc, R, lac, c, c1, c2, mat, haut=.62, bas=.50, ep=.10):
    L = []
    for sg, an in ((1, haut), (-1, bas)):
        t = np.linspace(0, 1, 26); p = np.linspace(-1.75, 1.75, 40); TT, PP = np.meshgrid(t, p, indexing='ij'); an = an * np.cos(PP / 1.75 * np.pi / 2) ** .8; th = an + (np.pi / 2 + .3 - an) * TT; X = np.stack([np.cos(th) * np.sin(PP), -np.cos(th) * np.cos(PP), sg * np.sin(th)], -1).reshape(-1, 3) * (R * (1.07 + ep * np.repeat(np.exp(-(t / .12) ** 2) + .5 * np.exp(-((t - .45) / .10) ** 2), 40)))[:, None]; X = X @ np.array(Matrix.Rotation(c * lac, 3, 'Z')).T; q = peau('paupiere', X, grille(26, 40), LI(X, c1, c2, .5 + .6 * bruit(X / R, 3, 1)), parent, mat); q.location = tuple(loc); q.modifiers.new('e', 'SOLIDIFY').thickness = R * .09; L.append(q)
    return L
def oriente_tete(o, p, f, up): f = V3(*f) / np.linalg.norm(f); up = V3(*up) - f * (V3(*up) @ f); up /= np.linalg.norm(up); y = Vector(-f); z = Vector(up); x = y.cross(z); o.location = tuple(p); o.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
def mottes(n, C, d0, d1, k0, k1, relief, teintes, probas, mat, rq, p=1.5): W, FF = sphere_q(12, 14); a = 6.283 * rq.random(n); d = d0 + d1 * rq.random(n) ** p; x, y = C[0] + d * np.cos(a), C[1] + d * np.sin(a); k = k0 + k1 * rq.random(n) ** 3.5; S = np.stack([W * (1 + .22 * bruit(W, 2.1, i % 40) + .08 * bruit(W, 6, i % 40))[:, None] * k_ * rq.uniform(.6, 1.2, 3) * A3(1, 1, .8) for i, k_ in enumerate(k)]) + np.stack([x, y, relief(x, y) + k * .3], 1)[:, None]; return peau('mottes', S.reshape(-1, 3), np.concatenate([FF + i * len(W) for i in range(n)]), np.repeat(np.array(teintes)[rq.choice(len(teintes), n, p=probas)] * rq.uniform(.7, 1.3, (n, 1)), len(W), 0), None, mat)
