# Hervé, poisson-globe à taches blanches, version documentaire : python herve_nature.py sortie/ plan mode images   (1 unité = 5 cm)
import sys
from arthro import *
P_ = sys.argv[2]; AER = P_ in ('h_etape1', 'h_etape2', 'h_rosace', 'h_zenith', 'h_courant')
studio.BR = (.035, .20, .27)
PLANS = dict(
 h_sillon=dict(cl='moyen', p=(-6.8, -6.2, 1.7), c=(.1, -.25, .45), f=74, d=.060, fl=(-.2, -.7, .4), ctr=(4, 25), e=1.),
 h_face=dict(cl='gros', p=(-1.5, -6.6, 1.0), c=(.05, -.45, .62), f=94, d=.055, fl=(-.1, -.75, .7), ctr=(5, 26), e=1.),
 h_gonfle=dict(cl='gros', p=(-5.6, -5.6, 1.5), c=(.05, -.05, .85), f=82, d=.060, fl=(-.3, -.5, .9), ctr=(5, 26), e=1.),
 h_profil=dict(cl='moyen', p=(-9.0, -3.2, 1.2), c=(.1, .05, .75), f=80, d=.065, fl=(-.25, -.3, .7), ctr=(26, 3), e=1.),
 h_ventre=dict(cl='gros', p=(-4.6, -2.8, .62), c=(0, -.18, .30), f=92, d=.055, fl=(-.3, -.3, .25), ctr=(24, 9), e=1.),
 h_etape1=dict(cl='large', p=(-12, -52, 36), c=(.5, .5, 0), f=39, d=.02, fl=(0, 0, 0), ctr=(0, 0), e=.30),
 h_etape2=dict(cl='large', p=(-12, -52, 36), c=(.5, .5, 0), f=39, d=.02, fl=(0, 0, 0), ctr=(0, 0), e=.66),
 h_rosace=dict(cl='large', p=(10, -50, 27), c=(0, 2.5, 0), f=37, d=.02, fl=(0, 0, 0), ctr=(0, 0), e=1.),
 h_zenith=dict(cl='large', p=(3, -21, 88), c=(0, .5, 0), f=46, d=.02, fl=(0, 0, 0), ctr=(0, 0), e=1.),
 h_rasant=dict(cl='moyen', p=(-10.5, -11.5, 4.2), c=(.6, .8, .95), f=48, d=.06, fl=(0, 0, 1.), ctr=(.883, 15.17), e=1.),
 h_coquille=dict(cl='gros', p=(-6.0, -4.8, 2.6), c=(.05, -.45, 2.0), f=68, d=.060, fl=(-.1, -.8, 1.8), ctr=(2.535, 14.378), e=1.),
 h_crete=dict(cl='gros', p=(-4.6, -5.6, 2.5), c=(.35, .4, 1.25), f=62, d=.065, fl=(.1, -.2, 1.2), ctr=(2.535, 14.378), e=1.),
 h_femelle=dict(cl='moyen', p=(-9.5, -9.0, 3.0), c=(.35, .2, .80), f=80, d=.065, fl=(0, -.4, .8), ctr=(0, 2.5), e=1.),
 h_ponte=dict(cl='gros', p=(-6.4, -4.6, 1.4), c=(0, -.1, .55), f=72, d=.060, fl=(-.2, -.5, .5), ctr=(0, 2.0), e=1.),
 h_garde=dict(cl='gros', p=(-5.8, -5.0, 1.9), c=(.05, -.3, .45), f=72, d=.060, fl=(-.1, -.7, .35), ctr=(0, 2.0), e=1.),
 h_courant=dict(cl='large', p=(-19, -31, 13), c=(0, 0, .3), f=40, d=.02, fl=(0, -4, 0), ctr=(0, 0), e=1.),
 h_neuf=dict(cl='moyen', p=(-6.0, -12.5, 5.8), c=(.1, .1, .3), f=74, d=.06, fl=(0, 0, .3), ctr=(60, 90), e=0.))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9)
from globe import *
C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); CX, CY = PC['ctr']; FX = {}
br2 = lambda x, y, e, g: bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), e, g).reshape(np.shape(x))
NR, R0, R1 = 27, 8.6, 18.6; gn = np.random.default_rng(31); ORD = gn.permutation(NR) / NR; LONG = gn.normal(size=NR) * .9
s1 = lambda a, b, t: float(lisse(a, b, np.float64(t)))
def rosace(x, y, e, use=0.):   # couronne de vallées et de crêtes rayonnantes, centre en petits dédales ; e : avancement 0..1 ; use : usure par le courant
    X, Y = x - CX, y - CY; r = np.hypot(X, Y); a = np.arctan2(Y, X) + .018 * br2(x, y, .8, 2); u = (a / (2 * np.pi) * NR) % NR; k = np.floor(u + .5).astype(int); du = u + .5 - k - .5; k = k % NR
    W = lisse(-.02, .22, e * 1.25 - ORD); w0 = W[k]; w1 = W[(k + np.where(du > 0, 1, -1)) % NR]; w = w0 + (w1 - w0) * np.abs(du); lg = LONG[k] * (1 - .75 * lisse(.6, 1, np.float64(e))); an = lisse(R0 - 1.6 + lg * .4, R0 + 1.1 + lg * .4, r) * lisse(R1 + 1.5 + lg, R1 - 1.2 + lg, r)
    ad = np.abs(du); cr = np.exp(-((ad - .5) / .20) ** 2); va = np.exp(-(du / .24) ** 2); z = an * w * ((1.45 + .16 * np.sin(r * 1.15 + k * 2.1)) * cr * (1 - .10 * use) - .42 * va + .055 * np.sin(r * 4.6 + .6 * br2(x, y, .7, 4)) * va)
    an2 = np.exp(-((r - R1 - 1.6) / 1.1) ** 2) * .42 * w + np.exp(-((r - R0 + 1.5) / .75) ** 2) * .40 * lisse(.35, .8, np.float64(e)); ce = lisse(R0 - 1.4, R0 - 2.6, r) * lisse(.45, .95, np.float64(e)); la_ = np.sin(1.75 * X + 1.2 * np.sin(1.3 * Y + 1) + .6 * br2(x, y, .9, 3)) * np.sin(1.85 * Y + 1.2 * np.sin(1.2 * X)); z = z + an2 + ce * (.17 * la_ - .10)
    if use: z = z * (1 - use) + use * .25 * an * w * cr
    return z, r, an * w, ce
def fond(x, y, pl): return pl * (.075 * np.sin(2.6 * y + 1.0 * np.sin(x * .5) + .3 * x + .9 * br2(x, y, .35, 6)) + .07 * br2(x, y, .5, 2)) + .16 * br2(x, y, .09, 7) + .018 * br2(x, y, 3.2, 5)
def sillon(x, y, av, larg=1.):   # vallée fraîche derrière lui ; av : position du poisson (y)
    q = np.abs(x + .05 * np.sin(2 * y)) / larg; f_ = lisse(av - .55, av + .35, y); return f_ * (-.30 * np.exp(-(q / .42) ** 2) + .27 * np.exp(-((q - .95) / .30) ** 2) + .025 * np.sin(q * 9 + y * 1.2) * lisse(.2, .5, q) * lisse(1.6, 1.1, q)) + .03 * f_ * br2(x, y, 2.6, 5) * lisse(1.8, .8, q)
MOB = P_ in ('h_sillon', 'h_neuf', 'h_courant')
def avance(t): return .55 - .42 * t if P_ == 'h_sillon' else 1.9 - .95 * t
def relief(x, y, t=0.):
    x, y = np.asarray(x, float), np.asarray(y, float); us = .90 * s1(.3, 3.4, t) if P_ == 'h_courant' else 0.; z, r, an, ce = rosace(x, y, PC['e'], us) if PC['e'] else (0 * x, 99 + 0 * x, 0 * x, 0 * x); libre = np.clip(lisse(R1 + .8, R1 + 3.2, r) + (1 - PC['e']) * (1 - an) * .7, 0, 1); z = z + fond(x, y, libre)
    if P_ == 'h_courant': z = z + us * .11 * np.sin(2.3 * (x * .8 + y * .6) - 1.1 * t + .8 * br2(x, y, .4, 6)) * (1 - libre)
    if P_ in ('h_sillon', 'h_neuf'):
        if P_ == 'h_sillon': k = np.exp(-(np.hypot(x, y * .5) / 2.6) ** 4); z = z * (1 - .7 * k)
        z = z + sillon(x, y, avance(t), 1. if P_ == 'h_sillon' else .95)
    if P_ == 'h_ventre': z = z * lisse(.8, 3., np.hypot(x, y)) + sillon(x, y, -.2) * .8
    return z
zs = lambda x, y, t=0.: float(relief(x, y, t))
M_SA = matiere_attr('sable_h', .92, Specular_IOR_Level=.12); grain(M_SA, 110 if not AER else 26, .9); brume(M_SA); gr = np.random.default_rng(3)
def couleur_s(V): n = len(V); c = mx(T1((.135, .108, .072), n), T1((.375, .315, .220), n), np.clip(.40 * (.5 + .5 * bruit(V, 1.1, 1)) + (.50 if not AER else .30) * gr.random(n) + .22 * np.clip(V[:, 2], -.4, 1.5), 0, 1)); return mx(c, T1((.42, .37, .28), n), .35 * lisse(.7, 1.5, V[:, 2]))
EXT, NG, PG, Y0 = (75, 760, 1.12, 0.) if AER else (62, 480, 1.9, 0.); g_ = np.linspace(-1, 1, NG); g_ = np.sign(g_) * np.abs(g_) ** PG * EXT; GX, GY = np.meshgrid(g_, g_ + Y0, indexing='ij')
sol(lambda x, y: relief(x, y, 40 / 24 if MODE == 'decor' else 0.), EXT, NG, couleur_s, M_SA, Y0, PG); SOL = [o for o in bpy.data.objects if o.name.startswith('sol')][-1]
# éclats de coquillages : coques côtelées, cassées
def eclat(i):
    g = np.random.default_rng(40 + i); n, m = 12, 16; u, v = np.meshgrid(np.linspace(.18, 1, n), np.linspace(-1, 1, m), indexing='ij'); u, v = u.ravel(), v.ravel(); a = v * (.55 + .35 * g.random()); r = u * (1 + (.16 * np.sin(4 * v + i) + .09 * np.sin(9 * v + 2 * i)) * lisse(.35, 1, u)); a = a * (1 + .30 * np.sin(5 * u + i)); V = np.c_[r * np.sin(a), r * np.cos(a) - .6, .42 * np.sin(np.pi * .5 * u) * np.cos(a * 1.1) + (.045 * np.cos(a * 22) * u)]; F = np.array([(k * m + j, k * m + j + 1, (k + 1) * m + j + 1, (k + 1) * m + j) for k in range(n - 1) for j in range(m - 1)]); V = np.r_[V, V * A3(.98, .98, 1) - V3(0, 0, .06)]; F = np.r_[F, F[:, ::-1] + n * m]
    a_, b_ = (((.58, .50, .42), (.88, .84, .77)), ((.46, .27, .21), (.72, .52, .43)), ((.66, .60, .50), (.90, .88, .83)), ((.18, .15, .13), (.36, .31, .26)), ((.60, .44, .28), (.84, .74, .58)))[i % 5]; c = mx(T1(a_, len(V)), T1(b_, len(V)), np.clip(.5 + .5 * np.sin(np.r_[u, u] * 19 + i) + .2 * bruit(V, 3, i), 0, 1)); return maille_c('eclat', V, F, c, M_CO)
M_CO = matiere_attr('coquille', .42, Specular_IOR_Level=.35); brume(M_CO); EC_ = [eclat(i) for i in range(10)]; LIBRE = dict(h_ventre=1.3, h_sillon=1.0, h_ponte=.8, h_garde=.7).get(P_, .5)
def pose_ec(x, y, k, z=None): z = zs(x, y) if z is None else z; o = inst(EC_[rq.integers(10)], (x, y, z + k * .10), (rq.normal() * .5, rq.normal() * .5 + (math.pi if rq.random() < .4 else 0), rq.random() * 6.28), k); return o
FX['ec'] = []
if PC['e'] >= .6 or P_ in ('h_sillon', 'h_face'):
    for i in range(1500 if PC['e'] == 1 else 260):   # posés sur les crêtes
        a = (rq.integers(NR) + .5 + .05 * rq.normal()) / NR * 2 * math.pi; r = R0 + .6 + (R1 - R0 - 1.) * rq.random(); x, y = CX + r * math.cos(a), CY + r * math.sin(a); k = (.10 + .13 * rq.random()) * (1.3 if AER else 1); o = pose_ec(x, y, k); FX['ec'].append((o, x, y, k))
if not AER:
    for i in range(420): x, y = rq.normal() * 3.4, rq.normal() * 3.4; k = .025 + .07 * rq.random() ** 3; math.hypot(x, y) > LIBRE and not (P_ in ('h_neuf', 'h_sillon') and abs(x) < 1.3) and pose_ec(x, y, k)
if P_ in ('h_crete', 'h_coquille'):   # la crête, soigneusement décorée
    for i in range(130 if P_ == 'h_crete' else 85):
        r = 14.6 + 2.6 * rq.normal(); a = -math.pi / 2 + (-.5 if False else 0); al = np.arctan2(-CY, -CX); ar = (round(al / (2 * math.pi) * NR - .5) + .5) / NR * 2 * math.pi + .012 * rq.normal(); x, y = CX + r * math.cos(ar), CY + r * math.sin(ar); (P_ == 'h_crete' or math.hypot(x, y + 1.3) > .55) and pose_ec(x, y, .13 + .15 * rq.random())
M_VG = m_vegetal('algue', .5, .4); RU = [ruban(rq, [(.05, .10, .03), (.08, .14, .04), (.13, .11, .04)], M_VG, .022, 34, .03) for _ in range(5)]
for i in range(110 if P_ != 'h_zenith' else 0): q = (13 + 26 * rq.random()) if not AER else (26 + 30 * rq.random()); p = C0 + dc * q + la * (rq.random() - .5) * (8 + q * 1.5); (math.hypot(p[0] - CX, p[1] - CY) > R1 + 5) and [inst(RU[rq.integers(5)], (p[0] + .3 * rq.normal(), p[1] + .3 * rq.normal(), zs(p[0], p[1]) - .05), (1.4 + .2 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), .9 + 1.8 * rq.random()) for _ in range(6)]
M_RC = realiste(matiere_attr('roche_h', .9), 1.4, 7, 9, .5, 1.); brume(M_RC)
for i in range(13): q = (24 + 16 * rq.random()) if not AER else 34 + 18 * rq.random(); p = C0 + dc * q + la * ((i / 12 - .5) * q * 1.7 + rq.normal()); k = .9 + 1.8 * rq.random(); W, FF = sphere_q(50, 64); W = W * (1 + .28 * bruit(W, 1.7, i) + .10 * bruit(W, 5, i))[:, None] * k * A3(1.4, 1, .7) + V3(p[0], p[1], zs(p[0], p[1])); (math.hypot(p[0] - CX, p[1] - CY) > R1 + 4) and peau('roche', W, FF, mx(T1((.05, .05, .045), len(W)), T1((.17, .14, .12), len(W)), .5 + .5 * bruit(W, 2, 2)), None, M_RC)
neige(320 if not AER else 500, (11, 12, 6) if not AER else (50, 60, 22), (-5.5, -6, .1) if not AER else (-25, -34, 1.), .003 if not AER else .012, .010 if not AER else .034, (.30, .46, .48), rq); ciel((.012, .085, .13), (.045, .25, .34), .95 if not AER else 1.05)
if AER: soleil_eau(2.9, (.85, 1, .97), (1.02, -.42, 0), .5, .6, 2.2); lampe((-34, -14, 30), (0, 0, 0), 5., 15000, (1, .96, .88))
else: soleil_eau(1.7, (.85, 1, .97), (.45, -.45, 0), 1.2, .6, 2.2); lampe((-4.4, -5.6, 5.4), (0, -.2, .5), 2.4, 300, (1, .96, .88)); lampe((3.4, 3.8, 5.), (0, 0, .6), 1.6, 420, (.70, .95, 1))
camera(PC, (2.2, 34) if not AER else (26, 135))
if P_ in ('h_face', 'h_profil', 'h_garde'): cadre(RU, rq, PC['f'], [(1.18, -1.15, 2)], .7)
# ---------------------------------------------------------------- acteurs
AV = set(o.name for o in bpy.data.objects); H_ = Globe(); FEM = Globe(1) if P_ in ('h_femelle', 'h_ponte') else None
class Repere:
    def __init__(s, u0=-1.02, u1=1.02, v0=-1.02, v1=1.02): w = 18 / PC['f'] * 5; s.o = maille('repere', np.array([tuple(bpy.context.scene.camera.matrix_world @ Vector((u * w, v * w * 9 / 16, -5))) for u in (u0, u1) for v in (v0, v1)]), [(0, 1, 3, 2)], M_SA); s.o.visible_camera = s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = s.o.visible_transmission = False
if MOB: Repere()
M_GS = matiere('grain_s', (.42, .36, .26), .85); W_, F_ = sphere_q(7, 9); mg = bpy.data.meshes.new('gr'); mg.from_pydata(W_.tolist(), [], F_.tolist()); mg.polygons.foreach_set('use_smooth', [True] * len(mg.polygons)); mg.materials.append(M_GS)
class Grains:   # sable soulevé par les nageoires, qui retombe derrière lui
    def __init__(s, n, k=1.): s.n = n; g = np.random.default_rng(6); s.p = g.random((n, 5)); s.q = g.normal(size=(n, 3)); s.r = (.005 + .017 * g.random(n) ** 3) * k; s.o = [bpy.data.objects.new('g', mg) for _ in range(n)]; [col.objects.link(o) for o in s.o]; [setattr(o, 'scale', (r,) * 3) for o, r in zip(s.o, s.r)]
    def pose(s, t, tr, zf, k=1., cap=0.):   # tr(t) : où est le ventre
        cc, ss = math.cos(cap), math.sin(cap)
        for i, o in enumerate(s.o):
            p, q = s.p[i], s.q[i]; vie = .8 + 1.0 * p[1]; u = (t / vie + p[0]) % 1; x, y = tr(t - u * vie); c = 1 if p[2] > .5 else -1; dx = k * (c * (.14 + .75 * u ** .6 * (.35 + .8 * p[3])) + .07 * q[0]); dy = k * (.10 + .55 * p[3] * u + .16 * q[1] + .15 * u); x, y = x + dx * cc - dy * ss, y + dx * ss + dy * cc; z = zf(x, y); o.location = (x, y, max(z + k * (.75 * u - .95 * u * u) * (.35 + 1.1 * p[4]) + .02 * k, z + .004))
FOND = {}
def zg(t): # hauteur du sable, lue sur une grille (rapide)
    from scipy.interpolate import RegularGridInterpolator as RI
    k = round(t, 4) if MOB and P_ != 'h_courant' else 0
    if k not in FOND: a = np.linspace(-5, 5, 260); X, Y = np.meshgrid(a, a, indexing='ij'); FOND.clear(); FOND[k] = RI((a, a), relief(X, Y, t if MOB else 0.), bounds_error=False, fill_value=0.)
    f = FOND[k]; return lambda x, y: float(f((x, y)))
if P_ in ('h_sillon', 'h_neuf', 'h_ventre'): FX['G'] = Grains(1100 if P_ != 'h_neuf' else 700, dict(h_ventre=.62, h_neuf=1.3).get(P_, 1.05))
if P_ in ('h_etape1', 'h_etape2'): FX['G'] = Grains(170, 2.3)
if P_ in ('h_garde', 'h_rasant'): FX['G'] = Grains(220 if P_ == 'h_garde' else 160)
if P_ in ('h_ponte', 'h_garde'):   # œufs minuscules posés sur le sable du centre
    M_OE = matiere('oeuf_h', (.86, .66, .40), .25, Subsurface_Weight=.6, Subsurface_Radius=(.06, .04, .02), Coat_Weight=.4); mo = mg.copy(); mo.materials.clear(); mo.materials.append(M_OE); FX['oe'] = []
    for i in range(900 if P_ == 'h_garde' else 420): a, r = rq.random() * 6.283, .62 * rq.random() ** .7; x, y = -.05 + r * math.cos(a) * 1.25, -.78 + r * math.sin(a); k = .014 + .006 * rq.random(); o = bpy.data.objects.new('oe', mo); col.objects.link(o); o.location = (x, y, zs(x, y) + k * .6); o.scale = (k,) * 3; FX['oe'].append((o, rq.random()))
if P_ == 'h_coquille': FX['co'] = inst(EC_[2], (0, 0, 0), (0, 0, 0), .17)
if P_ == 'h_courant':   # filets de sable emportés par le courant
    n = 1500; FX['f'] = rq.random((n, 5)); FX['go'] = [bpy.data.objects.new('g', mg) for _ in range(n)]; [col.objects.link(o) for o in FX['go']]; [setattr(o, 'scale', (.018 + .05 * p_[4] ** 3,) * 3) for o, p_ in zip(FX['go'], FX['f'])]
ACTEURS = [o for o in bpy.data.objects if o.name not in AV] + ([SOL] if MOB else [])
if P_ == 'h_courant': ACTEURS += [o for o, *_ in FX['ec']]; SEC = rq.random(len(FX['ec']))
AL = np.arctan2(-CY, -CX)
def radial(k, r): a = k / NR * 2 * math.pi; return CX + r * math.cos(a), CY + r * math.sin(a), a
def pose(t):
    n1 = .02 * math.sin(2.2 * t)
    if MOB: Z = relief(GX, GY, t); V = np.c_[GX.ravel(), GY.ravel(), Z.ravel()]; maj(SOL, V)
    if P_ == 'h_sillon': y = avance(t); H_.pose(t, (0, y, .235 + n1), qx(.12) @ qy(.07 * math.sin(3 * t)) @ qz(.05 * math.sin(2.4 * t)), 1.15, 1.9); FX['G'].pose(t, lambda w: (0, avance(w) + .05), zg(t))
    if P_ == 'h_neuf': y = avance(t); H_.pose(t, (0, y, .26 + n1), qx(.12) @ qy(.07 * math.sin(3 * t)), 1.2, 2.1); FX['G'].pose(t, lambda w: (0, avance(w) + .05), zg(t), 1.1)
    if P_ == 'h_ventre': H_.pose(t, (.0, .12 - .10 * t, .20 + .015 * math.sin(5 * t)), qx(.08) @ qy(.13 * math.sin(4.2 * t)), 1.1, 2.0, pec=1.25); FX['G'].pose(t, lambda w: (0, .15 - .10 * w), zg(0))
    if P_ == 'h_face': H_.pose(t, (.0 + .03 * math.sin(.9 * t), 0, .74 + .05 * math.sin(1.5 * t)), qz(-.10 + .10 * math.sin(.8 * t)) @ qx(-.03), .35, 1.0, regard=.10 * math.sin(1.1 * t))
    if P_ == 'h_gonfle': g = 1 - .97 * s1(.45, 2.5, t); H_.pose(t, (0, .1, .95 + .05 * math.sin(1.6 * t)), qz(.05 * math.sin(1.1 * t)) @ qy(.05 * math.sin(2.2 * t) * (1 + g)) @ qx(-.04), .30 + .3 * (1 - g), 1.1 + .4 * (1 - g), g * (1 + .015 * math.sin(6 * t)), .9)
    if P_ == 'h_profil': H_.pose(t, (0, .42 - .30 * t, .80 + .04 * math.sin(1.7 * t)), qx(-.02 + .03 * math.sin(1.4 * t)), .75, 1.35)
    if P_ in ('h_etape1', 'h_etape2', 'h_rosace', 'h_zenith'):
        k = dict(h_etape1=int(np.argsort(ORD)[int(.30 * NR * 1.05)]), h_etape2=int(np.argsort(np.where((np.arange(NR) > 14) & (np.arange(NR) < 26), ORD, 9))[2]), h_rosace=17, h_zenith=5)[P_]; r = 17.2 - 2.3 * t if P_ != 'h_zenith' else 12.8 - 1.6 * t; x, y, a = radial(k, r); H_.pose(t, (x, y, zs(x, y) + (.32 if 'etape' in P_ else .95)), qz(a - math.pi / 2) @ qy(.05 * math.sin(3 * t)), 1.2, 2.0)
        if 'G' in FX: FX['G'].pose(t, lambda w: radial(k, 17.2 - 2.3 * w)[:2], lambda x, y: zs(x, y), 1.8, a - math.pi / 2)
    if P_ == 'h_rasant': y = 1.7 - 1.15 * t; H_.pose(t, (.10 * math.sin(1.1 * t), y, 1.02 + .08 * math.sin(1.4 * t)), qz(.06 * math.sin(1.2 * t)) @ qx(-.03), 1., 1.7); FX['G'].pose(t, lambda w: (0, 1.7 - 1.15 * w), zg(0), .7)
    if P_ == 'h_coquille':   # il apporte un éclat dans sa bouche et le pose sur la crête
        zc = FX.setdefault('zc', zs(.0, -1.3)); d = s1(0, 1.15, t); lib = s1(1.45, 2.3, t); L_ = 1.32; pit = .42 * d - .30 * lib; y = .75 - .95 * d + .55 * lib; z = zc + .70 + .26 * (1 - d) + .16 * lib + .012 * math.sin(6 * t); q = qx(pit); H_.pose(t, (0, y, z), q @ qy(.04 * math.sin(3 * t)), .45 + .3 * abs(1 - d), 1.5); b = V3(*(q @ Vector((0, -1.05, -.06)))) + V3(0, y, z); o = FX['co']
        if t <= L_: o.location = tuple(b); o.rotation_euler = (.5 + pit, .1, .3)
        else:
            if 'b0' not in FX and not FX.get('en'): FX['en'] = 1; pose(L_); FX['b0'] = np.array(o.location); return pose(t)
            u = min(1, (t - L_) / .30); b0 = FX['b0']; zf = zs(b0[0], b0[1]) + .035; o.location = (b0[0], b0[1], b0[2] + (zf - b0[2]) * u * u); o.rotation_euler = (.5 + .42 - .75 * u, .1, .3 + .3 * u)
    if P_ == 'h_crete': H_.pose(t, (2.6 - .2 * t, 2.9 - .95 * t, 1.95 + .06 * math.sin(1.4 * t)), qz(-.15), .9, 1.6)
    if P_ == 'h_femelle':   # elle descend vers le centre et inspecte ; lui attend derrière
        d = s1(0, 2.4, t); FEM.pose(t + 2, (-.45 + .10 * math.sin(.9 * t), 1.0 - 1.35 * d, 1.15 - .52 * d + .03 * math.sin(1.9 * t)), qz(.12 * math.sin(.9 * t)) @ qx(.10 + .20 * d * (.6 + .4 * math.sin(1.3 * t))), .55, 1.2); H_.pose(t, (1.75 + .06 * math.sin(1.3 * t), .75, .95 + .05 * math.sin(1.7 * t)), qz(-.75 + .12 * math.sin(1.1 * t)), .5, 1.3)
    if P_ == 'h_ponte':
        w = math.sin(2 * math.pi * 5.5 * t) * (.4 + .6 * abs(math.sin(1.3 * t))); FEM.pose(t + 1, (-.24, .0, .33 + .010 * w), qz(-.05 + .012 * w) @ qx(.10), .35, 1.6, .06); H_.pose(t, (.36, .12, .36 - .010 * w), qz(.10 - .012 * w) @ qx(.10), .4, 1.7)
    if P_ == 'h_garde': H_.pose(t, (.02 * math.sin(1.2 * t), .22, .60 + .025 * math.sin(2.1 * t)), qz(.06 * math.sin(.8 * t)) @ qx(.20 + .02 * math.sin(1.5 * t)), .4, 1.3, pec=1.2, regard=.08 * math.sin(1.3 * t)); FX['G'].pose(t, lambda w: (0, -.5), zg(0), .45)
    if P_ == 'h_courant':
        H_.pose(t, (9.5 - .9 * t, -13 + .5 * t, 2.2 + .15 * math.sin(1.2 * t)), qz(.95), .9, 1.5); us = s1(.3, 3.4, t); dv = V3(.86, .50, 0)
        for o, p in zip(FX['go'], FX['f']): u = (p[0] * 70 + (6.5 + 4 * p[1]) * t) % 70 - 35; w = (p[2] - .5) * 60; x, y = dv[0] * u - dv[1] * w, dv[1] * u + dv[0] * w + .8 * math.sin(.3 * u + 6 * p[3]); o.location = (x, y, .5 + 2.6 * p[3] ** 2 + .3 * math.sin(.5 * u + 9 * p[1]))
        X = np.array([(x, y) for _, x, y, _ in FX['ec']]); Zc = relief(X[:, 0], X[:, 1], t)
        for (o, x, y, k), z, s_ in zip(FX['ec'], Zc, SEC): o.location = (x, y, z + k * .10 - .30 * us * (s_ > .35))
AV2 = set(o.name for o in bpy.data.objects); pose(0. if MODE == 'animal' else 40 / 24); ACTEURS += [o for o in bpy.data.objects if o.name not in AV2]
rendu(pose, ACTEURS, ombre=.45, marge=.07)
