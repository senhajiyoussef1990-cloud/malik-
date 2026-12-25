# Oiseaux réalistes : corps couvert de vraies plumes (lames), ailes et queue articulées, bec, pattes, serres
from studio import *
import studio
def m_plume(nom, rug=.5, **k): return matiere_attr(nom, rug, **k)
CT = np.array([0, .30, .62, .86, 1.]); CW = np.array([.55, .95, 1., .74, .16]); CU = np.array([-1, -.5, 0, .5, 1.])
def _faces(n, a=5, b=5):
    f = np.array([(i * b + j, i * b + j + 1, (i + 1) * b + j + 1, (i + 1) * b + j) for i in range(a - 1) for j in range(b - 1)]); return (f[None] + (np.arange(n) * a * b)[:, None, None]).reshape(-1, 4)
def maille_np(nom, V, F, mat, parent=None):
    m = bpy.data.meshes.new(nom); m.vertices.add(len(V)); m.vertices.foreach_set('co', V.ravel().astype(np.float32)); F = np.asarray(F); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype=np.int32)); m.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); m.update(calc_edges=True); o = bpy.data.objects.new(nom, m); col.objects.link(o); m.materials.append(mat); o.parent = parent; return o
def couleurs(o, c): at = o.data.color_attributes.get('teinte') or o.data.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[np.clip(c, 0, 2), np.ones(len(c))].ravel().astype(np.float32))
class Plumage:
    """plumes de contour posées sur une surface. teinte(P, t, u) : couleur selon l'endroit, la position le long (t) et en travers (u) de la plume"""
    def __init__(s, nom, V, F, mat, teinte, nb, L, larg, sens, parent=None, chauve=None, courbe=.8, leve=.03, dessous=(.03, .03, .03)):
        F = oriente(V - V.mean(0), F); s.V0, s.F, s.sens, s.courbe, s.leve = V, F, sens, courbe, leve; s.obj = maille_np(nom, V, F, mat, parent); couleurs(s.obj, np.tile(np.array(dessous), (len(V), 1)))
        A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); n = int(nb * (.45 + .55 * min(1, DENS))); s.tri = rng.choice(len(F), n, p=A / A.sum()); u = rng.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); s.bar = np.c_[1 - u.sum(1), u]; R = (V[F[s.tri]] * s.bar[..., None]).sum(1)
        if chauve is not None: g = ~chauve(R); s.tri, s.bar, R = s.tri[g], s.bar[g], R[g]
        n = s.n = len(R); s.R0 = R; s.L = (L(R) if callable(L) else np.full(n, L)) * (.82 + .36 * rng.random(n)); s.W = s.L * (larg(R) if callable(larg) else larg) * (.85 + .3 * rng.random(n)); s.J = rng.normal(size=(n, 3)) * .10; s.h = rng.random(n); s.ob = maille_np(nom + '_pl', np.zeros((n * 25, 3)), _faces(n), mat, parent); s.pose(V)
        t = np.tile(np.repeat(CT, 5), n); uu = np.tile(np.tile(CU, 5), n); idx = np.repeat(np.arange(n), 25); P = np.empty(len(s.ob.data.vertices) * 3, np.float32); s.ob.data.vertices.foreach_get('co', P); c = teinte(R[idx], t, uu, P.reshape(-1, 3)); c = c * (.84 + .32 * rng.random(n))[idx][:, None] * (1 - .16 * (np.abs(uu) < .1) * (t < .9))[:, None]; couleurs(s.ob, c)
    def pose(s, V, gonfle=0):
        N = normales(V, s.F); T = s.F[s.tri]; p = (V[T] * s.bar[..., None]).sum(1); n = (N[T] * s.bar[..., None]).sum(1); n /= np.linalg.norm(n, axis=1, keepdims=True); d = s.sens(s.R0) + s.J; d -= (d * n).sum(1, keepdims=True) * n; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-6; w = np.cross(n, d)
        t, u = CT[None, :, None], CU[None, None, :]; l = s.L[:, None, None]; x = l * t; lat = s.W[:, None, None] * CW[None, :, None] * u; z = (s.leve + gonfle) * l * (.25 + 1.5 * t) * (.7 + .6 * s.h[:, None, None]) - s.courbe * x * x - .55 * lat * lat / (s.W[:, None, None] + 1e-6) * .5
        q = p[:, None, None] + d[:, None, None] * x[..., None] + w[:, None, None] * lat[..., None] + n[:, None, None] * z[..., None]; s.ob.data.vertices.foreach_set('co', q.ravel().astype(np.float32)); s.ob.data.update(); s.obj.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); s.obj.data.update()
NL = 11
def lame(larg, forme='ronde', asym=0., coude=0.):   # une grande plume (rémige, rectrice), pointe vers +Y, dessus vers +Z
    t = np.linspace(0, 1, NL); w = np.where(t < .12, .18 + .82 * t / .12, 1.) * (np.sqrt(np.clip(1 - np.clip((t - .84) / .16, 0, 1) ** 2, 0, 1)) if forme == 'ronde' else np.clip(1 - np.clip((t - .62) / .38, 0, 1) ** 1.6, 0, 1)); u = np.array([-1, -.55, 0, .55, 1.]); V = np.stack([(larg * w[:, None] * (u + asym * np.abs(u)) + coude * t[:, None] ** 2.6), np.tile(t[:, None], (1, 5)), .10 * larg * (1 - np.abs(u))[None] * np.ones((NL, 1)) - .05 * t[:, None] ** 2], -1); return V.reshape(-1, 3), t, u
FL = np.array([(i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j) for i in range(NL - 1) for j in range(4)])
class Lames:   # paquet de grandes plumes dans un seul maillage ; chacune : base, direction, normale, longueur
    def __init__(s, nom, mat, defs, parent=None):   # defs : liste de (larg, forme, asym, coude, teinte(t, u) -> (n, 3))
        s.G = []; C = []
        for la, fo, asy, cou_, te in defs: V, t, u = lame(la, fo, asy, cou_); s.G.append(V); C.append(te(np.repeat(t, 5), np.tile(u, NL)) * (.92 + .16 * rng.random()))
        n = len(defs); s.o = maille_np(nom, np.concatenate(s.G), np.concatenate([FL + i * NL * 5 for i in range(n)]), mat, parent); couleurs(s.o, np.concatenate(C))
    def pose(s, B):   # B : liste de (base, dir, normale, longueur)
        X = []
        for V, (b, d, n, L) in zip(s.G, B): d = d / np.linalg.norm(d); n = n - d * np.dot(n, d); n = n / np.linalg.norm(n); x = np.cross(d, n); X.append(b + x * V[:, :1] + d * (V[:, 1:2] * L) + n * V[:, 2:] * L ** .5)
        s.o.data.vertices.foreach_set('co', np.concatenate(X).ravel().astype(np.float32)); s.o.data.update()
class Oiseau:
    """sp : corps (f, boite, pas), tête, teintes, bec, œil, ailes, queue, pattes. Repère du corps : avant = -Y, haut = +Z"""
    def __init__(s, sp):
        s.sp = sp; s.r = vide('oiseau'); s.r.rotation_mode = 'QUATERNION'; M = sp['mat']; s.Vc, F = sculpte(sp['f'], *sp['boite'], sp['pas']); s.C = Plumage('corps_o', s.Vc, F, M, sp['tc'], sp['nc'], sp['Lc'], sp['lc'], sp.get('sens', lambda P: np.tile(V3(0, 1, -.06), (len(P), 1))), s.r, chauve=(lambda P: P[:, 1] > sp['bout_nu']) if 'bout_nu' in sp else None, dessous=sp['fond'], leve=sp.get('leve', .03))
        T = s.T = vide('tete_o', s.r); s.Vt, F = sculpte(sp['ft'], *sp['boite_t'], sp['pas'] * .62); Y, R = sp['oeil']; s.H = Plumage('tete_o', s.Vt, F, M, sp['tt'], sp['nt'], sp['Lt'], .36, lambda P: (P - V3(0, -1.2 * sp['rt'], -.1 * sp['rt'])) + V3(0, .4 * sp['rt'], -.02), T, chauve=lambda P: pres_(P, Y) < R * sp.get("cil", 1.12) + .002, courbe=1.6, dessous=sp['fond_t'], leve=sp.get('leve_t', .05))
        s.bec(sp['bec'], T); s.Y = []
        for c in (-1, 1): e = vide('orb', T); e.location = (c * Y[0], Y[1], Y[2]); e.rotation_euler = (0, 0, c * sp.get('lacet', 1.15)); g = bosse('globe', (R,) * 3, sp['iris'], e, (0, 0, 0)); an = bosse('anneau', (R * 1.13, R * .55, R * 1.13), sp['cercle'], e, (0, R * .10, 0)); V, F2 = calotte(R * 1.05); p = maille('paup', V, F2, sp['paup'], e); s.Y.append((e, g, p, c))
        s.A = {}; A = sp['aile']
        for c in (-1, 1): s.A[c] = (Lames('remiges', M, A['rem'], s.r), Lames('couvertures', M, A['couv'], s.r))
        s.plis()
        s.Q = Lames('queue', M, sp['queue']['defs'], s.r); s.P = []
        for c in (-1, 1): s.P.append((maille('tarse', tuyau([(0, 0, 0), (0, 0, .2), (0, 0, .4)], ([0, 1], [.03, .03]), 20, 10), f_tuyau(20, 10), sp['m_patte']), [maille('doigt', tuyau([(0, 0, 0), (0, 0, .2), (0, 0, .4)], ([0, 1], [.03, .03]), 20, 10), f_tuyau(20, 10), sp['m_patte']) for _ in range(4)], [griffe() for _ in range(4)], c))
        for _, _, G, _ in s.P:
            for g in G: g.data.materials[0] = sp['m_griffe']
    def surf(s, y, a, off):   # point de la surface du corps à la hauteur y et à l'angle a (0 = dos, 90° = flanc)
        yy = min(y, s.sp.get('ymax', .62)); z0 = s.sp.get('zc', .02); u = np.array([math.sin(a), 0, math.cos(a)]); q = np.linspace(.03, .7, 120); P = np.array([0, yy, z0]) + q[:, None] * u; f = np.asarray(s.sp['f'](P)); k = int(np.argmax(f > 0)) if (f > 0).any() else 60; rr = q[k]
        if y > yy: rr = max(.045, rr * (1 - .75 * min(1, (y - yy) / .45)))
        return np.array([0, y, z0]) + (rr + off) * u, u
    def plis(s):   # aile repliée : chaque plume est couchée sur le corps, de sa base à sa pointe
        A = s.sp['aile']; R, B = [], []; np_, ns = A['np'], A['ns']; r_ = math.radians; y0 = A.get('y0', -.30); ras = A.get('ras', 0.); av = lambda b, t, n, L: (b, (t - b) / np.linalg.norm(t - b), n, L)   # ras : enfonce la base des plumes sous celles de l'épaule
        for j in range(np_): f = j / (np_ - 1); L = A['Lp'](f); b, n = s.surf(y0 + .26 + .10 * f, r_(82 + 14 * f), .012 + .0025 * (np_ - j)); t, n2 = s.surf(b[1] + L * .97, r_(38 + 16 * f), .012 + .0025 * (np_ - j)); R.append(av(b, t, n + n2, L))
        for j in range(ns): f = j / (ns - 1); L = A['Ls'](f); b, n = s.surf(y0 + .08 + .16 * f, r_(28 + 54 * f), .045 + .0035 * (ns - j) - .6 * ras); t, n2 = s.surf(b[1] + L * .97, r_(16 + 24 * f), .045 + .0035 * (ns - j)); R.append(av(b, t, n + n2, L))
        nc = len(A['couv']) // 2
        for q in range(2):
            for j in range(nc): f = j / (nc - 1); L = A['Lc'] * (.62 + .30 * q); b, n = s.surf(y0 - .10 + .13 * q + .10 * f, r_(24 + 74 * f), .078 + .014 * (1 - q) + .001 * (nc - j) - ras * (1.25 - .35 * q)); t, n2 = s.surf(b[1] + L * .97, r_(22 + 56 * f), .072 + .014 * (1 - q) + .001 * (nc - j) - ras * .25); B.append(av(b, t, n + n2, L))
        s.pli = (R, B)
    def bec(s, b, T):   # mandibules : coques effilées, crochet au bout
        def coque(haut):
            n, m = 22, 18; t = np.linspace(0, 1, n); L, l, h, cro = b['L'], b['l'], b['h'] if haut else b['h'] * .62, b['crochet']; V = []
            for q in t:
                k = (1 - q) ** b.get('fuse', .62) + .012; y = -L * (q if haut else q * .94); z0 = -cro * L * q ** 3.2 if haut else -.25 * cro * L * q ** 3
                for a in np.linspace(0, np.pi, m // 2): V.append((l * k * math.cos(a), y, z0 + h * k * math.sin(a) * (1 if haut else -1)))
                for a in np.linspace(np.pi, 0, m // 2): V.append((l * k * math.cos(a) * .96, y, z0 + .10 * h * k * math.sin(a) * (1 if haut else -1)))
            return np.array(V), [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]
        def peint(o, V): k = np.clip(-V[:, 1] / b['L'], 0, 1); c0, c1 = map(np.array, b['coul']); q = lisse(.10, .50, k)[:, None]; couleurs(o, c0 * (1 - q) + c1 * q)
        p = V3(*b['p']); V, F = coque(1); s.BH = maille('bec_h', V, F, b['mat'], T); s.BH.location = p; peint(s.BH, V); s.J = vide('mandibule', T); s.J.location = p; V, F = coque(0); s.BB = maille('bec_b', V, F, b['mat'], s.J); peint(s.BB, V); s.gorge = bosse('gorge', tuple(np.array([b['l'] * .62, b['L'] * .36, b['h'] * .22]) * np.array([1.15, 1.7, 2.2]) ** (b.get('gor', 1) > 1)), b.get('m_gorge', M_BOUCHE), T, p + V3(0, -.02, -.004)); s.lang = bosse('langue_o', (b['l'] * .4, b['L'] * .36, b['h'] * .10), M_LANGUE, s.J, (0, -.32 * b['L'], -.15 * b['h']))
        rv = np.random.default_rng(3)
        for k in range(b.get('soies', 0)): c = -1 if k % 2 else 1; a0 = p + V3(c * b['l'] * (.7 + .4 * rv.random()), .02, b['h'] * (.2 + .5 * rv.random())); d = V3(c * .35 * rv.random(), -1, .1 - .45 * rv.random()) * b['L'] * (.45 + .4 * rv.random()); tube('soie', [a0, a0 + d * .5 + V3(c * .01, 0, 0), a0 + d], .0016, sp_noir, T)
    def pose(s, t, q, pos, tete=((0, 0, 0), (0, 0, 0)), aile=0., batt=0., bout=0., bec=0., clig=0, regard_=(0, 0), queue=(0, 0, 0), perchoir=None, respire=1., gonfle=0, long_p=None, ecart=.0):
        """aile : 0 pliée .. 1 déployée ; batt : angle de battement ; queue : (éventail, lever, côté) ; perchoir : points des pattes (monde) ou None en vol"""
        sp = s.sp; s.r.rotation_quaternion = q; s.r.location = pos; re = math.sin(2 * math.pi * t / 1.6) * respire; V = s.Vc.copy(); g = np.exp(-((V[:, 1] / .35) ** 2)); V[:, [0, 2]] *= 1 + (.012 * re * g)[:, None]; s.C.pose(V, gonfle); s.T.location = V3(*sp['cou']) + V3(*tete[0]); s.T.rotation_euler = tete[1]; s.H.pose(s.Vt, gonfle * .6); s.J.rotation_euler = (.62 * bec, 0, 0); s.BH.rotation_euler = (-.16 * bec, 0, 0); s.lang.hide_render = s.gorge.hide_render = bec < .08
        for e, g_, p, c in s.Y: g_.rotation_euler = (regard_[1], 0, regard_[0]); p.rotation_euler = (-1.18 + 1.6 * clig, 0, 0)
        A = sp['aile']; k = aile
        for c in (-1, 1):
            m = lambda a: V3(c * a[0], a[1], a[2]); P = [m(np.array(f) * (1 - k) + np.array(d) * k) for f, d in zip(A['plie'], A['ouvert'])]; S, El, W, H = P
            def tourne(p, a, o): ca, sa = math.cos(a), math.sin(a); v = p - o; return o + V3(v[0] * ca - c * v[2] * sa, v[1], c * v[0] * sa + v[2] * ca)
            axe = lambda p: tourne(p, batt * k, S); El, W, H = axe(El), axe(W), axe(H); W2, H2 = W, tourne(H, bout * k, W); up = tourne(V3(0, 0, 1), batt * k, V3(0, 0, 0)); up2 = tourne(up, bout * k, V3(0, 0, 0)); R, B = [], []; np_, ns = A['np'], A['ns']; cote = V3(c, 0, .35) * (1 - k); cote_ = lambda j: cote * 1.0
            for j in range(np_):   # rémiges primaires, de l'intérieur vers le bout
                f = j / (np_ - 1); b = W2 * (1 - f) + H2 * f; d_o = V3(c * math.sin(A['ev'][0] + (A['ev'][1] - A['ev'][0]) * f), math.cos(A['ev'][0] + (A['ev'][1] - A['ev'][0]) * f), 0); d_o = tourne(d_o, (batt + bout) * k, V3(0, 0, 0)); d_p = V3(-c * (.05 + .02 * f), 1, A['pente'] + .045 * f); d = d_p * (1 - k) + d_o * k; R.append((b + (up2 * k + cote_(f)) * .006 * (np_ - j) - V3(0, 0, .010 * f * (1 - k)), d, up2 * k + (V3(c, 0, .30) * (1 - k)), A['Lp'](f) * (1 - (1 - k) * .04)))
            for j in range(ns):
                f = j / (ns - 1); b = El * (1 - f) + W * f; d = V3(c * .10 * f, 1, 0) * k + V3(-c * .10, 1, A['pente'] * .8) * (1 - k); d = tourne(d, batt * k, V3(0, 0, 0)); R.append((b + (up * k + cote) * (.010 * (ns - j) + .03) + V3(0, .05 * (1 - k) * (1 - f), .07 * (1 - f) * (1 - k)), d, up * k + V3(c, 0, .55) * (1 - k), A['Ls'](f)))
            nc = len(A['couv']) // 2
            for r_ in range(2):
                for j in range(nc): f = j / (nc - 1); arm = S * (1 - f / .45) + El * (f / .45) if f < .45 else (El * (1 - (f - .45) / .4) + W * ((f - .45) / .4) if f < .85 else W * (1 - (f - .85) / .15) + H2 * ((f - .85) / .15)); pli = S * (1 - f) + W * f + V3(0, .10 * r_, .10 * (1 - f)); b = pli * (1 - k) + (arm + V3(0, .05 * r_, 0)) * k; d = V3(c * .12 * f, 1, 0) * k + V3(-c * .08, 1, A['pente'] * .7) * (1 - k); d = tourne(d, batt * k, V3(0, 0, 0)); B.append((b + (up * k + cote) * (.055 + .035 * (1 - r_) + .003 * (nc - j)) * A.get('haut', 1.), d, up * k + V3(c, 0, .6) * (1 - k), A['Lc'] * (.62 + .30 * r_)))
            mc = np.array([c, 1, 1.]); e_ = k * k * (3 - 2 * k)
            if k < 1: R, B = [[(np.array(p[0]) * mc * (1 - e_) + np.array(q[0]) * e_, np.array(p[1]) * mc * (1 - e_) + np.array(q[1]) / np.linalg.norm(q[1]) * e_, np.array(p[2]) * mc * (1 - e_) + np.array(q[2]) * e_, p[3] * (1 - e_) + q[3] * e_) for p, q in zip(Pl, Op)] for Pl, Op in zip(s.pli, (R, B))]
            s.A[c][0].pose(R); s.A[c][1].pose(B)
        Q = sp['queue']; n = len(Q['defs']); ev, lev, co_ = queue; Z = []
        for j in range(n): f = (j / (n - 1) - .5) * 2; a = f * (Q['ouv'] + ev) + co_; Z.append((V3(*Q['p']) + V3(.05 * f, 0, .012 * (1 - abs(f)) * n / 2), V3(math.sin(a), math.cos(a), lev - .04 * abs(f)), V3(.25 * f, 0, 1), Q['L'](abs(f))))
        s.Q.pose(Z); M = Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4()
        for i, (ta, D_, G, c) in enumerate(s.P):
            h = np.array(M @ Vector((c * sp['hanche'][0], sp['hanche'][1], sp['hanche'][2])))
            if perchoir is None: p = np.array(M @ Vector((c * .10, sp['hanche'][1] + .32, sp['hanche'][2] - .10))); av = np.array(M.to_3x3() @ Vector((0, 1, -.15))); up_ = np.array(M.to_3x3() @ Vector((0, .2, 1)))
            else: p, av, up_ = [np.array(x, float) for x in perchoir[i]]
            ge = (h + p) / 2 + np.array(M.to_3x3() @ Vector((0, .10, -.03))); bouge(ta, tuyau([h, ge, p + up_ * .035], ([0, .3, .8, 1], [.050, sp['tarse'] * 1.05, sp['tarse'], sp['tarse'] * 1.3]), 20, 10)); la = np.cross(av, up_)
            for d_, g, (a, lg) in zip(D_, G, sp['doigts']):   # doigts qui s'enroulent sur la branche
                dr = av * math.cos(a) + la * math.sin(a) * c; e = sp.get('enroule', .55) if perchoir is not None else .9; p1 = p + dr * lg * .5 + up_ * .022; p2 = p + dr * lg * (.95 - .2 * e) - up_ * lg * .55 * e; bouge(d_, tuyau([p + up_ * .02, p1, p2], ([0, .5, .9, 1], [sp['tarse'] * 1.1, sp['tarse'] * .95, sp['tarse'] * .7, sp['tarse'] * .5]), 20, 10)); v = p2 - p1; v /= np.linalg.norm(v); g.matrix_basis = Matrix.Translation(Vector(p2)) @ Vector(v * .9 - up_ * .3).to_track_quat('-Y', 'Z').to_matrix().to_4x4(); g.scale = (sp.get('gr', .8),) * 3
def pres_(P, y): Q = P.copy(); Q[:, 0] = np.abs(Q[:, 0]); return np.linalg.norm(Q - np.array(y), axis=1)
sp_noir = matiere('soie', (.01, .009, .009), .5)
