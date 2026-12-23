# Pieuvre mimétique réaliste : corps resculpté à chaque image (tête, yeux pédonculés, membrane, racines des bras), huit longs bras qui rampent.  Après « from peaux import * »
from skimage.measure import marching_cubes
NB, MB, LB, R0, SV = 300, 26, 3.5, .078, .52   # rangs, points par rang, longueur d'un bras, rayon, longueur de racine fondue dans le corps
BRUN, BLANC, SAB1, SAB2 = A3(.058, .021, .011), A3(.54, .445, .33), A3(.235, .175, .120), A3(.40, .33, .25)
def m_pieuvre(nom):
    m = matiere_attr(nom, .42, Subsurface_Weight=.22, Subsurface_Radius=(.045, .022, .014), Coat_Weight=.22, Coat_Roughness=.28, Specular_IOR_Level=.45); n = m.node_tree; L = n.links.new; N = n.nodes.new; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; b = n.nodes['Principled BSDF']; r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'
    v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 46; no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 24; ad = N('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.035,) * 3; L(r.outputs['Vector'], no.inputs['Vector']); L(no.outputs['Color'], ad.inputs[0]); L(r.outputs['Vector'], ad.inputs[2]); L(ad.outputs[0], v.inputs['Vector']); p = N('ShaderNodeMapRange'); p.interpolation_type = 'SMOOTHSTEP'; [setattr(p.inputs[i], 'default_value', x) for i, x in ((1, .0), (2, .16), (3, 1.50), (4, .88))]; L(v.outputs['Distance'], p.inputs[0]); mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; L(at.outputs['Color'], mu.inputs[0]); L(p.outputs[0], mu.inputs['Scale'])   # réseau pâle entre les cellules pigmentaires
    for l in [l for l in n.links if l.from_node == at and l.to_node != mu]: q = l.to_socket; n.links.remove(l); L(mu.outputs[0], q)
    return realiste(m, 6, 44, 120, .24, .75, rug=.42)
M_PN = m_pieuvre('peau_pn'); M_VN = matiere('ventouse_n', (.66, .55, .45), .35, Subsurface_Weight=.35, Subsurface_Radius=(.04, .025, .02), Coat_Weight=.2)
def bandes(s, i, ve=0.):   # 0 : brun, 1 : blanc ; barres irrégulières, plus étroites sous le bras
    u = np.clip(s / LB, 0, 1); ph = 25 * u ** .86 + .37 * i; X = np.c_[u * 26, 0 * u + 3.1 * i, 0 * u]; return lisse(-.10, .22, np.cos(2 * np.pi * (ph + .16 * bruit(X, .9, 5))) + .10 + .28 * bruit(X, 1.7, 9) + 1.0 * ve)
def peint(ba, V, k, g=0):   # k : 0 = couleur du sable, 1 = livrée rayée
    n = len(ba); q = bruit(V, 9, 3 + g); br = BRUN * (1 + .45 * q)[:, None]; bl = BLANC * (1 - .10 * np.abs(q))[:, None]; bl = mx(bl, T1(A3(.30, .17, .10), n), .45 * lisse(.25, .6, bruit(V, 20, 7))); c = mx(br, bl, ba); sa = mx(T1(SAB1, n), T1(SAB2, n), np.clip(.5 + .6 * bruit(V, 7, 11) + .25 * (ba - .5), 0, 1)); kk = np.clip(k * 1.6 - .3 + .5 * bruit(V, 2.2, 13), 0, 1) if 0 < k < 1 else np.full(n, float(k)); return mx(sa, c, kk)
def seg_(P, a, b, ra, rb): v = b - a; h = np.clip(((P - a) @ v) / (v @ v + 1e-9), 0, 1); return np.linalg.norm(P - a - h[..., None] * v, axis=-1) - (ra + (rb - ra) * h)
def rayon(s): u = np.clip(s / LB, 0, 1); return R0 * (1 - u) ** .80 * (1 + .30 * np.exp(-(s / .22) ** 2)) + .0045
class PieuvreN:
    def __init__(s, aplat=0., pas=None):
        r = s.r = vide('pieuvre'); r.rotation_mode = 'QUATERNION'; s.ap = aplat; pas = s.pas = pas or (.021 if LEG_ else .0135); s.lo = V3(-.72, -.74, -.34); hi = V3(.72, 1.14, .78); g = [np.arange(a, b, pas) for a, b in zip(s.lo, hi)]; s.g = g; s.G = np.stack(np.meshgrid(*g, indexing='ij'), -1).astype(np.float32); Z = 1 - .50 * aplat
        def f(P):
            P = P / np.array([1, 1, Z]); q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1); d = smin(ell(P, (0, .50, .29), (.205, .42, .205)), ell(P, (0, .82, .27), (.115, .19, .115)), .10); d = smin(d, ell(P, (0, .08, .24), (.135, .19, .140)), .10); d = smin(d, ell(P, (0, -.10, .23), (.165, .165, .150)), .08); d = smin(d, ell(P, (0, -.05, .07), (.215, .215, .105)), .09); d = smin(d, ell(q, (.108, -.135, .385), (.052, .060, .105)), .05); d = smin(d, ell(q, (.122, -.150, .465), (.050, .054, .052)), .03); d = smin(d, _s(q, (.126, -.130, .50), (.142, -.095, .690), .021, .0045), .022); d = smin(d, _s(P, (.13, .22, .15), (.185, .05, .13), .045, .034), .04); d = np.maximum(d, -_s(P, (.186, .06, .13), (.20, -.02, .125), .020, .024)); return d * min(1, Z + .2)
        _s = lambda P, a, b, ra, rb: seg_(P, np.array(a, float), np.array(b, float), ra, rb); G = s.G.astype(float); D = np.concatenate([f(G[i:i + 12]) for i in range(0, len(G), 12)]); D -= .0045 * bruit(G.reshape(-1, 3), 13, 2).reshape(D.shape); s.D0 = D.astype(np.float32); s.B = maille_np('corps_pn', np.eye(3), np.array([[0, 1, 2]]), M_PN, r); s.UB = np.repeat(np.linspace(0, 1, NB), MB); an = np.tile(np.linspace(0, 2 * np.pi, MB, endpoint=False), NB); s.an = an; s.RP = np.c_[R0 * np.cos(an), LB * s.UB, R0 * np.sin(an)]; s.A = []; FA_ = np.array(f_tuyau(NB, MB)); n = 14; Vs, Fs = [], []; s.SU = 86
        for q in range(s.SU * 2):
            for rr, zz in ((.90, -.25), (1.0, .30), (.98, .62), (.74, .66), (.55, .40), (.18, .22)): Vs += [(rr * math.cos(a), rr * math.sin(a), zz) for a in np.linspace(0, 6.283, n, endpoint=False)]
            b = q * 6 * n; Fs += [(b + k * n + j, b + k * n + (j + 1) % n, b + (k + 1) * n + (j + 1) % n, b + (k + 1) * n + j) for k in range(5) for j in range(n)]
        s.VS = np.array(Vs[:6 * n]); s.ba = []
        for i in range(8): o = maille_np('bras_pn', np.zeros((NB * MB, 3)), FA_, M_PN); repos(o, s.RP + V3(0, 0, 3.3 * i)); ve = np.sin(an); s.ba.append(np.maximum(bandes(LB * s.UB, i, .55 * lisse(-.1, .9, ve)), .85 * lisse(.45, .75, ve))); s.A.append((o, maille_np('vent_n', np.zeros((len(Vs), 3)), np.array(Fs), M_VN)))
        s.MO = matiere_attr('oeil_pn', .10, Coat_Weight=.9, Coat_Roughness=.03); W, FF = sphere_q(60, 80); s.Y = []; X_, Y_, Z_ = W[:, 0], W[:, 1], W[:, 2]; an_ = np.arctan2(Z_, X_); c = LI(W, (.19, .120, .050), (.36, .25, .12), .5 + .3 * np.sin(an_ * 34) + .4 * bruit(W, 6, 1)); c = mx(c, T1((.10, .045, .022), len(W)), .8 * lisse(.35, .75, np.cos(an_ * 4 + .4))); pu = np.maximum(np.abs(Z_ + .05 * (1 - (X_ / .6) ** 2)) / .15, np.abs(X_) / .62); c = mx(c, T1((.60, .50, .33), len(W)), .6 * lisse(1.5, 1.15, pu)); c = mx(c, T1((.002, .002, .003), len(W)), lisse(1.08, .94, pu) * (Y_ < 0))
        for c_ in (-1, 1): e = vide('oe', r); e.location = (c_ * .143, -.172, (.468) * Z); e.rotation_euler = (0, 0, c_ * .80); o = peau('globe_pn', W * .041, FF, c, e, s.MO); s.Y.append((e, o, c_))
        s.cou = None
    def pose(s, t, q, pos, bras, k=1., reg=(0., 0.), bob=0., souffle=1.):   # bras : 8 (courbe (n, 3), côté ventouses) dans le monde ; k : livrée ; reg : regard
        s.r.rotation_quaternion = q; s.r.location = pos; R = np.array(q.to_matrix()); pos = np.array(pos, float); D = s.D0.copy(); K = []; g = s.g; pas = s.pas
        for i, (P, up) in enumerate(bras):   # courbes rééchantillonnées, racines dans le repère du corps
            L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; K.append((P, up, L))
        S_ = np.linspace(0, SV, 8); RA = [np.stack([np.interp(S_ / LB * L[-1], L, P[:, j]) for j in range(3)], 1) for P, _, L in K]; RA = [(x - pos) @ R for x in RA]; rr = rayon(S_) * np.interp(S_, [0, .30, SV], [1.06, 1.03, .86])
        def fond(a, b, ra, rb, ks):
            m = max(ra, rb) + ks + .02; I = [slice(max(0, int((min(a[j], b[j]) - m - s.lo[j]) / pas)), max(0, int((max(a[j], b[j]) + m - s.lo[j]) / pas) + 2)) for j in range(3)]; Bk = D[I[0], I[1], I[2]]
            if Bk.size: D[I[0], I[1], I[2]] = smin(Bk, seg_(s.G[I[0], I[1], I[2]], a, b, ra, rb), ks)
        for X in RA:
            for j in range(7): fond(X[j], X[j + 1], rr[j], rr[j + 1], .045 if j < 3 else .012)
        for i in range(8):   # membrane tendue entre les bras voisins
            A, B = RA[i], RA[(i + 1) % 8]
            for j in range(1, 5):
                if np.linalg.norm(A[j] - B[j]) < .42: mi = (A[j] + B[j]) / 2 * .97 + (A[0] + B[0]) / 2 * .03; mi = mi + ((A[max(0, j - 1)] + B[max(0, j - 1)]) / 2 - mi) * .45; fond(A[j], mi, .024, .015, .030); fond(mi, B[j], .015, .024, .030)
        V, F, _, _ = marching_cubes(D, 0., spacing=(pas,) * 3); V = V + s.lo; F = F[:, ::-1]; n = len(V); s_ = np.linspace(0, SV, 40); T_ = cKDTree(np.concatenate([np.stack([np.interp(s_, S_, X[:, j]) for j in range(3)], 1) for X in RA])); d, ix = T_.query(V); ia, si = ix // 40, s_[ix % 40]; pr = lisse(1.75, 1.15, d / rayon(si)) * lisse(.03, .12, si); ba = np.zeros(n)
        for i in range(8):
            m = ia == i
            if m.any(): ba[m] = bandes(si[m], i)
        ay = np.abs(V[:, 0]); Z = V[:, 2] / (1 - .5 * s.ap); bo = lisse(.28, .62, np.cos(V[:, 1] * 13.5 + 2.6 * ay + 1.1) + .35 * bruit(V, 5, 3)) * lisse(.24, .40, V[:, 1]); bo = np.maximum(bo, lisse(.034, .012, np.abs(ay - .040 - .09 * lisse(-.15, .45, V[:, 1]))) * lisse(.24, .32, Z) * lisse(.40, .15, V[:, 1])); bo = np.maximum(bo, lisse(.35, .7, np.cos(Z * 52)) * lisse(.485, .53, Z) * lisse(.10, .0, V[:, 1])); bo = np.maximum(bo, .8 * lisse(.35, .65, np.cos(np.arctan2(V[:, 0], -V[:, 1] - .05) * 8)) * lisse(.15, .07, Z)); bo = np.maximum(bo, .7 * lisse(.45, .75, bruit(V, 8, 21))); ba = bo * (1 - pr) + ba * pr
        c = peint(ba, V, k); re = math.sin(2 * math.pi * t / 1.7) * souffle; gm = np.exp(-(((V[:, 1] - .50) / .30) ** 2)); W = V.copy(); W[:, 0] *= 1 + .040 * re * gm; W[:, 2] += (.040 * re * (V[:, 2] - .28) + 0) * gm + bob * np.clip(V[:, 1] - .15, 0, 2) ** 1.6
        o = s.B; m = bpy.data.meshes.new('corps_pn'); m.vertices.add(n); m.vertices.foreach_set('co', W.ravel().astype(np.float32)); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype=np.int32)); m.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); m.update(calc_edges=True); m.materials.append(M_PN); v = o.data; o.data = m; bpy.data.meshes.remove(v); couleurs(o, c); repos(o, V)
        for e, o, c_ in s.Y: o.rotation_euler = (reg[1], 0, reg[0]); e.rotation_euler = (0, 0, c_ * .80)
        if s.cou != k:
            for i, (o, _) in enumerate(s.A): couleurs(o, peint(s.ba[i], s.RP + V3(0, 0, 3.3 * i), k, 1))
            s.cou = k
        an = s.an[:MB]
        for (o, ve), (P, up, L) in zip(s.A, K):
            u = np.linspace(0, 1, NB); C = np.stack([np.interp(u * L[-1], L, P[:, j]) for j in range(3)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; N = np.tile(np.asarray(up, float), (NB, 1)) if np.ndim(up) == 1 else np.stack([np.interp(u * L[-1], L, up[:, j]) for j in range(3)], 1); N -= (N * T).sum(1, keepdims=True) * T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; S = np.cross(T, N); rr_ = rayon(u * LB) * (1 + .05 * np.sin(u * 150)); X = C[:, None] + rr_[:, None, None] * (S[:, None] * np.cos(an)[None, :, None] * 1.02 + N[:, None] * (np.sin(an) * np.where(np.sin(an) > 0, .74, 1.))[None, :, None]); bouge(o, X.reshape(-1, 3))
            iq = (np.linspace(.035, .985, s.SU) ** 1.08 * (NB - 1)).astype(int); b = C[iq][:, None] + N[iq][:, None] * (rr_[iq] * .60)[:, None, None] + S[iq][:, None] * (np.array([-1, 1])[None, :] * (rr_[iq] * .40)[:, None])[..., None] + T[iq][:, None] * (np.array([0, 1])[None, :] * (rr_[iq] * .36)[:, None])[..., None]; z = (rr_[iq] * .36 + .0008)[:, None, None, None]; Y = b[:, :, None] + z * (S[iq][:, None, None] * s.VS[None, None, :, :1] + T[iq][:, None, None] * s.VS[None, None, :, 1:2] + N[iq][:, None, None] * s.VS[None, None, :, 2:]); bouge(ve, Y.reshape(-1, 3))
# ---------------------------------------------------------------- bras
JB = np.random.default_rng(5).random((8, 40)); NC = 120; SB_ = np.linspace(0, LB, NC)
def racine(i, R, pos, h=0.): a = (i + .5) / 8 * 2 * math.pi; return R @ V3(.150 * math.sin(a), -.06 - .150 * math.cos(a), .075 + h) + pos
def lissage(X, k=9): p = k // 2; return np.stack([np.convolve(np.pad(X[:, j], p, 'edge'), np.ones(k) / k, 'valid') for j in range(3)], 1)
def au_fond(i, n, C, cap, t, zs, br=1., L=LB, curl=1.):   # tracé du bras n° i posé sur le sable, pour le n-ième appui
    r = lambda k: JB[i, (n * 7 + k) % 40]; a = (i + .5) / 8 * 2 * math.pi + .45 * (r(0) - .5); th0 = a; sg = 1 if JB[i, 3] > .5 else -1; s = np.maximum(0, SB_ * L / LB - .62); u = s / (L - .62); th = th0 + (.35 + .5 * r(1)) * np.sin(2.1 * s + 6.28 * r(2)) * lisse(0, .8, s) + sg * curl * (2.2 + 3.5 * r(4)) * lisse(.62, 1.05, u) + .10 * np.sin(1.3 * t + 3 * s + i) * u; ca, sa = math.cos(cap), math.sin(cap); dx, dy = np.sin(th), -np.cos(th); wx, wy = dx * ca - dy * sa, dx * sa + dy * ca; ds = np.r_[0, np.diff(s)]; o = V3(math.sin(th0) * .52 * br, -math.cos(th0) * .52 * br, 0); x = C[0] + o[0] * ca - o[1] * sa + np.cumsum(wx * ds); y = C[1] + o[0] * sa + o[1] * ca + np.cumsum(wy * ds); return np.c_[x, y, zs(x, y) + rayon(SB_) * .78 + .035 * np.maximum(0, np.sin(4.2 * s + 9 * r(5) + .5 * t)) * lisse(.1, .5, u) * (1 - u)]
def ramper(t, chemin, zs, h=.30, St=.95, L=LB, ap=.70, leve=.30, d=0.):   # chemin(d) -> (x, y, cap) ; d : distance parcourue ; les appuis restent fixes au sol
    x, y, cap = chemin(d); pos = V3(x, y, zs(x, y) + h + .018 * math.sin(2 * math.pi * d / St * 2)); q = qz(cap) @ qx(.20 + .03 * math.sin(1.7 * t)); R = np.array(q.to_matrix()); B = []
    for i in range(8):
        ph = d / St + (i * 3 % 8) / 8; n = math.floor(ph); fr = ph - n
        def pas_(n): dm = (n + ap / 2 - (i * 3 % 8) / 8) * St; cx, cy, ch = chemin(dm); return au_fond(i, n, (cx, cy), ch, t, zs, L=L)
        X = pas_(n)
        if fr > ap: w = (fr - ap) / (1 - ap); w = w * w * (3 - 2 * w); X = X * (1 - w) + pas_(n + 1) * w + V3(0, 0, 1) * (leve * math.sin(math.pi * w) * lisse(.3, 1.4, SB_) * (1 - .45 * SB_ / LB))[:, None]
        B.append((raccord(X, racine(i, R, pos), pos), V3(0, 0, -1)))
    return q, pos, B
def raccord(X, b, pos, haut=.13):   # de la racine au point d'appui : une arche souple
    k = lisse(.0, 1., SB_ / .66); j = int(np.searchsorted(SB_, .66)); p1 = X[j]; dr = p1 - b; dr[2] = 0; nd = np.linalg.norm(dr) + 1e-9; m1 = b + dr / nd * min(.24, nd * .45) + V3(0, 0, haut * .7); A_ = bezier([tuple(b), tuple(m1), tuple((m1 + p1) / 2 + V3(0, 0, .03)), tuple(p1)], j + 1); Y = np.concatenate([A_, X[j + 1:]]); Y[1:-1] = lissage(Y, 9)[1:-1]; Y[0] = b; return Y
