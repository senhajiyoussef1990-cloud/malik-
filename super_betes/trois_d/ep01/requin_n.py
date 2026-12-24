# Requin du Groenland, version documentaire : corps à maille fine (œil, paupières, fentes, bouche), peau à cicatrices, copépode sur la cornée, nageoires usées.
# 1 unité = 1 m ; avant = -Y ; 5,4 unités. À importer après studio (from requin_n import *)
from peaux import *
from nature import *
import studio, cv2
from scipy.interpolate import PchipInterpolator
TEX = os.environ.get('TEX_JC', '/tmp/b3d/a/tex_jc.png')
# ------------------------------------------------------------ profil : largeur, dos, ventre, axe
YK = [-2.62, -2.58, -2.50, -2.35, -2.10, -1.80, -1.40, -.80, 0, .70, 1.20, 1.60, 1.95, 2.20, 2.36]
def prof(v): f = PchipInterpolator(YK, np.array(v) ** 2); return lambda y: np.sqrt(np.clip(f(np.clip(y, YK[0], YK[-1])), 1e-9, 9))
LA = prof([0, .098, .180, .262, .340, .396, .446, .480, .462, .375, .268, .172, .098, .044, .006])
HA = prof([0, .072, .130, .190, .258, .318, .384, .446, .446, .366, .268, .186, .124, .078, .034])
BA = prof([0, .074, .124, .172, .226, .294, .372, .452, .446, .346, .240, .156, .104, .070, .030])
ZA = lambda y: np.interp(y, [-2.62, -1.8, 0, 1.4, 2.36], [.015, -.01, -.01, .02, .05])
YE, ZE = -2.17, .105   # œil
def densite(lo, hi, n, d): x = np.linspace(lo, hi, 6000); c = np.r_[0, np.cumsum(d((x[1:] + x[:-1]) / 2))]; return np.interp(np.linspace(0, c[-1], n), c, x)
def surface(y, a): c = -np.cos(a); c = np.where(c < 0, -np.abs(c) ** (1 - .42 * lisse(-1.55, -2.1, y)), c); return np.stack([LA(y) * np.sin(a), y, ZA(y) + c * np.where(c > 0, HA(y), BA(y))], -1)
_GR = np.random.default_rng(77).normal(size=(4, 34, 34, 34)).astype(np.float32)
def bruit3(P, e, g, n=3):   # bruit de valeurs en 3D, plusieurs octaves : aucun motif régulier (environ -1..1)
    from scipy.ndimage import map_coordinates
    P = np.asarray(P, float); s = 0
    for k in range(n): Q = P * (e * .55 * 2.07 ** k) + 11.3 * k + g * 5.17; i = np.floor(Q).astype(int); f = Q - i; f = f * f * f * (f * (6 * f - 15) + 10); G = _GR[k % 4]; c = lambda a, b, c_: G[(i[:, 0] + a) % 34, (i[:, 1] + b) % 34, (i[:, 2] + c_) % 34]; x, y, z = f.T; s = s + .55 ** k * ((c(0, 0, 0) * (1 - x) + c(1, 0, 0) * x) * (1 - y) * (1 - z) + (c(0, 1, 0) * (1 - x) + c(1, 1, 0) * x) * y * (1 - z) + (c(0, 0, 1) * (1 - x) + c(1, 0, 1) * x) * (1 - y) * z + (c(0, 1, 1) * (1 - x) + c(1, 1, 1) * x) * y * z)
    return np.clip(s * .72, -1.6, 1.6)
# ------------------------------------------------------------ carte des marques : R clair (balafres, mouchetures), V sombre, B relief
def carte():
    if os.path.exists(TEX): return
    W, H = 8192, 4096; g = np.random.default_rng(31); M = [np.zeros((H, W), np.uint8) for _ in range(3)]; px = lambda y: (y - YK[0]) / (YK[-1] - YK[0]) * W; sy = W / (YK[-1] - YK[0]); sa = lambda y: H / (2 * np.pi * max(.05, float((LA(y) + HA(y)) / 2)))   # pixels par mètre, le long et autour
    def tache(k, y, a, r, v, al=1., rot=0.):
        for d in (-H, 0, H): cv2.ellipse(M[k], (int(px(y) * 16), int((a / 6.2832 * H + d) * 16)), (max(8, int(r * al * sy * 16)), max(8, int(r * sa(y) * 16))), rot, 0, 360, int(v), -1, cv2.LINE_AA, 4)
    def trait(y, a, L, an, w, v, k=0, cb=0.):
        t = np.linspace(-.5, .5, 26); an_ = an + cb * t; yy = y + L * np.cumsum(np.cos(an_)) / 26; s = L * np.cumsum(np.sin(an_)) / 26; X = px(yy); A = a / 6.2832 * H + s * sa(y)
        for i in range(25): e = w * sy * (1 - (2 * abs(t[i])) ** 2.5) * g.uniform(.5, 1.2); e > .5 and [cv2.line(M[k], (int(X[i] * 16), int((A[i] + d) * 16)), (int(X[i + 1] * 16), int((A[i + 1] + d) * 16)), int(v * g.uniform(.6, 1)), max(1, int(round(e))), cv2.LINE_AA, 4) for d in (-H, 0, H)]
    yr = lambda: YK[0] + (YK[-1] - YK[0]) * g.random(); ar = lambda: 6.2832 * g.random()
    for _ in range(15000): y = yr(); a = ar(); (g.random() < .35 + .65 * (np.sin(y * 3.1 + 2 * np.sin(a * 2)) > -.2)) and tache(0, y, a, .0011 + .0032 * g.random() ** 3, 70 + 150 * g.random(), 1 + g.random())
    for _ in range(500): tache(0, yr(), ar(), .003 + .006 * g.random() ** 2, 35 + 60 * g.random(), 1 + 1.2 * g.random(), 40 * g.normal())
    for _ in range(3200): tache(1, yr(), ar(), .002 + .010 * g.random() ** 3, 60 + 150 * g.random(), 1 + g.random(), 30 * g.normal())
    for _ in range(520): trait(yr(), ar(), .05 + .22 * g.random() ** 2, .5 * g.normal() + (np.pi / 2 if g.random() < .25 else 0), .0012 + .0014 * g.random(), 90 + 120 * g.random(), 0, .5 * g.normal())
    for _ in range(26):   # griffures parallèles, vieilles balafres
        y, a, an, L, n, c = max(-2.15, yr()), ar(), .6 * g.normal(), .18 + .45 * g.random(), g.integers(2, 5), .8 * g.normal()
        for j in range(n): b = a + (j - n / 2) * .035 / .42; y2, l2, w2 = y + .03 * g.normal(), L * g.uniform(.5, 1), .0025 + .0045 * g.random(); trait(y2, b, l2, an, w2, 190, 0, c); trait(y2, b, l2, an, w2, 200, 2, c)
    for y, a, L, an, c in ((-1.90, 2.45, .26, .3, .4), (-.55, 1.75, .85, .22, -.7), (.35, 4.3, .75, -.3, .6), (-1.95, 4.0, .24, -.5, .4), (-.95, 4.35, .55, .15, .5), (.2, 1.35, .60, -.15, .9)): trait(y, a, L, an, .011, 215, 0, c); trait(y, a, L, an, .009, 230, 2, c)   # grandes cicatrices
    M = [cv2.GaussianBlur(m, (0, 0), s) for m, s in zip(M, (.9, 1.3, 2.0))]; fo_ = lisse(-2.575, -2.47, YK[0] + (YK[-1] - YK[0]) * np.arange(W) / W)[None]; M = [(m * fo_).astype(np.uint8) for m in M]; f = f'{TEX[:-4]}_{os.getpid()}.png'; cv2.imwrite(f, np.dstack(M[::-1]), [cv2.IMWRITE_PNG_COMPRESSION, 3]); os.replace(f, TEX)
def m_requin(nom, c1=(.052, .046, .040), c2=(.205, .187, .160), clair=(.50, .49, .44), voile=True, marque=1.):
    m = matiere_attr(nom, .60, Specular_IOR_Level=.36); n = m.node_tree; L = n.links.new; N = n.nodes.new; b = n.nodes['Principled BSDF']; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'
    def br(e, d, g=.62): t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = e; t.inputs['Detail'].default_value = d; t.inputs['Roughness'].default_value = g; L(r.outputs['Vector'], t.inputs['Vector']); return t.outputs[0]
    def pl(s, a, b_, c, d): p = N('ShaderNodeMapRange'); [setattr(p.inputs[i], 'default_value', v) for i, v in ((1, a), (2, b_), (3, c), (4, d))]; L(s, p.inputs[0]); return p.outputs[0]
    def op(o, a, b_): p = N('ShaderNodeMath'); p.operation = o; L(a, p.inputs[0]); (L(b_, p.inputs[1]) if hasattr(b_, 'links') else setattr(p.inputs[1], 'default_value', b_)); return p.outputs[0]
    def mel(k, a, b_, mode='MIX'): p = N('ShaderNodeMix'); p.data_type = 'RGBA'; p.blend_type = mode; (L(k, p.inputs[0]) if hasattr(k, 'links') else setattr(p.inputs[0], 'default_value', k)); [L(v, p.inputs[i]) if hasattr(v, 'links') else setattr(p.inputs[i], 'default_value', (*v, 1)) for i, v in ((6, a), (7, b_))]; return p.outputs[2]
    im = N('ShaderNodeTexImage'); im.image = bpy.data.images.load(TEX, check_existing=True); im.image.colorspace_settings.name = 'Non-Color'; im.interpolation = 'Cubic'; uv = N('ShaderNodeUVMap'); uv.uv_map = 'uv'; L(uv.outputs[0], im.inputs[0]); se = N('ShaderNodeSeparateColor'); L(im.outputs[0], se.inputs[0]); R, G, B = se.outputs[:3]
    n1, n2, n3 = br(1.5, 7), br(6.5, 7, .66), br(48, 5, .7); vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 330; L(r.outputs['Vector'], vo.inputs['Vector'])
    c = mel(pl(op('ADD', op('MULTIPLY', n1, .55), op('MULTIPLY', n2, .45)), .40, .60, 0, 1), c1, c2); gr = N('ShaderNodeCombineColor'); k = op('MULTIPLY', pl(n3, .30, .70, .64, 1.32), pl(vo.outputs['Distance'], 0, .7, 1.08, .84)); [L(k, gr.inputs[i]) for i in range(3)]; c = mel(1., c, gr.outputs[0], 'MULTIPLY'); c = mel(op('MULTIPLY', G, .62 * marque), c, tuple(.45 * x for x in c1)); c = mel(op('MULTIPLY', op('MULTIPLY', R, .72 * marque), pl(n2, .30, .55, .35, 1)), c, clair); c = mel(1., c, at.outputs['Color'], 'MULTIPLY')
    L(c, b.inputs['Base Color']); L(pl(n2, .3, .7, .50, .72), b.inputs['Roughness'])
    h = op('ADD', op('ADD', op('MULTIPLY', vo.outputs['Distance'], -.35), op('MULTIPLY', n3, 1.1)), op('ADD', op('MULTIPLY', n2, 2.2), op('MULTIPLY', B, -.9))); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .0065; L(h, bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    if voile: studio.brume(m)
    return m
def pose_uv(o, uv):   # uv par coin de face
    l = o.data.uv_layers.new(name='uv'); l.data.foreach_set('uv', np.asarray(uv, np.float32).ravel())
FB = lambda n, m: np.stack([(np.arange(n - 1)[:, None] * m + np.arange(m)[None]), (np.arange(n - 1)[:, None] * m + (np.arange(m)[None] + 1) % m), (np.arange(1, n)[:, None] * m + (np.arange(m)[None] + 1) % m), (np.arange(1, n)[:, None] * m + np.arange(m)[None])], -1).reshape(-1, 4)
def nageoire(bord, fuite, N, ep, conge=.09, use=.012, g=0, n=70, m=60):   # bord d'attaque arrondi, bord de fuite usé, congé à la base
    s = np.linspace(0, 1, n) ** .9; L, T = bezier(bord, n), bezier(fuite, n); lg = np.linalg.norm(bord[-1] - np.array(bord[0])); s2 = np.linspace(0, 1, n); r = np.random.default_rng(g); us = sum(np.sin(s2 * f_ + p) * a for f_, p, a in zip((23, 47, 90), r.random(3) * 6, (.5, .35, .3))) * use * lisse(.10, .35, s2)
    d = (T - L); T = T - d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9) * np.clip(us, -.3 * use, 9)[:, None]; bo = np.sqrt(np.clip(1 - np.clip((s2 - .86) / .14, 0, 1) ** 2, 0, 1)); mi = L * .42 + T * .58; L, T = mi + (L - mi) * bo[:, None], mi + (T - mi) * bo[:, None]
    a = np.linspace(0, 2 * np.pi, m, endpoint=False); ch = (1 - np.cos(a)) / 2; pr = 2.4 * np.sqrt(ch) * (1 - ch) ** .85 * np.sign(np.sin(a) + 1e-9) + .06 * np.sin(a); N = np.array(N, float) / np.linalg.norm(N); e = ep * (1 - .80 * s2 ** 1.1) * (.25 + .75 * bo) + conge * np.exp(-s2 * lg / .055) * .55
    V = L[:, None] * (1 - ch[None, :, None]) + T[:, None] * ch[None, :, None] + (e[:, None] * pr[None])[..., None] * N; V[-1] = V[-1].mean(0); return V.reshape(-1, 3), np.repeat(s2, m), np.tile(ch, n)
class Requin:
    def __init__(s, ech=1., jeune=False, fin=1., f=.17, amp=1.):
        carte(); s.f, s.amp, s.ech = f, amp, ech; r = s.r = vide('requin'); r.rotation_mode = 'QUATERNION'; r.scale = (ech,) * 3; s.O = []; ae = math.acos(-(ZE - float(ZA(YE))) / float(HA(YE)))
        M_R = m_requin('peau_rq') if not jeune else m_requin('peau_jeune', (.045, .041, .037), (.125, .115, .102), marque=.45); ny, na = int(560 * fin), int(400 * fin)
        y = densite(YK[0] + .0006, YK[-1], ny, lambda y: 1 + 1.4 * (y < -1.05) + 6 * np.exp(-((y - YE) / .09) ** 2) + 5 * np.exp(-((y + 2.62) / .03) ** 2)); a = densite(0, 2 * np.pi, na + 1, lambda a: 1 + 5 * (np.exp(-((a - ae) / .22) ** 2) + np.exp(-((a - 2 * np.pi + ae) / .22) ** 2)))[:-1]; Y, A = np.meshgrid(y, a, indexing='ij'); V = surface(Y, A).reshape(-1, 3); V[:na] = (0, YK[0], float(ZA(YK[0]))); Y, A = Y.ravel(), A.ravel(); F = FB(ny, na); tri = np.r_[F[:, [0, 1, 2]], F[:, [0, 2, 3]]]; sg = 1
        N = normales(V, tri); N *= np.sign((N * (V - np.c_[0 * Y, Y, ZA(Y)])).sum(1).mean()); x = np.abs(V[:, 0]); z = V[:, 2]; n = len(V); c = np.ones((n, 3)); D = np.zeros(n)
        D += .010 * bruit3(V, 1.7, 4) * lisse(-2.6, -2.1, Y) + .0030 * bruit3(V, 9, 7); D += .0028 * np.sin(Y * 34 + 2 * bruit(V, 3, 1)) * lisse(-1.75, -1.55, Y) * lisse(-1.0, -1.2, Y) * lisse(.36, .1, z)   # plis du cou
        D += .016 * np.exp(-((z - .03) / .022) ** 2) * lisse(1.45, 1.9, Y); D += .012 * np.exp(-((x - .16) / .07) ** 2) * (z > 0) * lisse(-2.45, -2.3, Y) * lisse(-1.9, -2.1, Y)   # carène de la queue, arcades
        c *= (1 - .22 * lisse(.12, .40, z) + .16 * lisse(-.05, -.40, z))[:, None]; c *= (1 + .22 * lisse(-2.35, -2.60, Y))[:, None]; c *= (1 + (.15 * np.sin(Y * 11 + 2.4 * bruit(V, 2.2, 1)) + .16 * bruit3(V, 5., 3, 3)) * lisse(-1.9, -.8, Y))[:, None]
        # cinq petites fentes, basses, chacune sous son volet
        s.G = np.zeros(n)
        for i in range(5):
            yb = -1.615 + .082 * i + .10 * (z + .20) + .012 * np.sin(z * 14 + i); w = lisse(-.335, -.270, z) * lisse(.015 - .012 * i, -.055, z); d = Y - yb; vo = np.clip(1 + d / .072, 0, 1) * (d < 0) * w; s.G += .020 * vo ** 1.6; D += .009 * vo ** 1.5; cr = np.exp(-((d - .007) / .0075) ** 2) * w; D -= .032 * cr; c *= (1 - .93 * np.clip(1.2 * cr, 0, 1))[:, None]; c *= (1 - .22 * lisse(.03, 0, np.abs(d - .012)) * w)[:, None]
        # bouche en arc sous le museau, commissures, narines
        ym = -2.255 + 3.4 * x ** 2; dm = Y - ym; ba = lisse(-.05, -.12, z); lm = lisse(.235, .06, x) * ba; cr = np.exp(-(dm / (.0055 + .0085 * lm)) ** 2) * lisse(.225, .185, x) * ba; bx = np.exp(-(x / .135) ** 2) * lisse(-.02, -.15, z); D += (.007 * np.exp(-((dm + .036) / .024) ** 2) + .0055 * np.exp(-((dm - .055) / .040) ** 2)) * bx - (.012 + .058 * lm) * cr; c *= (1 - .93 * np.clip(1.4 * cr * (.45 + .55 * lm), 0, 1))[:, None]; c *= (1 - .46 * np.exp(-((dm - .022) / .030) ** 2) * np.exp(-(x / .19) ** 4) * lisse(-.02, -.15, z))[:, None]
        si = np.exp(-(((x - .165) * .7 + (Y + 2.16) * .7) / .009) ** 2) * lisse(.05, .02, np.hypot(x - .165, Y + 2.16)) * ba; D -= .014 * si; c *= (1 - .5 * si)[:, None]
        na_ = np.exp(-((((x - .112) * .82 + (Y + 2.47) * .57) / .010) ** 2 + ((-(x - .112) * .57 + (Y + 2.47) * .82) / .026) ** 2)) * lisse(-.02, -.06, z); D -= .018 * na_; c *= (1 - .92 * na_)[:, None]
        ev = np.exp(-(((Y + 1.955) / .022) ** 2 + ((z - .215) / .012) ** 2)); D -= .035 * ev; c *= (1 - .92 * np.clip(1.3 * ev, 0, 1))[:, None]   # évent
        s.J = np.zeros((n, 3)); mj = lisse(.004, .03, dm) * lisse(.34, .07, dm) * lisse(.25, .02, x) * lisse(-.05, -.15, z); s.J[:, 2] = -.055 * mj; s.J[:, 1] = .012 * mj
        # orbites et yeux
        s.yeux = []; te = c
        for cc in (1, -1):
            ang = ae if cc > 0 else 2 * np.pi - ae; pe = surface(np.array(YE), np.array(ang)); i0 = np.argmin(np.linalg.norm(V - pe, axis=1)); ne = N[i0]; ty = V3(0, 1, 0) - ne * ne[1]; ty /= np.linalg.norm(ty); th = np.cross(ne, ty); th *= np.sign(th[2]); q = V - pe; dy, dh = q @ ty, q @ th; pr = np.linalg.norm(q, axis=1) < .15; de = np.hypot(dy * .84, dh * (1.12 + .10 * (dh > 0))) + 9 * ~pr
            D += -.040 * lisse(.0335, .0290, de) + .0085 * np.exp(-((de - .044) / .0075) ** 2) - .0045 * np.exp(-((de - .063) / .005) ** 2) + .003 * np.exp(-((de - .076) / .007) ** 2); te *= (1 - .72 * lisse(.040, .031, de) - .22 * np.exp(-((de - .060) / .010) ** 2) * pr)[:, None]; s.yeux.append((pe + ne * float(D[i0] + .040), ne, ty, th, cc))
        V = V + N * D[:, None]; s.V0, s.N0 = V, N; o = s.B = peau('corps', V, oriente(V, F), np.clip(c, 0, 2), r, M_R); j = np.r_[np.arange(na), na]; U, W = np.meshgrid((y - YK[0]) / (YK[-1] - YK[0]), np.r_[a, 2 * np.pi] / (2 * np.pi), indexing='ij'); P = lambda i, k: np.stack([U[i, k], W[i, k]], -1); I, K = np.meshgrid(np.arange(ny - 1), np.arange(na), indexing='ij'); uv = np.stack([P(I, K), P(I, K + 1), P(I + 1, K + 1), P(I + 1, K)], 2).reshape(-1, 4, 2); Fo = np.empty(len(F) * 4, np.int32); o.data.loops.foreach_get('vertex_index', Fo); pose_uv(o, uv if (Fo[:4] == F[0]).all() else uv[:, ::-1])
        def nag(nom, b, f_, Nn, ep, g, **k):
            W_, sv, ch = nageoire(b, f_, Nn, ep, g=g, **k); W_ = W_ + .0022 * bruit3(W_, 11, g)[:, None] * np.array(Nn, float); Fw = oriente(W_, FB(70, 60)); t_ = (1.04 - .26 * sv * lisse(.5, 1, sv)) * (1 - .10 * np.cos(sv * 26) * lisse(.35, .9, ch)) * (1 - .24 * lisse(.86, 1., ch)); o = peau(nom, W_, Fw, np.tile(t_[:, None], (1, 3)), r, M_R); R_ = Fw.ravel(); uu = np.c_[(W_[:, 1] - YK[0] + .37 * g) / 4.98 % 1, .30 + .22 * g % 1 + sv * .22]; pose_uv(o, uu[R_]); s.O.append((o, W_, nom))
        for q in (-1, 1):
            nag('pect', [(q * .33, -1.17, -.20), (q * .62, -1.07, -.335), (q * .87, -.86, -.445), (q * .985, -.62, -.49)], [(q * .33, -.70, -.25), (q * .60, -.58, -.375), (q * .82, -.47, -.465), (q * .955, -.50, -.495)], (q * .42, 0, 1), .034, 1 + q); nag('pelv', [(q * .15, .80, -.24), (q * .30, .93, -.345), (q * .41, 1.10, -.405), (q * .455, 1.25, -.425)], [(q * .13, 1.17, -.205), (q * .27, 1.26, -.31), (q * .37, 1.33, -.385), (q * .44, 1.33, -.42)], (q * .6, 0, 1), .022, 4 + q, conge=.05)
        nag('dos1', [(0, -.34, .37), (0, -.14, .525), (0, .06, .625), (0, .22, .665)], [(0, .30, .36), (0, .325, .47), (0, .365, .575), (0, .31, .655)], (1, 0, 0), .026, 7, use=.012); nag('dos2', [(0, 1.0, .235), (0, 1.13, .345), (0, 1.26, .405), (0, 1.36, .43)], [(0, 1.43, .185), (0, 1.455, .285), (0, 1.485, .365), (0, 1.43, .425)], (1, 0, 0), .020, 8, conge=.06, use=.010)
        nag('cauh', [(0, 1.78, .06), (0, 2.08, .235), (0, 2.42, .50), (0, 2.70, .80)], [(0, 2.40, .03), (0, 2.53, .20), (0, 2.68, .45), (0, 2.83, .745)], (1, 0, 0), .030, 9, conge=.05, use=.013); nag('caub', [(0, 1.80, .03), (0, 2.02, -.165), (0, 2.21, -.36), (0, 2.34, -.53)], [(0, 2.40, .08), (0, 2.485, -.08), (0, 2.525, -.28), (0, 2.45, -.49)], (1, 0, 0), .028, 10, conge=.05, use=.012)
        # globes oculaires voilés et copépode Ommatokoita elongata
        W, FF = sphere_q(90, 120); M_O = matiere_attr('oeil_rq', .10, Coat_Weight=.9, Coat_Roughness=.03, Specular_IOR_Level=.4); M_C = matiere_attr('copepode', .42, Subsurface_Weight=.35, Subsurface_Radius=(.012, .009, .005), Coat_Weight=.25); studio.brume(M_O); studio.brume(M_C); s.W, s.cop = W, []
        u = np.arccos(np.clip(W[:, 0], -1, 1)); an = np.arctan2(W[:, 2], W[:, 1]); co_ = LI(W, (.035, .085, .080), (.110, .220, .190), .5 + .30 * np.sin(an * 34 + 3 * bruit(W, 4, 1)) + .5 * bruit(W, 9, 2)); co_ = mx(co_, T1((.014, .024, .024), len(W)), lisse(.66, .84, u)); co_ = mx(co_, LI(W, (.15, .29, .26), (.26, .42, .37), .5 + .6 * bruit(W, 5, 3)), lisse(.345, .30, u)); co_ = mx(co_, T1((.006, .012, .013), len(W)), .8 * np.exp(-((u - .335) / .028) ** 2)); co_ = mx(co_, T1((.36, .42, .37), len(W)), .62 * lisse(.05, .55, bruit3(W, 3.2, 8)) * lisse(.9, .3, u)); co_ = mx(co_, T1((.50, .50, .42), len(W)), .75 * lisse(.20, .08, np.hypot(W[:, 1] - .10, W[:, 2] + .04)))   # cornée rayée et cicatrisée autour de l'ancrage
        for pe, ne, ty, th, cc in s.yeux:
            o = peau('oeil', W * .04, FF, co_, r, M_O); s.O.append((o, None, 'oeil', (pe - ne * .0255, ne, ty, th)))
            a0 = pe - ne * .0255 + ne * .0398 + ty * .004; e1 = ty * .86 - th * .50; e1 /= np.linalg.norm(e1); e3 = np.cross(e1, ne); q_ = lambda s_, o_, l_: a0 + e1 * s_ + ne * o_ + e3 * l_; L = []
            for b in (-1, 1): L.append((tuyau([q_(-.001, -.002, .001 * b), q_(.005, .0065, .0072 * b), q_(.016, .0105, .0082 * b), q_(.0255, .0095, .0030 * b)], ([0, .15, .6, 1], [.0014, .0017, .0021, .0026]), 40, 18), (.66, .56, .36)))   # bras soudés à l'ancre
            L.append((tuyau([q_(-.0015, -.003, -.003), q_(0, .0018, 0), q_(.0005, .0035, .002)], ([0, .5, 1], [.0035, .0034, .0025]), 20, 18), (.30, .22, .13))); L.append((tuyau([q_(.013, .0125, 0), q_(.024, .0105, 0), q_(.036, .0125, .001), q_(.050, .013, .001), q_(.0645, .0105, 0)], ([0, .08, .22, .34, .55, .80, .95, 1], [.002, .0042, .0046, .0040, .0082, .0092, .0068, .003]), 90, 32), (.74, .64, .42)))
            for b in (-1, 1): X = tuyau([q_(.060, .0105, .0045 * b), q_(.080, .012, .0085 * b), q_(.115, .010, .0115 * b), q_(.150, .004, .0125 * b)], ([0, .06, .5, .90, .955, .975, .99, 1], [.0025, .0047, .0052, .0048, .0044, .0036, .0023, .0001]), 150, 24); X[-24:] = X[-24:].mean(0); L.append((X, (.78, .70, .50)))
            X = np.concatenate([l for l, _ in L]); f_ = []; k0 = 0
            for l, _ in L: m_ = 24 if len(l) == 3600 else 32 if len(l) == 2880 else 18; f_.append(np.array(f_tuyau(len(l) // m_, m_)) + k0); k0 += len(l)
            cv = np.concatenate([T1(k, len(l)) * (1 + (.16 * np.sin((l - a0) @ e1 * 1500)[:, None] * (len(l) == 3600)) + .22 * bruit(l, 160, 1)[:, None]) for l, k in L]); sac = np.concatenate([np.full(len(l), len(l) == 3600) for l, _ in L]); X = X + np.where(sac, .00045 * np.sin((X - a0) @ e1 * 1500), 0)[:, None] * ne; oc = peau('cop', X, np.concatenate(f_), np.clip(cv, 0, 1), r, M_C); s.O.append((oc, X, 'cop', ((X - a0) @ e1, e1, ne, e3, cc)))
        # petites dents pointues de la mâchoire supérieure
        M_D = matiere('dent_rq', (.72, .68, .56), .3); studio.brume(M_D); X, f_ = [], []
        for i, x_ in enumerate(np.linspace(-.150, .150, 40)): ym_ = -2.255 + 3.4 * x_ ** 2; zz = float(ZA(ym_) - BA(ym_) * math.sqrt(max(0, 1 - (x_ / float(LA(ym_))) ** 2)) ** .58); h_ = .0085 * (.75 + .5 * ((i * 7) % 5) / 5); w_ = tuyau([(x_, ym_ - .004, zz + .012), (x_, ym_ - .002, zz + .002), (x_, ym_ + .002, zz + .002 - h_)], ([0, .5, 1], [.0034, .0028, .0004]), 7, 7); f_.append(np.array(f_tuyau(7, 7)) + 49 * i); X.append(w_)
        o = peau('dents', np.concatenate(X), np.concatenate(f_), T1((1, 1, 1), 49 * 40), r, M_D); s.O.append((o, np.concatenate(X), 'dents'))
        s.objets = [s.B] + [q[0] for q in s.O]
    def onde(s, y, t):   # décalage latéral de l'axe : l'arrière bat lentement, la tête répond à peine
        k = np.clip((y + 1.9) / 4.5, 0, 1.2); w = 2 * np.pi * s.f * t + s.ph; return s.amp * (.40 * k ** 1.8 * np.sin(w - 1.25 * y) - .030 * np.sin(w + 2.2) * lisse(.6, -2.6, y)) + s.cb * .5 * np.clip(y + .4, 0, 9) ** 2 - s.cb * .35 * np.clip(-y - .4, 0, 9) ** 2 * -1
    def plie(s, V, t): y = V[:, 1]; e = .01; L0 = s.onde(y, t); p = (s.onde(y + e, t) - s.onde(y - e, t)) / (2 * e); k = 1 / np.sqrt(1 + p * p); return np.c_[L0 + V[:, 0] * k, y - V[:, 0] * p * k, V[:, 2]]
    def pose(s, t, q, pos, ph=0., cb=0., ouvre=0., souffle=1., reg=(0., 0.), f=None):   # ph : phase de nage, cb : corps courbé, ouvre : bouche, reg : regard
        s.f = f or s.f; s.ph, s.cb = ph, cb; s.r.rotation_quaternion = q; s.r.location = tuple(pos); so = .5 + .5 * math.sin(2 * math.pi * .21 * t + ph); V = s.V0 + s.N0 * (s.G * souffle * (.25 + 1.15 * so))[:, None] + s.J * (ouvre + .30 * souffle * (1 - so)); maj(s.B, s.plie(V, t))
        for it in s.O:
            o, X, nom = it[:3]
            if nom == 'oeil': p0, ne, ty, th = it[3]; ax = ne + ty * reg[0] + th * reg[1]; ax /= np.linalg.norm(ax); b = ty - ax * (ty @ ax); b /= np.linalg.norm(b); X = p0 + .04 * s.W @ np.stack([ax, b, np.cross(ax, b) * np.sign(np.cross(ax, b) @ th)])
            elif nom == 'cop': sl, e1, ne, e3, cc = it[3]; k = np.clip(sl, 0, 1); X = X + e3 * (.13 * k * np.sin(1.3 * t + cc - 16 * k) * lisse(.01, .07, k))[:, None] + ne * (.07 * k * np.sin(1.05 * t + 1 + cc - 13 * k) * lisse(.01, .07, k) + .10 * k)[:, None]
            elif nom == 'pect': X = X.copy(); d = np.clip(np.abs(X[:, 0]) - .34, 0, 1); X[:, 2] += d * (.02 + .11 * math.sin(2 * math.pi * s.f * t + 1 + ph)) + .10 * d ** 2
            maj(o, s.plie(X, t))
