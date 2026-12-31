# Paulette, termite champignonniste, version documentaire : python paulette_nature.py sortie/ plan mode images   (plans proches : 1 unité = 2 mm ; savane : 1 unité = 1 m)
import sys
from arthro import *
P_ = sys.argv[2]; SAV = P_ in ('p_tour', 'p_girafe', 'p_soir'); FIER = P_ == 'p_fiere'
studio.BR = (.62, .30, .20) if P_ == 'p_soir' else (.80, .52, .33) if SAV or FIER else (.13, .055, .028)
PLANS = dict(
 p_defile=dict(cl='moyen', p=(-9.5, -8.5, 2.6), c=(.4, .3, .70), f=62, d=.07, fl=(-.2, -.6, .6), sc='nid'),
 p_fiere=dict(cl='moyen', p=(-3.6, -6.6, .95), c=(.95, 0, 1.40), f=46, d=.075, fl=(-.1, -.5, .6), sc='fier'),
 p_profil=dict(cl='gros', p=(-8.2, -3.0, 1.5), c=(0, -.15, .55), f=88, d=.055, fl=(-.25, -.3, .6), sc='nid'),
 p_face=dict(cl='gros', p=(-1.7, -7.6, 1.35), c=(.05, -.75, .52), f=98, d=.045, fl=(-.05, -.95, .5), sc='nid'),
 p_pose=dict(cl='gros', p=(-6.4, -4.4, 2.0), c=(.05, -.95, .72), f=80, d=.055, fl=(-.1, -.9, .6), sc='rebord'),
 p_foule=dict(cl='large', p=(-6, -26, 21), c=(0, .5, 0), f=44, d=.05, fl=(0, 0, 0), sc='piste'),
 p_trous=dict(cl='large', p=(-15, -30, 6), c=(.5, 0, 4.6), f=50, d=.05, fl=(0, 0, 4.), sc='mur'),
 p_tunnel=dict(cl='moyen', p=(-.5, -9.0, 1.9), c=(.25, 2, 1.05), f=29, d=.05, fl=(0, -3, .6), sc='tunnel'),
 p_coupe=dict(cl='large', p=(-14, -92, 26), c=(0, 0, 22), f=48, d=.05, fl=(0, 0, 22), sc='coupe'),
 p_jardin=dict(cl='moyen', p=(-7.5, -11.5, 3.2), c=(.3, .6, 1.25), f=54, d=.065, fl=(-.1, -.4, .7), sc='jardin'),
 p_nodule=dict(cl='gros', p=(-6.6, -2.4, 1.35), c=(0, -1.25, .60), f=104, d=.045, fl=(-.1, -1.1, .55), sc='nodule'),
 p_bois=dict(cl='gros', p=(-6.0, -5.2, 2.1), c=(.15, -.85, .62), f=80, d=.055, fl=(-.1, -.8, .55), sc='bois'),
 p_reine=dict(cl='large', p=(-31, -29, 15), c=(1.5, 13, 2.9), f=43, d=.05, fl=(-3, 9, 4), sc='loge'),
 p_ponte=dict(cl='moyen', p=(-17, 49, 8.2), c=(-1.2, 33.0, 2.0), f=46, d=.06, fl=(-.3, 34.5, 2.6), sc='loge'),
 p_tour=dict(cl='large', p=(-9, -24, 1.7), c=(.4, 0, 3.75), f=37, d=.03, fl=(0, 0, 2.), sc='savane'),
 p_girafe=dict(cl='large', p=(-6, -34, 1.9), c=(2.4, 0, 3.7), f=48, d=.03, fl=(0, 0, 2.), sc='savane'),
 p_soir=dict(cl='large', p=(-13, -20, 1.2), c=(1.0, 0, 3.9), f=35, d=.03, fl=(0, 0, 2.), sc='savane'))
PC = PLANS[PLAN]; SC = PC['sc']; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9)
from termite import *
C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0)
br2 = lambda x, y, e, g: bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), e, g).reshape(np.shape(x)); FX = {}; M_SO = M_TB
class Repere:   # force la zone recalculée à couvrir (u0, u1, v0, v1) de l'image, -1..1
    def __init__(s, u0=-1.02, u1=1.02, v0=-1.02, v1=1.02): w = 18 / PC['f'] * 5; s.o = maille('repere', np.array([tuple(bpy.context.scene.camera.matrix_world @ Vector((u * w, v * w * 9 / 16, -5))) for u in (u0, u1) for v in (v0, v1)]), [(0, 1, 3, 2)], M_SO); s.o.visible_camera = s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = s.o.visible_transmission = False
def paroi_lisse(nom, f, lo, hi, pas, e=1., mat=None):   # terre maçonnée : surface sculptée, boulettes en relief
    V, F = sculpte(f, lo, hi, pas); N = normales(V, F); w = tord(V, e * .8) * e; b = np.maximum.reduce([bruit(w, 2.6, i * 1.7) for i in range(3)]); V = V + N * ((.10 * b + .035 * bruit(w, 7, 3) + .015 * bruit(w, 17, 5)) / e)[:, None]; n = len(V); c = terre_c(V, e); c = mx(c, T1(TR1 * .5, n), .55 * lisse(.35, -.15, b)); return peau(nom, V, F, c, None, mat or M_TB)
def graviers(BO, n, zs, s=3.6, libre=1.1, kmax=.09, c=(0, 0)):
    for i in range(n):
        x, y = c[0] + rq.normal() * s, c[1] + rq.normal() * s; k = .030 + kmax * rq.random() ** 1.6
        if math.hypot(x - c[0], y - c[1]) > libre or k < .045: inst(BO[i % 7], (x, y, zs(x, y) + k * .15), rq.random(3) * 6, k)
def fond_boules(BO, n, larg, haut, recul, k0=.15, trous=((1.7, .9), (-3.6, 2.9))):   # paroi du nid derrière l'animal, percée de galeries
    for i in range(n):
        w = (rq.random() - .5) * larg; h = haut * rq.random() ** 1.2; g = min(math.hypot((w - a) / 1.25, (h - b) / 1.2) for a, b in trous); dq = 2.4 * max(0, 1.25 - g) ** .8; k = k0 * (1 + .85 * rq.random()); p = C0 + dc * (recul + .9 * math.sin(w * .55) + .5 * math.sin(w * 1.3 + 1) + dq + .10 * h + .25 * rq.random()) + la * w; inst(BO[i % 7], (p[0], p[1], h - .3), rq.random(3) * 6, k * (1.1 + dq * .3))
    q = recul + 5; maille('fond', np.array([tuple(C0 + dc * q + la * s_ * 40 + V3(0, 0, z)) for s_, z in ((-1, -5), (1, -5), (1, 30), (-1, 30))]), [(0, 1, 2, 3)], matiere('noir', (.02, .008, .004), 1.))
lum = lambda a, b=(2.6, 2.2, 5.2), k=1.35: (lampe(a, (0, -.2, .5), 1.8, 330 * k, (1, .88, .72)), lampe(b, (0, 0, .5), 1.2, 330 * k, (1, .72, .46)))
def chemin2(P, zs):   # chemin au sol par des points (x, y) -> fonction(s) : position, avant, normale
    C = bezier([(x, y, 0) for x, y in P], 400); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    def f(s):
        s = s % D[-1]; q = lambda u: V3(np.interp(u, D, C[:, 0]), np.interp(u, D, C[:, 1]), 0); a, b = q(max(s - .3, 0)), q(min(s + .3, D[-1])); p = q(s); d = b - a; d /= np.linalg.norm(d); h = lambda x, y: float(zs(x, y)); p[2] = h(p[0], p[1]); e = .4; n = V3(h(p[0] - e, p[1]) - h(p[0] + e, p[1]), h(p[0], p[1] - e) - h(p[0], p[1] + e), 2 * e); d[2] = 0; return p, d, n
    f.L = D[-1]; return f
RAPIDE = 1.35   # vitesse d'une ouvrière (unités par seconde)
if SC in ('nid', 'rebord', 'jardin', 'nodule', 'bois', 'piste', 'fier'):
    BO = boules()
    if SC == 'piste': relief = lambda x, y: (lambda x, y: .75 * br2(x, y, .16, 3) + .16 * br2(x, y, .55, 2) + .04 * br2(x, y, 2.0, 5))(np.asarray(x, float), np.asarray(y, float))
    elif SC == 'fier': relief = lambda x, y: (lambda x, y: (.10 * br2(x, y, .7, 3) + .04 * br2(x, y, 2.2, 5)) * lisse(.5, 1.6, np.hypot(x, y)) - .9 * lisse(1.7, 7.0, np.hypot(x, y * .9)) - .12 * np.clip(y - 6, 0, 40) * .2)(np.asarray(x, float), np.asarray(y, float))
    else: relief = lambda x, y: (lambda x, y: (.14 * br2(x, y, .7, 3) + .05 * br2(x, y, 2.2, 5)) * lisse(.6, 2., np.hypot(x, y)))(np.asarray(x, float), np.asarray(y, float))
    zs = lambda x, y: float(relief(x, y))
    if SC != 'fier': sol(relief, 30, 260, lambda V: terre_c(V), M_TB, 3., 1.7 if SC != 'piste' else 1.15)
if SC in ('nid', 'rebord', 'jardin', 'nodule', 'bois'):
    if SC in ('nid', 'rebord'): graviers(BO, 3600, zs); fond_boules(BO, 11000, 17, 8.5, 3.6)
    if SC == 'rebord':   # le mur en construction, devant elle : boulettes fraîches, encore humides
        M_HU = realiste(matiere_attr('humide', .62, Coat_Weight=.12, Coat_Roughness=.35), 4, 20, 34, .35, 1.); BH = [maille_c('boulh', W, FF, mx(T1((.085, .030, .015), len(W)), T1((.17, .062, .030), len(W)), .5 + .5 * bruit(W, 2, i)), M_HU) for i in range(6) for W, FF in [sphere_q(18, 24)] for W in [W * A3(1.1, 1, .88) * (1 + .20 * bruit(W, 1.7, i) + .08 * bruit(W, 5, i))[:, None]]]
        hm = lambda x: .62 + .30 * math.sin(.9 * x + .6) + .16 * math.sin(2.3 * x) - .50 * math.exp(-((x - .02) / .42) ** 2); hm0 = hm; hm = lambda x: hm0(x) * (.16 + .84 * float(lisse(-1.9, .5, np.float64(x))))
        for i in range(2600):
            x = (rq.random() - .5) * 13; h = rq.random(); z = h * hm(x); e = .40 * (1 - .55 * h); y = -2.05 - .035 * x * x + e * (rq.random() * 2 - 1) * .8; k = .125 + .05 * rq.random(); inst(BH[i % 6], (x, y, z), rq.random(3) * 6, k)
        FX['cible'] = V3(.02, -1.92, hm(.02) + .10)
    if SC == 'jardin':
        graviers(BO, 2600, zs, 4.2, 1.3); fond_boules(BO, 9000, 26, 11, 7.5, .20, ((3.4, 6.5), (-7, 5))); FX['nod'] = [meule(tuple(p[:2]) + (zs(p[0], p[1]) + .1,), R, rq, nb) for p, R, nb in ((C0 + dc * 3.0 + la * 1.7, 1.75, 620), (C0 + dc * 4.0 + la * -2.6, 1.95, 620), (C0 + dc * 6.6 + la * 5.6, 2.2, 400), (C0 + dc * 7.5 + la * -8.0, 2.3, 300))]
    if SC == 'nodule':
        graviers(BO, 1500, zs, 3.6, 1.2); fond_boules(BO, 7000, 17, 8.5, 5.5); FX['nod'] = [meule((.30, -2.85, -.05), 1.35, rq, 520, .034), meule((1.6, 3.2, 0), 1.8, rq, 400)]
    if SC == 'bois':
        graviers(BO, 2600, zs, 3.6, 1.2); fond_boules(BO, 10000, 17, 8.5, 4.2); M_BO = realiste(matiere_attr('bois', .85), 3, 16, 30, .3, 1.)
        def fb(P): q = P - V3(.3, -2.35, .42); a = .32; x = q[..., 0] * math.cos(a) + q[..., 1] * math.sin(a); y = -q[..., 0] * math.sin(a) + q[..., 1] * math.cos(a); z = q[..., 2]; r = np.hypot(y * .92, z * 1.10); return np.maximum((r - .66 - .05 * np.sin(5 * np.arctan2(z, y)) - .02 * np.sin(13 * np.arctan2(z, y) + x)) * .8, -np.minimum(ell(P, (.05, -1.48, .55), (.34, .30, .24)), ell(P, (1.6, -1.35, .7), (.5, .35, .3))))
        V, F = sculpte(fb, (-6, -5.2, -.7), (6, .4, 1.6), .045); N = normales(V, F); a = .32; X = (V[:, 0] - .3) * math.cos(a) + (V[:, 1] + 2.35) * math.sin(a); Y = V[:, 1] * math.cos(a) - V[:, 0] * math.sin(a); W = np.c_[X * .16, Y * 3.0, V[:, 2] * 3.0]; fi = bruit(W, 2.2, 1) + .7 * bruit(W, 5.1, 2) + .5 * bruit(W, 11, 3); V = V + N * (.028 * fi)[:, None]; n = len(V); cr = np.minimum(ell(V, (.05, -1.48, .55), (.34, .30, .24)), ell(V, (1.6, -1.35, .7), (.5, .35, .3))); c = mx(T1((.13, .090, .058), n), T1((.34, .26, .18), n), np.clip(.5 + .35 * fi, 0, 1)); c = mx(c, T1((.58, .42, .24), n) * (.8 + .2 * fi)[:, None], lisse(.10, .0, cr)); peau('branche', V, F, c, None, M_BO)
        g = np.random.default_rng(5); k = g.integers(0, 2, 90); B0 = np.where(k[:, None] == 0, A3(.05, -1.50, .55), A3(1.6, -1.38, .7)) + g.normal(size=(90, 3)) * np.where(k[:, None] == 0, A3(.24, .05, .16), A3(.38, .06, .2)); soies(None, B0, np.c_[g.normal(size=90) * .8 + .9 * np.sign(g.normal(size=90)), .55 + .4 * g.random(90), g.normal(size=90) * .4], .04 + .08 * g.random(90), .0075, matiere('fibre', (.60, .45, .27), .7), .3, 'fibres')
        SCI = [bosse_l(matiere('sciure', (.62, .46, .27), .8)) for _ in range(1)]; [bpy.data.objects.remove(o) for o in SCI]
        for i in range(260): o = bosse_l(bpy.data.materials['sciure']); x, y = .1 + .5 * rq.normal(), -1.45 + .28 * rq.normal(); k_ = .012 + .022 * rq.random(); o.location = (x, y, zs(x, y) + .01); o.scale = (k_ * 1.8, k_, k_ * .6); o.rotation_euler = (0, 0, rq.random() * 6)
    neige(60, (6, 7, 4), (-3, -4, .3), .003, .007, (.4, .22, .12), rq); ciel((.030, .012, .006), (.42, .22, .12), .75)
    if P_ == 'p_face': lum((-3.6, -5.8, 4.6), (3.0, 1.8, 4.6))
    elif SC == 'jardin': lampe((-6.5, -6, 8), (0, 1, .8), 2.6, 900, (1, .90, .76)); lampe((5, 4.5, 8), (0, 2, 1), 2., 800, (1, .74, .50)); lampe((-5, 7, 7), (-1, 4, 1), 2., 420, (1, .80, .60))
    else: lum((-4.5, -4.2, 5))
    camera(PC, (2.6, 17) if SC != 'jardin' else (6, 30))
if SC == 'piste':
    graviers(BO, 9000, zs, 7.5, 0., .17); ciel((.10, .06, .035), (.70, .50, .36), .55); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.6; so.color = (1, .84, .62); so.angle = .03; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (.95, .15, -.8); camera(PC, (12, 90))
if SC == 'mur':   # le flanc de la tour, percé de bouches d'aération
    TR = [(-2.6, 6.6, 1.05), (3.9, 5.2, 1.25), (-6.6, 2.6, .95), (8.6, 8.6, 1.1), (.9, 1.7, .80), (-8.8, 8.2, 1.2), (6.6, .9, .9), (1.6, 9.9, 1.0)]; W0 = lambda x, z: .16 * z + 1.0 * br2(x, z, .16, 2) + .45 * br2(x, z, .42, 5) + .16 * br2(x, z, 1.0, 7)
    def fm(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; d = (W0(x, z) - y) * .82
        for a, b, r in TR: yy = np.clip(y - W0(np.float64(a), np.float64(b)), -3, 20); q = np.hypot(x - a - .10 * yy * math.sin(a), z - b - .16 * yy * math.cos(a + b)); d = smin(d, q - r * 1.35 - .0 * yy, .0001) if False else d; ri = np.maximum(np.abs(q - r * 1.12) - .20 * r, np.abs(yy + .05) - .42 * r); d = smin(d, ri, .25); d = np.maximum(d, -(q - r * (.92 + .05 * np.sin(3 * np.arctan2(z - b, x - a) + a))))
        return np.where(y > W0(x, z) + 6.5, 1., d) if False else np.maximum(d, y - 9.5)
    paroi_lisse('mur', fm, (-20, -4.5, -7), (28, 10.2, 18), .14, .9); maille('noirf', np.array([(-30, 9.3, -9), (30, 9.3, -9), (30, 9.3, 25), (-30, 9.3, 25)]), [(0, 1, 2, 3)], matiere('noir', (.008, .004, .002), 1.)); ciel((.34, .22, .13), (.62, .68, .80), .62); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 4.2; so.color = (1, .84, .62); so.angle = .012; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (.98, 0, -.75); camera(PC, (40, 300))
if SC == 'tunnel':   # une galerie, éclairée de loin par une bouche d'aération
    AX = lambda y: (1.0 * np.sin(.16 * (y - 2)) * lisse(1, 12, y) + .15 * np.sin(.6 * y), 1.75 + .35 * np.sin(.22 * y) + .035 * np.clip(y, 0, 40))
    def ft(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; ax, az = AX(y); r = 2.15 + .16 * np.sin(1.1 * y) + .10 * np.sin(2.3 * y + 1); q = np.hypot(x - ax, (z - az) * 1.12) - r; b1 = np.hypot(y - 9.0, z - 2.1) - 1.25; b1 = np.maximum(b1, -(x - 0)); b2 = np.maximum(np.hypot(y - 16.0 + .2 * (x + 1), z - 2.6) - 1.15, x); q = smin(smin(q, b1, .5), b2, .5); return -q
    V, F = sculpte(lambda P: np.maximum(ft(P), -99), (-6, -14, -2.6), (6.5, 34, 7), .15); N = normales(V, F); s_ = -1.; fl = lisse(-.2, -1.6, V[:, 2] - AX(V[:, 1])[1]); w = V; b = np.maximum.reduce([bruit(w, 2.4, i * 1.7) for i in range(3)]); d_ = V - np.c_[AX(V[:, 1])[0], V[:, 1], AX(V[:, 1])[1]]; d_ /= np.linalg.norm(d_, axis=1, keepdims=True); V = V - d_ * ((.13 * b + .04 * bruit(w, 7, 3) + .018 * bruit(w, 17, 5)) * (1 - .75 * fl))[:, None]; n = len(V); c = terre_c(V) * 1.35; c = mx(c, T1(TR1 * .5, n), .5 * lisse(.35, -.15, b) * (1 - fl)); peau('galerie', V, F, c, None, M_TB)
    zt = lambda x, y: float(AX(np.float64(y))[1] - math.sqrt(max(.05, (2.15 + .16 * math.sin(1.1 * y) + .10 * math.sin(2.3 * y + 1)) ** 2 - (x - float(AX(np.float64(y))[0])) ** 2)) / 1.12); FX['zt'] = zt
    ciel((.02, .009, .005), (.55, .30, .18), 1.0); lampe((AX(30.)[0], 32.5, AX(30.)[1] + 1.2), (AX(20.)[0], 18, 1.5), 3.4, 5200, (1, .80, .55)); lampe((.5, -8.5, 3.0), (0, 0, .6), 1.1, 420, (1, .86, .70)); lampe((4.6, 9.0, 2.6), (0, 8.5, 1.2), 1.4, 600, (1, .78, .52)); lampe((-.6, 3.5, 3.4), (.1, 3.0, .4), .9, 260, (1, .84, .62)); lampe((1.8, 19, 4.4), (0, 14, .5), 1., 520, (1, .80, .55))
    em = matiere('jour', (1, .8, .5), 1., Emission_Color=(1, .86, .62, 1), Emission_Strength=2.4); W, FF = sphere_q(20, 32); maille('jour', W * 2.4 + V3(AX(33.5)[0], 34.4, AX(33.5)[1]), FF, em); BO = boules(); camera(PC, (6, 60))
    for i in range(500): y = -8 + 38 * rq.random(); x = AX(y)[0] + rq.normal() * .95; k = .03 + .08 * rq.random() ** 2; abs(x - AX(y)[0]) < 1.9 and inst(BO[i % 7], (x, y, zt(x, y) + k * .5), rq.random(3) * 6, k)
if SC == 'coupe':   # un pan de la termitière s'est détaché : chambres, galeries, meules
    g = np.random.default_rng(12); CH = [(-20, 33, 8.5, 6.0), (4, 37, 9.5, 6.6), (27, 30, 8.8, 6.2), (-31, 15, 7.5, 5.4), (-7, 17, 10.5, 7.2), (18, 12, 9.0, 6.2), (39, 13, 6.5, 5.0), (-21, 2, 7.2, 4.8), (3, 0.5, 8.0, 5.0), (30, -3, 7.0, 4.8), (-43, 30, 6.5, 5.0), (47, 34, 7.0, 5.5)]; ga = []
    for i, a in enumerate(CH):
        for j, b in enumerate(CH):
            if i < j and math.hypot(a[0] - b[0], a[1] - b[1]) < 31: ga.append((V3(a[0], 1.5, a[1]), V3((a[0] + b[0]) / 2 + 2.5 * g.normal(), 1.5 + g.random(), (a[1] + b[1]) / 2 + 2.5 * g.normal()), V3(b[0], 1.5, b[1]), 1.15 + .5 * g.random()))
    ga += [(V3(x, 1, 60), V3(x + 3 * g.normal(), 1.5, 46), V3(c[0], 1.5, c[1]), 1.9) for x, c in ((-26, CH[0]), (8, CH[1]), (34, CH[2]))]
    W1 = lambda x, z: 2.2 * br2(x, z, .045, 2) + 1.0 * br2(x, z, .13, 5) + .35 * br2(x, z, .34, 7)
    def fc(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; d = (W1(x, z) - y) * .9; v = np.full(x.shape, 99.)
        for a, b, r, h in CH: v = np.minimum(v, ell(P, (a, 3.5, b), (r, 9.5, h)))
        for A, B, C, r in ga:
            for p, q in ((A, B), (B, C)): e = q - p; h = np.clip(((P - p) @ e) / (e @ e), 0, 1); v = smin(v, np.linalg.norm((P - p - h[..., None] * e) * V3(1, .7, 1), axis=-1) - r, .8)
        return np.maximum(np.maximum(d, -v), y - 16)
    paroi_lisse('coupe', fc, (-62, -5, -16), (62, 16.6, 62), .48, .42); maille('noirf', np.array([(-90, 15.5, -30), (90, 15.5, -30), (90, 15.5, 90), (-90, 15.5, 90)]), [(0, 1, 2, 3)], matiere('noir', (.03, .012, .006), 1.))
    for a, b, r, h in CH: R = min(r * .62, h * .74); meule((a + .4 * g.normal(), 5.2, b - h * .80 + R * .42), R, rq, 260, .16 if R > 3.5 else .13)
    ciel((.14, .075, .045), (.60, .42, .30), .7); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.4; so.color = (1, .86, .66); so.angle = .05; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.12, 0, -.45); camera(PC, (60, 400))
if SC == 'loge':   # loge royale : voûte basse, sol lisse
    relief = lambda x, y: (lambda x, y: .22 * br2(x, y, .22, 3) + .05 * br2(x, y, .9, 5) + 2.6 * lisse(.80, 1.35, np.hypot((x - 1) / 19, (y - 16) / 27)) * 4 * lisse(4, 14, (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]))(np.asarray(x, float), np.asarray(y, float)); zs = lambda x, y: float(relief(x, y)); sol(relief, 62, 300, lambda V: mx(terre_c(V, .5) * 1.25, terre_c(V, 1.7), lisse(-.2, .5, bruit(V, .3, 1))), M_TB, 14., 1.25); BO = boules()
    for i in range(1500): x, y = -2 + 15 * rq.normal(), 16 + 17 * rq.normal(); k = .06 + .22 * rq.random() ** 2; (abs(x) > 7.4 or not -5 < y < 40) and inst(BO[i % 7], (x, y, zs(x, y) + k * .3), rq.random(3) * 6, k)
    fond_boules(BO, 9000, 100, 40, 24, .5, ((99, 99),))   # murs de la loge
    maille('noirf', np.array([tuple(C0 + dc * 48 + la * a_ + V3(0, 0, z)) for a_, z in ((-120, -20), (120, -20), (120, 80), (-120, 80))]), [(0, 1, 2, 3)], matiere('noir', (.02, .008, .004), 1.)); ciel((.035, .014, .007), (.40, .21, .12), .7); q = V3(0, 14, 3); lampe((-24, -14, 27) if P_ == 'p_reine' else (-22, 44, 24), tuple(q if P_ == 'p_reine' else V3(0, 32, 3)), 9., 11500, (1, .88, .72)); lampe((20, 22, 26), (0, 16, 3), 6., 8500, (1, .72, .46)); camera(PC, (22, 140))
if SC in ('savane', 'fier'):
    SO = P_ == 'p_soir'; relief2 = lambda x, y: .10 * np.sin(np.asarray(x) * .22 + np.asarray(y) * .15) + .06 * br2(np.asarray(x), np.asarray(y), .4, 3); M_TM = realiste(matiere_attr('tour', .92), 1.3, 9, 16, .32, 1.); M_VG = m_vegetal('vg', .55, .35); TA = [(.10, .135, .035), (.16, .18, .055), (.22, .21, .08)]; RA = [rameau(M_VG, rq, TA, 34, 1., (.085, .020), (.20, .15, .10), .12, 1.05) for _ in range(5)]; M_EL = mat_nu(m_mele('ecorce_a', (.10, .075, .05), (.26, .20, .14)), .9); grain(M_EL, 5, .9); brume(M_EL); T0_ = tour(M_TM); HE = [(.46, .31, .11), (.60, .44, .19), (.36, .30, .11)]
if SC == 'savane':
    M_GI = realiste(matiere_attr('robe', .75, Sheen_Weight=.15), 2, 12, 30, .15, .3); brume(M_GI)
    zs = lambda x, y: float(relief2(x, y)); T0_.scale = (1.35, 1.35, 1.54); M_TS = realiste(matiere_attr('laterite', .95), .8, 6, 18, .35, 1.); brume(M_TS); sol(relief2, 140, 260, lambda V: mx(T1((.20, .080, .036), len(V)), T1((.40, .20, .095), len(V)), .5 + .5 * bruit(V, .7, 1)), M_TS, 30., 1.8); M_MT = mat_nu(m_mele('motte', (.18, .07, .03), (.36, .17, .08)), .95); [rocher(x, y, zs(x, y) + k * .2, k, M_MT, i) for i in range(190) for x, y, k in [(rq.normal() * 4, -1 + rq.normal() * 4, .02 + .13 * rq.random() ** 3)] if math.hypot(x, y) > 2.4]
    AR = dict(p_tour=((16, 9.5, 6.8), (24, -11, 7.4), (36, 5, 7.6), (40, -20, 8), (46, 22, 8), (58, -6, 8), (64, 13, 8.5), (72, -30, 9), (80, 31, 9), (94, 3, 9), (104, -17, 9), (110, 24, 9)), p_girafe=((21, 13, 7.4), (30, -12, 7.6), (44, 4, 8), (48, -22, 8), (55, 25, 8), (68, -7, 8.5), (76, 15, 8.5), (84, -33, 9), (95, 34, 9), (110, 2, 9)), p_soir=((18, -12, 7.2), (26, 12, 7.4), (38, -3, 7.8), (46, 24, 8), (50, -24, 8), (66, 9, 8.5), (80, -14, 9), (90, 34, 9)))[P_]
    for q, w, H in AR: p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]), H, H * .62, RA, M_EL, rq, 640 if q < 40 else 300, .16, .19, 0, 9, 1.0 if q < 40 else 1.7)
    n = 78000; nt = 1300; k = rq.integers(nt, size=n); q = -22 + 84 * rq.random(nt) ** 1.5; w = (rq.random(nt) - .5) * (17 + np.clip(q, 0, 99) * 1.35); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * .22; g = (np.hypot(P[:, 0], P[:, 1]) > 2.9) & (((P - P0) @ dc) > 2.0); P = P[g]; hl = (.35 + .75 * rq.random(nt))[k][g] * (.5 + .7 * rq.random(len(P))); fixe = ((P - P0) @ dc) > 17
    Lh = lambda m, P=P, hl=hl: herbes(P[m, 0], P[m, 1], relief2(P[m, 0], P[m, 1]), hl[m], HE, M_VG, rq, .0095, .5); Lh(fixe)
    a0 = set(bpy.data.objects); Lh(~fixe); av = [o for o in bpy.data.objects if o not in a0]; FX['vent'] = []
    for o in av: X = np.empty(len(o.data.points) * 3, np.float32); o.data.position_data.foreach_get('vector', X); X = X.reshape(len(o.data.curves), -1, 3); FX['vent'].append((o, X))
    if SO: ciel((1.05, .42, .16), (.20, .22, .42), .80)
    else: ciel((.95, .60, .34), (.34, .50, .80), .85)
    so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.4 if not SO else 3.0; so.color = (1, .74, .46) if not SO else (1, .52, .26); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.18, 0, -1.15) if not SO else (1.36, 0, 1.75); camera(PC, (16, 170))
    if P_ != 'p_girafe': cadre(RA, rq, PC['f'], [(-1.14, 1.12, 5)] if P_ == 'p_tour' else [(1.16, 1.12, 4)], .55)
    OV = []
    for i in range(9):   # oiseaux au loin
        e = vide('ois'); e.rotation_mode = 'QUATERNION'; OV.append((e, [maille('aile', np.zeros((9, 3)), [(j * 3 + a, j * 3 + a + 1, j * 3 + a + 4, j * 3 + a + 3) for j in range(2) for a in range(2)], matiere('ois', (.03, .025, .022), .9) if 'ois' not in bpy.data.materials else bpy.data.materials['ois'], e) for _ in (0, 1)], rq.random(4)))
    FX['oi'] = OV
if SC == 'fier':   # Paulette au premier plan sur une motte, sa tour floue derrière elle, au soleil levant
    sol(relief, 60, 260, lambda V: terre_c(V) * 1.5, M_TB, 5., 1.6); graviers(BO, 2400, zs, 3.2, 1.0, .10); k = 8.2; T0_.location = tuple(C0 + dc * 135 + la * 22 + V3(0, 0, -9)); T0_.scale = (k, k, k * 1.1); n = 60000; nt = 900; j = rq.integers(nt, size=n); q = 26 + 110 * rq.random(nt); w = (rq.random(nt) - .5) * (30 + q * 1.3); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[j] + rq.normal(size=(n, 3)) * 1.6; herbes(P[:, 0], P[:, 1], np.full(n, -9.), (5 + 5 * rq.random(nt))[j] * (.5 + .7 * rq.random(n)), HE, M_VG, rq, .085, .5)
    for q, w, H in ((120, -52, 58), (150, 66, 62), (170, -8, 60), (200, -95, 66), (210, 40, 66)): p = C0 + dc * q + la * w; arbre(p[0], p[1], -8, H, H * .62, [m_ for m_ in RA], M_EL, rq, 260, .16, 1.5, 0, 9, 13.)
    ciel((.95, .60, .34), (.34, .50, .80), .85); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 3.6; so.color = (1, .78, .52); so.angle = .02; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = (1.10, 0, -.95); camera(PC, (30, 420))
# ---------------------------------------------------------------- acteurs
AV = set(o.name for o in bpy.data.objects)
def place(f, t, x, y, cap, v, ph, zf=None, **k):
    z_ = zf or zs; d = V3(math.sin(cap), -math.cos(cap), 0) * v * t; x, y = x + d[0], y + d[1]; e = .45; pe = (z_(x + e * math.sin(cap), y - e * math.cos(cap)) - z_(x - e * math.sin(cap), y + e * math.cos(cap))) / (2 * e); f.pose(t, qz(cap) @ qx(-math.atan(pe)), (x, y, z_(x, y) + .43 * f.k), pas=v * t / (.548 * f.k) + ph, sol_=z_, **k)
s1 = lambda a, b, t: float(lisse(a, b, np.float64(t)))
if P_ == 'p_girafe': FX['gi'] = Girafe(M_GI)
if P_ == 'p_defile': FX['T'] = [(Termite(1., 0, 'boule'), 2.6, .0, .10), (Termite(.94, 0, 'boule'), 5.4, .25, -.05), (Termite(1.03, 0, 'boule'), -.6, -.12, .05), (Termite(.97, 0, 'boule'), 8.0, .1, .0), (Termite(.95), 1.2, 1.55, .03), (Termite(1.35, 1), 4.0, 2.3, .06)]
if P_ in ('p_fiere', 'p_profil', 'p_face', 'p_bois', 'p_nodule', 'p_jardin'): FX['P'] = Termite(1.)
if P_ == 'p_pose': FX['P'] = Termite(1., 0, 'boule'); FX['A'] = [Termite(.96), Termite(.93, 0, 'boule')]
if P_ in ('p_profil', 'p_face'): FX['A'] = [Termite(.95, 0, 'boule'), Termite(.92)]
if P_ == 'p_jardin': FX['A'] = [Termite(.96, 0, 'pate'), Termite(.93)]
if P_ in ('p_nodule', 'p_bois'): FX['A'] = [Termite(.94)]
if P_ == 'p_nodule': o = bosse_l(M_NO); o.parent = FX['P'].t; o.location = (0, -1.165, -.045); o.scale = (.052,) * 3
if P_ == 'p_tunnel': FX['T'] = [(Termite(1., 0, 'boule'), .1, .25, 1.0), (Termite(.95), 3.4, -.55, 1.0), (Termite(.97, 0, 'boule'), 6.4, .45, 1.05), (Termite(1., 0, 'boule'), 10.5, -.2, 1.0), (Termite(.95), 7.5, -.7, -1.3), (Termite(.96), 14.5, .6, -1.35), (Termite(.96), 19, -.4, -1.35)]
if SC in ('piste', 'mur', 'coupe', 'loge'): EN, EB = espece_foule(), espece_foule('boule'); ES = espece_foule(None, 1)
if SC == 'piste':
    L = []
    for i in range(11):   # pistes qui se croisent, dans les deux sens
        a = [(-19, -9 + 2.0 * i), (-9, -7 + 1.7 * i + 1.5 * rq.normal()), (0, -5.5 + 1.25 * i + 1.0 * rq.normal()), (9, -7 + 1.7 * i + 1.5 * rq.normal()), (19, -10 + 2.1 * i)]; ch = chemin2(a[::1 if i % 2 else -1], zs); vi = RAPIDE * (.9 + .25 * rq.random()); L += [(ch, ch.L * (j + .30 * rq.random()) / 14, vi, .92 + .14 * rq.random(), (EB if i % 2 and rq.random() < .75 else ES if rq.random() < .04 else EN), rq.random()) for j in range(14)]
    FX['F'] = Foule(L)
if SC == 'mur':
    def pm(a, b, x0, z0, v):
        def f(s): x, z = x0 + a * s, z0 + b * s; h = lambda x, z: float(W0(np.float64(x), np.float64(z))); y = h(x, z); e = .5; dx, dz = (h(x + e, z) - h(x - e, z)) / (2 * e), (h(x, z + e) - h(x, z - e)) / (2 * e); return V3(x, y - .12, z), V3(a, dx * a + dz * b, b), V3(dx, -1, dz)
        return f
    L = []
    for a, b, r in TR:   # elles réparent les bords des bouches d'aération : autour, lentement
        nj = 3 + int(r > 1); sj = 1 if rq.random() < .5 else -1; t0_ = rq.random() * 6
        for j in range(nj):
            th = t0_ + (j + .35 * rq.random()) * 6.283 / nj; R = r * (1.62 + .16 * rq.random()); w = sj * .55 / R; hy = lambda x, z: float(W0(np.float64(x), np.float64(z)))
            def f(s, a=a, b=b, R=R, th=th, sg=np.sign(w)): q = th + sg * s / R; x, z = a + R * math.cos(q), b + R * math.sin(q); e = .4; dx, dz = (hy(x + e, z) - hy(x - e, z)) / (2 * e), (hy(x, z + e) - hy(x, z - e)) / (2 * e); av_ = V3(-math.sin(q) * sg, 0, math.cos(q) * sg); av_[1] = dx * av_[0] + dz * av_[2]; return V3(x, hy(x, z) - .10 - .30 * r * math.exp(-((R / r - 1.2) / .25) ** 2), z), av_, V3(dx, -1, dz)
            L.append((f, 0, .62, .95, EB if j % 3 == 0 else EN, rq.random()))
    for i in range(22): a = rq.random() * 6.283; L.append((pm(math.cos(a), math.sin(a), -13 + 27 * rq.random(), -1 + 13 * rq.random(), 1), 0, RAPIDE * (.8 + .3 * rq.random()), .95, EB if rq.random() < .5 else EN, rq.random()))
    L = [l for l in L if all(math.hypot(q_[0] - a, q_[2] - b) > r * 1.25 for u in (0, 2, 4) for q_ in [l[0](u)[0]] for a, b, r in TR)]; FX['F'] = Foule(L)
if SC == 'coupe':
    L = []
    for a, b, r, h in CH:   # au sol des chambres et sur les meules
        for j in range(12):
            y = -1.0 + 6 * rq.random(); x0 = a + (rq.random() - .5) * r * 1.1; sg = 1 if rq.random() < .5 else -1
            def f(s, a=a, b=b, r=r, h=h, y=y, x0=x0, sg=sg): u = (x0 - a + sg * s) / (r * .78); u = (u + 1) % 4 - 1; d_ = sg if u <= 1 else -sg; u = u if u <= 1 else 2 - u; k = math.sqrt(max(.05, 1 - (u * .78) ** 2 - ((y - 3.5) / 9.5) ** 2)); return V3(a + u * r * .78, y, b - h * k + .05), V3(d_, 0, .5 * u * d_ * h / r), V3(-u * .6, 0, 1)
            L.append((f, 0, RAPIDE * (.7 + .4 * rq.random()), 1., EB if rq.random() < .3 else EN, rq.random()))
    for A, B, C, r in ga:
        for j in range(3):
            K = bezier([tuple(A), tuple(B), tuple(C)], 60); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
            def f(s, K=K, D=D, r=r): s = s % D[-1]; q = lambda u: np.array([np.interp(u, D, K[:, i]) for i in range(3)]); d = q(min(s + .5, D[-1])) - q(max(s - .5, 0)); d /= np.linalg.norm(d); n = V3(0, 0, 1) - d * d[2]; n = n / np.linalg.norm(n) if np.linalg.norm(n) > .25 else V3(-1, 0, 0); return q(s) - n * (r - .1) + V3(0, -.6, 0), d, n
            L.append((f, D[-1] * rq.random(), RAPIDE * (1 if rq.random() < .5 else -1) * (.9 + .2 * rq.random()), 1., EN if rq.random() < .5 else EB, rq.random()))
    FX['F'] = Foule(L)
if SC == 'loge':
    EO = espece_foule('oeuf'); FX['R'] = Reine(); L = []; fr = FX['R'].forme(0)
    def bord(y): u = np.clip(y / 34, .03, .985); k = np.abs(FX['R'].u - u) < .006; return fr[k, 0].min(), fr[k, 0].max()
    for i in range(64):   # cour serrée, têtes contre la reine
        c = -1 if i % 2 else 1; y = 1.0 + 32.5 * (i // 2 + .5 * rq.random()) / 32; X = bord(y); x = (X[0] if c < 0 else X[1]) * 1.0 + c * (1.05 + .18 * rq.random()); ca = V3(-c, .35 * rq.normal(), 0); L.append((lambda s, x=x, y=y, ca=ca, g=rq.random() * 6: (V3(x, y, zs(x, y)) + ca * .10 * math.sin(2.2 * s + g), ca + V3(0, .12 * math.sin(1.3 * s + g), 0), V3(-ca[0] * .28, 0, 1)), 0, .001, .95 + .12 * rq.random(), ES if i % 23 == 5 else EN, rq.random()))
    FX['cour'] = L; FX['F0'] = Foule([(f, 0, 0., k, ME, ph) for f, _, _, k, ME, ph in L]); M2 = []
    for i in range(26):   # va-et-vient des porteuses
        y0 = -12 + 4 * rq.random(); s_ = -1 if i % 4 else 1; ch = chemin2([(s_ * (13 + 3 * rq.random()), -12), (s_ * (10.5 + 1.5 * rq.random()), 2), (s_ * (9.4 + 1.2 * rq.random()), 17), (s_ * (10 + rq.random()), 31), (s_ * (3.0 + 2.0 * rq.random()), 39.5)][::1 if i % 2 else -1], zs); M2.append((ch, ch.L * rq.random(), RAPIDE * (.95 + .2 * rq.random()), .95, EO if i % 2 == 0 else EN, rq.random()))
    FX['F'] = Foule(M2); FX['roi'] = Termite(2.0); [couleurs(o.data and o, T1((.16, .055, .022), len(o.data.vertices))) for o in (FX['roi'].B,)]
    g = np.random.default_rng(8); FX['oe'] = []
    for i in range(46): o = bosse_l(M_OE); a, r_ = g.random() * 6.283, 1.5 * g.random() ** .6; x, y = -2.0 + r_ * math.cos(a), 36.6 + .7 * r_ * math.sin(a); o.location = (x, y, zs(x, y) + .10 + .13 * (1.5 - r_) * g.random()); o.scale = (.10, .22, .10); o.rotation_euler = (.2 * g.normal(), .2 * g.normal(), g.random() * 6)
    o = bosse_l(M_OE); FX['ponte'] = o
if SC in ('savane', 'fier', 'coupe', 'mur', 'loge', 'piste', 'tunnel'):
    if SC in ('savane',): Repere(-1.02, 1.02, -1.02, 1.02)
    elif SC in ('mur', 'piste', 'coupe', 'tunnel'): Repere()
if SC == 'tunnel': PO = [bosse_l(matiere('poussiere', (1, .85, .6), 1., Emission_Color=(1, .8, .5, 1), Emission_Strength=.5) if not i else bpy.data.materials['poussiere']) for i in range(240)]; PQ = rq.random((240, 5))
if SC == 'mur': PO = [bosse_l(matiere('poussiere', (.8, .5, .3), 1.) if not i else bpy.data.materials['poussiere']) for i in range(150)]; PQ = rq.random((150, 5))
ACTEURS = [o for o in bpy.data.objects if o.name not in AV]
def vent(t):
    for o, X in FX['vent']: w = np.linspace(0, 1, X.shape[1])[None, :] ** 1.6; p = X[:, 0]; a = .060 * np.sin(1.9 * t - .35 * p[:, 0] - .2 * p[:, 1]) + .025 * np.sin(4.3 * t + 2.1 * p[:, 0] + 1.3 * p[:, 1]); h = (X[:, -1, 2] - X[:, 0, 2])[:, None]; Y = X.copy(); Y[..., 0] += a[:, None] * w * h * 1.6; Y[..., 1] += .4 * a[:, None] * w * h; o.data.position_data.foreach_set('vector', Y.ravel().astype(np.float32)); o.data.update_tag()
def pose(t):
    if P_ == 'p_defile':
        for f, y, x, c in FX['T']: place(f, t, x + .16 * math.sin(.7 * (y - 1.35 * t)), y, c, RAPIDE * (1 if x < 1 else .85), y * .37, tete=(-.10 + .05 * math.sin(4 * t + y), .09 * math.sin(2 * t + y)), mand=.7)
    if P_ == 'p_fiere': FX['P'].pose(t, qz(.30) @ qx(-.10 - .02 * math.sin(1.1 * t)), (0, 0, zs(0, 0) + .47), .06 * s1(.5, .9, t) , (-.22 + .16 * math.sin(1.2 * t), .22 * math.sin(.8 * t + .4)), zs, .3 + .3 * math.sin(2.1 * t), resp=1.)
    if P_ == 'p_profil': place(FX['P'], t, 0, .45, -.12, .26, .1, tete=(.08 + .10 * math.sin(2.1 * t), .16 * math.sin(1.3 * t)), mand=.4 + .3 * math.sin(3 * t), resp=1.); place(FX['A'][0], t, 2.0, 2.4, .05, .95, .3, mand=.7); place(FX['A'][1], t, 2.6, -2.2, 3.1, .8, .5)
    if P_ == 'p_face': FX['P'].pose(t, qz(-.12) @ qx(-.04), (0, 0, zs(0, 0) + .43), .25 * s1(1.5, 2.1, t), (-.05 + .16 * math.sin(1.4 * t), .26 * math.sin(1.05 * t)), zs, .5 + .5 * math.sin(3.2 * t), 1.25, 1.); place(FX['A'][0], t, 1.8, 3.4, -.45, .6, .3, mand=.7); place(FX['A'][1], t, -1.9, 3.0, 2.2, .5, .5)
    if P_ == 'p_pose':   # elle apporte sa boulette, la tasse sur le mur, puis recule
        f = FX['P']; av = -.62 * s1(0, 1.0, t) + .55 * s1(2.05, 2.75, t); ap = s1(.8, 1.2, t) * (1 - s1(1.75, 2.1, t)); tas = ap * .085 * math.sin(2 * math.pi * 3.1 * t); y = -.30 + av; o = f.ch
        if 'par' not in FX: FX['par'] = o.parent
        f.pose(t, qz(-.03) @ qx(.05 * ap), (0, y, zs(0, y) + .43 + .03 * ap), pas=(-av) / .548 + (.55 if t > 2.05 else 0) * 0, tete=(-.16 + .30 * ap + tas, .10 * math.sin(2 * t) * (1 - ap) + .10 * ap * math.sin(2 * math.pi * 1.5 * t)), sol_=zs, mand=.75 - .45 * ap * (.5 + .5 * math.sin(9 * t)) + .3 * s1(1.75, 2., t)); bpy.context.view_layer.update()
        T1_ = 1.72
        if t < T1_: o.parent = FX['par']; o.matrix_parent_inverse = Matrix(); o.location = (0, -1.155, -.05); o.rotation_euler = (0, 0, 0)
        else:
            if 'fix' not in FX:   # position exacte au moment où elle la lâche
                tl = T1_; FX['fix'] = 1; pose(tl - 1e-4); bpy.context.view_layer.update(); FX['fix'] = o.matrix_world.copy(); return pose(t)
            if FX['fix'] != 1: o.parent = None; o.matrix_world = FX['fix']
        place(FX['A'][0], t, 2.7, .6, .15, .45, .2, tete=(0, .2 * math.sin(2 * t))); place(FX['A'][1], t, -1.5, 3.6, .25, .8, .6, mand=.7)
    if P_ == 'p_bois':   # elle ronge le bois mort
        w = math.sin(2 * math.pi * 1.6 * t); FX['P'].pose(t, qz(.02) @ qx(-.06), (.03, -.42 - .02 * w, zs(0, -.4) + .45), .12 * s1(1.2, 1.7, t), (.02 + .10 * w, .09 * math.sin(2.1 * t)), zs, .55 + .55 * math.sin(2 * math.pi * 3.2 * t), .8, 1.); place(FX['A'][0], t, 2.3, 1.6, -.35, .5, .3)
    if P_ == 'p_nodule':   # elle mange les nodules blancs du champignon
        w = math.sin(2 * math.pi * 1.4 * t); FX['P'].pose(t, qz(-.02) @ qx(-.08), (.0, -.37 - .02 * w, zs(0, -.3) + .47), .10 * s1(1.0, 1.5, t), (.0 + .08 * w, .08 * math.sin(1.7 * t)), zs, .5 + .5 * math.sin(2 * math.pi * 2.8 * t), .8, 1.); place(FX['A'][0], t, 1.9, 1.2, .5, .35, .3)
    if P_ == 'p_jardin': place(FX['P'], t, -.25, .55, -.55, .30, 0, tete=(.12 + .12 * math.sin(4 * t), .12 * math.sin(1.3 * t)), mand=.5 + .5 * math.sin(6 * t), resp=1.); place(FX['A'][0], t, 2.6, -.4, 1.75, .75, .3, mand=.7); place(FX['A'][1], t, -3.2, 1.0, -1.9, .65, .6)
    if P_ == 'p_tunnel':
        for f, y, x, v in FX['T']:
            yy = y - v * t * 1.; cap = 0 if v > 0 else math.pi; xx = lambda q: float(AX(np.float64(q))[0]) + x; e = .3; dx = (xx(yy - e) - xx(yy + e)) / (2 * e) * (1 if v > 0 else -1); z_ = FX['zt']; pe = (z_(xx(yy - e), yy - e) - z_(xx(yy + e), yy + e)) / (2 * e) * (1 if v > 0 else -1); ro = .33 * x; f.pose(t, qz(cap + math.atan(dx) * (1 if v > 0 else -1) * 1) @ qx(-math.atan(pe)) @ qy((-1 if v > 0 else 1) * ro), (xx(yy), yy, z_(xx(yy), yy) + .42 * f.k), abs(v) * t / (.548 * f.k) + y * .37, (.05 * math.sin(3 * t + y), .10 * math.sin(2 * t + y)), z_, .6)
        for o, p in zip(PO, PQ): y = -3.5 + (p[0] * 34 + (.9 + .8 * p[1]) * t) % 34; a, z = AX(y); r = 1.7 * math.sqrt(p[2]); q = 6.283 * p[3] + .25 * t; o.location = (a + r * math.cos(q), y, z + r * .85 * math.sin(q)); k = (.006 + .012 * p[4] ** 2) * (.6 if y < -2 else 1); o.scale = (k,) * 3
    if SC in ('piste', 'mur', 'coupe'): FX['F'].pose(t)
    if SC == 'mur':   # l'air tiède sort des bouches et emporte la poussière
        for i, (o, p) in enumerate(zip(PO, PQ)): a, b, r = TR[i % len(TR)]; u = (p[0] + t / (2.4 + p[1])) % 1; q = 6.283 * p[2]; R = r * .75 * math.sqrt(p[3]) * (1 + .8 * u); y0 = float(W0(np.float64(a), np.float64(b))); o.location = (a + R * math.cos(q) + 1.2 * u * u + .15 * math.sin(3 * t + q), y0 + 1.5 - 5.0 * u, b + R * math.sin(q) + 2.6 * u ** 1.5); k = (.012 + .022 * p[4] ** 2) * math.sin(math.pi * u) ** .5; o.scale = (k,) * 3
    if SC == 'loge':
        FX['R'].pose(t); FX['F'].pose(t)
        for (o, *_), (f, _, _, k, ME, ph) in zip(FX['F0'].L, FX['cour']): p, a, n = f(t); a = a / np.linalg.norm(a); n = n / np.linalg.norm(n); a = a - n * (a @ n); a /= np.linalg.norm(a); x = np.cross(-a, n); o.location = tuple(p + n * .43 * k); o.rotation_quaternion = Matrix(np.stack([x, -a, n], 1).tolist()).to_quaternion(); o.data = ME[int((ph * 8 + 1.2 * t)) % len(ME)]
        FX['roi'].pose(t, qz(.95), (5.0, -3.2, zs(5.0, -3.2) + .43 * 2.0), .15 * math.sin(.9 * t), (.08 * math.sin(1.5 * t), .15 * math.sin(.9 * t)), zs, .3)
        u = (t % 3.2) / 3.2; e = s1(.05, .55, u); ch_ = s1(.55, .72, u); xb = float(FX['R'].forme(t)[-120:, 0].mean()); o = FX['ponte']; o.location = (xb, 33.75 + .75 * e, 3.35 - 0 * e - 3.0 * ch_); o.scale = (.10, .22 * (.25 + .75 * e), .10); o.rotation_euler = (.6 * ch_, 0, 0)
    if SC == 'savane':
        vent(t)
        for i, (e, W, h) in enumerate(FX['oi']):
            p = C0 + dc * (70 + 14 * h[1]) + la * (-34 + 8.5 * i * .55 + 5 * h[0] + 5.5 * t) + V3(0, 0, 13 + 6 * h[2] + .3 * math.sin(2 * t + i)); e.location = tuple(p); e.rotation_quaternion = Vector(tuple(la)).to_track_quat('-Y', 'Z'); b = .5 * math.sin(2 * math.pi * 2.2 * t + 6 * h[3]); u = np.linspace(0, 1, 3)
            for o, c in zip(W, (-1, 1)): maj(o, np.concatenate([np.c_[c * 1.1 * u * math.cos(b), np.full(3, y_) + .18 * u * u, 1.1 * u * math.sin(b) * (1 - .25 * u)] for y_ in (-.17, .02, .17)]))
        if 'gi' in FX: FX['gi'].pose(t, tuple(V3(6.9, 3.2, zs(6.9, 3.2))), -.95)
AV2 = set(o.name for o in bpy.data.objects); pose(0. if MODE == 'animal' else 40 / 24); ACTEURS += [o for o in bpy.data.objects if o.name not in AV2]

rendu(pose, ACTEURS, ombre=.45, marge=.07)
