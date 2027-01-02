# Nadine, araignée de Darwin, version documentaire : python nadine_nature.py sortie/ plan mode images   (plans proches : 1 unité = 1 cm ; plans larges : 1 unité = 40 cm)
import sys, re as re_
from arthro import *
VUE = sys.argv[2]; P_, PRISE = re_.match(r'(.*?)(\d*)$', VUE).groups(); PRISE = int(PRISE or 0)   # n_face2 = deuxième prise : même scène, autre angle, autre moment
GRAND = P_ in ('n_large', 'n_riviere', 'n_fil', 'n_dessous')
studio.BR = (.47, .57, .48) if GRAND else (.34, .45, .28)
PLANS = dict(
 n_large=dict(cl='large', p=(-7, -52, 9.5), c=(2, 20, 11), f=33, d=.02, fl=(0, 0, 0), sc='fleuve'),
 n_riviere=dict(cl='large', p=(-4.2, -12.5, 7.6), c=(.35, 0, 8.85), f=48, d=.04, fl=(0, 0, 9), sc='fleuve'),
 n_fil=dict(cl='large', p=(-36, -34, 17), c=(3, 4, 9.5), f=36, d=.02, fl=(0, 0, 10), sc='fleuve'),
 n_dessous=dict(cl='large', p=(-6.6, -6.4, 6.6), c=(.55, 0, 9.0), f=41, d=.03, fl=(0, 0, 9), sc='fleuve'),
 n_ecorce=dict(cl='moyen', p=(-10.2, -5.6, 4.6), c=(0, -.1, .42), f=66, d=.07, fl=(-.2, -.4, .6), sc='branche'),
 n_face=dict(cl='gros', p=(-1.3, -9.4, 1.9), c=(0, -.9, .62), f=80, d=.055, fl=(-.05, -1.05, .5), sc='branche'),
 n_dos=dict(cl='gros', p=(-4.2, 4.6, 5.4), c=(0, .30, .85), f=92, d=.055, fl=(-.1, .5, 1.05), sc='branche'),
 n_lance=dict(cl='moyen', p=(-13.5, -4.2, .8), c=(0, -2.1, 1.75), f=54, d=.07, fl=(0, -.3, .7), sc='bout'),
 n_accroche=dict(cl='moyen', p=(-6.5, -12.5, 1.4), c=(-.9, 0, .30), f=62, d=.07, fl=(0, 0, 0), sc='feuille'),
 n_traverse=dict(cl='moyen', p=(-3.6, -14.5, -1.4), c=(-.2, 0, -.55), f=50, d=.07, fl=(0, 0, -.6), sc='fil'),
 n_toile=dict(cl='moyen', p=(-4.4, -11.6, 1.2), c=(.2, 0, .28), f=58, d=.07, fl=(0, -.5, .3), sc='toile'),
 n_tisse=dict(cl='moyen', p=(3.8, -9.6, 3.0), c=(.1, 0, 3.75), f=60, d=.065, fl=(0, -.5, 3.8), sc='toile'),
 n_choc=dict(cl='moyen', p=(-5.0, -15.0, .4), c=(1.2, 0, 1.0), f=46, d=.07, fl=(1.0, -.3, 1.0), sc='toile'),
 n_repas=dict(cl='gros', p=(5.6, -10.4, 3.4), c=(.05, -.3, .75), f=56, d=.06, fl=(0, -.6, 0), sc='toile'),
 n_macro=dict(cl='gros', p=(-1.6, -6.6, .5), c=(0, 0, -.22), f=82, d=.05, fl=(0, 0, 0), sc='fil'),
 n_insectes=dict(cl='moyen', p=(-4, -24, 1.5), c=(0, 0, 1.6), f=56, d=.08, fl=(0, -1, 0), sc='air'))
AUTRES = dict(   # prises supplémentaires : aucune image ni aucun cadrage repris ; t0 = moment de l'action
 n_face2=dict(p=(2.6, -8.6, 1.1), f=88, t0=1.5), n_face3=dict(p=(-2.0, -8.7, .6), f=92, t0=3.), n_face4=dict(p=(.6, -8.2, .9), f=116, t0=.8), n_face5=dict(p=(4.6, -7.6, 2.4), f=78, t0=5.), n_face6=dict(p=(-2.4, -9.8, 3.6), f=64, t0=2.2),
 n_dos2=dict(p=(3.6, 5.0, 4.6), f=90, t0=1.), n_dos3=dict(p=(-2.3, -1.0, 8.2), c=(0, .15, .8), f=84, t0=2.5), n_dos4=dict(p=(.8, 6.4, 3.4), f=84, t0=4.), n_ecorce2=dict(p=(9.6, -5.0, 5.6), f=68, t0=.35), n_ecorce3=dict(p=(-5.6, -10.0, 6.4), f=72, t0=.6),
 n_large2=dict(p=(7, -40, 14), c=(-2, 20, 9), f=32, t0=1.5), n_large3=dict(p=(-3, -52, 4.5), c=(1, 20, 9), f=36, t0=2.6), n_large4=dict(p=(0, -44, 24), c=(0, 30, 4), f=34, t0=3.6),
 n_lance2=dict(p=(12.5, -5.5, 2.6), t0=.8), n_lance3=dict(p=(-7.5, 6.5, 4.2), c=(0, -3.0, 1.6), f=46, t0=1.6),
 n_toile2=dict(p=(4.8, -11.0, -2.4), t0=2.), n_toile3=dict(p=(-3.5, 11.5, 1.5), t0=4.), n_toile4=dict(p=(-7.5, -18., 3.), f=44, t0=5.5), n_toile5=dict(p=(6.2, -8.4, 2.2), f=68, t0=7.),
 n_riviere2=dict(p=(5.2, -11.5, 10.6), t0=1.), n_riviere3=dict(p=(.6, -13.0, 13.4), c=(.1, 0, 8.95), f=50, t0=2.5), n_riviere4=dict(p=(9.5, -9., 8.2), f=56, t0=4.), n_dessous2=dict(p=(5.5, -7.2, 6.2), t0=1.6), n_dessous3=dict(p=(7.6, -4.2, 6.9), c=(0, 0, 9.0), f=46, t0=3.2),
 n_tisse2=dict(p=(-2.0, -9.8, 3.4), c=(2.3, 0, 1.9), f=50, t0=3.2), n_tisse3=dict(p=(6.4, -9.2, -1.4), c=(2.5, 0, -.2), f=50, t0=5.4), n_choc2=dict(p=(7.5, -12.5, 3.8), c=(2.0, 0, 1.6), f=48, t0=.35), n_choc3=dict(p=(-2., 13.5, 1.6), c=(1.6, 0, 1.3), t0=1.1),
 n_insectes2=dict(p=(5, -23, 3.5), t0=.2), n_insectes3=dict(p=(-11, -19, 2.4), t0=.7), n_accroche2=dict(p=(-2., -13.2, -1.4), f=70, t0=1.3), n_fil2=dict(p=(-8, -46, 7), c=(2, 4, 11), f=38, t0=1.), n_fil3=dict(p=(24, -32, 20), c=(-4, 6, 11), t0=1.6), n_fil4=dict(p=(4, -58, 12), c=(0, 4, 13), f=40, t0=3.),
 n_traverse2=dict(p=(3.8, -12.5, 1.6), c=(.5, 0, -.5), f=48, t0=.1), n_traverse3=dict(p=(-6.9, -11.5, -2.8), c=(.8, 0, -.6), f=48, t0=.25), n_macro2=dict(p=(2.2, -6.0, -.9), f=76, t0=.9), n_repas2=dict(p=(-6.0, -9.4, -.6), t0=2.4))
AU = AUTRES.get(VUE, {}); T0 = AU.get('t0', 0.); PLAN = P_
if PRISE: PLANS[PLAN] = dict(PLANS[PLAN], **{k: v for k, v in AU.items() if k in 'pcf'})
PC = PLANS[PLAN]; SC = PC['sc']; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9)
from darwin import *
PLAN = P_
C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); LC = float(np.linalg.norm((C0 - P0)[:2]))
br2 = lambda x, y, e, g: bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), e, g).reshape(np.shape(x))
def donnees(m):
    n = len(m.vertices); V = np.empty(n * 3, np.float32); m.vertices.foreach_get('co', V); c = np.empty(n * 4, np.float32); m.color_attributes['teinte'].data.foreach_get('color', c); f = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', f); return V.reshape(-1, 3), f.reshape(-1, 4), c.reshape(-1, 4)[:, :3]
def base_y(d, tour): d = np.asarray(d, float) / np.linalg.norm(d); a = np.cross(d, V3(0, 0, 1) if abs(d[2]) < .95 else V3(1, 0, 0)); a /= np.linalg.norm(a); b = np.cross(a, d); c, s = math.cos(tour), math.sin(tour); return np.stack([a * c + b * s, d, b * c - a * s], 1)
def maille_v(nom, V, F, c, mats, im=None):
    m = bpy.data.meshes.new(nom); F = np.asarray(F); m.vertices.add(len(V)); m.vertices.foreach_set('co', np.asarray(V, np.float32).ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', (np.arange(len(F)) * F.shape[1]).astype(np.int32)); m.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); [m.materials.append(x) for x in mats]
    if im is not None: m.polygons.foreach_set('material_index', np.asarray(im, np.int32))
    m.update(); a = m.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(len(V))].ravel().astype(np.float32)); return m
class Repere:   # force la zone recalculée à couvrir (u0, u1, v0, v1) de l'image, -1..1
    def __init__(s, u0=-1.02, u1=1.02, v0=-1.02, v1=1.02): w = 18 / PC['f'] * 5; s.o = maille('repere', np.array([tuple(bpy.context.scene.camera.matrix_world @ Vector((u * w, v * w * 9 / 16, -5))) for u in (u0, u1) for v in (v0, v1)]), [(0, 1, 3, 2)], M_SO); s.o.visible_camera = s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = s.o.visible_transmission = False
# ---------------------------------------------------------------- matières
M_SO = realiste(matiere_attr('berge', .95), .8, 5, 9, .4, 1.); brume(M_SO); M_EC = realiste(matiere_attr('tronc_t', .9), 2.5, 14, 30, .35, 1.); brume(M_EC); M_ECB = mat_nu(m_mele('ecorce', (.075, .060, .045), (.24, .20, .155)), .9); grain(M_ECB, 1.6, .9); brume(M_ECB)
M_VG = m_vegetal('vg', .38, .36); TA = [(.030, .085, .018), (.055, .125, .026), (.10, .17, .040), (.15, .20, .055)]
M_FI = matiere('soie', (.90, .92, .90), .22, Specular_IOR_Level=.8, Emission_Color=(.92, .96, .92, 1), Emission_Strength=.22)
M_FM = matiere('soie_m', (.80, .79, .72), .30, Specular_IOR_Level=.6, Subsurface_Weight=.25)
# ---------------------------------------------------------------- fils de soie
class Fils:   # paquet de courbes recalculables ; X : (n, k, 3)
    def __init__(s, X, r, nom='fils', mat=None):
        s.X = np.asarray(X, float); n, k = s.X.shape[:2]; h = s.h = bpy.data.hair_curves.new(nom); h.add_curves([k] * n); h.position_data.foreach_set('vector', s.X.ravel().astype(np.float32)); r = np.broadcast_to(np.asarray(r, float).reshape(-1, 1) if np.ndim(r) == 1 else r, (n, k)); h.points.foreach_set('radius', r.ravel().astype(np.float32)); h.materials.append(mat or M_FI); s.o = bpy.data.objects.new(nom, h); col.objects.link(s.o)
    def pose(s, X, r=None):
        s.h.position_data.foreach_set('vector', np.asarray(X).ravel().astype(np.float32))
        if r is not None: s.h.points.foreach_set('radius', np.broadcast_to(r, s.X.shape[:2]).ravel().astype(np.float32))
        s.h.update_tag()
class Toile:   # toile géométrique (plan XZ), déformable ; r0 : début de la spirale, r1 : fin, pas : écart des tours
    def __init__(s, NR, RT, pas, r0, ep, r1=None, centre=(0, 0, 0), anc=(), moyeu=5, trou=.02):
        s.c = V3(*centre); s.NR, s.RT = NR, RT; g = np.random.default_rng(4); s.an = np.sort((np.arange(NR) + .20 * g.normal(size=NR)) / NR * 2 * np.pi); s.ex = RT * (1 + .05 * g.normal(size=NR)); A = []
        A += [np.linspace(s.pt(i, .10 * r0 / 2), s.pt(i, s.ex[i]), 24) for i in range(NR)]; s.ray = Fils(A, .0040 * ep, 'rayons'); L = []; ec = r0 * .55 / moyeu
        for j in range(moyeu):
            for i in range(NR): r = r0 * .10 + ec * j; L.append(np.linspace(s.pt(i, r + ec * i / NR), s.pt(i + 1, r + ec * (i + 1) / NR), 5))
        j = 0; r1 = r1 or RT * .97
        while r0 + pas * j < RT:
            r = r0 + pas * j + .10 * pas * g.normal(); j += 1
            for i in range(NR):
                if g.random() < trou or r < r1[0] if isinstance(r1, tuple) else (g.random() < trou or r > min(r1, s.ex[i] * .97)): continue
                if r > s.ex[i] * .97: continue
                a, b = s.pt(i, r + pas * i / NR), s.pt(i + 1, r + pas * (i + 1) / NR); u = np.linspace(0, 1, 5)[:, None]; L.append(a * (1 - u) + b * u + (s.c - (a + b) / 2) * .035 * 4 * u * (1 - u))
        s.spi = Fils(L, .0028 * ep, 'spirale'); E_ = [s.pt(i, s.ex[i]) for i in range(NR)]; s.cad = Fils([np.linspace(E_[i], E_[(i + 1) % NR], 5) for i in range(NR)], .0062 * ep, 'cadre'); X = []
        for a in anc: k = int(np.argmin([np.linalg.norm(e - V3(*a)) for e in E_])); u = np.linspace(0, 1, 5)[:, None]; X.append(E_[k] * (1 - u) + V3(*a) * u - V3(0, 0, 1) * u * (1 - u) * .04 * np.linalg.norm(V3(*a) - E_[k]))
        s.pon = Fils(X, .0085 * ep, 'ponts') if X else None; s.F = [f for f in (s.ray, s.spi, s.cad, s.pon) if f]; s.t = 0.; s.choc = []; s.ob = [f.o for f in s.F]
    def pt(s, i, r): a = s.an[i % s.NR]; return s.c + V3(math.cos(a) * r, 0, math.sin(a) * r - .025 * r * math.sin(a))
    def dep(s, X):   # déplacement au temps courant : souffle du vent et chocs
        q = X - s.c; r = np.sqrt(q[..., 0] ** 2 + q[..., 2] ** 2) / s.RT; m = np.clip(1 - r * r, 0, 1); D = np.zeros_like(X); t = s.t; D[..., 1] = s.RT * m * (s.vent * (.010 * math.sin(1.7 * t) + .005 * math.sin(3.3 * t + 1)) + s.vent * .0025 * np.sin(2.9 * t + 7 * r)); D[..., 2] = s.RT * m * s.vent * .003 * math.sin(2.3 * t + 2)
        for (x, z), l, dy, dz in s.choc: e = np.exp(-((X[..., 0] - x) ** 2 + (X[..., 2] - z) ** 2) / l ** 2) * (.25 + .75 * m); D[..., 1] += dy * e; D[..., 2] += dz * e
        return D
    vent = 1.
    def pose(s, t): s.t = t; [f.pose(f.X + s.dep(f.X)) for f in s.F]
    def sur(s, p): p = np.asarray(p, float); return p + s.dep(p)
# ---------------------------------------------------------------- décor lointain des plans proches : rivière et forêt floues
if not GRAND:
    RA = [rameau(M_VG, rq, TA, 14, 1., (.26, .10), (.12, .09, .06), .25, 1.) for _ in range(5)]; PA = [fronde(M_VG, rq, TA[1:], 34, 1., .34, .62, True) for _ in range(3)]; ZE = -13. if SC != 'air' else -5.; LR = 20.
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; w = (x - C0[0]) * la[0] + (y - C0[1]) * la[1]; b = br2(x, y, .05, 2); m = 9 * np.sin(q * .022) * lisse(20, 90, q); return ZE - 3 + 6.5 * lisse(LR - 2, LR + 6, np.abs(w - m) + 5 * b) + 1.2 * b + 14 * lisse(110, 190, q)
    zs = lambda x, y: float(relief(x, y)); sol(relief, 260, 200, lambda V: mx(T1((.05, .045, .02), len(V)), T1((.10, .13, .035), len(V)), .5 + .5 * bruit(V, .5, 1)), M_SO, 60., 1.5); M_EA = matiere('eau', (.030, .042, .026), .06, IOR=1.33, Specular_IOR_Level=.55); grain(M_EA, .9, .25); brume(M_EA); maille('eau', np.array([(-320, -120, ZE), (320, -120, ZE), (320, 420, ZE), (-320, 420, ZE)], float), [(0, 1, 2, 3)], M_EA); mea = lambda q: 9 * math.sin(q * .022) * float(lisse(20, 90, np.array(q)))
    for i in range(64):
        q = 14 + 130 * (i / 63) ** 1.35; c = -1 if i % 2 else 1; w = mea(q) + c * (LR + 1 + 9 * rq.random()); p = C0 + dc * q + la * w; H = 20 + 16 * rq.random(); z0 = zs(p[0], p[1])
        if i % 5 == 2:
            t_ = (p[0] - c * la[0] * 3, p[1] - c * la[1] * 3, z0 + H * .75); tronc_([(p[0], p[1], z0 - 1), (p[0], p[1], z0 + H * .4), t_], .55, .40, M_ECB, 24, 9, .06)
            for j in range(17): a = 6.283 * j / 17; e = .9 * rq.random(); pose_r(PA[j % 3], t_, (math.cos(a), math.sin(a), .75 - 1.0 * e), 8 + 3 * rq.random(), rq)
            continue
        t_ = V3(p[0], p[1], z0 + H) - la * c * 4; tronc_([(p[0], p[1], z0 - 1), (p[0] + .5 * rq.normal(), p[1], z0 + H * .5), tuple(t_)], .75, .28, M_ECB, 26, 9, .08); [buisson(t_[0] + 3.5 * rq.normal(), t_[1] + 3.5 * rq.normal(), z0 + H * h, 5.5, 4.5, RA, rq, 46, 3.4) for h in (.45, .66, .82, .97)]
    for i in range(120): q = 10 + 130 * rq.random() ** 1.5; c = -1 if i % 2 else 1; w = mea(q) + c * (LR - .5 + 5 * rq.random()); p = C0 + dc * q + la * w; buisson(p[0], p[1], max(ZE + .5, zs(p[0], p[1])), 3.2, 3.4, RA, rq, 34, 2.6)
    for i in range(70): q = 150 + 50 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * 190; buisson(p[0], p[1], ZE + 2 + 30 * rq.random(), 10, 9, RA, rq, 22, 8)
# ---------------------------------------------------------------- fleuve : 25 m de large, forêt de Madagascar
else:
    ZE = 0.; LR = 31.; RA = [rameau(M_VG, rq, TA, 15, 1., (.24, .085), (.14, .12, .09), .22, 1.05) for _ in range(4)]; PA = [fronde(M_VG, rq, TA[1:], 30, 1., .34, .62, True) for _ in range(2)]; mea = lambda y: 26 * np.sin(np.clip(np.asarray(y, float) - 25, 0, 400) * .011)
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); b = br2(x, y, .10, 2); w = np.abs(x - mea(y)); return -1.8 + 3.0 * lisse(LR - 2.5, LR + 2.5, w + 1.8 * b) + 9 * lisse(LR + 8, LR + 110, w) + .5 * b + .12 * br2(x, y, .7, 5)
    zs = lambda x, y: float(relief(x, y)); sol(relief, 420, 420, lambda V: mx(mil(V, A3(.055, .038, .022), A3(.12, .085, .048), .5 + .5 * bruit(V, .6, 1)), T1((.05, .075, .02), len(V)), lisse(.8, 1.8, V[:, 2])), M_SO, 120., 1.5)
    M_EA = matiere('eau', (.030, .040, .024), .035, IOR=1.33, Specular_IOR_Level=.62); grain(M_EA, .55, .10); brume(M_EA); g = np.linspace(-1, 1, 360); g = np.sign(g) * np.abs(g) ** 1.8 * 300; X, Y = np.meshgrid(g, g + 40, indexing='ij'); W_ = np.c_[X.ravel(), Y.ravel(), 0 * X.ravel()]; W_[:, 2] = .030 * bruit(W_ * A3(1, 1.6, 1), .55, 1) + .016 * bruit(W_, 1.7, 4); I = np.arange(360 * 360).reshape(360, 360); peau('eau', W_, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), T1((.03, .04, .024), len(W_)), None, M_EA)
    def arbre_t(genre, g):
        r = np.random.default_rng(g); V, F, C, IM = [], [], [], []; k = 0; H = 10.
        def aj(v, f, c, i): nonlocal k; V.append(v); F.append(np.asarray(f) + k); C.append(c); IM.append(np.full(len(f), i)); k += len(v)
        def bois(P, ra, n=16, m=7): t = tuyau(P, ra, n, m); aj(t, f_tuyau(n, m), mil(t, A3(.16, .125, .095), A3(.36, .31, .25), .5 + .5 * bruit(t, 2.5, 2)), 0)
        D_ = [donnees(m) for m in RA]
        def feuilles_(o, R, n, e, plat=.6):
            for _ in range(n): d = r.normal(size=3); d /= np.linalg.norm(d); p = o + d * R * V3(1, 1, plat) * r.random() ** .4; v, q, c = D_[r.integers(4)]; aj(v @ base_y(d + V3(0, 0, .35) + r.normal(size=3) * .4, r.normal()).T * e * (.7 + .6 * r.random()) + p, q, c * (.65 + .6 * r.random() + .25 * d[2]), 1)
        if genre == 'feuillu':
            cx, cy = r.normal(size=2) * .7; h = .48 + .14 * r.random(); bois([(0, 0, -.5), (cx * .3, cy * .3, H * h * .5), (cx, cy, H * h)], ([0, .06, 1], [.42, .22, .15]), 26, 10)
            for i in range(9): a = 2.4 * i + .5 * r.normal(); R = 1.5 + 1.7 * r.random(); e = V3(cx + R * math.cos(a), cy + R * math.sin(a), H * (.66 + .30 * r.random() - .035 * R)); o = V3(cx, cy, H * h * (.80 + .2 * r.random())); bois([tuple(o), tuple((o + e) / 2 + V3(0, 0, -.25)), tuple(e)], ([0, 1], [.11, .03]), 12, 6); feuilles_(e, 1.25, 62, .85)
        elif genre == 'bas': [feuilles_(V3(*(r.normal(size=2) * 2.6), 1.6 + 1.6 * r.random()), 2.4, 60, 1.9, .8) for _ in range(6)]
        elif genre == 'ravinala':   # arbre du voyageur : éventail de grandes feuilles
            bois([(0, 0, -.5), (.1, 0, 2.2), (0, 0, 4.4)], ([0, 1], [.24, .20]), 14, 9)
            for i in range(19):
                a = -1.25 + 2.5 * i / 18; d = V3(math.sin(a), .06 * r.normal(), math.cos(a)); b = V3(.22 * math.sin(a), 0, 4.2 + .2 * math.cos(a)); m = b + d * 2.6; bois([tuple(b), tuple(b + d * 1.4), tuple(m)], ([0, 1], [.085, .045]), 8, 5); v, f = limbe(3.1 * (.85 + .3 * r.random()), .46, .25, .30 + .3 * r.random(), 12); f = np.asarray(f); nz = np.cross(d, V3(0, 1, 0)); M = np.stack([V3(0, 1, 0), d, np.cross(V3(0, 1, 0), d)], 1); v2 = v @ M.T; v2[:, 2] -= .10 * (v[:, 1] / 3) ** 2 * abs(math.sin(a)) * 3; aj(v2 + m, f, T1(TA[2] if i % 3 else TA[3], len(v)) * (.8 + .4 * r.random()), 1)
        else:
            bois([(0, 0, -.5), (.35, 0, 4), (.9 * r.random(), .3, 8.0)], ([0, 1], [.17, .12]), 26, 8); t = V[-1].mean(0) * 0 + V3(*bezier([(0, 0, -.5), (.35, 0, 4), (.45, .3, 8.0)], 5)[-1]); D2 = [donnees(m) for m in PA]
            for i in range(20): a = 2.4 * i; d = V3(math.cos(a), math.sin(a), .95 - 1.3 * i / 20); v, q, c = D2[i % 2]; aj(v @ base_y(d, .3 * r.normal()).T * (2.6 + .6 * r.random()) + t, q, c * (.8 + .4 * r.random()), 1)
        return maille_v(genre, np.concatenate(V) / H, np.concatenate(F), np.concatenate(C), [M_EC, M_VG], np.concatenate(IM))
    AR = dict(feuillu=[arbre_t('feuillu', i) for i in range(3)], ravinala=[arbre_t('ravinala', 5)], palme=[arbre_t('palme', 7)], bas=[arbre_t('bas', 11 + i) for i in range(2)])
    def libre(x, y, m=4): q = (V3(x, y, 0) - P0) @ dc; w = abs((V3(x, y, 0) - P0) @ la); return not (math.hypot(x - P0[0], y - P0[1]) < 9 or (0 < q < LC * .85 and w < q * 18 / PC['f'] + m))
    for i in range(1500):   # deux rives
        y = -70 + 330 * rq.random() ** 1.15; c = -1 if i % 2 else 1; e = 62 * rq.random() ** 1.6; x = float(mea(y)) + c * (LR + 2.2 + e); g = 'ravinala' if (e < 14 and rq.random() < .16) else 'palme' if rq.random() < .10 else 'feuillu'; h = dict(feuillu=30 + 26 * rq.random(), ravinala=17 + 8 * rq.random(), palme=24 + 14 * rq.random())[g]
        if libre(x, y, 9): inst(AR[g][rq.integers(len(AR[g]))], (x, y, zs(x, y) - .3), (.04 * rq.normal(), .04 * rq.normal() - c * .05 * (e < 10), 6.28 * rq.random() if g != 'ravinala' else .5 * rq.normal()), (h, h, h))
    for i in range(1500): y = -70 + 300 * rq.random() ** 1.2; c = -1 if i % 2 else 1; e = 26 * rq.random() ** 2; x = float(mea(y)) + c * (LR + .3 + e); h = 9 + 9 * rq.random(); libre(x, y, 6) and inst(AR['bas'][i % 4 // 2], (x, y, zs(x, y) - .5), (0, 0, 6.28 * rq.random()), (h, h, h * (.8 + .5 * rq.random())))
    n = 26000; y = -60 + 170 * rq.random(n) ** 1.3; c = np.where(rq.random(n) < .5, -1, 1); x = mea(y) + c * (LR - 1.2 + 4 * rq.random(n)); z = relief(x, y); g = z > -.3; herbes(x[g], y[g], z[g], .8 + 1.6 * rq.random(g.sum()), [(.075, .125, .030), (.13, .18, .045), (.20, .20, .07)], M_VG, rq, .035, .5, 'rive')
# ---------------------------------------------------------------- branche moussue
def branche_(P, r0, r1, n=1100, m=220, nom='branche'):   # écorce crevassée, lichens gris-vert
    V = tuyau(P, ([0, .02, .97, 1], [r0 * .6, r0, r1, r1 * .5]), n, m); C = np.repeat(bezier(P, n), m, 0); W = V * A3(1.6, .55, 1.6); k = 1 + .10 * bruit(W, 2.2, 3) + .07 * np.abs(bruit(W, 5.5, 5)) - .10 * lisse(.25, .55, np.abs(bruit(W, 3.4, 7))) + .03 * bruit(V, 14, 2) - .075 * lisse(.16, .02, np.abs(bruit(V * A3(1, .22, 1), 5.5, 8))) - .035 * lisse(.14, .02, np.abs(bruit(V * A3(1, .3, 1), 12, 9))); V = C + (V - C) * k[:, None]; c = mil(V, A3(.050, .036, .026), A3(.19, .145, .105), .5 + .7 * bruit(W, 4, 1)); c = mx(c, T1((.028, .020, .015), len(V)), .75 * lisse(.14, .02, np.abs(bruit(V * A3(1, .22, 1), 5.5, 8)))); c = mx(c, T1((.030, .022, .016), len(V)), .8 * lisse(.30, .6, np.abs(bruit(W, 3.4, 7)))); li = lisse(.18, .42, bruit(V, 1.5, 11) + .25 * bruit(V, 7, 12)); c = mx(c, mil(V, A3(.24, .25, .19), A3(.40, .40, .31), .5 + .6 * bruit(V, 11, 4)), .8 * li); return peau(nom, V, np.array(f_tuyau(n, m)), c, None, M_BR)
M_BR = realiste(matiere_attr('branche', .92, Specular_IOR_Level=.2), 3, 26, 60, .45, .9) if not GRAND else None; RB_ = .86
if SC in ('branche', 'bout'):
    PB = [(-1.2, 22, -4.6), (.2, 9, -1.6), (0, 0, -RB_), (-.05, -5.5, -1.3), (.7, -13, -3.8)] if SC == 'branche' else [(-1.5, 24, -5.0), (.2, 9, -2.2), (0, 1.0, -RB_ * .8), (.02, -1.9, -.42)]; branche_(PB, RB_ * 1.5 if SC == 'branche' else 1.2, RB_ * .75 if SC == 'branche' else .20); CB = bezier(PB, 400)
    def cen(y): i = int(np.argmin(np.abs(CB[:, 1] - y))); return CB[i]
    n = 1500; j = rq.integers(120, 330, size=n); a = .9 * rq.normal(size=n); g = bruit(CB[j] * 1. + np.c_[np.sin(a), 0 * a, np.cos(a)], .8, 5) > .12; g &= np.abs(CB[j][:, 1]) > 2.0; j, a = j[g], a[g]; B = CB[j] + np.c_[np.sin(a), 0 * a, np.cos(a)] * (RB_ * (1.02 if SC == 'branche' else .8)); herbes(B[:, 0], B[:, 1], B[:, 2], .10 + .22 * rq.random(len(B)), [(.10, .16, .04), (.17, .21, .07), (.24, .25, .13)], M_VG, rq, .012, .8, 'mousse')
    for y, s_ in (((8.5, 1), (-10.5, 1)) if SC == 'branche' else ((8.5, 1),)): c_ = cen(y); tronc_([tuple(c_), tuple(c_ + V3(1.6 * s_, .6, 1.6)), tuple(c_ + V3(3.8 * s_, .2, 4.6))], .30, .10, M_ECB, 16, 8, .15); [pose_r(RA[i % 5], tuple(c_ + V3(3.8 * s_, .2, 4.6) * (.6 + .08 * i)), rq.normal(size=3) + V3(s_, 0, .3), 4.5, rq) for i in range(7)]
def feuille_g(L, l, coul, n=40, m=17):   # grande feuille vernissée à nervures
    u = np.linspace(0, 1, n); v = np.linspace(-1, 1, m); U_, V_ = np.meshgrid(u, v, indexing='ij'); w = l * np.sin(np.pi * np.clip(U_ * .94 + .03, 0, 1)) ** .75 * (1.1 - .45 * U_); ne = np.abs(np.sin((U_ * 9 - np.abs(V_) * 1.6) * np.pi)); X = np.c_[(V_ * w).ravel(), (U_ * L).ravel(), (.16 * l * np.abs(V_) ** 1.3 - .20 * L * U_ ** 2 + .012 * L * (1 - ne ** .3) * -1 + .03 * L * np.sin(7 * U_ + 2 * V_)).ravel()]; c = mx(T1(coul, X.shape[0]), T1(A3(*coul) * 2.1 + .02, X.shape[0]), np.maximum(.8 * lisse(.10, .0, np.abs(V_)), .35 * lisse(.25, .0, ne)).ravel()); return X, np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]), c
M_FE = m_vegetal('fe', .28, .28, voile=False)
# ---------------------------------------------------------------- lumière
def soleil(force, coul, haut, az, ang=.012): so = bpy.data.lights.new('sol', 'SUN'); so.energy = force; so.color = coul; so.angle = ang; o = bpy.data.objects.new('sol', so); col.objects.link(o); d = -(dc * math.cos(az) + la * math.sin(az)) * math.cos(haut) - V3(0, 0, math.sin(haut)); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return o
if GRAND: ciel((.40, .47, .38), (.74, .87, 1.), 1.3); soleil(8.0, (1, .90, .72), 1.0, 1.55 if PLAN != 'n_fil' else 2.7, .02); camera(PC, dict(n_large=(80, 620), n_fil=(60, 480)).get(PLAN, (45, 420)))
else:
    ciel((.10, .14, .07), (.80, .98, 1.12), 1.1); av = -dc * 5; cl_ = C0 + av - la * 4 + V3(0, 0, 6); ar = C0 + dc * 6.5 + la * 4.5 + V3(0, 0, 6.5); lampe(tuple(cl_), tuple(C0), 2.4, 950, (1, .95, .86)); lampe(tuple(ar), tuple(C0), 2.4, 650, (1, .90, .70)); soleil(3.2, (1, .86, .62), .62, .9, .02); camera(PC, (60, 420))
    cadre(RA, rq, PC['f'], dict(n_ecorce=[(-1.15, 1.10, 4)], n_face=[(1.28, 1.2, 2)], n_lance=[(-1.16, -1.16, 3)], n_toile=[(1.16, 1.10, 4)], n_choc=[(-1.14, -1.10, 4)], n_insectes=[(1.10, 1.05, 5), (-1.12, -1.08, 4)], n_traverse=[(1.15, 1.10, 4)]).get(PLAN if VUE != 'n_choc2' else '', []), .6)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); FX = {}; SOLO = PLAN in ('n_large', 'n_fil', 'n_accroche', 'n_macro', 'n_insectes')
D_ = Darwin(.06 if GRAND else 1.) if not SOLO else None; I3 = np.eye(3); mat = lambda q: np.array(q.to_matrix())
PAT = [(c, k) for c in (-1, 1) for k in range(4)]
if SC == 'fleuve' and PLAN in ('n_riviere', 'n_dessous'): FX['to'] = Toile(38, 2.05, .040, .20, .62 if PLAN == 'n_riviere' else .55, centre=(0, 0, 9), anc=[(-34, 5, 17), (34, 7, 16), (-33, 3, 9.5), (2.2, 1, .2), (-3.0, .5, .2)], moyeu=5); D_.r.scale = (.030,) * 3
if PLAN == 'n_fil': FX['f'] = Fils(np.zeros((1, 200, 3)), .02, 'pont')
if PLAN == 'n_large':
    M_OI = matiere('aigrette', (.88, .88, .84), .6); FX['oi'] = []
    for i in range(5): e = vide('oi'); e.rotation_mode = 'QUATERNION'; bosse('c', (.22, .85, .20), M_OI, e, (0, 0, 0)); tube('cou', [(0, -.7, .05), (0, -1.1, .28), (0, -1.05, .02), (0, -1.5, .10)], .07, M_OI, e); tube('pat', [(0, .6, 0), (0, 1.7, -.05)], .035, matiere('po', (.03, .03, .03), .6), e); u = np.linspace(0, 1, 14); FX['oi'].append((e, [(maille('ail', np.array([(0, 0, 0)] * 42, float), [(a * 3 + b, a * 3 + 3 + b, a * 3 + 4 + b, a * 3 + 1 + b) for a in range(13) for b in range(2)], M_OI, e), c) for c in (-1, 1)], rq.random(4)))
if SC == 'toile' and not GRAND:
    ANC = [(-32, 3, 17), (33, 4, 14), (-30, 0, -9), (31, 2, -8), (-34, 2, 4)]; FX['to'] = Toile(30, 17., .46, 1.75, 1., centre=(0, 0, 0), anc=ANC, r1=(4.55,) if PLAN == 'n_tisse' else None)
    MG = matiere('rosee', (1, 1, 1), .02, Transmission_Weight=1., IOR=1.33); X = FX['to'].spi.X; k = rq.choice(len(X), 120 if PLAN != 'n_repas' else 60); FX['ro'] = [(bosse('rosee', (.016 + .018 * rq.random(),) * 3, MG, None, tuple(X[i, 2])), X[i, 2]) for i in k if np.linalg.norm(X[i, 2]) > 1.6]
if PLAN == 'n_choc': FX['li'] = Libellule(((.030, .045, .030), (.20, .24, .08)))
if PLAN == 'n_tisse': FX['f'] = Fils(np.zeros((2, 12, 3)), .0045, 'fil_neuf'); FX['sp'] = Fils(np.zeros((40, 5, 3)), .0042, 'spire')
if PLAN == 'n_traverse': FX['f'] = Fils(np.zeros((1, 160, 3)), .011, 'pont')
if PLAN == 'n_lance': FX['f'] = Fils(np.zeros((5, 120, 3)), .0065, 'jet')
if PLAN == 'n_accroche':
    M_R = realiste(matiere_attr('rameau', .85), 3, 26, 60, .4, .7); P = [(9, 5, 5.5), (5, 2.2, 2.8), (1.7, .4, .9), (.9, .1, .25)]; V = tuyau(P, ([0, 1], [.30, .10]), 90, 16); peau('rameau_g', V * 1., np.array(f_tuyau(90, 16)), mil(V, A3(.07, .05, .035), A3(.20, .16, .11), .5 + .6 * bruit(V, 3, 2)), None, M_R); FX['fe'] = []
    for i, (p, d, L, l, c) in enumerate((((.95, .1, .28), (-1, -.25, -.28), 3.3, .95, (.045, .12, .026)), ((1.5, .3, .75), (-.35, -.7, .75), 2.9, .85, (.06, .14, .03)), ((2.6, .9, 1.35), (-.2, -.9, -.55), 3.0, .9, (.040, .105, .024)), ((3.6, 1.4, 2.0), (-.5, -.5, 1.), 3.2, .95, (.07, .15, .035)), ((4.8, 2.1, 2.7), (.3, -1, -.3), 3.1, .9, (.045, .12, .026)))): X, F, c_ = feuille_g(L, l, c); e = vide('fe'); e.location = p; o = peau('feuille', X, F, c_, e, M_FE); e.rotation_mode = 'QUATERNION'; q = Matrix(base_y(d, (.15, -.4, .5, .2, -.3)[i]).tolist()).to_quaternion(); e.rotation_quaternion = q; FX['fe'].append((e, q, i))
    FX['f'] = Fils(np.zeros((1, 160, 3)), .010, 'fil')
if PLAN == 'n_macro':
    FX['f'] = Fils(np.zeros((9, 240, 3)), .0075, 'brins', M_FM); MG = matiere('goutte', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33); W, F = sphere_q(60, 80); FX['g'] = (peau('goutte', W * .3, F, T1((1, 1, 1), len(W)), None, MG), W); FX['pe'] = [(bosse('g', (r_,) * 3, MG, None, (0, 0, 0)), x, r_) for x, r_ in ((-2.1, .045), (-1.62, .035), (-1.18, .060), (-.70, .030), (.62, .035), (.98, .055), (1.42, .030), (1.85, .050), (2.3, .04))]
if PLAN == 'n_repas':
    M_PQ = matiere('paquet', (.46, .44, .38), .6, Subsurface_Weight=.2); grain(M_PQ, 26, .5); e = FX['pq'] = vide('pq'); f_ = lambda P: smin(ell(P, (0, 0, 0), (.62, .40, .40)), ell(P, (.62, 0, .02), (.34, .24, .24)), .15) + .03 * bruit(P.reshape(-1, 3), 4, 2).reshape(P.shape[:-1]); V, F = sculpte(f_, (-.9, -.6, -.6), (1.2, .6, .6), .03); maille_np('paquet', V, np.asarray(F), M_PQ, e); n = 620; u = np.linspace(0, 2 * np.pi, 40); L = []
    for i in range(n): x = -.62 + 1.5 * rq.random(); r = (.41 * math.sqrt(max(0, 1 - (x / .64) ** 2)) if x < .42 else .25 * math.sqrt(max(0, 1 - ((x - .62) / .36) ** 2)) + .02) + .025; tl = .16 * rq.normal(); L.append(np.c_[x + tl * r * np.cos(u + 6 * rq.random()), r * np.cos(u), r * np.sin(u)])
    FX['tr'] = Fils(L, .0022, 'emballage', M_FM); FX['tr'].o.parent = e; MAL = m_aile('aile_p', 9.); [setattr(aile(e, 1.9, .5, MAL), 'rotation_euler', a) for a in ((.4, .5, .25), (-.5, -.35, -.2))]; FX['f'] = Fils(np.zeros((14, 10, 3)), .0020, 'nappe')
if PLAN == 'n_insectes':
    FX['li'] = [Libellule(((.030, .045, .030), (.20, .24, .08))), Libellule(((.10, .030, .012), (.36, .10, .030)), .92)]; FX['ep'] = [(Ephemere(.95 + .3 * rq.random()), rq.random(6)) for _ in range(7)]; M_MO = matiere('mouch', (.05, .04, .03), .6); MW = m_aile('aile_m', 30., (.5, .5, .45), .35); FX['mo'] = []
    for i in range(70): e = vide('m'); bosse('m', (.045, .13, .045), M_MO, e, (0, 0, 0)); a = [aile(e, .26, .10, MW, n=6, m=3) for _ in range(2)]; a[1].scale = (-1, 1, 1); FX['mo'].append((e, a, rq.random(8)))
if SC == 'fleuve': Repere(*dict(n_riviere=(-1.02, 1.02, -1.02, 1.02), n_dessous=(-1.02, 1.02, -1.02, 1.02), n_large=(-.95, .75, .05, .75), n_fil=(-1.02, 1.02, -.35, .72))[PLAN])
elif PLAN not in ('n_ecorce', 'n_face', 'n_dos'): Repere()
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
# ---------------------------------------------------------------- poses
R_T = mat(qx(math.pi / 2))   # sur la toile : tête en bas, dos vers la caméra
def moyeu(t, to, pos=V3(0, -.42, .45), jeu=1., ech=1., rap=0.):   # immobile au centre, pattes sur les rayons
    b = to.sur(to.c + V3(0, 0, 0)); R = R_T @ mat(qz(.05 * math.sin(.7 * t) * jeu)); o = b + pos * ech; o = o + V3(0, .10 * rap, 0) * ech; P = {}
    for c, k in PAT:
        a = (.36, .92, 1.62, 2.66)[k] + .03 * c * math.sin(k * 3.); r = (2.75, 2.45, 1.45, 2.1)[k]; l = jeu * max(0, math.sin(.95 * t + 1.9 * k + 2.4 * c)) ** 14; p = to.c + V3(c * math.sin(a) * r, 0, -math.cos(a) * r + .15) * ech; P[c, k] = to.sur(p) + V3(0, -.30 * l, .16 * l) * ech
    if ech == 1: D_.pose(t, R, o, P, abdo=.10 + .02 * math.sin(1.1 * t))
    else: pose_ech(t, R, o, P, ech)
def pose_ech(t, R, o, P, k): D_.pose(t, R, V3(0, 0, 0), {a: (p - o) / k for a, p in P.items()}, abdo=.1); D_.r.location = tuple(o)
def posee(t, y0=0., sens=1, h=.44, tang=0., av=0., leve=None, ouv=1., z0=None):   # posée sur la branche ; sens = 1 : tête vers -Y
    c0 = cen(y0); u = cen(y0 - .8) - cen(y0 + .8); pit = math.atan2(u[2], -u[1]); R = mat(qz(0 if sens > 0 else math.pi)) @ mat(qx(-(pit if sens > 0 else -pit) + tang)); rb = RB_ if SC == 'branche' else .62; o = c0 + V3(0, 0, rb + h) if z0 is None else z0; P = {}
    for c, k in PAT:
        y = (-1.95, -1.35, -.45, .95)[k] * ouv - .05 * c; q = cen(y0 + sens * y); r_ = rb * (1.0 if SC == 'branche' else np.interp(y0 + sens * y, [-1.9, .8, 3], [.42, .95, 1.4])); th = c * sens * (.75, 1.05, 1.25, 1.0)[k]; P[c, k] = q + V3(math.sin(th) * r_, 0, math.cos(th) * r_ + .02)
    if leve: [P.__setitem__(a, P[a] + V3(*d)) for a, d in leve.items()]
    return R, o, P
fil_sag = lambda x, x0, f, L=30.: -f * np.where(x < x0, (x + L) / (x0 + L), (L - x) / (L - x0))
def pose(t):
    if 'to' in FX: FX['to'].choc = []
    if PLAN == 'n_ecorce':
        l = E(t, (.9, 0), (1.25, 1), (1.6, 1), (2.0, 0)); R, o, P = posee(t, h=.30 + .10 * E(t, (.7, 0), (1.3, 1)), ouv=.80 + .12 * E(t, (.9, 0), (2.0, 1)), leve={(-1, 0): (-.25 * l, -.45 * l, .55 * l), (1, 1): (.1 * E(t, (1.5, 0), (1.7, 1), (2.0, 0)), 0, .25 * E(t, (1.5, 0), (1.7, 1), (2.0, 0)))}); D_.pose(t, R, o, P, abdo=-.05, palpes=.7); return
    if PLAN == 'n_face': l = .5 + .5 * math.sin(1.9 * t); R, o, P = posee(t, h=.46 + .03 * math.sin(1.3 * t), tang=-.05, leve={(1, 0): (.12, -.30 * l, .35 * l)}); D_.pose(t, R @ mat(qz(.05 * math.sin(.9 * t))), o, P, palpes=1.8, croc=.8 * E(t, (.8, 0), (1.3, 1), (2.0, .3)) + .2); return
    if PLAN == 'n_dos': R, o, P = posee(t, h=.42); D_.pose(t, R, o + V3(0, .04 * math.sin(1.1 * t), .03 * math.sin(1.6 * t)), P, abdo=-.03 + .05 * math.sin(1.0 * t), abdz=.05 * math.sin(.8 * t), souffle=1.8); return
    if PLAN == 'n_lance':
        k = E(t, (0, .55), (.7, 1)); R, o, P = posee(t, y0=-.75, sens=-1, h=.62 + .30 * k, tang=-.42 * k, ouv=.95); D_.pose(t, R, o, P, abdo=.55 * k + .04 * math.sin(2 * t), palpes=.6); s0 = D_.filiere(); u = np.linspace(0, 1, 120); X = []
        for j in range(5): L = 2 + 13 * E(t, (0, .25), (2.0, 1)); s_ = u * L; X.append(np.c_[s0[0] + s_ * (.10 * math.sin(j)) * u + .10 * j * u * np.sin(1.4 * s_ - 5 * t + j), s0[1] - s_ * (.97 - .02 * j), s0[2] + .10 * s_ + .010 * s_ ** 1.7 + u * (.16 + .05 * j) * np.sin(1.05 * s_ - 6.0 * t + .5 * j) + .05 * j * u * s_ * .2])
        FX['f'].pose(X); return
    if PLAN == 'n_accroche':
        k = E(t, (0, 0), (1.45, 1)); te = E(t, (1.55, 0), (2.0, 1)); vib = te * .10 * math.exp(-2.2 * max(0, t - 2.0)) * math.sin(17 * (t - 1.9)); e, q, _ = FX['fe'][0]
        for e, q, i in FX['fe']: e.rotation_quaternion = q @ qx(.03 * math.sin(2.1 * t + 1.7 * i) + (.14 * te + .6 * vib if i == 0 else 0)) @ qy(.04 * math.sin(1.7 * t + i))
        e, q, _ = FX['fe'][0]; M = np.array(e.rotation_quaternion.to_matrix()); att = V3(*e.location) + M @ V3(.10, 2.5, -.20 * 3.3 * (2.5 / 3.3) ** 2 + .03); b = att + (1 - k) * V3(-5.0, -.8, 2.6 + .8 * math.sin(3 * t)); s0 = V3(-26, -3, 3.4 + .4 * math.sin(1.3 * t) * (1 - te)); u = np.linspace(0, 1, 160)[:, None]; w = (1 - te) * (1.8 * np.sin(math.pi * u) * V3(0, .2, -1) + (.5 * np.sin(13 * u - 6 * t) * V3(0, 0, 1) + .3 * np.sin(17 * u - 5 * t) * V3(.5, 1, 0)) * (.3 + u) * np.minimum(1, (1 - u) * 14 + (1 - k)))
        FX['f'].pose((s0 * (1 - u) + b * u + w + vib * .8 * np.sin(math.pi * u * 6) * V3(0, 0, 1) * (1 - u))[None]); return
    if PLAN == 'n_traverse':
        v = 3.2; T_ = .52; A = v * T_ * .31; x0 = -4.6 + v * t; f = .35 + .04 * math.sin(2 * math.pi * t / T_ * 2); X = np.linspace(-30, 30, 160); X = np.sort(np.r_[X[:-1], x0]) if 0 else X; zf = lambda x: fil_sag(np.asarray(x, float), x0, f); FX['f'].pose(np.c_[X, 0 * X, zf(X) + .02 * np.sin(1.2 * X - 9 * t)][None]); R = np.stack([V3(0, -1, 0), V3(-1, 0, 0), V3(0, 0, -1)], 1); o = V3(x0 - .5, 0, float(zf(x0)) - 1.02 + .03 * math.sin(2 * math.pi * t / T_ * 2)); P = {}
        for c, k in PAT: of, le = foulee(t / T_ + (.5 if (k + (c > 0)) % 2 else 0) + .06 * k, A, .30); x = o[0] + (2.35, 1.55, .35, -1.25)[k] + .10 * c - of; P[c, k] = V3(x, -.03 * c, float(zf(x)) - le + .01)
        D_.pose(t, R @ mat(qx(.10)), o, P, abdo=-.10 + .03 * math.sin(12 * t), abdz=.03 * math.sin(2 * math.pi * t / T_)); return
    if PLAN == 'n_toile': FX['to'].pose(t); [setattr(o, 'location', tuple(FX['to'].sur(p))) for o, p in FX['ro']]; moyeu(t, FX['to']); return
    if PLAN == 'n_tisse':   # elle avance de rayon en rayon et colle le fil avec ses filières
        to = FX['to']; to.pose(t); [setattr(o, 'location', tuple(to.sur(p))) for o, p in FX['ro']]; n = to.NR; pa = 2 * math.pi / n; T_ = .62; a0 = math.pi / 2 + .62 - pa * t / T_; ph = (t / T_) % 1; rf = 4.15; r_ = 3.95; ce = lambda a, r: to.sur(to.c + V3(math.cos(a) * r, 0, math.sin(a) * r)); av = pa * (lisse(.0, .8, np.array(ph)) - ph); a = a0 - float(av); o = ce(a, r_ - .55) + V3(0, -.52, 0); rad = V3(math.cos(a), 0, math.sin(a)); tg = V3(math.sin(a), 0, -math.cos(a)); y_ = rad * .80 - tg * .60; y_ /= np.linalg.norm(y_); z_ = V3(0, -1, 0); x_ = np.cross(y_, z_); dab = math.exp(-((ph - .93) / .10) ** 2) + math.exp(-((ph + .07) / .10) ** 2); R = np.stack([x_, y_, z_], 1); P = {}
        k0 = math.floor((a - to.an[0]) / pa)
        for c, k in PAT:
            l = V3(c * (.9, 1.6, 1.45, .75)[k], (-2.5, -1.7, -.35, 1.35)[k], 0); w = o + R @ l; q = w - to.c; ang = math.atan2(q[2], q[0]); rr = math.hypot(q[0], q[2]); j = int(np.argmin(np.abs(np.angle(np.exp(1j * (to.an - (ang + a * 0))))))); i2 = to.an[j]; prox = V3(math.cos(i2) * rr, 0, math.sin(i2) * rr); u = (t / T_ * 1. + .13 * k + (.5 if c > 0 else 0)) % 1; lv = math.sin(math.pi * min(1, u / .3)) if u < .3 else 0; m_ = lisse(.0, 1., np.array(abs(((ang - i2) / pa)) * 2)); P[c, k] = to.sur(to.c + prox * (1 - float(m_)) + q * V3(1, 0, 1) * float(m_)) + V3(0, -.35 * lv - .02, 0)
        fi_a = ce(math.floor((a0) / pa) * pa + pa, rf); D_.pose(t, R, o, P, abdo=-.10 - .42 * dab); s0 = D_.filiere(); u = np.linspace(0, 1, 12)[:, None]; FX['f'].pose([fi_a * (1 - u) + s0 * u, fi_a * (1 - u) + s0 * u + V3(0, .0, .002)]); L = []
        for i in range(40): a1 = math.floor(a0 / pa) * pa + pa * (1 + i); u5 = np.linspace(0, 1, 5); L.append([ce(a1 + pa * z, rf - .12 * 4 * z * (1 - z) + .46 * (i + z) / n) for z in u5])
        FX['sp'].pose(L); return
    if PLAN == 'n_choc':
        to = FX['to']; ti = .62; x, z = 3.1, 2.3; u = max(0, t - ti); a = 2.6 * math.exp(-1.25 * u) * math.sin(6.4 * u + .0) if u > 0 else 0.; a = a + (.55 * (1 - math.exp(-3 * u))) ; to.choc = [((x, z), 5.2, a, -.35 * (1 - math.exp(-3 * u)))] + ([((x, z), 1.5, .5 * a, 0)]); to.pose(t); [setattr(o, 'location', tuple(to.sur(p))) for o, p in FX['ro']]; li = FX['li']; c = to.sur(V3(x, 0, z)); d = V3(-.42, .90, -.10); d /= np.linalg.norm(d); q0 = qz(math.atan2(d[0], -d[1])); vol = V3(x, 0, z) - d * 17 * max(0, ti - t)
        if t < ti: li.pose(t, q0 @ qx(.05), vol + V3(0, -.35, .12 * math.sin(9 * t)), 1.)
        else: k = E(t, (ti, 0), (ti + .35, 1)); q1 = qy(-.55 + .10 * math.sin(7 * u) * math.exp(-.5 * u)) @ qx(1.35); li.pose(t, q0.slerp(q1, k), c + V3(0, -.34, 0), (.8 * math.exp(-.7 * u) + .10) * (.4 + .6 * abs(math.sin(4.5 * u))), pend=.3 * math.sin(6 * u) * math.exp(-.8 * u))
        moyeu(t, to, jeu=.3, rap=E(t, (ti, 0), (ti + .12, 1), (ti + .7, .3))); return
    if PLAN == 'n_repas':   # elle fait tourner sa proie et l'enveloppe de soie
        to = FX['to']; to.vent = .5; to.pose(t); [setattr(o, 'location', tuple(to.sur(p))) for o, p in FX['ro']]; b = to.sur(V3(0, 0, 0)); pc = b + V3(.05, -.40, -.95); FX['pq'].location = tuple(pc); FX['pq'].rotation_euler = (2.6 * t, .06 * math.sin(3 * t), .12); R = mat(qy(math.pi)) @ R_T @ mat(qx(.10)); R = np.stack([V3(1, 0, 0), V3(0, .10, -1), V3(0, -1, -.10)], 1); R[:, 1] /= np.linalg.norm(R[:, 1]); R[:, 2] = np.cross(R[:, 0], R[:, 1]); o = b + V3(0, -.55 + .02 * math.sin(4 * t), 1.05); P = {}
        for c, k in PAT:
            if k < 2: a = (.42, 1.05)[k]; r = (2.4, 2.2)[k]; P[c, k] = to.sur(o * V3(1, 0, 1) + V3(c * math.sin(a) * r, 0, math.cos(a) * r + .3))
            elif k == 2: w = 6.2 * t + (0 if c < 0 else math.pi); P[c, k] = pc + V3(c * (.62 + .10 * math.sin(w)), -.18 + .20 * math.cos(w), .22 * math.sin(w))
            else: w = 9.0 * t + (0 if c < 0 else math.pi); P[c, k] = pc + V3(c * .30, -.42 - .10 * math.cos(w), .25 + .30 * math.sin(w))
        D_.pose(t, R, o, P, abdo=-.32 + .05 * math.sin(9 * t), abdz=.07 * math.sin(4.5 * t)); s0 = D_.filiere(); X = []
        for j in range(14): w = -.5 + 1.0 * j / 13; e_ = pc + V3(w, -.36, -.05 + .05 * math.sin(3 * j)); u = np.linspace(0, 1, 10)[:, None]; X.append(s0 * (1 - u) + e_ * u + V3(0, -.10, 0) * np.sin(np.pi * u))
        FX['f'].pose(X); return
    if PLAN == 'n_macro':   # une goutte tombe sur le fil : il s'étire, rebondit, et tient
        ti = .75; u = max(0, t - ti); f = 0. if u <= 0 else .62 * (1 - math.exp(-9 * u) * math.cos(13 * u)) if u < 4 else .62; f = f if u <= 0 else .50 * (1 - math.exp(-2.6 * u) * math.cos(12.5 * u)) ; xg = .05; X = np.linspace(-6, 6, 240); z = -f * np.exp(-np.abs(X - xg) / 2.3) * (1 + .0 * X) + f * math.exp(-6 / 2.3) + .006 * np.sin(3 * X - 7 * t) + (.03 * math.exp(-2 * u) * np.sin(9 * np.abs(X - xg) - 40 * u) if u > 0 else 0); X_ = []
        for j in range(9): a = 6.283 * j / 9; r_ = .015 if j else 0.; X_.append(np.c_[X, r_ * np.cos(a + 5.0 * X), z + r_ * np.sin(a + 5.0 * X)])
        FX['f'].pose(X_); zi = lambda x: float(np.interp(x, X, z)); [setattr(o, 'location', (x, -.004, zi(x) - r_ * .35)) for o, x, r_ in FX['pe']]; o, W = FX['g']; zt = zi(xg); R0 = .25
        if u <= 0: zg = .10 + R0 + 4.9 * 8 * (ti - t) ** 2 + (ti - t) * 3.0; V = W * R0 * V3(.95, .95, 1.08)
        else: s_ = .16 * math.exp(-3 * u) * math.cos(19 * u); zg = zt + R0 * .10 - .20 * E(u, (0, -1.4), (.16, 1)); V = W * R0 * V3(1 + s_, 1 + s_, 1 - 1.6 * s_); V[:, 0] *= 1 - .10 * lisse(.0, 1., W[:, 2]); V[:, 2] += .05 * lisse(.6, 1, W[:, 2])
        bouge(o, V + V3(xg, 0, zg)); return
    if PLAN == 'n_insectes':
        for i, li in enumerate(FX['li']):
            if i == 0: p = lambda s: V3(-8.5 + 5.6 * s + .5 * math.sin(2 * s), 1.0 + .8 * math.sin(1.3 * s), 2.3 + .7 * math.sin(1.7 * s))
            else: p = lambda s: V3(6.8 - 3.0 * s + .8 * math.sin(2.1 * s), 5 - 1.6 * s, 5.0 - .8 * s + .35 * math.sin(2.6 * s))
            d = p(t + .06) - p(t - .06); li.pose(t, qz(math.atan2(d[0], -d[1])) @ qx(-.12 * d[2]), p(t), 1., ph=2.1 * i)
        for ep, h in FX['ep']: s = 1.9 * t + 6.28 * h[0]; p = V3(-6.5 + 13 * h[1] + .8 * math.sin(.8 * s), -3 + 8 * h[2], -2.2 + 7 * h[3] + 1.1 * math.sin(1.6 * s) + .3 * t); ep.pose(t, qz(6.28 * h[4] + .5 * math.sin(s)) @ qx(-.75), p, 1., ph=6 * h[5])
        for e, a, h in FX['mo']: s = 2.6 * t; p = V3(-9 + 18 * h[0], -5 + 18 * h[1], -3.2 + 8.5 * h[2]) + V3(math.sin(s * (1 + h[3]) + 6 * h[4]), math.cos(s * (1 + h[5]) + 6 * h[6]), .7 * math.sin(1.7 * s * (1 + h[7]) + 6 * h[3])) * .75; e.location = tuple(p); e.rotation_euler = (.2, 0, 6.28 * h[6] + s * .4); [setattr(w, 'rotation_euler', (0, (-1, 1)[j] * .9 * math.sin(80 * t + 6 * h[2]), 0)) for j, w in enumerate(a)]
        return
    if PLAN in ('n_riviere', 'n_dessous'): FX['to'].vent = 1.3; FX['to'].pose(t); moyeu(t, FX['to'], ech=.030, jeu=1.); return
    if PLAN == 'n_fil':
        S0, T1_ = V3(-37.5, -17, 12.6), V3(30.5, 20, 16.5); k = E(t, (-.4, 0), (2.35, 1)); te = E(t, (2.35, 0), (2.75, 1)); u = np.linspace(0, 1, 200); s_ = u * k; w = (1 - te); X = S0 + (T1_ - S0) * s_[:, None]; X[:, 2] += -3.2 * (1 - .45 * te) * np.sin(np.pi * u) * k + w * u * (1.5 * np.sin(6.5 * s_ - 3.5 * t) + .6 * np.sin(15 * s_ - 6 * t)) + te * .25 * math.exp(-1.6 * max(0, t - 2.6)) * np.sin(3 * np.pi * u) * math.sin(14 * t); X[:, 1] += w * u * 1.8 * np.sin(5 * s_ - 3 * t + 1); d = np.linalg.norm(X - P0, axis=1); FX['f'].pose(X[None], (d * .00052)[None]); return
    if PLAN == 'n_large':
        for i, (e, W, h) in enumerate(FX['oi']):
            x = -26 + 7.0 * t + 3.4 * i + 2 * h[0]; e.location = (x, 46 + 5 * h[1] + 2 * i, 15 + 1.5 * h[2] + .3 * i + .25 * math.sin(6 * t + i)); e.rotation_quaternion = qz(math.pi / 2 - .15); b = .55 * math.sin(2 * math.pi * 2.0 * t + 5 * h[3]); u = np.linspace(0, 1, 14); co_ = 1 - .75 * u ** 2.2
            for o, c in W: x_ = np.cos(b * (1 + .5 * u)) * 1.9 * u; z_ = np.sin(b * (1 + .5 * u) - .3 * u * math.cos(2 * math.pi * 2.0 * t + 5 * h[3])) * 1.9 * u; bouge(o, np.stack([np.c_[c * x_, -.38 * co_ + .22 * u ** 2, z_], np.c_[c * x_, 0 * u + .1 * u ** 2, z_ + .05 * co_], np.c_[c * x_, .42 * co_ + .25 * u ** 2, z_]], 1).reshape(-1, 3))
        return
AV2 = set(o.name for o in bpy.data.objects); pose(T0 + (0. if MODE == 'animal' else 40 / 24)); ACTEURS += [o for o in bpy.data.objects if o.name not in AV2]
rendu(lambda t: pose(t + T0), ACTEURS, ombre=.45, marge=.07)
