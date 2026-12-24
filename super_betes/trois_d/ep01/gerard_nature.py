# Gérard le tardigrade, version documentaire : python gerard_nature.py sortie/ plan mode images   (1 unité = 0,25 mm)
import sys, studio
P0 = sys.argv[2]
# env : vert (mousse mouillée), sec, gel, chaud, uv, esp, mer, mont, jard ; l : cap de Gérard ; fa : axe de la feuille ; p, c, f, d, fl : caméra
G_ = dict(env='vert', l=0., fa=.12, sd=9, cl='moyen')
def P(**k): d = dict(G_); d.update(k); return d
PLANS = dict(
 g_large=P(p=(-9.5, -9.0, 3.4), c=(.3, .2, 1.25), f=44, d=.16, fl=(-.2, -.4, .6), l=.35, sd=11, cl='large'),
 g_gros=P(p=(-3.3, -6.6, 1.35), c=(.08, -.50, .50), f=100, d=.085, fl=(-.12, -1.0, .60), l=.05, cl='gros'),
 g_marche=P(p=(-7.6, -5.2, 1.35), c=(.0, -.1, .70), f=86, d=.12, fl=(-.32, -.6, .6), l=.12, sd=12),
 g_dessus=P(p=(-2.2, -3.6, 9.2), c=(.05, -.15, .3), f=66, d=.14, fl=(0, -.3, .9), l=.5, fa=.45, sd=13),
 g_jardin=P(env='jard', p=(-19, -29, 6.6), c=(.8, 0, 2.0), f=74, d=1.3, fl=(0, 0, .5), l=.75, fa=.6, sd=14, cl='large'),
 g_face=P(p=(-.55, -7.6, 1.10), c=(.02, -.6, .50), f=108, d=.085, fl=(0, -1.0, .55), l=.03, fa=.0, sd=15, cl='gros'),
 g_pattes=P(p=(-5.2, -3.6, .75), c=(-.18, -.12, .30), f=128, d=.075, fl=(-.38, -.35, .2), l=.0, sd=16, cl='gros'),
 g_dos=P(p=(-3.6, 7.0, 2.6), c=(.05, -.2, .62), f=84, d=.12, fl=(0, .5, .8), l=.10, sd=17),
 g_griffes=P(p=(-3.0, -4.2, .62), c=(-.22, -.62, .17), f=172, d=.050, fl=(-.38, -.75, .1), l=.0, sd=16, cl='gros'),
 g_mange=P(p=(-4.6, -4.6, .95), c=(.05, -1.0, .46), f=138, d=.065, fl=(-.06, -1.15, .45), l=.0, sd=18, cl='gros'),
 g_mer=P(env='mer', p=(-7.2, -6.2, 2.0), c=(.0, .0, .75), f=72, d=.12, fl=(-.2, -.5, .6), l=.2),
 g_mont=P(env='mont', p=(-7.0, -7.4, 1.5), c=(.1, .1, 1.05), f=62, d=.10, fl=(-.2, -.5, .6), l=.3),
 g_glace=P(env='gel', p=(-6.6, -6.8, 1.9), c=(.0, -.05, .72), f=76, d=.12, fl=(-.2, -.5, .6), l=.25, sd=43),
 g_gel=P(env='gel', p=(-5.2, -7.4, 2.5), c=(.0, .0, .55), f=84, d=.11, fl=(-.1, -.35, .4), l=.35, sd=20),
 g_gelg=P(env='gel', p=(-2.2, -5.6, 1.25), c=(.05, -.02, .34), f=104, d=.060, fl=(-.1, -.40, .35), l=.75, sd=21, cl='gros'),
 g_vert=P(p=(-5.6, -7.6, 2.2), c=(.0, -.05, .62), f=88, d=.12, fl=(-.2, -.5, .6), l=.35, sd=19),
 g_sec=P(env='sec', p=(-5.6, -7.6, 2.2), c=(.0, -.05, .62), f=88, d=.12, fl=(-.2, -.5, .6), l=.35, sd=19),
 g_tete=P(env='sec', p=(-3.6, -5.6, 1.2), c=(.02, -.66, .52), f=120, d=.075, fl=(-.1, -.85, .5), l=.08, sd=19, cl='gros'),
 g_rentre=P(env='sec', p=(-5.4, -3.2, .9), c=(-.12, -.05, .32), f=122, d=.080, fl=(-.38, -.2, .25), l=.0, sd=22, cl='gros'),
 g_tonnelet=P(env='sec', p=(-4.6, -7.4, 2.3), c=(0, -.05, .46), f=98, d=.10, fl=(-.1, -.35, .45), l=.55, sd=23),
 g_grain=P(env='sec', p=(-7.0, -9.4, 5.6), c=(.2, .3, .3), f=66, d=.16, fl=(0, -.1, .4), l=.9, sd=24, cl='large'),
 g_tun=P(env='sec', p=(-6.6, -1.6, .95), c=(.0, .0, .38), f=132, d=.065, fl=(-.36, -.05, .4), l=.10, sd=25, cl='gros'),
 g_tunh=P(env='sec', p=(-1.4, -3.2, 6.0), c=(.0, .0, .3), f=112, d=.075, fl=(0, 0, .7), l=.85, sd=26, cl='gros'),
 g_tunf=P(env='sec', p=(-1.2, -6.6, .85), c=(.03, -.1, .37), f=128, d=.065, fl=(0, -.55, .35), l=.15, sd=27, cl='gros'),
 g_jour=P(env='sec', p=(-6.8, -6.8, 1.7), c=(.2, .1, .85), f=68, d=.13, fl=(-.1, -.3, .35), l=.6, sd=28),
 g_soir=P(env='sec', p=(-6.8, -6.8, 1.7), c=(.2, .1, .85), f=68, d=.13, fl=(-.1, -.3, .35), l=.6, sd=28, lum='soir'),
 g_nuit=P(env='sec', p=(-6.8, -6.8, 1.7), c=(.2, .1, .85), f=68, d=.13, fl=(-.1, -.3, .35), l=.6, sd=28, lum='nuit'),
 g_chaud=P(env='chaud', p=(-5.4, -6.6, 1.9), c=(.0, .1, .55), f=78, d=.11, fl=(-.1, -.35, .4), l=.5, sd=30),
 g_uv=P(env='uv', p=(-4.4, -6.0, 1.5), c=(.0, .0, .42), f=94, d=.085, fl=(-.1, -.4, .4), l=.65, sd=31, cl='gros'),
 g_esp=P(env='esp', p=(-1.2, -11.5, 1.3), c=(.35, 0, .05), f=66, d=.02, fl=(0, 0, 0), l=.7),
 g_espg=P(env='esp', p=(-1.6, -5.4, .7), c=(.0, 0, -.02), f=88, d=.02, fl=(0, -.3, 0), l=1.0, cl='gros'),
 g_esps=P(env='esp', p=(4.6, -8.0, 1.15), c=(-.75, 0, .28), f=66, d=.02, fl=(0, 0, 0), l=.4),
 g_retour=P(p=(-5.6, -7.8, 2.7), c=(.1, .1, .45), f=70, d=.12, fl=(-.2, -.4, .5), l=.3, sd=32),
 g_oeufs=P(p=(-3.4, -5.4, 1.5), c=(.02, -.1, .20), f=104, d=.060, fl=(-.1, -.35, .2), l=.3, sd=33, cl='gros'),
 g_famille=P(p=(-6.6, -7.4, 2.2), c=(.05, -.3, .52), f=70, d=.12, fl=(-.3, -.7, .5), l=.25, sd=34),
 g_eau=P(env='sec', p=(-4.8, -7.2, 1.7), c=(0, 0, .62), f=88, d=.10, fl=(-.1, -.35, .45), l=.55, sd=35),
 g_regonfle=P(p=(-5.6, -6.4, 1.6), c=(0, -.12, .52), f=92, d=.10, fl=(-.2, -.45, .5), l=.30, sd=36),
 g_antar=P(env='gel', p=(-9.0, -10.0, 4.2), c=(.2, .4, 1.0), f=52, d=.20, fl=(0, -.2, .3), l=1.1, sd=37, cl='large'),
 g_degel=P(p=(-2.2, -5.6, 1.25), c=(.05, -.02, .34), f=104, d=.060, fl=(-.1, -.40, .35), l=.75, sd=21, cl='gros'),
 g_reveil=P(p=(3.2, -6.4, 1.15), c=(-.02, -.46, .55), f=96, d=.085, fl=(.12, -1.0, .60), l=-.05, sd=38, cl='gros'),
 g_sel=P(p=(-6.0, -8.6, 2.6), c=(.85, .25, .95), f=66, d=.13, fl=(-.2, -.4, .6), l=.3, sd=39),
 g_loin=P(p=(-6.5, 10.5, 3.3), c=(.2, -1.4, 1.05), f=50, d=.17, fl=(0, -.3, .6), l=.12, sd=40, cl='large', lum='soir'),
 g_ouv1=P(p=(10.5, -8.6, 2.6), c=(-.2, .1, 1.35), f=42, d=.17, fl=(.2, -.3, .6), l=-.45, fa=-.2, sd=41, cl='large', lum='soir'),
 g_ouv2=P(p=(-3.4, -11.5, 2.3), c=(.1, -.2, 1.0), f=52, d=.15, fl=(-.1, -.7, .6), l=.16, sd=42, cl='large'))
PC = PLANS[P0]; ENV = PC['env']; LUM = PC.get('lum', 'jour'); SEC = ENV in ('sec', 'uv'); GEL = ENV == 'gel'; NUIT = LUM == 'nuit'
studio.BR = dict(vert=(.17, .30, .055), jard=(.24, .36, .10), sec=(.42, .29, .14), uv=(.030, .016, .085), gel=(.26, .48, .74), chaud=(.16, .045, .012), mer=(.030, .20, .26), mont=(.22, .38, .66), esp=(0, 0, 0))[ENV]
if LUM == 'soir': studio.BR = (.44, .24, .07) if ENV == 'sec' else (.36, .27, .055)
if NUIT: studio.BR = (.020, .035, .075)
from tardigrade import *
LEG = 'LEGER' in os.environ; rq = np.random.default_rng(PC['sd']); D = np.random.default_rng(PC['sd'] + 500); sc.view_settings.exposure = 0
ETAT['cl'] = PC['cl']; CAM, CIB = A3(*PC['p']), A3(*PC['c']); u_ = (CIB - CAM) * A3(1, 1, 0); u_ /= np.linalg.norm(u_); v_ = A3(u_[1], -u_[0], 0)   # u_ : vers le fond ; v_ : vers la droite de l'image
ici = lambda a, b, z: tuple(CIB * A3(1, 1, 0) + u_ * a + v_ * b + A3(0, 0, z))
LK, LC_ = ici(-4.2, -3.8, 5.6), ici(4.6, 2.6, 4.6); SOM = {}; AX = (CIB - CAM) / np.linalg.norm(CIB - CAM); DR = np.cross(AX, A3(0, 0, 1)); DR /= np.linalg.norm(DR); HA = np.cross(DR, AX)
def rocher(x, y, z, k, mat, g, ecr=(1.3, 1, .8), ru=1.): return bosse('roche', tuple(k * e for e in ecr), mat, None, (x, y, z), (0, 0, g), extra=lambda W: W * (1 + ru * (.28 * bruit(W, 1.8, g) + .12 * bruit(W, 4.6, g) + .05 * bruit(W, 11, g)))[:, None])
def brume_(m): brume(m); return m
def place(me, p, rot, k, l_=.80):   # pose une feuille, sauf si elle cache Gérard, le traverse ou lui prend la lumière
    if me.name not in SOM: v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); SOM[me.name] = v.reshape(-1, 3)[::2]
    o = inst(me, p, rot, k); M_ = np.array(Matrix.LocRotScale(Vector(p), Euler(tuple(rot)), Vector((k,) * 3))); W = SOM[me.name] @ M_[:3, :3].T + M_[:3, 3]; R = W - CAM; pr = R @ AX; q = PC['f'] / 18 / np.maximum(pr, .05); X, Y = R @ DR * q, R @ HA * q * 16 / 9
    bad = ((np.hypot(W[:, 0], W[:, 1]) < 2.0) & (W[:, 2] > -.12)).any() or ((pr > .05) & (pr < np.linalg.norm(CIB - CAM) + 1.3) & (np.abs(X) < l_) & (np.abs(Y) < 1.)).any()
    if not TERRE: a_, b_ = loc_(W[:, 0], W[:, 1]); bad = bad or ((np.abs(a_) < 2.75 * np.clip(1 - (np.abs(b_) / 13) ** 2.6, 0, 1) ** .7) & (np.abs(b_) < 11.5) & (np.abs(W[:, 2] - HS(W[:, 0], W[:, 1]) - .15) < .45)).any()   # ni ne traverse la grande feuille
    for L_ in (LK, LC_):
        a = np.array(L_); d = A3(0, 0, .5) - a; t = np.clip((W - a) @ d / (d @ d), 0, 1); bad = bad or (np.linalg.norm(W - a - t[:, None] * d, axis=1) < 1.15).any()
    if bad: bpy.data.objects.remove(o); return None
    return o
# ---------------------------------------------------------------- mousse : feuilles d'une seule couche de cellules
def attr(m, nom, W): a = m.attributes.new(nom, 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(W, np.float32).ravel())
def m_cell(nom, trans, rug=.40, coat=.16, relief=.35, force=1., voile=True):   # parois des cellules, chloroplastes, cellules bombées
    m = m_vegetal(nom, rug, trans, voile); n = m.node_tree; N = n.nodes.new; L = n.links.new; b = n.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .16; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; ce = N('ShaderNodeAttribute'); ce.attribute_name = 'cell'
    def vo(ech, feat): v = N('ShaderNodeTexVoronoi'); v.feature = feat; v.inputs['Scale'].default_value = ech; L(ce.outputs['Vector'], v.inputs['Vector']); return v
    def mr(s, a, b_, c, d): r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; [setattr(r.inputs[i], 'default_value', q) for i, q in ((1, a), (2, b_), (3, c), (4, d))]; L(s, r.inputs[0]); return r.outputs[0]
    def mul(a, b_): p = N('ShaderNodeMath'); p.operation = 'MULTIPLY'; L(a, p.inputs[0]); L(b_, p.inputs[1]); return p.outputs[0]
    e = vo(6.0, 'DISTANCE_TO_EDGE'); w = vo(6.0, 'F1'); c = vo(27, 'F1'); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .9; no.inputs['Detail'].default_value = 5; L(ce.outputs['Vector'], no.inputs['Vector']); se = N('ShaderNodeSeparateColor'); L(w.outputs['Color'], se.inputs[0])
    k = mul(mul(mr(e.outputs['Distance'], .008, .075, 1 - .50 * force, 1.06), mr(c.outputs['Distance'], .22, .52, 1 + .20 * force, 1 - .22 * force)), mul(mr(se.outputs[0], 0, 1, .86, 1.14), mr(no.outputs[0], .32, .68, .74, 1.22))); mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; L(at.outputs['Color'], mu.inputs[0]); L(k, mu.inputs['Scale'])
    for l in [l for l in n.links if l.from_node == at and l.to_node != mu]: q = l.to_socket; n.links.remove(l); L(mu.outputs[0], q)
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = relief; bp.inputs['Distance'].default_value = .035; L(mr(e.outputs['Distance'], 0, .17, 0, 1), bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return m
M_MO = m_cell('mousse', .46 if not SEC else .30, .40 if not SEC else .75, .16 if not (SEC or GEL) else 0, .40 if not SEC else .7); M_SO = m_cell('mousse_sol', .40 if not SEC else .22, .50 if not SEC else .78, .07 if not (SEC or GEL) else 0, .45 if not SEC else .8, 1. if not SEC else .7)
TA = [(.060, .155, .012), (.100, .215, .020), (.155, .255, .030), (.215, .285, .045)]
if SEC: TA = [(.235, .150, .055), (.300, .205, .085), (.165, .110, .045), (.255, .195, .070)]
if GEL: TA = [(.26, .46, .56), (.38, .58, .70), (.20, .38, .42), (.50, .68, .82)]
def limbe_(L, l, n, m, tr, courb, ond, g, ne=.05):   # feuille lancéolée en gouttière, nervure, pointe recourbée
    t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(-1, 1, m), n); w = l * np.minimum(1, .45 + 3.2 * t) * np.clip(1 - t ** 2.4, 0, 1) ** .85 * np.clip((1 - t) * 9, 0, 1) ** .5; an = courb * t ** 1.3; dy = np.cos(an); dz = -np.sin(an); q = (t.reshape(n, m)[:, 0], L / (n - 1)); Y = np.concatenate([[0], np.cumsum(dy.reshape(n, m)[:-1, 0])]) * q[1]; Z = np.concatenate([[0], np.cumsum(dz.reshape(n, m)[:-1, 0])]) * q[1]
    x = w * u; h = tr * np.abs(u) ** 1.7 * w + ne * l * np.exp(-(x / (.09 * l)) ** 2) * (1 - t) + ond * l * np.sin(7 * t + 2.4 * u + g) * np.abs(u); V = np.c_[x, np.repeat(Y, m) + h * np.repeat(np.sin(courb * np.linspace(0, 1, n) ** 1.3), m), np.repeat(Z, m) + h * np.repeat(np.cos(courb * np.linspace(0, 1, n) ** 1.3), m)]
    return V, np.c_[x * 1.5, L * t * .8, t * 0 + g], np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]), t, u
def teinte_f(V, t, u, coul, g): c = np.tile(A3(*coul), (len(V), 1)) * (1 + .20 * bruit(V, .9, g))[:, None]; c = c * (1 - .28 * np.exp(-(u / .07) ** 2))[:, None]; c = mx(c, T1(A3(.30, .27, .06) if not GEL else A3(.7, .8, .88), len(V)), .55 * lisse(.80, 1., t)); return c * (.62 + .38 * lisse(0, .3, t))[:, None]
def pousse(rq, coul, n=30, H=8., L=4.0, l=.58, ouvre=1.05, res=(24, 7)):   # tige feuillue : feuilles en spirale, de plus en plus serrées vers le haut
    VV, WW, FF, CC, k = [], [], [], [], 0; ax = lambda t: A3(.5 * math.sin(2.2 * t + coul), .3 * math.sin(3 * t), H * t); T = tuyau([tuple(ax(t)) for t in np.linspace(0, 1, 6)], ([0, 1], [.17, .10]), 24, 8); VV.append(T); WW.append(T); FF.append(np.array(f_tuyau(24, 8))); CC.append(T1((.16, .09, .03) if not GEL else (.4, .45, .5), len(T))); k = len(T)
    for i in range(n):
        t = .10 + .90 * i / (n - 1); a = 2.39996 * i + .25 * rq.normal(); o = ouvre * (1.15 - .75 * t ** 3) + .12 * rq.normal(); ll = L * (.75 + .35 * math.sin(math.pi * min(1, t * 1.1))) * (.85 + .3 * rq.random()); g = 6 * rq.random(); j = rq.integers(len(TA)); V, W, F, tt, uu = limbe_(ll, l * (.8 + .4 * rq.random()), *res, .55, (.9 if not SEC else 1.9) * (.5 + .8 * rq.random()), .06, g); C = teinte_f(V, tt, uu, TA[j], g) * (.70 + .45 * t); V = rotx(V, math.pi / 2 - o); V = rotz(V, a) + ax(t); VV.append(V); WW.append(W); FF.append(F + k); CC.append(C); k += len(V)
    me = maille_c('pousse', np.concatenate(VV), np.concatenate(FF), np.concatenate(CC), M_MO); attr(me, 'cell', np.concatenate(WW)); return me
def f_seule(rq, L, l, coul, res=(60, 21), c=.8, mat=None): g = 6 * rq.random(); V, W, F, t, u = limbe_(L, l, *res, .5, c, .06, g); me = maille_c('f1', V, F, teinte_f(V, t, u, coul, g), mat or M_MO); attr(me, 'cell', W); return me
# ---------------------------------------------------------------- sol : la grande feuille où marche Gérard, ou un terrain
FA = PC['fa']; cf, sf = math.cos(FA), math.sin(FA); g0 = PC['sd'] * 1.7
def loc_(x, y): return x * cf + y * sf, -x * sf + y * cf
def H_feuille(x, y): a, b = loc_(np.asarray(x, float), np.asarray(y, float)); return .036 * a * a + .050 * np.sin(.55 * b + g0) + .028 * np.sin(1.1 * a + .8 * b + g0) + .075 * np.exp(-((a + .15) / .26) ** 2) - .0042 * b * b + .05 * np.abs(a / 2.6) ** 3 * np.sin(1.9 * b + 2 * np.sign(a) + g0) - .05
def H_terre(x, y): x, y = np.asarray(x, float), np.asarray(y, float); return .10 * np.sin(.7 * x + g0) * np.sin(.6 * y + 1) + .05 * np.sin(1.7 * x + 1.1 * y + g0) + .03 * np.sin(2.9 * y - 1.7 * x) + .012 * np.maximum(0, np.hypot(x, y) - 2.5) ** 1.5 * np.sin(1.3 * x + g0) * .8
TERRE = ENV in ('chaud', 'mer', 'mont'); Hs = H_terre if TERRE else H_feuille; Z0 = float(Hs(0, 0)); HS = lambda x, y: Hs(x, y) - Z0
def feuille_sol(lg=13., la=2.65, n=460, m=170):
    b = np.linspace(-lg, lg, n); u = np.linspace(-1, 1, m); w = la * np.clip(1 - (np.abs(b) / lg) ** 2.6, 0, 1) ** .7 * (1 + .012 * np.abs(((b * 1.9) % 1) - .3)); a = w[:, None] * u; B = np.tile(b[:, None], (1, m)); X, Y = a * cf - B * sf, a * sf + B * cf; Z = HS(X, Y); V = np.stack([X, Y, Z], -1).reshape(-1, 3); a_, b_, uu = a.ravel(), B.ravel(), np.tile(u, n)
    c = T1(TA[1], n * m) * (1.0 + .20 * bruit(V, .55, 3))[:, None]; c = mx(c, T1(TA[2], n * m), lisse(.0, .8, bruit(V, .8, g0))); c = c * (1 - .30 * np.exp(-((a_ + .15) / .20) ** 2))[:, None]; c = mx(c, T1(TA[3], n * m), .6 * lisse(.86, 1., np.abs(uu)))
    if GEL: c = mx(c, T1((.86, .92, .97), n * m), .85 * lisse(-.25, .55, bruit(V, 1.9, 4) + .5 * bruit(V, 6, 2)))
    F = np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]); o = maille_np('sol', V, F, M_SO); couleurs(o, c); attr(o.data, 'cell', np.c_[a_ * 1.5, b_ * .8, 0 * a_]); return o
def pose_sur(x, y, dz=0.): return (x, y, float(HS(x, y)) + dz)
def libre(x, y, r=.9): return math.hypot(x, y + .2) > r
def bord(a, b): return (a * cf - b * sf, a * sf + b * cf)   # coordonnées de la feuille -> monde
FE = []
def decor_mousse(nb=80):
    global FE
    feuille_sol(); PO = [pousse(rq, i, 26 + 3 * i, 7.5 + i, 3.6 + .5 * i, .50 + .06 * i) for i in range(4)]; FE = [f_seule(rq, 6, .95, TA[i % 4], (40, 11)) for i in range(5)]
    for i in range(nb if not LEG else 10):   # tiges voisines, du proche au lointain
        a = 4.8 + 24 * rq.random() ** 1.15; b = (rq.random() - .5) * (7 + a * 1.35); z = -6.5 + 5.5 * rq.random() + .05 * a; o = place(PO[rq.integers(4)], ici(a, b, z), (.35 * rq.normal(), .35 * rq.normal(), 6.28 * rq.random()), .75 + .55 * rq.random())
    for i in range(18):   # feuilles sœurs, sous la grande feuille et derrière
        a = -2.5 + 9 * rq.random(); s = 1 if i % 2 else -1; b = s * (3.2 + 4.5 * rq.random()); p = ici(a, b, -3.4 + 1.2 * rq.random()); place(FE[rq.integers(5)], p, (.35 + .55 * rq.random(), 0, 6.28 * rq.random()), .75 + .5 * rq.random())
    for i in range(26): place(PO[rq.integers(4)], ici(-3 + 13 * rq.random(), (rq.random() - .5) * 16, -13 + 2 * rq.random()), (.3 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), 1.)
    bosse('fond', (70, 70, 1), brume_(matiere('terre', (.030, .034, .008) if ENV == 'vert' else (.05, .032, .015) if SEC else (.3, .4, .5), .9)), None, (0, 0, -14))
def gouttes(L):
    M = matiere('goutte', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33)
    for x, y, k in L: setattr(bosse('goutte', (k, k * (1 + .06 * math.sin(9 * x)), k * .78), M, None, pose_sur(x, y, k * .50)), 'visible_shadow', False)
def debris(n=80, ray=2.6, kmax=.055, coul=((.10, .055, .025), (.30, .20, .10)), r0=.85):
    M = mat_nu(m_mele('debris', *coul), .85)
    for i in range(n):
        a, b = rq.normal() * 1.1, rq.normal() * ray; x, y = bord(np.clip(a, -2.3, 2.3), b); k = .012 + kmax * rq.random() ** 2.4
        if libre(x, y, r0): rocher(x, y, float(HS(x, y)) + k * .45, k, M, i, (1.4, 1, .8))
def algues(n=9):   # petites algues rondes vertes en paquets, filaments de cyanobactéries
    M = matiere('algue', (.10, .26, .03), .28, Subsurface_Weight=.5, Subsurface_Radius=(.05, .09, .02), Coat_Weight=.4); M2 = matiere('filament', (.055, .16, .06), .35, Subsurface_Weight=.3, Subsurface_Radius=(.02, .04, .02))
    for i in range(n):
        x, y = bord(rq.normal() * 1.3, rq.normal() * 3.4)
        if not libre(x, y, 1.35): continue
        for j in range(rq.integers(4, 12)): k = .030 + .028 * rq.random(); a, b = x + .085 * rq.normal(), y + .085 * rq.normal(); bosse('algue', (k,) * 3, M, None, pose_sur(a, b, k * (.7 + 1.2 * (j > 6))))
    for i in range(5):
        x, y = bord(rq.normal() * 1.4, rq.normal() * 3.4); a = 6.28 * rq.random(); Q = []
        for j in range(7): Q.append(pose_sur(x, y, .02 + .05 * (rq.random() > .7))); a += .55 * rq.normal(); x += .26 * math.cos(a); y += .26 * math.sin(a)
        if all(libre(q[0], q[1], 1.05) for q in Q): tube('filament', Q, .013, M2, None)
def rosee():   # perles d'eau sur les bords de la feuille
    M = matiere('rosee', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33)
    for i in range(34): b = -9 + 18 * rq.random(); s = 1 if rq.random() < .5 else -1; a = s * (1.5 + 1.0 * rq.random()); x, y = bord(a, b); k = .035 + .13 * rq.random() ** 2.5; libre(x, y, 1.3) and setattr(bosse('rosee', (k, k, k * .85), M, None, pose_sur(x, y, k * .55)), 'visible_shadow', False)
def givre(n=700):   # aiguilles de glace, cristaux dressés
    M = matiere('givre', (.80, .92, 1.), .14, Subsurface_Weight=.75, Subsurface_Radius=(.30, .42, .55), Coat_Weight=.5, Transmission_Weight=.25, IOR=1.31, Emission_Color=(.20, .50, .95, 1), Emission_Strength=.16); cr = [maille_c(f'cr{i}', *cristal(i), T1((1, 1, 1), 14), M) for i in range(4)]; [m.polygons.foreach_set('use_smooth', [False] * len(m.polygons)) for m in cr]
    for i in range(n if not LEG else 120):
        a, b = 2.5 * (2 * rq.random() - 1), 7 * (2 * rq.random() - 1); a = np.sign(a) * 2.5 * (abs(a) / 2.5) ** .6; x, y = bord(a, b); k = .05 + .22 * rq.random() ** 3 * (1 + (abs(a) > 1.8))
        if libre(x, y, .62): inst(cr[rq.integers(4)], pose_sur(x, y, -.01), (.75 * rq.normal(), .75 * rq.normal(), 6.28 * rq.random()), k)
    for i in range(7):   # glaçons
        a = 6.28 * rq.random(); r = 1.5 + 1.6 * rq.random(); x, y = r * math.cos(a), r * math.sin(a)
        if (A3(x, y, 0) @ u_) > -.6: k = .18 + .30 * rq.random(); [inst(cr[rq.integers(4)], pose_sur(x + .12 * rq.normal(), y + .12 * rq.normal(), -.05), (.45 * rq.normal(), .45 * rq.normal(), 6 * rq.random()), k * (1.2 + 1.6 * rq.random())) for _ in range(6)]
def cristal(i):   # prisme à six pans terminé en pointe
    r = np.random.default_rng(i); a = np.arange(6) * math.pi / 3; w = .13 + .05 * r.random(); V = np.r_[np.c_[w * np.cos(a), w * np.sin(a), 0 * a], np.c_[w * np.cos(a) * .8, w * np.sin(a) * .8, .72 + .10 * r.random(6)], [[0, 0, 1.]], [[0, 0, -.1]]]; F = [(j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j) for j in range(6)] + [(6 + j, 6 + (j + 1) % 6, 12, 12) for j in range(6)]; return V, [f if f[2] != f[3] else f[:3] for f in F]
def lumieres(key=350, contre=800, bas=300, ck=(1, .96, .86), cc=(1, .95, .74), cb=(.85, 1, .55), force=.95, cb_=(.035, .060, .010), ch=(.66, .84, .36)):
    ciel(cb_, ch, force); lampe(LK, ici(0, 0, .5), 1.9, key, ck); lampe(LC_, ici(0, 0, .5), 1.2, contre, cc); lampe(ici(1, -1, -4.2), ici(0, 0, 0), 3, bas, cb)
# ---------------------------------------------------------------- les milieux
if ENV in ('vert', 'jard'):
    if ENV == 'vert':
        decor_mousse(); debris(64); algues(); rosee(); GO = {'g_large': [(-2.0, 2.4, .42), (1.7, 1.9, .55), (1.2, -2.6, .24)], 'g_gros': [(1.15, .7, .34), (-1.55, 1.7, .42)], 'g_marche': [(1.6, .9, .42), (1.2, -1.9, .20), (-.9, -1.9, .10)], 'g_face': [(1.4, .9, .40), (-1.25, 1.4, .30)], 'g_dessus': [(-1.6, .2, .30), (1.4, 1.5, .44), (1.3, -1.6, .16)], 'g_sel': [(-1.6, 1.4, .3)], 'g_regonfle': [(1.35, .75, .46), (-.95, 1.5, .30), (.95, -1.05, .14), (-1.0, -.75, .10)], 'g_retour': [(1.9, 1.7, .5)], 'g_famille': [(1.7, 1.5, .45), (-1.5, 1.9, .3)], 'g_degel': [(.95, .75, .30), (-.85, .55, .16), (.75, -.65, .10), (-.70, -.62, .07)], 'g_oeufs': [(1.2, 1.1, .3)], 'g_vert': [(1.45, 1.0, .40), (-1.3, 1.6, .3), (1.0, -1.5, .16), (-1.1, -1.0, .09)]}.get(P0, [(1.6, 1.4, .45), (-1.7, 1.9, .30), (1.3, -1.8, .15)]); gouttes(GO)
        if LUM == 'soir': lumieres(210, 1150, 170, (1, .88, .70), (1, .70, .34), (.95, .85, .4), .72, (.05, .05, .012), (.95, .66, .30))
        else: lumieres()
    else:   # coussin de mousse dans un jardin, Gérard minuscule sur une feuille
        feuille_sol(4.4, 1.25, 260, 90); PO = [pousse(rq, i, 30, 7.5 + i, 4.2, .62) for i in range(4)]; FE = [f_seule(rq, 6, .95, TA[i % 4], (40, 11)) for i in range(5)]; M_SE = matiere('soie', (.34, .10, .025), .35, Coat_Weight=.4); M_CA = matiere('capsule', (.30, .20, .04), .35, Coat_Weight=.4, Subsurface_Weight=.2, Subsurface_Radius=(.1, .06, .02))
        for i in range(420 if not LEG else 60):
            a = -17 + 52 * rq.random(); b = (rq.random() - .5) * (30 + .6 * abs(a)); r = math.hypot(a, b); z = -7.6 - .0060 * r * r + .8 * rq.normal() - 1.6 * (r < 6); r > 2.2 and place(PO[rq.integers(4)], ici(a, b, z), (.22 * rq.normal(), .22 * rq.normal(), 6.28 * rq.random()), .8 + .35 * rq.random())
        for i in range(15): a, b = -3 + 24 * rq.random(), (rq.random() - .5) * 30; h = 7 + 7 * rq.random(); e = rq.normal(size=2) * 1.3; a > 7 and (tube('soie', [ici(a, b, -4), ici(a + e[0] * .3, b + e[1] * .3, h * .45), ici(a + e[0], b + e[1], h)], .10, M_SE, None), bosse('capsule', (.42, .42, 1.05), M_CA, None, ici(a + e[0] * 1.25, b + e[1] * 1.25, h + .8), (.5 * rq.normal(), .5 * rq.normal(), 0)))
        for i, (a, b, z, k, c) in enumerate([(110, -26, 1, 4, (.85, .12, .30)), (130, -10, -4, 4, (.90, .55, .05)), (120, 13, 2, 5, (.80, .70, .85)), (140, 30, -3, 5, (.85, .14, .22)), (130, 3, 3, 3.5, (.40, .22, .80)), (100, 22, -5, 4, (.90, .60, .06)), (150, -38, 0, 5, (.9, .82, .7))]): [bosse('fleur', (k * .5,) * 3, matiere(f'fl{i}{j}', c, .7), None, ici(a + k * rq.normal(), b + k * rq.normal(), z + k * rq.normal())) for j in range(5)]
        for i in range(60): a = 60 + 130 * rq.random(); inst(FE[rq.integers(5)], ici(a, (rq.random() - .5) * a * 1.4, -26 + 14 * rq.random()), rq.random(3) * 6.28, 3 + 3 * rq.random())
        bosse('fond', (400, 400, 1), brume_(matiere('terre', (.05, .10, .02), .9)), None, (0, 0, -30)); ciel((.06, .10, .02), (.62, .82, .52), 1.); so = bpy.data.lights.new('so', 'SUN'); so.energy = 6.5; so.color = (1, .93, .78); so.angle = .05; o = bpy.data.objects.new('so', so); col.objects.link(o); o.rotation_euler = Vector(tuple(-(u_ * .35 - v_ * 1.0 + A3(0, 0, 1.0)))).to_track_quat('-Z', 'Y').to_euler()
if SEC:
    decor_mousse(); debris(150 if P0 != 'g_grain' else 620, 2.8, .07 if P0 != 'g_grain' else .17, r0=.72)
    if ENV == 'uv': lumieres(330, 1300, 60, (.30, .22, 1.), (.26, .42, 1.), (.4, .1, 1.), .16, (.01, .005, .03), (.05, .03, .16))
    elif NUIT: lumieres(190, 620, 10, (.45, .62, 1.), (.55, .70, 1.), (.2, .3, .6), .12, (.01, .015, .04), (.05, .09, .20))
    elif LUM == 'soir': lumieres(170, 1250, 90, (1, .82, .62), (1, .58, .24), (1, .7, .4), .55, (.06, .035, .015), (.95, .52, .22))
    else: lumieres(330, 620, 180, (1, .95, .84), (1, .90, .68), (1, .85, .55), .95, (.07, .045, .02), (.90, .72, .46))
if GEL:
    decor_mousse(); givre(900 if P0 != 'g_antar' else 1500); lumieres(210, 640, 200, (.90, .96, 1.), (.72, .88, 1.), (.40, .72, 1.), .80, (.06, .13, .24), (.42, .70, 1.)); M_GL = matiere('glace', (.72, .88, 1.), .10, Subsurface_Weight=.75, Subsurface_Radius=(.35, .5, .65), Coat_Weight=.8, Coat_Roughness=.05, Transmission_Weight=.40, IOR=1.31, Emission_Color=(.20, .50, .95, 1), Emission_Strength=.12)
    for x, y, k in () if P0 == 'g_glace' else ((-.55, .35, .30), (.52, .30, .36), (.10, .62, .34), (-.42, -.42, .18), (.50, -.30, .20)): bosse('glace', (k * 1.3, k * 1.1, k * .8), M_GL, None, pose_sur(x, y, k * .15), (0, 0, x * 7), extra=lambda W: W * (1 + .16 * bruit(W, 2.2, x * 9) + .05 * bruit(W, 7, y))[:, None])
def terrain(ext, n, c, mat): return sol(lambda X, Y: HS(X, Y), ext, n, c, mat)
if ENV == 'chaud':   # roche brûlante, fissures rougeoyantes
    M = matiere_attr('basalte', .82); grain(M, 26, .7); n = M.node_tree; ge = n.nodes.new('ShaderNodeNewGeometry'); no = n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 6; ad = n.nodes.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.55, .55, .55); v = n.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = .75; r = n.nodes.new('ShaderNodeValToRGB'); L = n.links.new; L(ge.outputs['Position'], no.inputs['Vector']); L(no.outputs['Color'], ad.inputs[0]); L(ge.outputs['Position'], ad.inputs[2]); L(ad.outputs[0], v.inputs['Vector']); L(v.outputs['Distance'], r.inputs[0]); E_ = r.color_ramp.elements; E_[0].position, E_[0].color = 0, (1., .17, .012, 1); E_[1].position, E_[1].color = .050, (0, 0, 0, 1); e = E_.new(.016); e.color = (.42, .030, .002, 1); b = n.nodes['Principled BSDF']; L(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 2.6
    terrain(26, 320, lambda V: mx(T1((.040, .030, .027), len(V)), T1((.105, .070, .055), len(V)), lisse(-.3, .8, bruit(V, 1.3, 2) + .5 * bruit(V, 5, 1))), M); M_R = mat_nu(m_mele('scorie', (.030, .022, .020), (.13, .075, .055)), .9); grain(M_R, 12, .8); brume(M_R)
    for i in range(110): a = -3 + 26 * rq.random(); b = (rq.random() - .5) * (8 + 1.2 * abs(a)); x, y, _ = ici(a, b, 0); k = .05 + .16 * rq.random() + (.05 * a if a > 3 else 0) * rq.random(); libre(x, y, 1.1 + k) and rocher(x, y, float(HS(x, y)) + k * .3, k, M_R, i, (1.3, 1, .85))
    lumieres(120, 900, 0, (1, .70, .45), (1, .42, .14), (1, .3, .1), .42, (.30, .06, .01), (.22, .055, .015)); lampe((-.5, -.9, .25), (0, 0, .4), .5, 9, (1, .32, .08)); neige(70, (8, 9, 5), (-4, -4, .3), .004, .013, (1, .4, .1), rq)
    m_ = bpy.data.materials['susp'].node_tree.nodes['Principled BSDF']; m_.inputs['Emission Color'].default_value = (1, .30, .04, 1); m_.inputs['Emission Strength'].default_value = 14
if ENV == 'mer':   # entre les grains de sable, au fond de l'eau
    M = matiere_attr('fond_s', .8); grain(M, 18, .5); brume(M); terrain(24, 240, lambda V: T1((.20, .19, .13), len(V)) * (1 + .3 * bruit(V, 2, 1))[:, None], M); GR = [mat_nu(m_mele(f'grain{i}', a, b), .34) for i, (a, b) in enumerate([((.40, .30, .15), (.60, .48, .28)), ((.34, .17, .07), (.52, .31, .15)), ((.42, .38, .28), (.62, .56, .42)), ((.09, .08, .06), (.22, .18, .13))])]; [brume(m) for m in GR]; [m.node_tree.nodes['Principled BSDF'].inputs.__getitem__('Subsurface Weight').__setattr__('default_value', .3) for m in GR]
    for i in range(620 if not LEG else 120):
        a = -4 + 22 * rq.random() ** 1.3; b = (rq.random() - .5) * (9 + a * 1.1); x, y, _ = ici(a, b, 0); k = .10 + .22 * rq.random() + (.06 * a * rq.random() if a > 1.8 else 0); (libre(x, y, .55 + k) or k < .13) and rocher(x, y, float(HS(x, y)) + (k * .35 if libre(x, y, .9) else -k * .55), k, GR[rq.integers(4)], i, (1.25, 1, .9), .45)
    M_AL = m_vegetal('algue_m', .35, .4); RU = [ruban(rq, [(.16, .20, .03), (.20, .07, .03), (.08, .18, .05)], M_AL, .06, 34, .05) for _ in range(4)]
    for i in range(38): a = 4 + 16 * rq.random(); b = (rq.random() - .5) * (6 + a); inst(RU[rq.integers(4)], ici(a, b, -.2), (1.35 + .3 * rq.normal(), 0, 6.28 * rq.random()), 4 + 5 * rq.random())
    ciel((.006, .05, .07), (.10, .52, .62), .85); soleil_eau(3.4, (.80, 1., .95), (.35, -.35, 0), 1.3); lampe(ici(-4, -3.5, 5), ici(0, 0, .5), 2, 190, (.75, 1, .96)); lampe(ici(4.5, 2.5, 4.5), ici(0, 0, .5), 1.4, 420, (.55, .95, 1.)); neige(160, (12, 14, 7), (-6, -6, .3), .006, .020, (.6, .8, .75), rq)
if ENV == 'mont':   # lichen sur un rocher d'altitude
    M = matiere_attr('roche_m', .85); grain(M, 22, .8)
    def cr(V): n = len(V); b1 = bruit(V, .9, 3) + .45 * bruit(V, 2.6, 7) + .2 * bruit(V, 7, 1); c = mx(T1((.17, .165, .16), n), T1((.33, .32, .30), n), lisse(-.4, .6, bruit(V, 4, 2))); c = mx(c, T1((.62, .26, .025), n), lisse(.12, .30, b1)); c = mx(c, T1((.42, .46, .28), n), lisse(-.22, -.42, b1)); return c
    terrain(30, 330, cr, M); LI = [matiere(f'li{i}', c, .7, Subsurface_Weight=.2, Subsurface_Radius=(.05, .03, .01)) for i, c in enumerate([(.72, .30, .03), (.80, .42, .05), (.46, .50, .30)])]
    for i in range(700 if not LEG else 100):
        a = -4 + 16 * rq.random(); b = (rq.random() - .5) * (8 + a); x, y, _ = ici(a, b, 0); q = float(bruit(np.array([[x, y, 0.]]), .9, 3)[0]); k = .05 + .13 * rq.random(); libre(x, y, .75 + k) and abs(q) > .1 and bosse('lichen', (k * 1.3, k * 1.1, k * .5), LI[(rq.integers(2) if q > 0 else 2)], None, pose_sur(x, y, k * .12), (0, 0, i), extra=lambda W: W * (1 + .25 * bruit(W, 3, i))[:, None])
    M_MT = matiere_attr('montagne', .9); g = np.linspace(-1, 1, 420)
    for j, (di, ha, br_) in enumerate(((420, 120, .55), (260, 62, .30))):
        X, Y = np.meshgrid(g * di * .9, np.linspace(0, 1, 60), indexing='ij'); cr_ = ha * (.42 + sum(a_ * (1 - np.abs(np.sin(X / di * f_ + 1.7 * f_ + j))) for a_, f_ in ((.55, 3.1), (.28, 7.3), (.13, 17.), (.06, 37.)))); Zz = cr_ * Y ** .9 + .05 * ha * np.sin(X / di * 60 + Y * 14) * Y * (1 - Y) * 3; W = CIB * A3(1, 1, 0) + u_ * (di + 120 * Y.ravel()[:, None]) + v_ * X.ravel()[:, None] + A3(0, 0, 1) * (Zz.ravel()[:, None] - 26); nei = lisse(.45, .62, Y.ravel() + .12 * np.sin(X.ravel() / di * 40)); c = mx(T1((.10, .14, .20) if j == 0 else (.07, .13, .08), len(W)), T1((.85, .90, .97), len(W)), nei * (j == 0)); c = mx(c, T1((.20, .36, .62), len(W)), np.full(len(W), br_)); o = maille_np('mt', W, np.array([(i * 60 + k, (i + 1) * 60 + k, (i + 1) * 60 + k + 1, i * 60 + k + 1) for i in range(419) for k in range(59)]), M_MT); couleurs(o, c)
    ciel((.16, .30, .55), (.05, .17, .50), .9); so = bpy.data.lights.new('so', 'SUN'); so.energy = 4.0; so.color = (1, .95, .86); so.angle = .02; o = bpy.data.objects.new('so', so); col.objects.link(o); o.rotation_euler = Vector(tuple(u_ * .5 + v_ * .9 - A3(0, 0, .9))).to_track_quat('-Z', 'Y').to_euler(); lampe(ici(4.5, 2.5, 4.5), ici(0, 0, .5), 1.4, 260, (1, .95, .85))
if ENV == 'esp':   # orbite basse : la Terre, le vide, le soleil cru
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; n = N.nodes.new; L = N.links.new; bg = N.nodes.get('Background') or n('ShaderNodeBackground'); tc = n('ShaderNodeTexCoord'); v = n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 95; r = n('ShaderNodeMapRange'); [setattr(r.inputs[i], 'default_value', q) for i, q in ((1, .0), (2, .10), (3, 1.), (4, 0.))]; po = n('ShaderNodeMath'); po.operation = 'POWER'; po.inputs[1].default_value = 3; se = n('ShaderNodeSeparateColor'); p2 = n('ShaderNodeMath'); p2.operation = 'POWER'; p2.inputs[1].default_value = 7; mu = n('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(tc.outputs['Generated'], v.inputs['Vector']); L(v.outputs['Distance'], r.inputs[0]); L(r.outputs[0], po.inputs[0]); L(v.outputs['Color'], se.inputs[0]); L(se.outputs[0], p2.inputs[0]); L(po.outputs[0], mu.inputs[0]); L(p2.outputs[0], mu.inputs[1]); L(mu.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 2.4; L(bg.outputs[0], (N.nodes.get('World Output') or n('ShaderNodeOutputWorld')).inputs[0])
    RT = 620.; CT = {'g_esp': ici(520, 60, -690), 'g_espg': ici(560, -260, -640), 'g_esps': ici(540, 120, -700)}[P0]; bpy.ops.mesh.primitive_uv_sphere_add(segments=512, ring_count=256, radius=RT, location=CT); TR = bpy.context.object; TR.data.polygons.foreach_set('use_smooth', [True] * len(TR.data.polygons)); TR.rotation_euler = (.6, .3, {'g_esp': 1.2, 'g_espg': 3.4, 'g_esps': 5.0}[P0])
    m = matiere('terre_', (.01, .03, .10), .5); n_ = m.node_tree; n = n_.nodes.new; L = n_.links.new; b = n_.nodes['Principled BSDF']; tc = n('ShaderNodeTexCoord')
    def br(ech, det, rg, dist=0.): t = n('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = ech; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = rg; t.inputs['Distortion'].default_value = dist; L(tc.outputs['Object'], t.inputs['Vector']); return t.outputs[0]
    def rampe(s, P): r = n('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = P[0][0], (*P[0][1], 1); e[1].position, e[1].color = P[-1][0], (*P[-1][1], 1); [setattr(e.new(p), 'color', (*c, 1)) for p, c in P[1:-1]]; L(s, r.inputs[0]); return r.outputs[0]
    te = rampe(br(4.6 / RT, 12, .58), [(.47, (.004, .020, .075)), (.515, (.008, .055, .120)), (.525, (.17, .13, .070)), (.60, (.10, .095, .040)), (.70, (.26, .19, .11))]); nu = rampe(br(8.5 / RT, 15, .64, 1.4), [(.50, (0, 0, 0)), (.60, (.55, .55, .55)), (.72, (1, 1, 1))]); mi = n('ShaderNodeMix'); mi.data_type = 'RGBA'; L(nu, mi.inputs[0]); L(te, mi.inputs[6]); mi.inputs[7].default_value = (.82, .86, .92, 1); lw = n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .32; at = n('ShaderNodeMix'); at.data_type = 'RGBA'; L(rampe(lw.outputs['Facing'], [(.30, (.10,) * 3), (.70, (.28,) * 3), (.98, (.90,) * 3)]), at.inputs[0]); L(mi.outputs[2], at.inputs[6]); at.inputs[7].default_value = (.20, .46, .95, 1); L(at.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .6
    bpy.ops.mesh.primitive_uv_sphere_add(segments=512, ring_count=256, radius=RT * 1.012, location=CT); AT = bpy.context.object; AT.data.polygons.foreach_set('use_smooth', [True] * len(AT.data.polygons)); AT.visible_shadow = False; ma = bpy.data.materials.new('atm'); ma.use_nodes = True; k = ma.node_tree; lw = k.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; r = k.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .72, (0, 0, 0, 1); e[1].position, e[1].color = 1., (0, 0, 0, 1); [setattr(e.new(p), 'color', (*c, 1)) for p, c in ((.84, (.22,) * 3), (.905, (.62,) * 3), (.95, (.20,) * 3))]; em = k.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (.18, .48, 1., 1); em.inputs[1].default_value = 1.6; tr = k.nodes.new('ShaderNodeBsdfTransparent'); x = k.nodes.new('ShaderNodeMixShader'); k.links.new(lw.outputs['Facing'], r.inputs[0]); k.links.new(r.outputs[0], x.inputs[0]); k.links.new(tr.outputs[0], x.inputs[1]); k.links.new(em.outputs[0], x.inputs[2]); k.links.new(x.outputs[0], k.nodes['Material Output'].inputs[0]); AT.data.materials.append(ma); TR.data.materials.append(m)
    ds = {'g_esp': -u_ * .55 + v_ * -.95 + A3(0, 0, .75), 'g_espg': -u_ * .35 + v_ * .95 + A3(0, 0, .55), 'g_esps': u_ * .95 + v_ * -.150 + A3(0, 0, .035)}[P0]; so = bpy.data.lights.new('so', 'SUN'); so.energy = 7.5; so.color = (1, .97, .92); so.angle = .009; o = bpy.data.objects.new('so', so); col.objects.link(o); o.rotation_euler = Vector(tuple(-ds)).to_track_quat('-Z', 'Y').to_euler(); lampe(ici(1.5, .5, -4.5), (0, 0, 0), 5, 130, (.35, .60, 1.)); lampe(ici(-5, 2.5, -.5), (0, 0, 0), 3, 26 if P0 != 'g_esps' else 170, (.55, .70, 1.) if P0 != 'g_esps' else (.80, .86, 1.))
    if P0 == 'g_esps':   # le soleil dans le champ, avec son halo
        p = CAM + ds / np.linalg.norm(ds) * 900; me = bpy.data.meshes.new('halo'); ta = 330; me.from_pydata([(-ta, -ta, 0), (ta, -ta, 0), (ta, ta, 0), (-ta, ta, 0)], [], [(0, 1, 2, 3)]); ho = bpy.data.objects.new('halo', me); col.objects.link(ho); ho.location = tuple(p); ho.rotation_euler = Vector(tuple(-ds)).to_track_quat('Z', 'Y').to_euler(); mh = bpy.data.materials.new('halo'); mh.use_nodes = True; k = mh.node_tree; tc = k.nodes.new('ShaderNodeTexCoord'); ln = k.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; r = k.nodes.new('ShaderNodeMath'); r.operation = 'POWER'; r.inputs[1].default_value = -2.3; so2 = k.nodes.new('ShaderNodeMath'); so2.operation = 'SUBTRACT'; so2.use_clamp = True; so2.inputs[1].default_value = .00022; dv = k.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = ta * .0245; em = k.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .93, .82, 1); em.inputs[1].default_value = 14; tr = k.nodes.new('ShaderNodeBsdfTransparent'); x = k.nodes.new('ShaderNodeMixShader'); l = k.links.new; l(tc.outputs['Object'], ln.inputs[0]); l(ln.outputs['Value'], dv.inputs[0]); l(dv.outputs[0], r.inputs[0]); l(r.outputs[0], so2.inputs[0]); l(so2.outputs[0], x.inputs[0]); l(tr.outputs[0], x.inputs[1]); l(em.outputs[0], x.inputs[2]); l(x.outputs[0], k.nodes['Material Output'].inputs[0]); me.materials.append(mh); ho.visible_shadow = ho.visible_diffuse = ho.visible_glossy = False
M_SO.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .14
if ENV not in ('esp', 'chaud', 'mer', 'jard'): neige(90, (9, 10, 5), (-4.5, -5, .4), .004, .012, {'vert': (.45, .50, .30), 'sec': (.6, .48, .3), 'uv': (.3, .3, .8), 'gel': (.95, .97, 1.), 'mont': (.7, .7, .7)}[ENV], rq)
def cadre_(mes, rq, f, coins, t=.2, dist=2.6):   # premier plan flou au bord de l'image, jamais devant Gérard
    for u, v, n in coins:
        for _ in range(60):
            av_ = set(bpy.data.objects); devant(u, v, dist, n, .13, t, mes, rq, f); bpy.context.view_layer.update(); N_ = [o for o in bpy.data.objects if o not in av_]; Mi = np.array(sc.camera.matrix_world.inverted()); ok = True; vu = False
            for o in N_: W = np.array([x.co for x in o.data.vertices]) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]; c = W @ Mi[:3, :3].T + Mi[:3, 3]; X, Y = c[:, 0] / -c[:, 2] * f / 18, c[:, 1] / -c[:, 2] * f / 18 * 16 / 9; ok &= bool((c[:, 2] < -.6).all() and ((np.abs(X) > .66) | (np.abs(Y) > .78)).all()); vu |= bool(((np.abs(X) < .97) & (np.abs(Y) < .97)).any())
            if ok and vu: break
            [bpy.data.objects.remove(o) for o in N_]
camera(PC, dict(vert=(1.5, 21), jard=(12, 130), sec=(1.5, 19), uv=(.8, 14), gel=(1.5, 17), chaud=(1.5, 22), mer=(1.0, 13), mont=(9, 80), esp=(1, 9))[ENV]); bpy.data.cameras[0].clip_end = 5000
if FE and ENV != 'jard' and PC['cl'] != 'gros': cadre_(FE, D, PC['f'], {'g_large': [(-1.10, -1.10, 1), (1.12, -1.0, 1)], 'g_ouv1': [(1.12, -1.05, 1), (-1.15, 1.0, 1)], 'g_ouv2': [(-1.12, -1.05, 1)], 'g_loin': [(1.12, -1.08, 1)], 'g_antar': [(-1.12, -1.10, 1)], 'g_marche': [(1.15, -1.12, 1)], 'g_famille': [(1.15, -1.12, 1)]}.get(P0, []), .16)
# ---------------------------------------------------------------- extra par plan
def sel(x, y, k):   # cristal de sel : cube à arêtes usées, limpide
    M = matiere('sel', (.96, .97, 1.), .07, Transmission_Weight=.90, IOR=1.45); n = M.node_tree; no = n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 8; tc = n.nodes.new('ShaderNodeTexCoord'); r = n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .42, .66, .97, .50; n.links.new(tc.outputs['Object'], no.inputs['Vector']); n.links.new(no.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Transmission Weight']); bp = n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .05; n.links.new(no.outputs[0], bp.inputs['Height']); n.links.new(bp.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
    o = planche('sel', k, k * .96, k * .92, (x, y, float(HS(x, y)) + k * .44), (.05, .03, .5), None, M); o.modifiers['b'].width = .10; o.modifiers['b'].segments = 4; o.data.polygons.foreach_set('use_smooth', [True] * 6); return o
def oeuf(x, y, k, i, ouvert=False):   # œuf hérissé de petits cônes
    g = np.random.default_rng(i); M = bpy.data.materials.get('oeuf') or matiere('oeuf', (.62, .50, .26), .38, Subsurface_Weight=.6, Subsurface_Radius=(.12, .09, .05), Subsurface_Scale=.5, Coat_Weight=.25); a = np.arange(90); z = 1 - 2 * (a + .5) / 90; th = a * 2.39996; K = np.c_[np.sqrt(1 - z * z) * np.cos(th), np.sqrt(1 - z * z) * np.sin(th), z]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=1); o = bpy.context.object; o.name = 'oeuf'; V = np.array([v.co for v in o.data.vertices]); dm = (V @ K.T).max(1); an = np.arccos(np.clip(dm, -1, 1)); V = V * (1 + .20 * np.clip(1 - an / .115, 0, 1) ** 1.2)[:, None]; o.data.vertices.foreach_set('co', V.ravel()); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.materials.append(M); o.scale = (k,) * 3; o.location = pose_sur(x, y, k * .95); o.rotation_euler = tuple(g.random(3) * 6); return o
if P0 == 'g_sel': setattr(sel(1.35, 1.05, 1.9), 'visible_shadow', False)
if P0 == 'g_mange':   # paquet d'algues juste devant la bouche
    MA = matiere('algue2', (.12, .30, .035), .26, Subsurface_Weight=.5, Subsurface_Radius=(.05, .09, .02), Coat_Weight=.4); [bosse('algue', (k,) * 3, MA, None, pose_sur(x, y, z)) for x, y, z, k in [(.10 * rq.normal(), -1.62 + .13 * rq.normal(), .06 + .20 * rq.random(), .055 + .030 * rq.random()) for _ in range(46)]]
AVANT = set(o.name for o in bpy.data.objects); PAS_M = .0165 if PC['cl'] == 'large' else .0125 if PC['cl'] == 'moyen' else .0100
if LEG: PAS_M = .03
SECS = ('g_sec', 'g_tete', 'g_rentre', 'g_tonnelet')   # peau encore souple au début
TUN = ENV in ('sec', 'gel', 'chaud', 'uv', 'esp') and P0 not in SECS + ('g_glace',)
if P0 in ('g_esp',): BE = [Tardigrade(PAS_M, k_, True) for k_ in (1., .86, .92, .80)]
elif P0 == 'g_retour': BE = [Tardigrade(PAS_M), Tardigrade(PAS_M, .92, True), Tardigrade(PAS_M, .86, True), Tardigrade(PAS_M, .95)]
elif P0 == 'g_famille': BE = [Tardigrade(PAS_M)] + [Tardigrade(.0165, k_, jeune=.7) for k_ in (.42, .38, .45)]
elif P0 == 'g_oeufs': BE = [Tardigrade(.0165, k_, jeune=.7) for k_ in (.34, .31)]
elif P0 == 'g_antar': BE = [Tardigrade(PAS_M, 1., True), Tardigrade(PAS_M, .9, True)]
else: BE = [Tardigrade(PAS_M, 1., TUN or P0 == 'g_degel')]
G = BE[0]
if ENV == 'uv': b_ = M_CS.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.10, .32, 1., 1); b_.inputs['Emission Strength'].default_value = .045
if P0 in SECS or P0 == 'g_regonfle':   # la peau change de couleur et ses replis se creusent pendant qu'il sèche
    def sechage(k): c = np.clip(G.c0 * (1 - k) + G.c1 * k, 0, 1); couleurs(G.B, c); kr = lisse(.35, .95, k); G.B.data.attributes['repos'].data.foreach_set('vector', (G.V0 * (1 - kr) + G.W * 1.5 * kr).ravel().astype(np.float32)); [setattr(M_CU.node_tree.nodes['Principled BSDF'].inputs[q], 'default_value', a * (1 - k) + b * k) for q, a, b in (('Coat Weight', .20, .03), ('Subsurface Weight', .50, .25))]
if P0 == 'g_eau':
    M_EAU = matiere('eau', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33); GT = bosse('eau', (1, 1, 1), M_EAU, None, (0, 0, 5)); GT.visible_shadow = False
if P0 == 'g_oeufs': OE = [oeuf(x, y, k, i) for i, (x, y, k) in enumerate([(.42, .30, .23), (-.02, .50, .22), (.84, -.26, .22), (-.46, .34, .23), (.94, .30, .22), (.20, .92, .21)])]; [o.name for o in OE]; AVANT |= set(o.name for o in OE)
if GEL and TUN:   # givre sur le dos
    for b in BE: w = tonneau(b.V0); n_ = normales(w, moule(PAS_M)[1]); n_ = n_ * np.sign((n_ * w).sum()); k_ = lisse(.15, .85, n_[:, 2] + .45 * bruit(w, 9, 3) + .25 * bruit(w, 24, 1)); couleurs(b.B, mx(b.c1, T1((.80, .90, .98), len(w)), .88 * k_))
# ---------------------------------------------------------------- jeu
LC = PC['l']; av = lambda d, l=LC: (d * math.sin(l), -d * math.cos(l)); cherche = lambda t, a=.28, g=0.: a * (.7 * math.sin(1.05 * t + g) + .3 * math.sin(2.3 * t + 1 + g))
def REG():
    cy = sc.cycles; cy.transmission_bounces = 6; cy.max_bounces = max(6, cy.max_bounces); cy.transparent_max_bounces = 8
    if ENV == 'esp': sc.world.light_settings.distance = 3; cy.use_fast_gi = False
def pose(t): REG(); globals()['_' + P0](t)
def M(t, d0=0., v=.40, a=.22, **k):   # il marche : v cycles par seconde
    p = v * t * 1.45; X = av(d0 + PAS_ * p); d = dict(tete=cherche(t, a), leve=.06 + .10 * math.sin(.9 * t), bouche=.35 * max(0, math.sin(2.1 * t))); d.update(k); G.pose(t, HS, X, LC, p, **d)
def _g_large(t): M(t, -.45, .50)
def POSE(t, d0, a=.22, **k): G.pose(t, HS, av(d0), LC, .1, **dict(dict(tete=cherche(t, a), leve=.06 + .10 * math.sin(.9 * t), bouche=.35 * max(0, math.sin(2.1 * t))), **k))   # posé : seule la tête cherche
def _g_gros(t): POSE(t, -.12, .26, leve=.06 + .14 * E(t, (1.0, 0), (1.7, 1), (2.6, 1), (3.3, 0)), bouche=.5 + .5 * math.sin(3.2 * t))
def _g_marche(t): M(t, -.60, .52)
def _g_dessus(t): M(t, -.40, .50, .32)
def _g_jardin(t): M(t, -.5, .50)
def _g_face(t): POSE(t, -.08, tete=.22 * E(t, (.5, 0), (1.1, 1), (1.4, 1), (2.2, -.7)), leve=.05 + .18 * E(t, (.2, 0), (.9, 1), (2.2, .6)), bouche=.5 + .5 * math.sin(3.6 * t))
def _g_pattes(t): M(t, -.75, .46)
def _g_dos(t): M(t, -.30, .50, .30)
def _g_griffes(t): M(t, -.35, .34)
def _g_mange(t): w = math.sin(2 * math.pi * .9 * t); G.pose(t, HS, av(.10 + .015 * w), LC, .12, tete=.07 * math.sin(1.3 * t), leve=-.22 + .05 * w, bouche=.5 + .5 * w, gonfle=.3 * w)
def _g_mer(t): M(t, -.35, .50)
def _g_mont(t): M(t, -.35, .50)
def _g_glace(t): M(t, -.30, .50)
def tun(t, **k): G.pose(t, HS, (0, 0), LC, 0, st=1, sp=1, sc_=1, **k)
for q in ('g_gel', 'g_gelg', 'g_grain', 'g_tun', 'g_tunh', 'g_tunf', 'g_jour', 'g_soir', 'g_nuit', 'g_chaud', 'g_uv', 'g_degel'): globals()['_' + q] = lambda t: tun(t, enfonce=.05 if GEL or P0 == 'g_degel' else 0.)
def _g_vert(t): POSE(t, .12, .30, leve=.05 + .12 * math.sin(1.3 * t), bouche=.3 + .3 * math.sin(2 * t))
def _g_sec(t): sechage(.35); _g_vert(t)
def _g_tete(t): k = E(t, (1.25, 0), (2.35, 1)); sechage(.35 + .1 * k); G.pose(t, HS, (0, 0), LC, .1, tete=(.10 + .16 * math.sin(2.2 * t)) * (1 - k), leve=.10 * (1 - k), st=k, sp=.10 * k)
def _g_rentre(t): k = E(t, (.15, 0), (1.9, 1)); sechage(.45 + .1 * k); G.pose(t, HS, (0, 0), LC, .1, st=1, sp=k, sc_=.16 * k)
def _g_tonnelet(t): a, b, c = E(t, (.0, .25), (.9, 1)), E(t, (.2, .1), (1.7, 1)), E(t, (.7, .06), (3.75, 1)); sechage(.45 + .55 * c); G.pose(t, HS, (0, 0), LC, .1, st=a, sp=b, sc_=c)
def _g_esp(t):
    for i, (b, p, ax, v) in enumerate(zip(BE, [(-.35, 0, .10), (2.5, 2.6, 1.25), (-2.7, 4.2, -.9), (3.6, 6.5, -.6)], [(.3, .8, .5), (1, .2, .4), (.2, -.6, 1), (.7, .5, -.6)], (.34, .45, -.38, .50))): b.pose(t, HS, st=1, sp=1, sc_=1, libre=(Matrix.Rotation(v * t + 1.3 * i + .4, 3, Vector(ax)).to_quaternion() @ qz(LC), A3(*p) + A3(.05 * t * (1 - i * .5), 0, .035 * t * (-1) ** i)))
def _g_espg(t): G.pose(t, HS, st=1, sp=1, sc_=1, libre=(Matrix.Rotation(.30 * t + .3, 3, Vector((.55, .4, .7))).to_quaternion() @ qz(LC), A3(-.10 + .035 * t, 0, .02 * t)))
def _g_esps(t): G.pose(t, HS, st=1, sp=1, sc_=1, libre=(Matrix.Rotation(-.32 * t + 1.2, 3, Vector((.3, .7, .5))).to_quaternion() @ qz(LC), A3(.25 - .04 * t, 0, -.10 + .03 * t)))
def _g_retour(t):   # deux se réveillent, deux restent en tonnelet
    M(t, -.15, .34); BE[1].pose(t, HS, (1.75, -.25), 1.3, 0, st=1, sp=1, sc_=1); BE[2].pose(t, HS, (-1.45, .85), -.4, 0, st=1, sp=1, sc_=1); k = E(t, (.6, 1), (3.4, .0)); BE[3].pose(t, HS, (1.15, 1.75), .9, .15 * t, tete=cherche(t, .2, 2) * (1 - k), st=k, sp=k, sc_=k)
def _g_oeufs(t):
    for i, (b, (x, y), l, v) in enumerate(zip(BE, [(-.12, -.16), (-.86, -.42)], (.45, .95), (.55, .40))): p = v * t * 2 + .3 * i; d = PAS_ * b.k * v * 2 * t; b.pose(t, HS, (x + d * math.sin(l), y - d * math.cos(l)), l, p, tete=cherche(t, .35, 2 * i), leve=.10 + .10 * math.sin(1.4 * t + i), bouche=.4)
def _g_famille(t):
    M(t, -.35, .42)
    for i, (b, (x, y), l, v) in enumerate(zip(BE[1:], [(-1.05, -.55), (-.95, .95), (1.15, -.35)], (.35, .15, -.05), (.85, .95, .75))): p = v * t * 2 + .3 * i; d = PAS_ * b.k * v * 2 * t; b.pose(t, HS, (x + d * math.sin(l), y - d * math.cos(l)), l, p, tete=cherche(t, .30, 2 * i), leve=.08, bouche=.3)
def _g_eau(t):   # une goutte tombe, l'enveloppe et s'étale
    tun(t); t = max(0, t - .30); h = E(t, (0, 0), (.42, 1)) ** 2; e = E(t, (.40, 0), (.62, .7), (.95, 1)); w = math.exp(-2.6 * max(0, t - .5)) * math.sin(15 * max(0, t - .5)); r = .62; z = 3.3 * (1 - h) + .50 * h
    if e == 0: GT.scale = (r * .94, r * .94, r * (1.10)); GT.location = (0, 0, z + .15)
    else: a = r * (1 + .62 * e + .10 * w); GT.scale = (a, a, .74 * (1 - .02 * e - .13 * w)); GT.location = (0, 0, .30 * (1 - e) + .12)
def _g_regonfle(t):
    c, b, a = E(t, (.25, 1), (2.7, 0)), E(t, (1.1, 1), (3.1, 0)), E(t, (1.7, 1), (3.6, 0)); sechage(c ** .7); p = .32 * max(0, t - 3.4) ** 1.0; w = max(0, 1 - a); G.pose(t, HS, av(PAS_ * p), LC, .1 + p, tete=.22 * w * math.sin(2.2 * (t - 1.7)), leve=.12 * w * math.sin(1.7 * (t - 1.7)), bouche=.4 * w, st=a, sp=b, sc_=c)
def _g_antar(t): tun(t, enfonce=.05); BE[1].pose(t, HS, (1.3, .9), -.5, 0, st=1, sp=1, sc_=1, enfonce=.05)
def _g_reveil(t): POSE(t, -.05, .32, leve=.02 + .24 * E(t, (.2, 0), (1.0, 1), (2.0, 1), (2.8, .3)), bouche=.5 + .5 * math.sin(3.4 * t))
def _g_sel(t): M(t, -.35, .46)
def _g_loin(t): M(t, -.2, .56)
def _g_ouv1(t): M(t, -.55, .52)
def _g_ouv2(t): M(t, -.65, .52, leve=.04 + .26 * E(t, (1.4, 0), (2.2, 1), (3.4, 1), (4.0, .2)))
def allege(m, trans=.35):   # les rayons indirects voient une matière simple (la vraie n'est calculée que pour l'œil) : calcul bien plus rapide
    n = m.node_tree; L = n.links.new; so = n.nodes['Material Output'].inputs[0]; plein = so.links[0].from_socket; at = [x for x in n.nodes if x.type == 'ATTRIBUTE' and x.attribute_name == 'teinte']
    if at: col_ = at[0].outputs['Color']
    else: r = n.nodes.new('ShaderNodeRGB'); r.outputs[0].default_value = n.nodes['Principled BSDF'].inputs['Base Color'].default_value; col_ = r.outputs[0]
    k = n.nodes.new('ShaderNodeVectorMath'); k.operation = 'SCALE'; k.inputs['Scale'].default_value = .82; L(col_, k.inputs[0]); d = n.nodes.new('ShaderNodeBsdfDiffuse'); L(k.outputs[0], d.inputs[0]); s_ = d.outputs[0]
    if trans: t = n.nodes.new('ShaderNodeBsdfTranslucent'); L(k.outputs[0], t.inputs[0]); x = n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = trans; L(s_, x.inputs[1]); L(t.outputs[0], x.inputs[2]); s_ = x.outputs[0]
    lp = n.nodes.new('ShaderNodeLightPath'); mi = n.nodes.new('ShaderNodeMixShader'); L(lp.outputs['Is Diffuse Ray'], mi.inputs[0]); L(plein, mi.inputs[1]); L(s_, mi.inputs[2]); L(mi.outputs[0], so)
if 'PLEIN' not in os.environ: allege(M_SO, .45); allege(M_MO, .45); allege(M_CU, 0); allege(M_CS, 0)
pose(0.); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]   # après une première pose : pattes et griffes naissent à ce moment-là
rendu(pose, ACTEURS, ombre=.28, marge=(.75 if ENV == 'chaud' else .085) if ENV not in ('esp',) else .16)
