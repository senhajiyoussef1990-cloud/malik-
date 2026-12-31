# Nadine, araignée de Darwin (Caerostris darwini), et insectes des rivières. 1 unité = 1 cm ; avant = -Y, dos = +Z
from arthro import *
from vraipeau import realiste, repos
from oiseaux import maille_np
mil = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1))
NOI, BRU, ROU, CRE, GRI = A3(.017, .012, .009), A3(.070, .043, .027), A3(.155, .085, .043), A3(.44, .385, .31), A3(.20, .168, .132)
M_AB = realiste(matiere_attr('ecorce_a', .78, Specular_IOR_Level=.25), 5, 30, 60, .45, .9); M_PA = realiste(matiere_attr('patte_a', .55, Specular_IOR_Level=.35), 6, 34, 60, .35, .35)
BOS = [(.42, .10, .60, .15, .25), (.60, .44, .42, .11, .14), (.27, .60, .56, .10, .12), (.15, .93, .36, .09, .10), (.50, .76, .30, .09, .10)]   # tubercules du dos : x, y, z, rayon, hauteur
plat = lambda f: (lambda P: f(P.reshape(-1, 3)).reshape(P.shape[:-1]))
def f_abdo(P):
    d = ell(P, (0, .42, .20), (.72, .64, .45)); d = smin(d, ell(P, (0, .84, .08), (.44, .40, .34)), .15)
    for x, y, z, r, h in BOS:
        for c in (-1, 1): d = smin(d, ell(P, (c * x, y, z), (r, r, h)), .10)
    return d + .020 * bruit(P, 6, 3) + .012 * bruit(P, 15, 6) + .030 * np.exp(-((P[:, 0] / .05) ** 2)) * (P[:, 2] > .2)
def t_abdo(P):
    n = len(P); c = mx(T1(BRU, n), T1(NOI, n), np.clip(.55 + .9 * bruit(P, 2.6, 1), 0, 1)); c = mx(c, T1(ROU, n), .65 * lisse(.15, .55, bruit(P, 3.6, 4))); c = mx(c, T1(GRI, n), .75 * lisse(.05, .45, bruit(P, 5.5, 8)) * lisse(-.1, .3, P[:, 2]))
    k = lisse(.10, .45, bruit(P, 2.4, 9) + .75 * np.exp(-((P[:, 1] + .02) / .17) ** 2) * (np.abs(P[:, 0]) < .55) - .25) * lisse(.05, .32, P[:, 2]); c = mx(c, T1(CRE, n), .85 * k)
    for x, y, z, r, h in BOS: d = np.hypot(np.abs(P[:, 0]) - x, P[:, 1] - y); c = mx(c, T1(NOI, n), .75 * lisse(r * 1.0, r * .45, d) * lisse(z - .05, z + .1, P[:, 2]))
    return mx(c, T1(NOI, n), .7 * lisse(.0, -.2, P[:, 2]))
def f_ceph(P):
    d = ell(P, (0, -.58, .00), (.36, .40, .25)); d = smin(d, ell(P, (0, -.88, .07), (.235, .21, .215)), .12); d = smin(d, ell(P, (0, -1.02, .12), (.12, .09, .11)), .06)
    for c in (-1, 1): d = smin(d, ell(P, (c * .13, -.74, .25), (.055, .06, .06)), .05); d = smin(d, ell(P, (c * .20, -.98, .10), (.055, .06, .055)), .05)
    return smin(d, ell(P, (0, -.24, .04), (.12, .16, .12)), .06) + .008 * bruit(P, 13, 6)
def t_ceph(P): n = len(P); c = mx(T1(BRU, n), T1(NOI, n), np.clip(.4 + .8 * bruit(P, 5, 1), 0, 1)); c = mx(c, T1(CRE * .85, n), .7 * lisse(-.25, .3, bruit(P, 4, 4)) * lisse(-.02, .15, P[:, 2])); return mx(c, T1(NOI, n), .7 * lisse(-.95, -1.05, P[:, 1]) * lisse(.16, .10, P[:, 2]))
LG = (3.25, 3.0, 1.75, 2.75); PR = (.40, .115, .235, .235, .115)   # longueur des pattes et part de chaque article
RY = ((.075, .135, .125, .090), (.090, .108, .100, .080), (.080, .100, .088, .062), (.058, .062, .052, .042), (.040, .042, .036, .012)); ZR = ([0, .12, .5, .92, 1.], )
NS, NA = 26, 12; FP = f_tuyau(NS, NA); FP3 = np.array([g for a in FP for g in ((a[0], a[1], a[2]), (a[0], a[2], a[3]))])
def t_patte(q, L):   # anneaux sombres et clairs, propres à chaque article
    def T(P):
        P = P - np.array([0, 0, 0]); u = (P[:, 2] - P[:, 2].min()) / max(1e-6, np.ptp(P[:, 2])) if len(P) > 500 else np.clip(P[:, 2] / L + .5, 0, 1); n = len(P); b = bruit(P + q * 3.1, 7, 2); c = mx(T1(BRU, n), T1(NOI, n), np.clip(.5 + .8 * b, 0, 1)); c = mx(c, T1(ROU, n), .4 * lisse(.1, .6, bruit(P + q, 9, 5)))
        a = {0: .75 * lisse(.70, .78, u) * lisse(.97, .90, u) + .35 * lisse(.30, .38, u) * lisse(.52, .44, u), 1: .55 * lisse(.3, .5, u), 2: .85 * lisse(.12, .20, u) * lisse(.44, .36, u) + .80 * lisse(.66, .72, u) * lisse(.90, .84, u), 3: .85 * lisse(.05, .12, u) * lisse(.42, .34, u) + .6 * lisse(.62, .70, u) * lisse(.88, .80, u), 4: .5 * lisse(.05, .2, u) * lisse(.6, .4, u)}[q]
        return mx(c, T1(CRE * .9, n), np.clip(a * (1 + .5 * b), 0, 1))
    return T
class Darwin:
    def __init__(s, poils=1.):
        r = s.r = vide('nadine'); r.rotation_mode = 'QUATERNION'; A = s.A = vide('abdo', r); A.location = (0, -.16, .06); O = V3(0, -.16, .06)
        V, F = sculpte(plat(f_abdo), (-.98, -.40, -.55), (.98, 1.45, 1.05), .024); F = np.asarray(F); V = V - O; f1 = lambda P: t_abdo(P + O); s.c0 = V.mean(0)
        def sens(P): d = np.c_[.15 * P[:, 0], np.full(len(P), .7), np.full(len(P), .10)]; return d
        s.abd = Piece('abd', V, F, f1, 15000 * poils, lambda P: .055 + .050 * lisse(.05, .3, bruit(P, 2.4, 9)), sens, A, ray=.0042, couche=.62, meche=1.3); s.abd.obj.data.materials[0] = M_AB; s.recale(s.abd, V, f1, 1.)
        V, F = sculpte(plat(f_ceph), (-.5, -1.25, -.4), (.5, .05, .5), .018); s.cep = Piece('ceph', V, np.asarray(F), t_ceph, 9000 * poils, lambda P: .055 + .03 * lisse(-.9, -.5, P[:, 1]), (0, .8, .25), r, ray=.0036, couche=.72, chauve=lambda P: (P[:, 1] < -1.06) & (P[:, 2] > .02)); s.cep.obj.data.materials[0] = M_AB; s.recale(s.cep, V, t_ceph, 1.)
        MO = matiere('oeil_a', (.004, .003, .003), .04, Coat_Weight=1., Coat_Roughness=.02); MC = realiste(matiere('chel', (.050, .024, .014), .3, Coat_Weight=.4), 6, 30, 60, .3, .3, rug=.3) if 0 else matiere('chel', (.050, .024, .014), .28, Coat_Weight=.5); MG_ = matiere('croc', (.012, .006, .004), .15, Coat_Weight=.8)
        for a, b, h, k in ((.058, -1.098, .110, .037), (.066, -1.065, .185, .033), (.222, -1.028, .098, .024), (.238, -.985, .128, .022)):
            for c in (-1, 1): bosse('oeil', (k,) * 3, MO, r, (c * a, b, h))
        s.CH = []
        for c in (-1, 1): e = vide('chel', r); e.location = (c * .085, -1.02, .02); bosse('chel', (.082, .105, .185), MC, e, (0, -.02, -.13), (.18, 0, 0)); tube('croc', [(-c * .01, -.07, -.28), (-c * .045, -.11, -.32), (-c * .075, -.07, -.36)], .018, MG_, e); s.CH.append((e, c))
        for x, y in ((.045, .84), (.040, .92)):
            for c in (-1, 1): bosse('filiere', (.030, .034, .075), MC, A, (c * x, y - O[1] - .02, -.23 - O[2]), (.55, c * .15, 0))
        s.P = {}
        for c in (-1, 1):
            for k in range(4):
                X = []
                for q in range(5): L = LG[k] * PR[q]; o = Piece('pat', tuyau([(0, 0, 0), (0, 0, L / 2), (0, 0, L)], (ZQ, RR(q)), NS, NA), FP3, t_patte(q, L), (1500, 700, 1100, 800, 350)[q] * poils, .060 if q < 3 else .042, (0, 0, 1), r, ray=.0032, couche=.70); o.obj.data.materials[0] = M_PA; X.append(o)
                s.P[c, k] = X
        s.PP = [(c, [Piece('palpe', tuyau([(0, 0, 0), (0, 0, l / 2), (0, 0, l)], ([0, .1, .5, .9, 1], [r0 * .7, r0, r0, r0 * .85, r0 * .5]), NS, NA), FP3, t_patte(q, l), 500 * poils, .05, (0, 0, 1), r, ray=.0030) for q, (l, r0) in ((0, (.34, .045)), (2, (.24, .042)), (3, (.26, .034)))]) for c in (-1, 1)]
    def recale(s, pc, V, f, k): c = f(V); a = pc.obj.data.color_attributes['teinte']; a.data.foreach_set('color', np.c_[np.clip(c * k, 0, 1), np.ones(len(V))].ravel().astype(np.float32)); repos(pc.obj, V); pc.pose(V)
    def pose(s, t, R, pos, pieds, abdo=0., abdz=0., palpes=1., croc=0., souffle=1.):   # R : matrice 3x3 du corps ; pieds : {(côté, patte): point du monde}
        R = np.asarray(R, float); pos = np.asarray(pos, float); s.R, s.pos = R, pos; s.r.location = tuple(pos); s.r.rotation_quaternion = Matrix(R.tolist()).to_quaternion(); s.A.rotation_euler = (abdo, 0, abdz); k = 1 + .010 * souffle * math.sin(2.1 * t); s.A.scale = (k, 1 + .006 * souffle * math.sin(2.1 * t), k)
        for (c, k), X in s.P.items():
            h = V3(c * (.24, .29, .28, .22)[k], (-.80, -.68, -.54, -.40)[k], -.04); p = R.T @ (np.asarray(pieds[c, k], float) - pos); L = LG[k]; La, Lb = .42 * L, .60 * L; v = p - h; D = np.linalg.norm(v) + 1e-9; x = v / D
            if D > .985 * (La + Lb): D = .985 * (La + Lb); p = h + x * D
            D = max(D, abs(La - Lb) + .05); u = V3(c * .15, 0, 1.); u = u - x * (u @ x); u /= np.linalg.norm(u) + 1e-9; a = (La * La - Lb * Lb + D * D) / (2 * D); b = math.sqrt(max(1e-4, La * La - a * a)); g = h + x * a + u * b; w = p - g; m = u - (w / np.linalg.norm(w)) * (u @ w) / np.linalg.norm(w); m /= np.linalg.norm(m) + 1e-9; m = m if m @ x > -9 else m
            f = lambda z: g + w * z + m * .13 * Lb * math.sin(math.pi * z ** .8); Q = [h + (h - g) / np.linalg.norm(h - g) * .10, g, f(.17), f(.52), f(.86), p]; nz = np.cross(x, u)
            for q, (o, A_, B_) in enumerate(zip(X, Q, Q[1:])): d = B_ - A_; dl = np.linalg.norm(d) + 1e-9; A1, B1 = A_ - d / dl * .03 * (q > 0), B_ + d / dl * .025 * (q < 4); mi = (A1 + B1) / 2 + m * (.02 * dl) * (q in (0, 2, 3)); o.pose(tuyau([A1, mi, B1], (ZQ, RR(q)), NS, NA, up=tuple(nz)))
        for c, X in s.PP:
            b = palpes * (.05 * math.sin(3.1 * t + c) + .07 * max(0, math.sin(1.3 * t + 1.7 * c)) ** 6); Q = [V3(c * .16, -.96, -.02), V3(c * .22, -1.22, .10 + b), V3(c * .17, -1.40, -.02 + b), V3(c * .13, -1.46, -.26 + b * 1.4)]
            for o, A_, B_ in zip(X, Q, Q[1:]): d = (B_ - A_); d /= np.linalg.norm(d); o.pose(tuyau([A_ - d * .02, (A_ + B_) / 2, B_ + d * .02], o.pr if hasattr(o, 'pr') else ([0, .1, .5, .9, 1], [.030, .043, .042, .036, .018]), NS, NA, up=(1, 0, 0)))
        for e, c in s.CH: e.rotation_euler = (-.10 * croc * (1 + .4 * math.sin(5 * t + c)), c * .16 * croc, 0)
    def filiere(s): M = np.array(Matrix.Rotation(s.A.rotation_euler[0], 3, 'X')); q = V3(0, .88 + .16, -.30 - .06); return s.pos + s.R @ (V3(0, -.16, .06) + M @ q)
    def monde(s, p): return s.pos + s.R @ np.asarray(p, float)
ZQ = [0, .10, .30, .72, .93, 1.]
def RR(q): a, b, c, d = RY[q]; return [a * .72, a * 1.05, b, c, d, d * .70]
# ---------------------------------------------------------------- insectes
def m_aile(nom, ech=16., coul=(.30, .24, .16), clair=.10):   # membrane transparente, nervures fines
    m = matiere(nom, (.75, .78, .72), .12, Specular_IOR_Level=.6); n = m.node_tree; L = n.links.new; b = n.nodes['Principled BSDF']; tc = n.nodes.new('ShaderNodeTexCoord'); v = n.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; mp = n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1.5, 0); L(tc.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], v.inputs['Vector'])
    r = n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .02, .05, .92, clair; L(v.outputs['Distance'], r.inputs[0]); c = n.nodes.new('ShaderNodeMapRange'); c.inputs[1].default_value, c.inputs[2].default_value = .02, .05; mc = n.nodes.new('ShaderNodeMix'); mc.data_type = 'RGBA'; mc.inputs[6].default_value = (*coul, 1); mc.inputs[7].default_value = (.85, .88, .84, 1); L(v.outputs['Distance'], c.inputs[0]); L(c.outputs[0], mc.inputs[0]); L(mc.outputs[2], b.inputs['Base Color'])
    tr = n.nodes.new('ShaderNodeBsdfTransparent'); mx_ = n.nodes.new('ShaderNodeMixShader'); L(r.outputs[0], mx_.inputs[0]); L(tr.outputs[0], mx_.inputs[1]); L(b.outputs[0], mx_.inputs[2]); L(mx_.outputs[0], n.nodes['Material Output'].inputs[0]); return m
def aile(parent, L, l, mat, fl=.35, n=26, m=8):   # aile à plat, attache à l'origine, longueur +X, bord d'attaque +Y
    u = np.linspace(0, 1, n); pr = np.sin(np.pi * np.clip(.06 + .92 * u ** .8, 0, 1)) ** .55; w = np.linspace(-1, 0, m); V = np.array([(L * a, l * (fl * .55 * p + b * p * (1 - .25 * a)), .02 * L * math.sin(3 * a) - .03 * L * a * a) for a, p in zip(u, pr) for b in w]); return maille('aile', V, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], mat, parent)
class Libellule:   # corps fin annelé, gros yeux ; longueur 5 cm, avant = -Y
    def __init__(s, teinte=((.03, .10, .13), (.10, .30, .34)), k=1.):
        s.r = r = vide('libellule'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; a, b = A3(*teinte[0]), A3(*teinte[1]); MC = realiste(matiere_attr('lib', .3, Coat_Weight=.4), 8, 40, 80, .25, .2, rug=.3); u = np.linspace(0, 1, 120); ra = .085 * (1 + .55 * np.exp(-(u / .08) ** 2) - .22 * np.exp(-((u - .28) / .16) ** 2) + .30 * np.exp(-((u - .80) / .12) ** 2)) * (1 - .12 * np.abs(np.sin(u * 10 * np.pi)) ** 14)
        V = tuyau([(0, .35, .0), (0, 1.8, .06), (0, 3.45, .0)], (u, ra), 120, 14); y = np.repeat(u, 14); c = mx(T1(a, len(V)), T1(b, len(V)), lisse(.2, .8, np.abs(np.sin(y * 10 * np.pi)) ** .6) * .9 * (.4 + .6 * (V[:, 2] > .02))); s.q = peau('abdomen', V, np.array(f_tuyau(120, 14)), c, r, MC); s.V = V
        f = lambda P: smin(ell(P, (0, 0, .02), (.25, .45, .30)), ell(P, (0, -.40, .02), (.13, .15, .13)), .08); V, F = sculpte(f, (-.4, -.7, -.45), (.4, .6, .5), .022); peau('thorax', V, F, mx(T1(a * 1.3, len(V)), T1(b, len(V)), lisse(.4, .6, np.sin(V[:, 1] * 9 + V[:, 2] * 5) * .5 + .5)), r, MC); MO = matiere('yl', (.035, .055, .030), .10, Coat_Weight=1.)
        for c_ in (-1, 1): bosse('oeil', (.17, .16, .18), MO, r, (c_ * .13, -.60, .06), (0, 0, c_ * .3))
        bosse('face', (.12, .10, .13), matiere('fl', tuple(b * 1.1), .4), r, (0, -.68, -.06)); MA = m_aile('aile_l', 7., clair=.20); s.W = []
        for y_, L, l in ((-.12, 2.9, .62), (.16, 2.75, .78)):
            for c_ in (-1, 1): e = vide('w', r); e.location = (c_ * .10, y_, .27); w = aile(e, L, l, MA); w.scale = (c_, 1, 1); s.W.append((e, c_, y_ > 0))
        MP = matiere('pl', (.02, .015, .012), .4); s.L = [tube('patte', [(c_ * .10, -.25 + .16 * i, -.20), (c_ * .32, -.40 + .22 * i, -.34), (c_ * .30, -.50 + .28 * i, -.62)], .018, MP, r) for i in range(3) for c_ in (-1, 1)]
    def pose(s, t, q, pos, bat=1., ph=0., pend=0., f=11.):
        s.r.rotation_quaternion = q; s.r.location = tuple(pos); V = s.V.copy(); u = np.clip((V[:, 1] - .3) / 3.1, 0, 1); V[:, 2] += pend * u ** 2; bouge(s.q, V)
        for e, c, ar in s.W: a = bat * .75 * math.sin(2 * math.pi * f * t + ph + (1.7 if ar else 0)); e.rotation_euler = (bat * .35 * math.cos(2 * math.pi * f * t + ph + (1.7 if ar else 0)), -c * (a + .06), c * (-.16 if not ar else .17))
class Ephemere:   # corps frêle, grandes ailes dressées, trois longs filets ; 1,5 cm
    def __init__(s, k=1., coul=(.42, .33, .18)):
        s.r = r = vide('ephemere'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; M = matiere('eph', coul, .45, Subsurface_Weight=.2); u = np.linspace(0, 1, 40); s.q = maille('corps_e', tuyau([(0, -.35, .02), (0, .2, .0), (0, .95, .14)], (u, .085 * (1 - .62 * u) * (1 + .5 * np.exp(-((u - .2) / .12) ** 2)) * (1 - .15 * np.abs(np.sin(u * 28)))), 40, 10), f_tuyau(40, 10), M, r); MO = matiere('oe', (.04, .02, .01), .2); [bosse('o', (.055,) * 3, MO, r, (c * .055, -.40, .05)) for c in (-1, 1)]
        MF = matiere('filet', (.30, .25, .16), .5); [tube('filet', [(0, .93, .14), (c * .22, 1.6, .28), (c * .50, 2.3, .26)], .008, MF, r) for c in (-1, 0, 1)]; [tube('p', [(c * .05, -.28, -.02), (c * .16, -.55, .10), (c * .12, -.85, -.02)], .010, MF, r) for c in (-1, 1)]; MA = m_aile('aile_e', 20., (.35, .28, .18), .14); s.W = []
        for y, L, l in ((-.12, 1.15, .62), (.10, .48, .30)):
            for c in (-1, 1): e = vide('w', r); e.location = (c * .03, y, .07); w = aile(e, L, l, MA); w.scale = (c, 1, 1); s.W.append((e, c, 0))
    def pose(s, t, q, pos, bat=1., ph=0., f=9.):
        s.r.rotation_quaternion = q; s.r.location = tuple(pos)
        for e, c, _ in s.W: e.rotation_euler = (0, -c * (.75 + .70 * bat * math.sin(2 * math.pi * f * t + ph)), c * .1)
