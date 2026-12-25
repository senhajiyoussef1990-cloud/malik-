# Mimi, acarien des mousses (Archegozetes longisetosus), version documentaire : QUALITE=film python mimi_nature.py sortie plan mode images
# 1 unité = 0,6 mm environ. Animal aveugle, une seule griffe par patte, longues soies ; mousse à larges feuilles (Plagiomnium) et litière. Avant = -Y.
import os; os.environ.setdefault('EXPO', '.45')
import sys, runpy
if sys.argv[2].startswith('r_'): sys.argv[2] = sys.argv[2][2:]; sys.argv[0] = 'roger.py'; os.environ['EXPO'] = os.environ.get('EXPO_R', '.30'); _c = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roger.py'); _t = open(_c).read(); assert _t.count('; ACTEURS = [') == 1; exec(compile(_t.replace('; ACTEURS = [', '; R_.pose(0.); ACTEURS = ['), _c, 'exec'), {'__name__': '__main__', '__file__': _c}); sys.exit()   # Roger, le bousier cité par la voix : son propre décor
from arthro import *
from mathutils import Quaternion
PLANS = dict(   # d : ouverture ; mo : décor
 m_tapis=dict(cl='large', p=(-26, -58, 56), c=(1.0, 3.5, 0), f=40, d=.50, fl=(0, 0, .6)),
 m_foret=dict(cl='large', p=(-11.5, -21, 4.6), c=(.4, .5, .9), f=50, d=.22, fl=(-.2, -.5, .6)),
 m_approche=dict(cl='moyen', p=(-4.6, -9.6, 2.7), c=(.2, .3, .75), f=66, d=.12, fl=(-.1, .4, .6)),
 m_marche=dict(cl='moyen', p=(-7.6, -1.9, 1.75), c=(0, 0, .62), f=62, d=.10, fl=(-.35, 0, .55)),
 m_face=dict(cl='gros', p=(-1.25, -5.4, 1.0), c=(.04, -.6, .60), f=92, d=.060, fl=(-.04, -.95, .50)),
 m_dos=dict(cl='moyen', p=(-.7, 2.1, 6.9), c=(-.35, -.12, .3), f=50, d=.10, fl=(0, 0, .9)),
 m_contre=dict(cl='gros', p=(-3.5, -4.9, .52), c=(.10, -.10, .84), f=82, d=.07, fl=(-.15, -.5, .6)),
 m_pattes=dict(cl='gros', p=(-5.0, -2.1, 1.35), c=(-.05, -.16, .36), f=68, d=.06, fl=(-.55, -.2, .3)),
 m_griffe=dict(cl='gros', p=(-2.15, -2.75, .55), c=(-.33, -1.05, .15), f=92, d=.034, fl=(-.36, -1.22, .06)),
 m_soies=dict(cl='gros', p=(-3.3, 2.9, 2.15), c=(-.02, .22, .98), f=80, d=.05, fl=(-.22, .45, .95)),
 m_goutte=dict(cl='moyen', p=(-7.6, -5.0, 2.0), c=(.45, .0, .95), f=60, d=.11, fl=(-.2, -.3, .6)),
 m_vent=dict(cl='moyen', p=(-5.4, -6.4, 1.55), c=(.1, .05, .72), f=70, d=.09, fl=(-.2, -.4, .6)),
 m_ventg=dict(cl='gros', p=(-3.5, -2.6, .60), c=(-.32, -.30, .34), f=74, d=.045, fl=(-.66, -.6, .12)),
 m_tire=dict(cl='moyen', p=(-6.6, -2.2, 1.5), c=(0, .10, .62), f=66, d=.08, fl=(-.35, -.2, .5), roll=-1.18),
 m_terre=dict(cl='moyen', p=(-5.8, -6.6, 2.5), c=(.1, 0, .55), f=62, d=.11, fl=(-.2, -.3, .5), mo='terre'),
 m_mange=dict(cl='gros', p=(-3.2, -4.2, 1.15), c=(.10, -.95, .36), f=72, d=.055, fl=(-.12, -.92, .42), mo='terre'))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; MO = PC.get('mo', 'mousse'); studio.BR = (.050, .105, .020) if MO == 'mousse' else (.060, .052, .026)
rq = np.random.default_rng(9); GR = PC['cl'] == 'gros'
# ------------------------------------------------------------ eau
def m_eau(nom):
    m = matiere(nom, (1, 1, 1), .0, IOR=1.33, Transmission_Weight=1., Specular_IOR_Level=.5); return m
M_GO = m_eau('goutte')
def goutte(p, r, n=(0, 0, 1), plat=.80, nom='goutte'):   # goutte posée : dôme aplati, bord rentrant
    def f(W): z = W[:, 2]; k = np.where(z < 0, .55, 1.); return np.c_[W[:, :2] * (1 - .16 * np.clip(-z, 0, 1) ** 2)[:, None], z * k]
    o = bosse(nom, (r, r, r * plat), M_GO, None, p, tuple(Vector(n).to_track_quat('Z', 'Y').to_euler()), extra=f); o.visible_shadow = False; return o
# ------------------------------------------------------------ mousse
def m_mousse(nom, ech, trans):   # parois des cellules et grains de chlorophylle, lumière qui traverse
    m = m_vegetal(nom, .42, trans); n = m.node_tree; b = n.nodes['Principled BSDF']; N = n.nodes.new; L = n.links.new; b.inputs['Coat Weight'].default_value = 0; b.inputs['Specular IOR Level'].default_value = .10; b.inputs['Roughness'].default_value = .55
    tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1.35, .85, 1); L(tc.outputs['Object'], mp.inputs[0])
    v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; L(mp.outputs[0], v.inputs['Vector']); r = N('ShaderNodeMapRange'); [setattr(r.inputs[k], 'default_value', x) for k, x in ((1, .0), (2, .13), (3, .55), (4, 1.05))]; L(v.outputs['Distance'], r.inputs[0])
    g = N('ShaderNodeTexVoronoi'); g.inputs['Scale'].default_value = ech * 5.5; L(mp.outputs[0], g.inputs['Vector']); gr = N('ShaderNodeMapRange'); [setattr(gr.inputs[k], 'default_value', x) for k, x in ((1, .15), (2, .60), (3, .72), (4, 1.16))]; L(g.outputs['Distance'], gr.inputs[0])
    no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .55; no.inputs['Detail'].default_value = 5; L(tc.outputs['Object'], no.inputs['Vector']); nr = N('ShaderNodeMapRange'); [setattr(nr.inputs[k], 'default_value', x) for k, x in ((1, .3), (2, .7), (3, .70), (4, 1.28))]; L(no.outputs[0], nr.inputs[0])
    def fois(a, b_): p = N('ShaderNodeMath'); p.operation = 'MULTIPLY'; L(a, p.inputs[0]); L(b_, p.inputs[1]); return p.outputs[0]
    k = fois(fois(r.outputs[0], gr.outputs[0]), nr.outputs[0]); mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; L(at.outputs['Color'], mu.inputs[0]); L(k, mu.inputs['Scale'])
    for l in [l for l in n.links if l.from_node == at and l.to_node != mu]: q = l.to_socket; n.links.remove(l); L(mu.outputs[0], q)
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .02; L(r.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return m
M_F1, M_F2 = m_mousse('feuille_m', 7.5, .46), m_mousse('feuille_v', 6.5, .48)
TV = [(.070, .165, .016), (.105, .215, .022), (.150, .245, .030), (.060, .135, .020)]
def largeur(t): return np.clip(np.minimum((t * 3.2 + .16), 1) * np.clip(1 - t, 0, 1) ** .50 * 1.12, 0, 1)   # feuille ovale à pointe courte
XC, YB, LG, WG = 1.05, 11., 21., 4.3   # grande feuille où marche Mimi : nervure en x = XC, pointe vers -Y
def G(x, y):
    X = np.asarray(x, float) - XC; y = np.asarray(y, float); return .021 * X ** 2 - .023 + .045 * np.sin(.8 * y + .5) - .022 + .030 * np.sin(1.5 * X + .7 * y) + .012 * np.sin(4.1 * X - 2.3 * y) + .13 * np.exp(-(X / .19) ** 2) - .0024 * np.clip(-y - 3, 0, None) ** 2.2
def grande_feuille(teint, g0=0.):
    n, m = 300, 121; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); dent = 1 + .016 * (.6 + .5 * np.sin(23 * t)) * np.abs(np.sin(150 * t + 2 * np.sin(17 * t))) * (t > .12); w = WG * largeur(t) * dent; X = w[:, None] * u; Y = np.tile((YB - LG * t)[:, None], (1, m)); Z = G(X + XC, Y) + .10 * np.abs(u[None]) ** 14 + .16 * np.sin(5 * t[:, None] + 3 * np.sign(u)[None]) * np.abs(u[None]) ** 3
    c = np.tile(np.array(teint, float), (n * m, 1)) * (1 + .20 * bruit(np.c_[X.ravel(), Y.ravel(), Z.ravel()], .7, 3 + g0))[:, None]; ne = np.exp(-(X.ravel() / .17) ** 2); c = mx(c, T1((.20, .26, .06), len(c)), .65 * ne); bo = np.tile(np.abs(u) ** 20, n); c = mx(c, T1((.24, .27, .07), len(c)), .6 * bo); V = np.stack([X + XC, Y, Z], -1).reshape(-1, 3); br = lisse(.45, .75, bruit(V, .55, 8 + g0)) * .55; c = mx(c, T1((.21, .17, .04), len(c)), br)
    return maille_c('grande', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, M_F1)
def pousse(rq, nf=24, H=15., L=8., W=2.0):   # tige rouge-brun, feuilles en spirale, rosette au sommet (z = 0 au sommet)
    V, F, C = [], [], []; T = tuyau([(0, 0, -H), (.3 * rq.normal(), .3 * rq.normal(), -H * .5), (0, 0, 0)], ([0, 1], [.34, .22]), 14, 7); V.append(T); F += f_tuyau(14, 7); C.append(np.tile([.16, .075, .030], (len(T), 1))); k = len(T); n, m = 15, 7; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); te = np.array(TV)
    for i in range(nf):
        q = i / (nf - 1); a = 2.4 * i + .25 * rq.normal(); l = L * (.50 + .62 * math.sin(math.pi * min(1, .22 + .62 * q))) * (.85 + .3 * rq.random()); w = W * l / L * largeur(t); el = 1.35 - 1.15 * (1 - q) ** .6 if q > .93 else .15 + .40 * q + .10 * rq.normal(); cr = .035 + .045 * rq.random(); x = w[:, None] * u; s = l * t; ro = s * math.cos(el); zz = s * math.sin(el) - cr * s ** 2 * .55; tw = .5 * rq.normal(); zz = zz[:, None] + .09 * x ** 2 + tw * .10 * x * t[:, None] + .06 * np.sin(9 * t[:, None] + 4 * u + i); ro = np.tile(ro[:, None], (1, m)); v = np.stack([ro * math.cos(a) - x * math.sin(a), ro * math.sin(a) + x * math.cos(a), zz - (1 - q) ** 1.15 * H * .85], -1).reshape(-1, 3)
        c = te[rq.integers(4)] * (.70 + .5 * rq.random()) * (.55 + .55 * q); c = np.tile(c, (len(v), 1)); c = mx(c, T1((.21, .26, .06), len(c)), .55 * np.exp(-(np.tile(u, n) / .16) ** 2)); c = mx(c, T1((.20, .13, .035), len(c)), (.7 * lisse(.55, 0, q)) * np.ones(len(c)))
        V.append(v); C.append(c); F += [(k + i_ * m + j, k + i_ * m + j + 1, k + (i_ + 1) * m + j + 1, k + (i_ + 1) * m + j) for i_ in range(n - 1) for j in range(m - 1)]; k += len(v)
    return maille_c('pousse', np.concatenate(V), F, np.concatenate(C), M_F2)
CAM = np.array(PC['p'], float); VISE = np.array(PC['fl'], float)
def gene(p, r):   # vrai si une pousse cache Mimi à la caméra
    d = VISE - CAM; k = np.clip(np.dot(np.asarray(p) - CAM, d) / np.dot(d, d), 0, 1); return np.linalg.norm(np.asarray(p) - CAM - d * k) < r and k < .97
if MO == 'mousse':
    SOL = lambda x, y: float(G(x, y)); GF = grande_feuille(TV[1]); FO = bpy.data.objects.new('sol_feuille', GF); col.objects.link(FO)
    G2 = grande_feuille(TV[0], 5.); axe = Vector((XC, YB + .6, -.5))   # les autres feuilles de la même rosette
    for i, a in enumerate((1.05, 2.05, 3.1, 4.15, 5.2)): o = inst(G2, (0, 0, 0), (0, 0, 0), 1.); o.matrix_world = Matrix.Translation(axe + Vector((0, 0, -.35 - .18 * i))) @ Matrix.Rotation(a + .1 * rq.normal(), 4, 'Z') @ Matrix.Rotation(-.10 - .20 * rq.random(), 4, 'X') @ Matrix.Translation(-Vector((XC, YB, 0)))
    PO = [pousse(rq, 22 + int(6 * rq.random()), 15, 7.4 + 1.6 * rq.random(), 1.9 + .5 * rq.random()) for _ in range(7)]; pas = 12.2; NG = 13 if PLAN == 'm_tapis' else 8
    for i in range(-NG, NG + 1):
        for j in range(-NG + 1, NG + 6):
            x = (i + .5 * (j % 2)) * pas + 1.5 * rq.normal(); y = j * pas * .87 + 1.5 * rq.normal(); d = math.hypot(x - XC, (y - 2) * .62); q = rq.random(4)
            if d < 11.8: continue
            z = -4.4 + 2.4 * (q[0] - .3) + (0 if PLAN == 'm_tapis' else .30 * max(0, d - 10)) + 1.6 * math.sin(x * .07 + 1) * math.cos(y * .06); e = 1.35 + .60 * q[1]
            if PLAN != 'm_tapis' and gene((x, y, z), 11.): continue
            inst(PO[int(q[2] * 7)], (x, y, z), (.16 * rq.normal(), .16 * rq.normal(), 6.28 * q[3]), e)
    # capsules sur leurs soies rouges, dressées au-dessus du tapis
    M_SE = matiere('seta', (.30, .075, .020), .4, Subsurface_Weight=.2); M_CA = m_mele('capsule', (.30, .20, .045), (.42, .17, .045)); studio.brume(M_SE); studio.brume(M_CA)
    for i in range(70 if PLAN == 'm_tapis' else 34):
        x, y = rq.normal() * (34 if PLAN == 'm_tapis' else 20), rq.uniform(-30, 60) if PLAN == 'm_tapis' else rq.uniform(7, 44); h = 11 + 9 * rq.random()
        if math.hypot(x, y) < 9 or gene((x, y, 3), 6): continue
        dx, dy = 2.2 * rq.normal(size=2); P = [(x, y, -19), (x + .3 * dx, y + .3 * dy, h * .5), (x + dx, y + dy, h), (x + dx * 1.5, y + dy * 1.5, h + .55), (x + dx * 1.8, y + dy * 1.8, h - .15)]
        if any(gene(p_, 7. if PLAN == 'm_tapis' else 4.) for p_ in P[1:]): continue
        tube('seta', P, .11, M_SE, None); u = Vector((dx * .4, dy * .4, -1)).normalized(); bosse('capsule', (.62, .62, 1.45), M_CA, None, tuple(Vector(P[-1]) + u * 1.3), tuple(u.to_track_quat('Z', 'Y').to_euler()), extra=lambda W: W * np.c_[(1 + .18 * W[:, 2]), (1 + .18 * W[:, 2]), np.ones(len(W))])
    sol(lambda X, Y: -19 + .8 * np.sin(.4 * X) * np.cos(.33 * Y), 170, 70, lambda V: mx(T1((.020, .014, .007), len(V)), T1((.045, .030, .014), len(V)), .5 + .5 * bruit(V, .7, 1)), peau_t := matiere_attr('terre', .95))
    # rosée et miettes sur la grande feuille
    lib = lambda x, y: abs(x) > 1.15 and not gene((x, y, .2), .75)
    for i in range(70 if PLAN != 'm_tapis' else 34):
        x, y = XC + 3.7 * (2 * rq.random() - 1), rq.uniform(-7, 10); r = .035 + .30 * rq.random() ** 4
        if lib(x, y) and not (PLAN == 'm_goutte' and math.hypot(x - 1.9, y - .2) < 2): goutte((x, y, float(G(x, y)) + r * .35), r)
    if PLAN in ('m_tapis', 'm_foret', 'm_approche'):
        for i in range(120 if PLAN == 'm_tapis' else 40): x, y = rq.normal() * (24 if PLAN == 'm_tapis' else 9), rq.uniform(-26, 40) if PLAN == 'm_tapis' else rq.uniform(2, 26); r = .25 + .55 * rq.random() ** 2; (math.hypot(x, y) > 7 and not gene((x, y, 1), 5)) and goutte((x, y, -1.4 + 1.3 * rq.random()), r, plat=.95)
    M_DB = mat_nu(m_mele('debris', (.055, .032, .016), (.20, .13, .07)), .9); grain(M_DB, 14, .7)
    for i in range(130):
        x, y = rq.normal() * 2.1, rq.normal() * 3.2; k = .010 + .050 * rq.random() ** 3
        if abs(x) > .95 or k < .016: rocher(x, y, float(G(x, y)) + k * .35, k, M_DB, i, (1.4, 1, .8))
    M_HY = matiere('hyphe', (.62, .58, .48), .5, Subsurface_Weight=.3)
    for i in range(20):
        x, y = XC + 2.6 * (2 * rq.random() - 1), rq.uniform(-3, 5); a = 6.28 * rq.random(); l = .5 + 1.0 * rq.random(); P = [(x + l * w * math.cos(a) + .05 * rq.normal(), y + l * w * math.sin(a) + .05 * rq.normal()) for w in (0, .33, .66, 1)]
        if all(abs(p_[0]) > 1.05 for p_ in P): tube('hyphe', [(p_[0], p_[1], float(G(*p_)) + .015 + .06 * rq.random()) for p_ in P], .0055, M_HY, None)
else:   # litière : terre grumeleuse, filaments de champignons, moisissures à tête ronde, film d'algues
    bz = lambda x, y: .10 * np.sin(1.1 * x + .6) * np.cos(.8 * y) + .06 * np.sin(2.3 * x - 1.7 * y + 1)
    def fin_(x, y): return bz(x, y) - bz(0, 0) + .05 * np.sin(5 * x + 2 * np.sin(3 * y)) * np.sin(4.4 * y + x) * np.clip((np.abs(x) - .6) / 1.2, .25, 1) + .0035 * np.clip(np.abs(x) + .55 * np.clip(y, 0, None) - 3, 0, None) ** 2.4
    SOL = lambda x, y: float(fin_(np.float64(x), np.float64(y))); M_TE = realiste(matiere_attr('terre', .92, Specular_IOR_Level=.2), 2.5, 9, 26, .5, .9); studio.brume(M_TE)
    def ct(V): n = len(V); c = mx(T1((.040, .024, .012), n), T1((.105, .066, .034), n), .5 + .5 * bruit(V, 1.3, 2)); return mx(c, T1((.050, .110, .016), n), .85 * lisse(.05, .55, bruit(V, .9, 5) + .35 * np.exp(-((V[:, 0] - .2) ** 2 + (V[:, 1] + 1.6) ** 2) / 1.2)))
    sol(lambda X, Y: fin_(X, Y) + .03 * bruit(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), 6, 2).reshape(X.shape), 26, 420, ct, M_TE, 5., 1.9)
    MR = [mat_nu(m_mele(f'grain{i}', a, b), .9) for i, (a, b) in enumerate((((.045, .026, .013), (.12, .075, .038)), ((.030, .018, .010), (.075, .046, .024)), ((.085, .058, .032), (.145, .102, .060))))]; [grain(m, 9, .8) for m in MR]; [studio.brume(m) for m in MR]
    M_QZ = matiere('quartz', (.75, .68, .55), .16, Transmission_Weight=.55, IOR=1.5)
    for i in range(1050):
        y = -4.5 + 24 * rq.random() ** 1.5; x = rq.normal() * (2.0 + .42 * max(0, y)); k = (.03 + .16 * rq.random() ** 3) if y < 3 else .05 + .75 * rq.random() ** 2.6
        if (abs(x) < .95 + k and y < 4.5 and k > .035) or gene((x, y, .25), .55 + k) : continue
        rocher(x, y, SOL(x, y) + k * .30, k, M_QZ if rq.random() < .06 and k < .12 else MR[rq.integers(3)], i, (1.25, 1, .85))
    M_FM = m_vegetal('fmorte', .7, .20); MF = [feuille_morte(rq, c, M_FM) for c in ((.20, .115, .045), (.26, .16, .07), (.13, .075, .035)) for _ in range(2)]
    for i in range(16): x, y = rq.normal() * 7, 6 + 13 * rq.random(); inst(MF[rq.integers(6)], (x, y, SOL(x, y) + .5 + rq.random()), (.5 * rq.normal(), .5 * rq.normal(), 6.28 * rq.random()), 5 + 5 * rq.random())
    M_HY = matiere('hyphe', (.42, .39, .31), .6, Subsurface_Weight=.4, Subsurface_Radius=(.03, .03, .02))
    for i in range(170):   # mycélium : filaments blancs au ras du sol
        x, y = (rq.normal() * 1.1 + (0 if PLAN == 'm_mange' else 1.4), rq.normal() * .8 - 1.7) if i < 110 else (rq.normal() * 2.6, 1.5 + rq.normal() * 2.6); a = 6.28 * rq.random(); l = .5 + 1.5 * rq.random(); P = [(x + l * w * math.cos(a) + .09 * rq.normal(), y + l * w * math.sin(a) + .09 * rq.normal()) for w in (0, .25, .5, .75, 1)]
        if any(abs(p_[0]) < .85 and p_[1] > -1.12 for p_ in P): continue
        tube('hyphe', [(p_[0], p_[1], SOL(*p_) + .015 + .07 * rq.random()) for p_ in P], .0028 + .0030 * rq.random(), M_HY, None)
    M_SP = matiere('sporange', (.045, .038, .026), .6); grain(M_SP, 60, .5); M_SB = matiere('sporange_b', (.40, .33, .19), .5, Subsurface_Weight=.4)
    for i in range(46):   # moisissures : pied translucide, tête ronde
        x, y = (rq.normal() * .55 + .75, -1.55 + rq.normal() * .40) if i < 14 else (1.7 + abs(rq.normal()) * 1.3, rq.normal() * 1.6 + .6) if i < 30 else (rq.normal() * 3, 3.4 + 3 * rq.random()); h = .30 + .55 * rq.random() + (.3 if i >= 30 else 0)
        if (abs(x) < .8 and -1.2 < y < 3) or gene((x, y, .4), .32): continue
        b_ = rq.normal(size=2) * .16; z0 = SOL(x, y); r = .024 + .034 * rq.random(); tube('pied', [(x, y, z0 - .02), (x + b_[0] * .4, y + b_[1] * .4, z0 + h * .55), (x + b_[0], y + b_[1], z0 + h)], .0050, M_HY, None); bosse('tete', (r,) * 3, M_SP if rq.random() < .6 else M_SB, None, (x + b_[0], y + b_[1], z0 + h + r * .7))
    for i in range(16): x, y = rq.normal() * 2.4, rq.normal() * 2.2; r = .05 + .16 * rq.random() ** 2; (abs(x) > 1.2 and not gene((x, y, .2), .6)) and goutte((x, y, SOL(x, y) + r * .4), r)
    PO = [pousse(rq, 22, 13, 7.5, 1.9) for _ in range(4)]
    for i in range(26): a = rq.uniform(-.2, 3.34); r = 15 + 10 * rq.random(); inst(PO[rq.integers(4)], (r * math.cos(a), 2 + r * math.sin(a), 3 + 5 * rq.random()), (.2 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), .9)
# ------------------------------------------------------------ Mimi
M_CU = carapace('carapace_m', .27, .34, .30, .14, 5, 30, 95, Subsurface_Weight=.22, Subsurface_Radius=(.12, .035, .010)); M_PT = carapace('patte_m', .30, .28, .28, .12, 6, 34, 60, Subsurface_Weight=.28, Subsurface_Radius=(.10, .035, .010)); C1, C2, C0_ = A3(.120, .032, .009), A3(.270, .083, .020), A3(.026, .008, .004)
for m_ in (M_CU, M_PT): m_.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value = .30
M_SM = matiere('soie_m', (.34, .19, .075), .35, Transmission_Weight=.15); M_GF = matiere('griffe_m', (.060, .020, .008), .28, Coat_Weight=.4); M_SA = mat_nu(m_mele('poussiere_m', (.05, .03, .016), (.24, .17, .10)), .95)
HAN = [(-.62, .145), (-.40, .235), (-.10, .285), (.10, .265)]; PIE = [(-1.20, .34), (-.60, .76), (.26, .80), (.86, .56)]   # hanches et appuis : (y, x)
class Griffes(Tuyaux):   # crochets : repère latéral, pour que la pointe ne se torde pas
    def pose(s, L, lat):
        V = np.concatenate([tuyau(P, r, s.n, s.m, e, up=tuple(w)) for (P, r, e), w in zip(L, lat)])
        if s.o is None: f = np.array(f_tuyau(s.n, s.m)); s.o = peau('griffes', V, np.concatenate([f + k * s.n * s.m for k in range(len(L))]), T1((.06, .02, .008), len(V)), s.par, s.mat)
        else: maj(s.o, V)
class Acarien:
    """notogaster en œuf, aspis en pointe, pas d'yeux ; longues soies dans leur alvéole ; huit pattes à cinq articles et griffe unique"""
    def __init__(s):
        r = s.r = vide('acarien'); r.rotation_mode = 'QUATERNION'
        def f(P):
            d = ell(P, (0, .24, .08), (.500, .620, .460)); e = ell(P, (0, -.40, .00), (.285, .34, .225)); e = smin(e, ell(P, (0, -.66, -.055), (.150, .20, .125)), .09); ve = ell(P, (0, -.05, -.17), (.30, .62, .20)); e = smin(e, ve, .05); e = np.minimum(e, 1e9)
            for c in (-1, 1): e = smin(e, ell(P, (c * .235, -.36, -.07), (.070, .20, .090)), .05)   # tectums latéraux
            return smin(d, e, .022)
        V, F = sculpte(f, (-.60, -.96, -.5), (.60, .94, .62), .0130 if GR else .0155); N = normales(V, F); y, z = V[:, 1], V[:, 2]; n = len(V); s.V0 = V; c = mx(T1(C1, n), T1(C2, n), .48 + .42 * bruit(V, 2.2, 2)); c = mx(c, T1(C2 * 1.30, n), .55 * lisse(-.28, -.62, y)); si = np.exp(-((y + .325 + .10 * (V[:, 0] / .4) ** 2) / .020) ** 2) * (z > -.12); c = mx(c, T1(C0_, n), .8 * si); c = mx(c, T1(C0_, n), .50 * lisse(.05, .55, z) * (y > -.3)); c = mx(c, T1(C2 * 1.15, n), .5 * lisse(-.05, -.35, z)); s.B = peau('corps', V, F, c, r, M_CU)
        P, D_, L = [], [], []; q_ = np.random.default_rng(4)
        for c_ in (-1, 1):
            for yy, zz, l in ((-.16, .40, .50), (.06, .50, .58), (.10, .30, .46), (.33, .52, .64), (.38, .28, .50), (.56, .40, .66), (.62, .16, .52), (.74, .20, .60), (.80, -.02, .44), (.20, .05, .34), (-.02, .12, .36), (.50, -.05, .34), (-.52, .19, .34), (-.66, .06, .24), (-.78, -.02, .17)):
                xx = c_ * (.09 + .34 * max(0, 1 - zz / .5) ** .8 if yy > -.3 else .10 if yy < -.6 else .13); i = np.argmin(np.sum((V - V3(xx, yy, zz)) ** 2, 1)); P.append(V[i] - .006 * N[i]); D_.append(N[i] * 1.0 + V3(.10 * q_.normal(), .62 if yy > -.3 else -.75, .10 + .10 * q_.normal())); L.append(l * (.92 + .16 * q_.random())); bosse('alveole', (.017, .017, .009), M_GF, r, tuple(V[i]), tuple(Vector(N[i]).to_track_quat('Z', 'Y').to_euler()))
        for c_ in (-1, 1):   # trichobothries : long cil sensible aux courants d'air, dans une coupelle
            i = np.argmin(np.sum((V - V3(c_ * .19, -.36, .19)) ** 2, 1)); bosse('coupelle', (.026, .026, .016), M_GF, r, tuple(V[i]), tuple(Vector(N[i]).to_track_quat('Z', 'Y').to_euler())); P.append(V[i]); D_.append(V3(c_ * .85, -.10, .75)); L.append(.62)
        s.SP, s.SD, s.SL = np.array(P), np.array(D_), np.array(L); s.S = soies(r, s.SP, s.SD, s.SL, .0068, M_SM, .3)
        for i in range(46): j = q_.integers(n); (V[j, 2] > -.1 and abs(V[j, 0]) > .05) and rocher_(r, V[j], .004 + .011 * q_.random() ** 2, N[j], i)
        s.T = Tuyaux(r, M_PT, 16 if GR else 12, 14 if GR else 11); s.G = Griffes(r, M_GF, 20 if GR else 12, 12 if GR else 9); s.P_ = Tuyaux(r, M_PT, 9, 8); s.so = None; q2 = np.random.default_rng(6); s.CS = [[(w, 6.28 * q2.random(), (.10 + .16 * q2.random()) * (1.25 if w > .5 else .9)) for w in np.sort(q2.uniform(.10, .97, 17))] for _ in range(8)]
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pieds=None, vent=0., palpe=1., sens=(0, 1.)):   # pieds : liste de 8 appuis (x, y, z) dans le monde ; vent : soies couchées
        s.r.rotation_quaternion = q; s.r.location = pos; R = np.array(q.to_matrix()); O_ = np.array(pos, float); loc = lambda p: R.T @ (np.asarray(p, float) - O_); up = R.T @ V3(0, 0, 1)
        u = np.linspace(0, 1, 5)[None, :, None]; D_ = s.SD / np.linalg.norm(s.SD, axis=1, keepdims=True); n = len(D_); ph = np.arange(n) * 1.7; fr = np.stack([.05 * np.sin(3 * t + ph), .04 * np.sin(2.3 * t + ph), 0 * ph], 1); X = s.SP[:, None] + D_[:, None] * s.SL[:, None, None] * u
        if vent: g_ = (.75 + .35 * np.sin(17 * t + ph) * np.sin(5.3 * t + .4 * ph)); fr = fr + vent * np.stack([sens[0] * g_ + .22 * np.sin(23 * t + ph), sens[1] * g_, -.22 + .22 * np.sin(29 * t + 2 * ph)], 1)
        X = X + (fr - np.array([0, 0, .34]))[:, None] * s.SL[:, None, None] * u ** 2; bouge_soies(s.S, X); L, Gr, La, S0, S1, SL = [], [], [], [], [], []; k = 0
        for i in range(4):
            for j, c in enumerate((-1, 1)):
                h = V3(c * HAN[i][1], HAN[i][0], -.135); p = loc(pieds[k]); d = p - h; d_ = np.linalg.norm(d); dh = d - up * d.dot(up); dh /= np.linalg.norm(dh) + 1e-9; ha = .30 * max(.35, 1.25 - .55 * d_ / .9)
                A = [h, h + d * .13 + up * ha * .42, h + d * .42 + up * ha * 1.10, h + d * .57 + up * ha * 1.05, h + d * .80 + up * ha * .55, p + up * .050 - dh * .02]; L += segs(A, (.074, .096, .080, .066, .048), 1.0)
                b = p + up * .056; La.append(np.cross(dh, up)); Gr.append(([tuple(b - dh * .03), tuple(b + dh * .038 + up * .016), tuple(b + dh * .082 + up * .006), tuple(b + dh * .108 - up * .030), tuple(b + dh * .106 - up * .068)], ([0, .3, .6, .85, 1], [.027, .025, .018, .009, .002]), (1, 1)))
                C_ = bezier(A, 41); T_ = np.gradient(C_, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True)
                for w, a, l in s.CS[k]: m = int(w * 40); a1 = np.cross(T_[m], up); a1 /= np.linalg.norm(a1) + 1e-9; a2 = np.cross(a1, T_[m]); o = a1 * math.cos(a) + a2 * math.sin(a); S0.append(C_[m] + o * .035); S1.append(o + T_[m] * .85 + V3(0, vent * .6, 0)); SL.append(l)
                if i == 0: S0.append(C_[33]); S1.append(up * 1.1 + dh * 1.0 + V3(c * .3, 0, 0)); SL.append(.46)   # long solénidion des pattes avant
                k += 1
        cp = lambda V, u_, k_: (1 - .55 * np.exp(-(u_ / .10) ** 2) - .45 * np.exp(-((1 - u_) / .09) ** 2))[:, None] * mx(T1(C2 * .72, len(V)), T1(C2 * 1.25, len(V)), .5 + .5 * bruit(V, 6, 1)); s.T.pose(L, cp); s.G.pose(Gr, La)
        PL = []
        for c in (-1, 1): m = palpe * math.sin(7.5 * t + 1.4 * c) * (.5 + .5 * math.sin(1.9 * t)); b = V3(c * .070, -.70, -.135); PL.append(([tuple(b), tuple(b + V3(c * .030, -.075, -.030 + .02 * m)), tuple(b + V3(c * .012, -.150, -.085 + .035 * m))], ([0, .4, .8, 1], [.026, .024, .018, .008]), (1, 1))); PL.append(([(c * .030, -.70, -.130), (c * .028, -.80, -.128 - .012 * m), (c * .020, -.865 - .018 * m, -.150)], ([0, .5, 1], [.030, .026, .009]), (1, 1)))
        s.P_.pose(PL, lambda V, u_, k_: T1(C1 * .9, len(V))); S0, S1, SL = np.array(S0), np.array(S1), np.array(SL); S1 /= np.linalg.norm(S1, axis=1, keepdims=True)
        if s.so is None: s.so = soies(s.r, S0, S1, SL, .0045, M_SM)
        bouge_soies(s.so, S0[:, None] + S1[:, None] * SL[:, None, None] * u - up * (.16 * SL[:, None, None] * u ** 2))
def rocher_(par, p, k, n, g): o = rocher(0, 0, 0, k, M_SA, g, (1.3, 1, .7)); o.parent = par; o.location = tuple(np.array(p) + np.array(n) * k * .4)
HC = .565   # hauteur du corps
def appuis(x, y, cap, ph=None, amp=.155, dec=None):   # appuis des 8 pattes dans le monde : ordre alterné, chaque pied reste planté pendant qu'elle avance
    c_, s_ = math.cos(cap), math.sin(cap); P = []
    for i in range(4):
        for c in (-1, 1):
            a, lv = (0., 0.) if ph is None else foulee(ph + .5 * ((i + (c > 0)) % 2) + .06 * i, amp, .13); X, Y = c * PIE[i][1], PIE[i][0] + a
            if dec: e = dec.get((i, c), (0, 0, 0)); X += e[0]; Y += e[1]; lv += e[2]
            wx, wy = x + X * c_ - Y * s_, y + X * s_ + Y * c_; P.append(V3(wx, wy, SOL(wx, wy) + lv))
    return P
def debout(t, x=0., y=0., cap=0., ph=None, h=0., tang=0., roul=0., dec=None, **k):   # corps posé sur ses appuis : il suit la pente
    P = appuis(x, y, cap, ph, dec=dec); f = lambda a, b: SOL(x + a * math.cos(cap) - b * math.sin(cap), y + a * math.sin(cap) + b * math.cos(cap)); z = np.mean([f(a, b) for a in (-.5, .5) for b in (-.8, .5)]); pe = (np.mean([f(a, .7) for a in (-.4, .4)]) - np.mean([f(a, -.9) for a in (-.4, .4)])) / 1.6; ro = (np.mean([f(.6, b) for b in (-.6, .6)]) - np.mean([f(-.6, b) for b in (-.6, .6)])) / 1.2
    q = qz(cap) @ qx(math.atan(pe) * .8 + tang + .012 * math.sin(1.7 * t)) @ qy(-math.atan(ro) * .7 + roul); A_.pose(t, q, (x, y, z + HC + h + .006 * math.sin(2.1 * t)), P, **k)
VP_ = lambda v: v / .5   # phase de marche par unité parcourue (2 x .155 / .62)
def marche(t, x0, y0, cap, v, **k): d = v * t; debout(t, x0 + d * math.sin(cap), y0 - d * math.cos(cap), cap, ph=VP_(d), tang=.012 * math.sin(4 * math.pi * VP_(d)), roul=.022 * math.sin(2 * math.pi * VP_(d)), **k)
AVANT = set(o.name for o in bpy.data.objects); A_ = Acarien()
def _m_tapis(t): marche(t, -.3, 1.4, .10, .42)
def _m_foret(t): marche(t, -.2, 1.6, -.10, .44)
def _m_approche(t): marche(t, .15, 2.9, -.06, .62)
def _m_marche(t): marche(t, 0, 1.15, .0, .52)
def _m_face(t): e = .5 + .5 * math.sin(1.6 * t - 1.2); debout(t, .02, .05, .08 + .05 * math.sin(.9 * t), tang=-.03 + .03 * math.sin(1.3 * t), dec={(0, -1): (.03 * math.sin(3.1 * t), -.03 * e, .16 * max(0, math.sin(2.2 * t)) ** 1.5), (0, 1): (0, 0, .13 * max(0, math.sin(2.2 * t + 2.6)) ** 1.5)})
def _m_dos(t): marche(t, .0, .20, .04, .16)
def _m_contre(t): debout(t, 0, 0, .10 + .10 * math.sin(.8 * t), h=.05 * lisse(.2, 1.4, t), tang=-.05 * lisse(.2, 1.4, t) + .02 * math.sin(1.1 * t), dec={(0, -1): (0, -.02, .24 * max(0, math.sin(1.9 * t - .4)) ** 1.4)})
def _m_pattes(t): marche(t, 0, .50, .0, .30)
def _m_griffe(t):   # la patte avant tâte, la griffe se plante et tire
    k = t % 3.; l = .16 * math.sin(math.pi * min(1, k / .9)) if k < .9 else 0; tr = lisse(1.1, 1.7, k) * (1 - lisse(2.5, 2.95, k)); debout(t, 0, .03 * tr, 0, tang=.02 * tr, h=-.03 * tr, roul=.012 * math.sin(9 * t) * tr, dec={(0, -1): (-.02 + .03 * math.sin(3 * k) * (k < .9), .07 * math.cos(math.pi * min(1, k / .9)) - .02, l)})
def _m_soies(t): debout(t, 0, 0, .05 * math.sin(.7 * t), tang=.02 * math.sin(1.2 * t), vent=.10 + .10 * math.sin(1.1 * t) ** 2)
def _m_goutte(t): marche(t, -.35, 1.25, .02, .46); GG.scale = tuple(1 + a * math.sin(5.2 * t + b) for a, b in ((.010, 0), (.010, 2), (.014, 4)))
def souffle(t): return .55 + .45 * lisse(0, .7, t) + .22 * math.sin(3.1 * t) * math.sin(1.7 * t + 1)
def _m_vent(t):
    f = souffle(t); debout(t, 0, .05 * f, 0, h=-.09 * f, tang=.05 * f + .012 * math.sin(19 * t), roul=.020 * math.sin(13 * t) + .012 * math.sin(23 * t), vent=1.0 * f); vole(t, f)
def _m_ventg(t): f = souffle(t + .8); debout(t, .0, .06 * f, 0, h=-.09 * f, tang=.05 * f + .012 * math.sin(19 * t), roul=.022 * math.sin(13 * t), vent=1.0 * f); vole(t, f)
def _m_tire(t):   # accrochée à la feuille dressée : le corps bascule en arrière, les griffes tiennent, elle se ramène
    k = (.5 - .5 * math.cos(2 * math.pi * t / 2.6)) ; debout(t, 0, .05 + .13 * k, 0, h=.03 + .15 * k, tang=-.05 - .16 * k, roul=.012 * math.sin(11 * t) * k)
def _m_terre(t): marche(t, .05, 1.35, .04, .46)
def _m_mange(t): debout(t, 0, -.03 + .025 * math.sin(2.4 * t), .02, h=-.10, tang=.13 + .035 * math.sin(4.8 * t), palpe=2.2, dec={(0, -1): (.0, .0, .10 * max(0, math.sin(1.5 * t)) ** 3)})
if PLAN in ('m_vent', 'm_ventg'):   # ce que le vent emporte : spores, miettes, brins
    q3 = np.random.default_rng(3); VO = [rocher(0, 0, 0, .014 + .045 * q3.random() ** 2, M_DB, i, (1.6, 1, .7)) for i in range(70)] + [bosse('spore', (.016,) * 3, M_HY, None, (0, 0, 0)) for _ in range(60)]; VQ = q3.random((len(VO), 5))
    def vole(t, f):
        for o, v in zip(VO, VQ): u = (v[0] + t * (.75 + .6 * v[3])) % 1; o.location = (-3.2 + 6.4 * v[1] + .3 * math.sin(7 * u + 9 * v[4]), -4.4 + 9.5 * u, .15 + 2.3 * v[2] ** 1.2 + .22 * math.sin(8 * u + 6 * v[3])); o.rotation_euler = (9 * t + 6 * v[1], 7 * t, 5 * t); o.scale = (max(.001, float(lisse(1.9, 2.6, np.linalg.norm(np.array(o.location) - CAM)))),) * 3   # rien contre l'objectif
if PLAN == 'm_goutte': GG = goutte((2.05, .25, SOL(2.05, .25) + .60), 1.62, plat=.92, nom='grosse_goutte')
MV = globals()['_' + PLAN]; ACT_ = lambda: [o for o in bpy.data.objects if o.name not in AVANT]
MV(0.); ACTEURS = ACT_()
# ------------------------------------------------------------ lumière de sous-bois
if MO == 'mousse': ciel((.045, .080, .018), (.46, .62, .27), .62)
else: ciel((.040, .040, .020), (.50, .55, .36), .80)
neige(70, (11, 14, 6), (-5.5, -5, .3), .004, .011, (.55, .58, .40), rq)
so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 5.2 if MO == 'mousse' else 4.2; so.color = (1, .90, .70); so.angle = .05; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (Vector((0, 0, 0)) - Vector((3.4, 5.0, 5.6))).to_track_quat('-Z', 'Y').to_euler()   # contre-jour
lampe((-6, -7, 7), (0, 0, .4), 7, 330, (.93, 1, .90)); lampe((-1.5, -7, 2.2), (0, -.3, .5), 4, 70, (1, .97, .9))
if PLAN == 'm_goutte':
    SG = bpy.data.collections.new('sans_goutte'); SG.objects.link(GG); SG.collection_objects[0].light_linking.link_state = 'EXCLUDE'
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_transmission = False; o.light_linking.receiver_collection = SG   # pas de lampe vue dans l'eau
camera(PC, (2.2, 30) if PLAN not in ('m_tapis',) else (12, 120)); studio.co.rotation_euler.rotate_axis('Z', PC.get('roll', 0))
def pose(t):
    cy = sc.cycles
    if PLAN == 'm_goutte' or MODE == 'decor': cy.max_bounces, cy.transmission_bounces, cy.glossy_bounces = 8, 6, 4
    MV(t)
# Vitesse : tout ce qui est loin de Mimi ne bouge pas. Le décor est calculé une 2e fois sans la feuille proche (fond.exr), puis sert de fond aux images de l'animal.
bpy.context.view_layer.update(); FOND = os.path.join(OUT, 'fond.exr') if MODE == 'decor' else os.path.join(OUT, '..', 'decor', 'fond.exr')
if MO == 'mousse': LOIN = [o for o in bpy.data.objects if o not in ACTEURS and o.type in (('MESH',) if PLAN == 'm_tire' else ('MESH', 'CURVE')) and o is not FO and (o.data.name.startswith(('pousse', 'grande')) or o.name.startswith(('seta', 'capsule', 'sol')))]
else: LOIN = []   # sur la terre, le sol proche cacherait la toile : calcul complet
def fond_fixe():   # toile lointaine : chaque rayon lit le fond au point où il traverse le plan net, donc sans second flou
    im = bpy.data.images.load(os.path.abspath(FOND)); co_ = studio.co; Mw = co_.matrix_world; C = Mw.translation; X, Y, Z = (Vector(Mw.col[k][:3]).normalized() for k in range(3)); Z = -Z; ca = co_.data; F = ca.dof.focus_distance if not ca.dof.focus_object else (ca.dof.focus_object.matrix_world.translation - C).dot(Z); D = 260.; k = ca.lens / 18; w = D / k * 1.3
    m = bpy.data.materials.new('toile'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); N = n.nodes.new; L = n.links.new; ge = N('ShaderNodeNewGeometry')
    def vm(op, a, b): q = N('ShaderNodeVectorMath'); q.operation = op; L(a, q.inputs[0]); (L(b, q.inputs[1]) if hasattr(b, 'links') else setattr(q.inputs[1], 'default_value', tuple(b))); return q
    def ma(op, a, b): q = N('ShaderNodeMath'); q.operation = op; [L(v, q.inputs[i_]) if hasattr(v, 'links') else setattr(q.inputs[i_], 'default_value', v) for i_, v in enumerate((a, b))]; return q.outputs[0]
    pc = vm('SUBTRACT', ge.outputs['Position'], C).outputs[0]; dz = vm('DOT_PRODUCT', pc, Z).outputs['Value']; iz = vm('DOT_PRODUCT', ge.outputs['Incoming'], Z).outputs['Value']; s_ = ma('DIVIDE', ma('SUBTRACT', F, dz), iz); sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; L(ge.outputs['Incoming'], sc_.inputs[0]); L(s_, sc_.inputs['Scale']); q = vm('ADD', pc, sc_.outputs[0]).outputs[0]
    u = ma('ADD', ma('MULTIPLY', vm('DOT_PRODUCT', q, X).outputs['Value'], .5 * k / F), .5); v = ma('ADD', ma('MULTIPLY', vm('DOT_PRODUCT', q, Y).outputs['Value'], .5 * k * studio.LX / studio.LY / F), .5)
    cb = N('ShaderNodeCombineXYZ'); L(u, cb.inputs[0]); L(v, cb.inputs[1]); ti = N('ShaderNodeTexImage'); ti.image = im; ti.extension = 'EXTEND'; L(cb.outputs[0], ti.inputs[0]); em = N('ShaderNodeEmission'); L(ti.outputs[0], em.inputs[0]); ou = N('ShaderNodeOutputMaterial'); L(em.outputs[0], ou.inputs[0])
    P = [C + Z * D + X * a * w + Y * b * w for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; me = bpy.data.meshes.new('toile'); me.from_pydata([tuple(p_) for p_ in P], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('toile', me); col.objects.link(o); studio.co.data.clip_end = 1000
    for a in ('diffuse', 'glossy', 'transmission', 'volume_scatter', 'shadow'): setattr(o, 'visible_' + a, False)
    for o in LOIN: o.visible_camera = 'BANDE' in os.environ and o.type == 'MESH' and o.data.name.startswith('grande')
if MODE == 'animal' and os.path.exists(FOND) and 'PLEIN' not in os.environ: fond_fixe()
if 'BANDE' in os.environ:   # retouche d'une bande fixe de l'image (x0,x1,y0,y1 en pixels, y vers le bas), grandes feuilles comprises
    FOND = os.environ['FOND']; fond_fixe(); b_ = list(map(int, os.environ['BANDE'].split(','))); r_ = sc.render; r_.use_border = r_.use_crop_to_border = True; r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = b_[0] / studio.LX, b_[1] / studio.LX, 1 - b_[3] / studio.LY, 1 - b_[2] / studio.LY
rendu(pose, ACTEURS, marge=float(os.environ.get('MARGE', .12)))
if MODE == 'decor' and LOIN:
    PR = set(LOIN)
    for o in bpy.data.objects:
        if o not in PR and o.type not in ('LIGHT', 'CAMERA'): o.visible_camera = False
    sc.cycles.samples = 16; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = FOND; bpy.ops.render.render(write_still=True)
