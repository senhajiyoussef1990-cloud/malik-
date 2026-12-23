# Mireille la pieuvre mimétique (Thaumoctopus mimicus) et la demoiselle : python mireille.py sortie/ plan mode images
from oiseaux import *
from nature import *
from vraipeau import *
import studio
studio.BR = (.035, .135, .150)
PLANS = dict(
 pose=dict(cl='moyen', p=(-1.2, -10.0, 2.7), c=(-.05, 0, .62), f=84, d=.05, fl=(0, -.3, .8), s=3),
 gros=dict(cl='gros', p=(-2.0, -6.4, 1.75), c=(-.05, -.1, 1.00), f=112, d=.045, fl=(-.05, -.4, 1.1), s=4),
 rascasse=dict(cl='moyen', p=(-1.2, -11.0, 1.9), c=(-.45, 0, 1.45), f=70, d=.05, fl=(0, -.3, 1.4), s=5),
 sole=dict(cl='moyen', p=(-.8, -9.4, 3.9), c=(-.22, 0, .30), f=92, d=.05, fl=(0, -.2, .3), s=6),
 serpent=dict(cl='moyen', p=(-.6, -10.5, 1.9), c=(.0, 0, .66), f=72, d=.05, fl=(0, -.1, .5), s=7))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(51); A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]; T1 = lambda c, n: np.tile(np.asarray(c, float), (n, 1)); fz = np.array
BRU, BLA = A3(.070, .026, .014), A3(.62, .53, .41)
M_PO = matiere_attr('peau_p', .50, Subsurface_Weight=.30, Subsurface_Radius=(.07, .035, .02), Subsurface_Scale=.5, Coat_Weight=.15, Coat_Roughness=.35); realiste(M_PO, 7, 34, 46, .34, .85, rug=.50); M_VE = matiere('ventouse', (.74, .64, .54), .4, Subsurface_Weight=.3, Subsurface_Radius=(.05, .03, .02))
def peau(nom, V, F, c, parent=None, mat=None): o = maille_np(nom, np.asarray(V, float), np.asarray(F), mat or M_PO, parent); couleurs(o, c); return repos(o, V, (NA, MA) if nom == 'bras' else None)
NA, MA = 150, 16; FA = np.array(f_tuyau(NA, MA)[:(NA - 1) * MA]); SU = 46
class Pieuvre:
    """tête et manteau sculptés, deux yeux sur pédoncules avec « cornes », huit bras fins à bandes brunes et blanches, ventouses"""
    def __init__(s):
        r = s.r = vide('pieuvre'); r.rotation_mode = 'QUATERNION'; U_ = np.repeat(np.linspace(0, 1, NA), MA); s.A = []
        for i in range(8):
            ph = D.random() * .3; bw = lisse(.10, .30, np.cos((U_ ** .82 * 17 + ph) * 2 * np.pi) + .12 * np.sin(np.tile(np.arange(MA), NA) * 1.7 + U_ * 90)); c = mx(T1(BRU, len(U_)), T1(BLA, len(U_)), bw); V = np.zeros((NA * MA, 3)); o = peau('bras', V, FA, c, None); vt = []
            m = bpy.data.meshes.new('vt'); Vs, Fs = [], []; n = 10
            for q in range(SU * 2):
                for rr, zz in ((1., 0), (1.1, .45), (.55, .55), (.45, .15)): Vs += [(rr * math.cos(a), rr * math.sin(a), zz) for a in np.linspace(0, 6.283, n, endpoint=False)]
                b = q * 4 * n; Fs += [(b + k * n + j, b + k * n + (j + 1) % n, b + (k + 1) * n + (j + 1) % n, b + (k + 1) * n + j) for k in range(3) for j in range(n)]
            s.VS = fz(Vs[:4 * n]); s.A.append((o, maille_np('vent', fz(Vs), fz(Fs), M_VE, None)))
        Q_ = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
        def f(P):   # manteau vers l'arrière et le haut, tête, tiges des yeux, base des bras
            d = smin(ell(P, (0, .52, .42), (.27, .46, .29)), ell(P, (0, -.02, .34), (.215, .24, .24)), .13); d = smin(d, ell(P, (0, -.03, .06), (.34, .34, .15)), .14); q = Q_(P); d = smin(d, ell(q, (.115, -.12, .60), (.070, .080, .125)), .07); d = smin(d, ell(q, (.135, -.10, .80), (.022, .026, .085)), .04); return smin(d, ell(q, (.20, .10, .28), (.07, .12, .07)), .06)
        s.V0, F = sculpte(lambda P: f(P) - .010 * np.clip(np.sin(P[..., 0] * 41 + 2 * np.sin(P[..., 1] * 9)) * np.sin(P[..., 1] * 37) * np.sin(P[..., 2] * 39 + 1), 0, 1) ** .7, (-.65, -.65, -.25), (.65, 1.25, 1.0), .017); V = s.V0; c = T1(BRU * 1.15, len(V)) * (1 + .25 * bruit(V, 6))[:, None]
        ra = lisse(.35, .75, np.cos(V[:, 1] * 15 + 3.2 * np.abs(V[:, 0]) + .5) + .25 * bruit(V, 7, 3)) * lisse(.10, .30, V[:, 1]); ra = np.maximum(ra, lisse(.045, .018, np.abs(np.abs(V[:, 0]) - .05 - .10 * lisse(-.1, .5, V[:, 1]))) * lisse(.30, .40, V[:, 2]) * lisse(.05, -.05, V[:, 1] - .15)); ra = np.maximum(ra, lisse(.20, .55, np.cos(np.arctan2(V[:, 0], -V[:, 1]) * 8)) * lisse(.16, .06, V[:, 2])); ra = np.maximum(ra, lisse(.3, .7, np.cos(V[:, 2] * 38)) * lisse(.56, .64, V[:, 2]) * lisse(.1, .0, V[:, 1])); c = mx(c, T1(BLA, len(V)), np.clip(ra, 0, 1) * .92); s.B = peau('corps_p', V, F, c, r)
        s.MO = matiere('oeil_p', (.30, .19, .085), .10, Coat_Weight=.8, Coat_Roughness=.03); s.Y = []
        for c in (-1, 1): e = vide('oe', r); e.location = (c * .148, -.158, .625); e.rotation_euler = (0, 0, c * .75); bosse('globe', (.046,) * 3, s.MO, e, (0, 0, 0)); p = bosse('pupille', (.032, .010, .010), matiere('pup', (.004, .004, .005), .06, Coat_Weight=1.), e, (0, -.041, .002)); s.Y.append(e)
    def pose(s, t, q, pos, bras, r0=.082, plat=1., aplat=0):   # bras : 8 courbes (n, 3) dans le monde, 8 normales de ventouses ; aplat : corps aplati (sole)
        s.r.rotation_quaternion = q; s.r.location = pos; re = math.sin(2 * math.pi * t / 1.9); V = s.V0.copy(); g = np.exp(-(((V[:, 1] - .52) / .35) ** 2)); V[:, [0, 2]] *= (1 + .035 * re * g)[:, None]; V[:, 2] *= 1 - .55 * aplat; s.B.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); s.B.data.update()
        for e in s.Y: e.location[2] = .625 * (1 - .52 * aplat)
        for (o, ve), (P, up) in zip(s.A, bras):
            L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, 1, NA); C = np.stack([np.interp(u * L[-1], L, P[:, k]) for k in range(3)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; N = np.tile(np.asarray(up, float), (NA, 1)) if np.ndim(up) == 1 else np.stack([np.interp(u * L[-1], L, up[:, k]) for k in range(3)], 1); N -= (N * T).sum(1, keepdims=True) * T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; S = np.cross(T, N); R = r0 * (1 - u) ** .85 * (1 + .25 * np.exp(-((u / .06) ** 2))) + .005; a = np.linspace(0, 2 * np.pi, MA, endpoint=False)
            X = C[:, None] + R[:, None, None] * (S[:, None] * np.cos(a)[None, :, None] * plat + N[:, None] * (np.sin(a) * np.where(np.sin(a) > 0, .72, 1.))[None, :, None]); o.data.vertices.foreach_set('co', X.reshape(-1, 3).ravel().astype(np.float32)); o.data.update()   # N : côté des ventouses
            k = np.linspace(.03, .97, SU) ** 1.05 * (NA - 1); W = []
            for q_ in range(SU):
                i = int(k[q_])
                for c in (-1, 1): z = R[i] * .30 + .001; b = C[i] + N[i] * R[i] * .62 + S[i] * c * R[i] * .42; W.append(b + z * (S[i] * s.VS[:, :1] + T[i] * s.VS[:, 1:2] + N[i] * s.VS[:, 2:] * .8))
            ve.data.vertices.foreach_set('co', np.concatenate(W).ravel().astype(np.float32)); ve.data.update()
# ---------------------------------------------------------------- demoiselle (petit poisson)
class Demoiselle:   # demoiselle : corps haut et plat, écailles fines, nageoires à rayons
    def __init__(s, k=.55):
        r = s.r = vide('poisson'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; M_EC = realiste(matiere_attr('ecaille', .46, Specular_IOR_Level=.4), 7, 40, 90, .30, .30); s.V0, F = sculpte(lambda P: smin(smin(ell(P, (0, 0, 0), (.105, .43, .255)), ell(P, (0, -.30, -.02), (.080, .17, .13)), .10), ell(P, (0, .44, .0), (.030, .19, .085)), .12), (-.25, -.62, -.4), (.25, .8, .4), .012); V = s.V0
        c = mx(T1((.050, .058, .062), len(V)), T1((.42, .34, .14), len(V)), lisse(.12, .50, V[:, 1] - V[:, 2] * .7)); c = mx(c, T1((.26, .25, .21), len(V)), .7 * lisse(.02, -.20, V[:, 2]) * lisse(.35, -.1, V[:, 1])); rg = V[:, 2] / .034; co_ = V[:, 1] / .040 + .5 * (np.floor(rg) % 2); e_ = np.hypot(co_ - np.floor(co_) - .35, (rg - np.floor(rg) - .5) * .9); ec = lisse(.62, .30, e_) * lisse(-.26, -.16, V[:, 1]); c = c * (.55 + .75 * ec)[:, None] * (1 + .12 * bruit(V, 5, 3))[:, None]
        op = np.exp(-((np.hypot(V[:, 1] + .17, V[:, 2] * .8 - .01) - .11) / .010) ** 2) * (V[:, 1] > -.18); c = c * (1 - .55 * op)[:, None]; s.B = peau('poisson', V, F, c, r, M_EC); M_NA = matiere_attr('nageoire', .45, Subsurface_Weight=.25, Alpha=.70); s.N = []
        def nag(nom, base, bout, coul, nr, par=None, x=0.):   # membrane entre la base et le bord, plissée par les rayons
            m, h = nr * 6 + 1, 9; u = np.linspace(0, 1, m); f2 = lambda P: np.stack([np.interp(u, np.linspace(0, 1, len(P)), np.array(P)[:, k_]) for k_ in (0, 1)], 1); lb = lambda A: np.stack([np.convolve(np.pad(A[:, k_], 6, 'edge'), np.ones(13) / 13, 'valid') for k_ in (0, 1)], 1); a, b = lb(f2(base)), lb(f2(bout)); ra = .5 + .5 * np.cos(2 * np.pi * u * nr); v = np.linspace(0, 1, h)[:, None, None]; P = a + (b - a) * v * (1 - .07 * (1 - ra))[:, None]; V = np.c_[(x + .007 * (ra - .5) * np.sin(np.pi * np.linspace(0, 1, h))[:, None]).ravel(), P.reshape(-1, 2)]; F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(h - 1) for j in range(m - 1)]; w = np.tile(ra, h)[:, None]; vv = np.repeat(np.linspace(0, 1, h), m)[:, None]; cc = np.array(coul) * (.55 + .75 * w) * (1.05 - .35 * vv); return peau(nom, V, fz(F), cc, par or r, M_NA), V
        s.N += [nag('dos', [(-.20, .20), (.05, .235), (.40, .075)], [(-.16, .31), (.02, .37), (.22, .40), (.42, .34), (.50, .16)], (.075, .080, .075), 15), nag('anal', [(.05, -.225), (.40, -.065)], [(.10, -.32), (.26, -.36), (.42, -.28), (.49, -.13)], (.30, .25, .11), 10), nag('caud', [(.58, .062), (.60, 0), (.58, -.062)], [(.90, .27), (.84, .13), (.78, 0), (.84, -.13), (.90, -.27)], (.46, .38, .17), 14)]
        for c in (-1, 1): s.N.append(nag('pelv', [(-.13, -.20), (-.05, -.225)], [(-.02, -.36), (.03, -.38), (.05, -.30)], (.22, .19, .10), 5, x=c * .035))
        MO = matiere('oeil_d', (.006, .006, .008), .05, Coat_Weight=1.); MI = matiere('iris_d', (.13, .11, .06), .25); s.PE = []
        xo = V[np.hypot(V[:, 1] + .315, V[:, 2] - .045) < .025, 0].max(); yb = V[np.abs(V[:, 0]) < .03].min(0)[1]; V[:, 1] += .035 * np.exp(-((V[:, 2] + .035) / .022) ** 2) * lisse(yb + .10, yb, V[:, 1])   # yeux posés sur la tête, bouche creusée
        for c in (-1, 1):
            bosse('iris', (.020, .052, .052), MI, r, (c * (xo - .004), -.315, .045)); bosse('oeil', (.020, .034, .034), MO, r, (c * (xo + .003), -.316, .045)); e = vide('pect', r); e.location = (c * .096, -.12, -.045); a = np.linspace(-.55, .55, 7); nag('pect', [(0, .022), (0, -.022)], [(.20 * math.cos(z), -.20 * math.sin(z)) for z in a], (.34, .30, .17), 9, e); s.PE.append((e, c))
        tube('bouche', [(-.040, yb + .050, -.052), (0, yb + .022, -.036), (.040, yb + .050, -.052)], .007, MO, r)
    def pose(s, t, q, pos, f=2.6, amp=1.):
        s.r.rotation_quaternion = q; s.r.location = pos; on = lambda y: amp * .10 * np.clip(y + .25, 0, 2) ** 1.5 * np.sin(2 * np.pi * f * t - 3.2 * y)
        for o, V0 in [(s.B, s.V0)] + s.N: V = V0.copy(); V[:, 0] += on(V[:, 1]); o.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); o.data.update()
        for e, c in s.PE: e.rotation_euler = (0, 0, c * (-.45 - .35 * math.sin(2 * math.pi * 3.1 * t)))
# ---------------------------------------------------------------- fond de sable volcanique gris (Sulawesi), sous l'eau
def relief(x, y): return .060 * np.sin(5.2 * y + 1.0 * np.sin(x * .9) + .4 * x) * np.exp(-(((x) / 7) ** 2)) + .03 * bruit(np.stack([np.ravel(x), np.ravel(y), np.ravel(x) * 0], 1), 1.2, 2).reshape(np.shape(x)) + .30 * lisse(6, 26, np.asarray(y, float)) * np.sin(np.asarray(x) * .3 + 1)
GN = 340; GX = np.r_[np.linspace(-30, -4.2, 40), np.linspace(-4, 4, 260), np.linspace(4.2, 30, 40)]; GY = np.r_[np.linspace(-11, -3.2, 60), np.linspace(-3, 5, 210), np.linspace(5.3, 46, 70)]; X, Y = np.meshgrid(GX, GY, indexing='ij'); Z = relief(X, Y); TROU = (0., .05) if PLAN == 'serpent' else None
if TROU: dd = np.hypot(X - TROU[0], Y - TROU[1]); Z += .20 * np.exp(-((dd - .50) / .20) ** 2) - .75 * np.exp(-((dd / .30) ** 4))
V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; M_SA = matiere_attr('sable_m', .85, Specular_IOR_Level=.2); grain(M_SA, 130, .8); brume(M_SA); gr = D.random(len(V)); b = .5 + .5 * bruit(V, 1.6, 8); c = mx(T1((.085, .078, .068), len(V)), T1((.21, .19, .16), len(V)), np.clip(.55 * b + .45 * gr, 0, 1)); peau('sable', V, [(i * GN + j, (i + 1) * GN + j, (i + 1) * GN + j + 1, i * GN + j + 1) for i in range(GN - 1) for j in range(GN - 1)], c, None, M_SA)
zs = lambda x, y: relief(np.asarray(x, float), np.asarray(y, float)) if not TROU else relief(np.asarray(x, float), np.asarray(y, float)) + .20 * np.exp(-((np.hypot(np.asarray(x) - TROU[0], np.asarray(y) - TROU[1]) - .50) / .20) ** 2)
M_CO = [mat_nu(m_mele(f'coq{i}', a, b), .6) for i, (a, b) in enumerate((((.50, .42, .34), (.75, .68, .58)), ((.10, .08, .07), (.22, .18, .15)), ((.32, .16, .11), (.55, .36, .26))))]
for i in range(420):
    x, y = D.normal() * 3.2, -1 + D.normal() * 3; k = .012 + .035 * D.random() ** 3; o = bosse('debris', (k * (1 + D.random()), k, k * .6), M_CO[D.integers(3)], None, (x, y, float(zs(x, y)) + k * .2), (D.normal() * .3, D.normal() * .3, D.random() * 6.28))
M_ALG = [matiere(f'alg{i}', c, .5, Subsurface_Weight=.2, Subsurface_Radius=(.04, .05, .02)) for i, c in enumerate(((.10, .16, .05), (.20, .10, .05), (.16, .20, .09)))]; [brume(m) for m in M_ALG]
rq = np.random.default_rng(9); M_ZO = matiere_attr('zostere', .45); brume(M_ZO); nt = 46; cx, cy = (rq.random(nt) - .5) * 17, 2.6 + 13 * rq.random(nt); n = 5200; k = rq.integers(nt, size=n); x = cx[k] + rq.normal(size=n) * .30; y = cy[k] + rq.normal(size=n) * .26; herbes(x, y, zs(x, y), (.35 + .75 * rq.random(nt))[k] * (.5 + .7 * rq.random(n)), [(.08, .15, .04), (.13, .20, .06), (.20, .19, .08)], M_ZO, rq, .015, .55, 'zostere')
M_PM = matiere_attr('plume_mer', .5, Subsurface_Weight=.2); brume(M_PM); PMR = [fronde(M_PM, rq, [(.30, .13, .08), (.38, .20, .10), (.24, .11, .13)], 30, 1., .16, .12) for _ in range(2)]
for i in range(9): x, y = (-1) ** i * (1.9 + 3 * rq.random()), 1.6 + 6 * rq.random(); inst(PMR[i % 2], (x, y, float(zs(x, y)) - .05), (1.15, 0, rq.random() * 6.28), .38 + .3 * rq.random())   # plumes de mer
M_RC = mat_nu(m_mele('roche', (.06, .055, .05), (.22, .18, .15)), .95); grain(M_RC, 12, .9); brume(M_RC)
for i in range(9): x = (-1) ** i * (2.6 + 5 * D.random()); y = 5 + 9 * D.random(); k = .5 + .9 * D.random(); bosse('roche', (k * 1.3, k, k * .8), M_RC, None, (x, y, float(zs(x, y)) + .1), extra=lambda W: W * (1 + .28 * bruit(W, 1.8, i) + .10 * bruit(W, 5, i))[:, None])
P_ = D.random((260, 3)) * A3(9, 8, 4) + A3(-4.5, -5, .2); M_NG = matiere('neige', (.25, .42, .42), .8)
for p in P_: bosse('neige', (.0035 + .004 * D.random(),) * 3, M_NG, None, tuple(p))
ciel((.018, .105, .130), (.10, .46, .55), .95); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 2.3; so.color = (.80, 1, .95); so.angle = .03; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (.35, -.38, 0)   # caustiques : ondes de lumière au sol
so.use_nodes = True; N_ = so.node_tree; ge = N_.nodes.new('ShaderNodeNewGeometry'); mp = N_.nodes.new('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1, 1, 0); no = N_.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .8; ad = N_.nodes.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.7, .7, 0); vo = N_.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'SMOOTH_F1'; vo.inputs['Scale'].default_value = 1.7; vo.inputs['Smoothness'].default_value = .25; mr = N_.nodes.new('ShaderNodeMapRange'); [setattr(mr.inputs[k], 'default_value', v) for k, v in ((1, .25), (2, .75), (3, .55), (4, 2.6))]; mr.interpolation_type = 'SMOOTHSTEP'; em = [n for n in N_.nodes if n.type == 'EMISSION'][0]; L = N_.links.new; L(ge.outputs['Position'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector']); L(no.outputs['Color'], ad.inputs[0]); L(mp.outputs[0], ad.inputs[2]); L(ad.outputs[0], vo.inputs['Vector']); L(vo.outputs['Distance'], mr.inputs[0]); L(mr.outputs[0], em.inputs['Strength'])
lampe((-4, -6, 5), (0, 0, .8), 2.6, 420, (.86, 1, .97)); lampe((4, 4, 5), (0, 0, 1), 1.8, 520, (.55, .95, 1)); camera(PC, (1.0, 11))
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); M_ = Pieuvre(); P2 = Demoiselle() if PLAN in ('rascasse', 'serpent') else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
u = np.linspace(0, 1, 70); RB = np.random.default_rng(5); JA = RB.random((8, 4))
def bras_sol(t, q, pos, L=2.5, jeu=1.):   # bras qui rampent sur le sable, pointes enroulées
    R = np.array(q.to_matrix()); B = []
    for i in range(8):
        a = (i + .5) / 8 * 2 * math.pi + .12 * (JA[i, 0] - .5); d = R @ V3(math.sin(a), -math.cos(a), 0); d[2] = 0; d /= np.linalg.norm(d); n = V3(-d[1], d[0], 0); s_ = 1 if JA[i, 1] > .5 else -1; Li = L * (.80 + .35 * JA[i, 2]); th = s_ * (.35 + .5 * u + 5.2 * lisse(.62, 1., u) * (.4 + .6 * JA[i, 3])) + .55 * np.sin(6.0 * u - 1.6 * t * jeu + i * 1.7) * u ** .7; st = Li / 69 * (1 - .45 * lisse(.6, 1, u)); X = np.cumsum((d[None] * np.cos(th)[:, None] + n[None] * np.sin(th)[:, None]) * st[:, None], 0); X += np.array(pos) + d * .16; z0 = pos[2] + .10
        z = zs(X[:, 0], X[:, 1]) + .055 * (1 - u) ** .8 + .012; k = lisse(.0, .26, u); lev = .26 * np.exp(-((u - .18) / .12) ** 2) + .10 * np.maximum(0, np.sin(9 * u - 1.6 * t * jeu + i * 2.1)) * lisse(.3, .5, u) * (1 - u); X[:, 2] = z0 * (1 - k) + z * k + lev; B.append((X, V3(0, 0, -1)))
    return B
def pose(t):
    if PLAN in ('pose', 'gros'): q = qzz(-.42 + .05 * math.sin(.8 * t)) @ qx(.10); pos = V3(0, .0, .32 + .02 * math.sin(1.5 * t)); M_.pose(t, q, pos, bras_sol(t, q, pos)); return
    if PLAN == 'rascasse':   # rascasse volante : bras raides, ouverts en éventail, au-dessus du fond
        k = E(t, (0, .75), (.8, 1)); q = qzz(-.55) @ qx(-.05); pos = V3(.35 - .10 * t, .1, 1.35 + .06 * math.sin(1.6 * t)); R = np.array(q.to_matrix()); B = []
        for i in range(8):
            a = (i + .5) / 8 * 2 * math.pi; c = math.sin(a); hz_ = (abs(c) > 0); el = (.95, .45, -.05, -.45)[min(i, 7 - i)]; sgn = 1 if i < 4 else -1; d = V3(sgn * math.cos(el) * .95, (-.35, -.05, .30, .60)[min(i, 7 - i)], math.sin(el)); d /= np.linalg.norm(d); up = V3(0, 0, 1); X = V3(sgn * .13, -.05, .06) + d[None] * (u * 1.75 * k)[:, None] + up[None] * (.10 * np.sin(u * 3.1) - .30 * u ** 2 * (1 - .5 * math.sin(el)))[:, None] + V3(0, .16, 0)[None] * (u ** 2 * math.sin(2.2 * t + i))[:, None]; X = X @ R.T + pos; B.append((X, R @ V3(0, .3, -1)))
        M_.pose(t, q, pos, B, r0=.066, plat=1.5); P2.pose(t, qzz(1.35 - 1.1 * E(t, (.9, 0), (1.4, 1))) @ qx(0), (-2.35 - .5 * E(t, (1., 0), (2.2, 1)), -.5, 1.55 + .05 * math.sin(3 * t))); return
    if PLAN == 'sole':   # sole : tous les bras plaqués vers l'arrière, corps en feuille qui ondule
        cap = -1.35; q = qzz(cap) @ qx(0); pos = V3(-.75 - .10 * t, .0, .17 + .03 * math.sin(2 * t)); R = np.array(q.to_matrix()); B = []
        for i in range(8):
            j = min(i, 7 - i); sgn = 1 if i < 4 else -1; ec = (.48, .36, .22, .08)[j]; y = .04 + 1.95 * u; x = sgn * ec * (np.sin(np.pi * np.clip(.18 + .80 * u, 0, 1)) ** .8) * (.12 + .88 * lisse(0, .16, u)); z = .06 * (1 - lisse(0, .16, u)) + .02 + .085 * np.sin(4.6 * y - 5.2 * t) * (.35 + u) - .02 * j; X = np.stack([x, y, z], 1) @ R.T + pos; B.append((X, V3(0, 0, -1)))
        M_.pose(t, q, pos, B, r0=.105, plat=1.75, aplat=1); return
    # serpent de mer : elle est dans son trou, deux bras rayés ondulent en sens opposés
    q = qzz(-.3) @ qx(-.35); pos = V3(.0, .10, -.18 + .03 * math.sin(1.7 * t)); B = []
    for i in range(8):
        if i in (1, 6): c = 1 if i == 1 else -1; L_ = 2.35; X = np.stack([c * (.10 + L_ * u), -.10 + .20 * np.sin(5.5 * u - 3.4 * t * c), 0 * u], 1); z = zs(X[:, 0], X[:, 1]); k = lisse(0, .22, u); X[:, 2] = -.1 * (1 - k) + (z + .16 + .10 * np.sin(4.2 * u - 2.6 * t)) * k + .22 * np.exp(-((u - .20) / .10) ** 2) + .16 * lisse(.8, 1, u); B.append((X, V3(0, 0, -1)))
        else: a = i * .8; X = np.stack([.16 * np.cos(a + 3 * u), .16 * np.sin(a + 3 * u), -.35 - .8 * u], 1); B.append((X, V3(0, 0, -1)))
    M_.pose(t, q, pos, B, r0=.088); k = E(t, (.7, 0), (1.6, 1)); P2.pose(t, qzz(-1.25 - 1.6 * E(t, (.6, 0), (.9, 1))), (1.55 + .9 * k, -.35, 1.32 + .25 * k + .04 * math.sin(3.3 * t)), f=2.6 + 2 * (t > .7))
rendu(pose, ACTEURS)
