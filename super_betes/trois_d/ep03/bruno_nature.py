# Bruno le crocodile marin (Crocodylus porosus), version documentaire : python bruno_nature.py sortie/ plan mode images   (1 unité = 36 cm)
import sys, os, studio
from arthro import *
P_ = dict
PLANS = dict(
 # ---- mangrove, dans l'eau
 b_dessus=P_(lieu='eau', cl='large', p=(4.6, -4.5, 15.5), c=(.2, 2.7, 0), f=37, d=.10, fl=(0, 3, 0), s=31, az=.9, el=.55),
 b_tronc=P_(lieu='eau', cl='large', p=(-11.5, -6.0, 1.35), c=(.2, 3.0, .35), f=52, d=.10, fl=(0, 1.6, .2), s=32, az=2.0),
 b_oeil=P_(lieu='eau', cl='gros', p=(-4.0, -3.5, .62), c=(-.30, -.52, .235), f=190, d=.036, fl=(-.37, -.45, .24), s=33, az=2.0),
 b_claque=P_(lieu='eau', cl='moyen', p=(-7.0, -8.2, 1.0), c=(.0, -.55, 1.05), f=54, d=.09, fl=(-.3, -.9, .7), s=34, az=1.75),
 b_face=P_(lieu='eau', cl='moyen', p=(-1.1, -9.6, .50), c=(.0, 0, .34), f=92, d=.09, fl=(0, -1.0, .2), s=35),
 b_nage=P_(lieu='eau', cl='moyen', p=(-9.5, -4.4, 1.55), c=(.0, 2.2, .25), f=50, d=.09, fl=(-.2, .5, .2), s=36, az=1.8),
 b_plonge=P_(lieu='eau', cl='moyen', p=(-5.6, -6.6, .85), c=(.0, .1, .22), f=72, d=.09, fl=(-.2, -.6, .2), s=37, az=1.7),
 # ---- en mer
 b_mer=P_(lieu='mer', cl='moyen', p=(-8.8, -6.0, 1.7), c=(.0, 2.0, .45), f=46, d=.08, fl=(-.2, .3, .2), s=41),
 b_sous=P_(lieu='sous', cl='large', p=(-7.5, -5.2, 3.6), c=(.0, 2.4, 7.4), f=32, d=.05, fl=(0, 1.0, 7.4), s=42),
 b_plage=P_(lieu='plage', cl='moyen', p=(-6.8, -10.6, 2.75), c=(.35, 2.0, 1.0), f=54, d=.09, fl=(-.4, -.2, .9), s=43),
 # ---- sur la berge
 b_large=P_(lieu='berge', cl='large', p=(-15.5, -1.5, 2.3), c=(.3, 4.1, .95), f=39, d=.10, fl=(-.6, 2.5, .8), s=51),
 b_marche=P_(lieu='berge', cl='moyen', p=(-10.5, -8.6, 1.35), c=(.2, 1.7, .95), f=54, d=.09, fl=(-.6, .2, .9), s=52),
 b_gueule=P_(lieu='berge', cl='moyen', p=(-4.6, -8.8, 1.25), c=(.05, -.6, .78), f=74, d=.09, fl=(-.2, -1.0, .7), s=54),
 b_dents=P_(lieu='berge', cl='gros', p=(-4.6, -3.4, .85), c=(-.22, -1.22, .60), f=150, d=.05, fl=(-.30, -1.25, .6), s=55),
 b_ferme=P_(lieu='berge', cl='moyen', p=(4.9, -6.6, .95), c=(.05, -.75, .52), f=78, d=.07, fl=(.25, -1.0, .5), s=57, az=-1.2),
 b_machoire=P_(lieu='berge', cl='gros', p=(-6.4, -2.6, 1.05), c=(-.2, -.62, .66), f=96, d=.07, fl=(-.45, -.35, .7), s=56))
PC = PLANS[PLAN]; os.environ.setdefault('EXPO', dict(eau='.60', berge='.62', mer='.35', plage='.20', sous='.35')[PC['lieu']]); LIEU = PC['lieu']; ETAT['cl'] = PC['cl']; EAU = LIEU != 'berge' and LIEU != 'plage'; LEG = 'LEGER' in os.environ; NIV = 9. if LIEU == 'sous' else 0.
studio.BR = dict(eau=(.30, .34, .26), berge=(.36, .40, .31), mer=(.40, .53, .64), plage=(.52, .63, .70), sous=(.012, .105, .120))[LIEU]
MURK = dict(eau=(.050, .052, .026), berge=(.060, .056, .032), mer=(.010, .060, .070), plage=(.020, .095, .100), sous=(.012, .105, .120))[LIEU]
OL, GR, NO, CR = A3(.055, .051, .025), A3(.104, .092, .048), A3(.013, .013, .010), A3(.34, .30, .185)
PAS_T = .0185 if LEG else .0125 if PC['cl'] == 'gros' else .0155
MOU = EAU   # peau mouillée
M_PE = realiste(matiere_attr('peau_croco', .5, Coat_Weight=.30 if MOU else .06, Coat_Roughness=.16 if MOU else .45, Specular_IOR_Level=.40), 3, 22, 13, .42, .95, rug=.40 if MOU else .64)
M_TT = realiste(matiere_attr('peau_tete', .5, Coat_Weight=.30 if MOU else .06, Coat_Roughness=.16 if MOU else .45, Specular_IOR_Level=.40), 4, 30, 24, .36, .60, rug=.38 if MOU else .60)
M_GU = realiste(matiere_attr('gueule', .34, Coat_Weight=.5, Coat_Roughness=.12, Subsurface_Weight=.25, Subsurface_Radius=(.12, .05, .03)), 5, 30, 40, .26, .4)
M_DE = realiste(matiere_attr('dent', .30, Coat_Weight=.5, Subsurface_Weight=.2), 8, 30, 60, .24, .12)
for m_, d_ in ((M_PE, .034), (M_TT, .026)):
    for b_ in m_.node_tree.nodes:
        if b_.type == 'BUMP': b_.inputs['Distance'].default_value = d_
def ecailles(m, ech, prof, sombre, etire=(1, 1, 1)):   # écailles jointives : sillons creusés et plus sombres
    n = m.node_tree; N, L = n.nodes.new, n.links.new; b = n.nodes['Principled BSDF']; r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'; e = N('ShaderNodeVectorMath'); e.operation = 'MULTIPLY'; e.inputs[1].default_value = etire; L(r.outputs['Vector'], e.inputs[0]); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech * .5; L(e.outputs[0], no.inputs['Vector']); ad = N('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.5 / ech,) * 3; L(no.outputs['Color'], ad.inputs[0]); L(e.outputs[0], ad.inputs[2])
    v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; L(ad.outputs[0], v.inputs['Vector']); p = N('ShaderNodeMapRange'); p.interpolation_type = 'SMOOTHSTEP'; [setattr(p.inputs[i], 'default_value', x) for i, x in ((1, .0), (2, .16), (3, 0), (4, 1))]; L(v.outputs[0], p.inputs[0])
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = prof; L(p.outputs[0], bp.inputs['Height']); a = b.inputs['Normal'].links[0].from_socket; L(a, bp.inputs['Normal']); L(bp.outputs[0], b.inputs['Normal'])
    s0 = b.inputs['Base Color'].links[0].from_socket; q = N('ShaderNodeMapRange'); [setattr(q.inputs[i], 'default_value', x) for i, x in ((1, 0), (2, 1), (3, 1 - sombre), (4, 1.06))]; L(p.outputs[0], q.inputs[0]); mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; L(s0, mu.inputs[0]); L(q.outputs[0], mu.inputs['Scale']); L(mu.outputs[0], b.inputs['Base Color'])
ecailles(M_PE, 21., .0036, .20, (1, .85, 1)); ecailles(M_TT, 30., .0019, .15)
def voile_eau(m, prof=1.3):   # sous la surface, l'animal se fond peu à peu dans l'eau trouble
    n = m.node_tree; N, L = n.nodes.new, n.links.new; out = n.nodes['Material Output'].inputs[0]; s0 = out.links[0].from_socket; g = N('ShaderNodeNewGeometry'); sx = N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'], sx.inputs[0]); p = N('ShaderNodeMapRange'); [setattr(p.inputs[i], 'default_value', x) for i, x in ((1, .02), (2, -prof), (3, 0), (4, 1))]; L(sx.outputs['Z'], p.inputs[0]); d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (*MURK, 1); x = N('ShaderNodeMixShader'); L(p.outputs[0], x.inputs[0]); L(s0, x.inputs[1]); L(d.outputs[0], x.inputs[2]); L(x.outputs[0], out)
if LIEU in ('eau', 'mer'): [voile_eau(m) for m in (M_PE, M_TT, M_GU, M_DE)]
if LIEU == 'sous': [studio.brume(m) for m in (M_PE, M_TT, M_GU, M_DE)]
def fgorge(P):   # gorge et énormes muscles qui ferment la gueule
    d = ell(P, (0, .06, -.10), (.52, .46, .25))
    for c in (-1, 1): d = smin(d, ell(P, (c * .37, .16, -.13), (.165, .50, .185)), .20)
    return d
Y_ = np.array([-2.05, -1.98, -1.85, -1.66, -1.52, -1.30, -1.00, -.70, -.40, -.10, .25]); LG = lambda y: np.interp(y, Y_, [.02, .15, .245, .262, .205, .265, .330, .385, .470, .575, .600]); HT = lambda y: np.interp(y, Y_, [.02, .13, .205, .205, .165, .185, .235, .290, .395, .420, .430]); BA = lambda y: np.interp(y, Y_, [.02, .08, .125, .140, .135, .155, .190, .225, .270, .310, .330]); ZJ = lambda y: .030 * np.sin(6.2 * (y + 1.72)) * lisse(-1.95, -1.75, y) + .085 * lisse(-.55, -.05, y)
def section(P, lg, h, z0, p=2.6): x, y, z = P[..., 0], P[..., 1], P[..., 2]; L, H = lg(y), h(y); return ((np.abs(x / L) ** p + np.abs((z - z0) / H) ** p) ** (1 / p) - 1) * np.minimum(L, H)
def machoire_haute():
    def f(P):
        y = P[..., 1]; d = section(P, LG, HT, 0.); d = np.maximum(d, ZJ(y) - P[..., 2]); d = np.maximum(d, -2.05 - y); d = -smin(-d, .22 - y, .16)
        for c in (-1, 1): d = smin(d, ell(P, (c * .225, -.36, .385), (.135, .215, .125)), .06); d = smin(d, ell(P, (c * .085, -1.80, .185), (.085, .115, .060)), .05); d = smin(d, ell(P, (c * .12, -.90, .205), (.050, .42, .035)), .06)
        d = smin(d, ell(P, (0, -.02, .335), (.30, .26, .105)), .06)
        for c in (-1, 1): d = np.maximum(d, -ell(P, (c * .322, -.40, .395), (.074, .086, .066))); d = np.maximum(d, -ell(P, (c * .085, -1.825, .250), (.022, .050, .030)))
        return d
    V, F = sculpte(f, (-.72, -2.12, -.12), (.72, .30, .60), PAS_T); N = normales(V, F); x, y, z = V[:, 0], V[:, 1], V[:, 2]; n = len(V); des = lisse(.02, .09, z - ZJ(y)); oeil_ = np.exp(-((np.hypot(np.abs(x) - .30, (y + .40) * .8) / .10) ** 2)); V = V + N * (des * (.012 * bruit(V, 5, 1) + .007 * bruit(V, 12, 3)) * (1 - oeil_) + .014 * np.abs(np.sin(y * 21 + 2 * bruit(V, 3, 5))) * des * lisse(-.5, -.8, y) * lisse(.10, .22, z))[:, None]
    c = mx(T1(OL, n), T1(GR, n), .5 + .5 * bruit(V, 2.2, 2)); c = mx(c, T1(NO, n), .75 * lisse(.12, .5, bruit(V, 3.4, 9))); c = mx(c, T1(CR, n), .55 * lisse(.11, .015, z - ZJ(y))); c = mx(c, T1(NO, n), .45 * oeil_ + .75 * np.exp(-((np.hypot(np.abs(x) - .085, y + 1.825)) / .045) ** 2) * (z > .1)); des_ = (z - ZJ(y) < .012) & (N[:, 2] < -.5); c = mx(c, T1((.52, .34, .24), n), des_ * 1.); return V, F, c
def machoire_basse():
    LB = lambda y: LG(y) * np.interp(y, [-2.05, -1.62, -1.5, -1.3, -.4, .2], [.86, .84, 1.04, .90, .94, .97]); f = lambda P: np.maximum(np.maximum(section(P, LB, BA, 0.), P[..., 2] - ZJ(P[..., 1]) + .006), np.maximum(-1.99 - P[..., 1], P[..., 1] - .20)); V, F = sculpte(f, (-.72, -2.12, -.42), (.72, .30, .16), PAS_T); N = normales(V, F); x, y, z = V[:, 0], V[:, 1], V[:, 2]; n = len(V); V = V + N * (.010 * bruit(V, 6, 1) * (N[:, 2] < .5))[:, None]; c = mx(T1(CR, n), T1(GR * 1.3, n), lisse(-.16, -.02, z) * .55); c = mx(c, T1(OL * .7, n), .75 * lisse(.05, .45, bruit(V, 4, 6)) * lisse(-.20, -.05, z)); c = mx(c, T1((.55, .36, .26), n), (N[:, 2] > .6) * (z > ZJ(y) - .03) * 1.); return V, F, c
SA = np.array([-.25, 0, .5, 1.1, 1.9, 2.9, 3.9, 4.8, 5.3, 6.0, 7.2, 8.6, 10.0, 11.2, 12.0]); B_L = lambda s: np.interp(s, SA, [.30, .55, .62, .70, .93, 1.05, 1.0, .84, .70, .54, .40, .27, .17, .09, .02]); B_H = lambda s: np.interp(s, SA, [.20, .38, .43, .47, .56, .60, .57, .52, .49, .45, .40, .34, .27, .17, .03]); B_B = lambda s: np.interp(s, SA, [.12, .28, .38, .42, .50, .56, .54, .48, .44, .40, .34, .28, .20, .12, .02])
class Croco:
    """longue tête bosselée, dents apparentes, dos cuirassé d'écailles carénées, queue à double puis simple crête, pattes courtes ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('croco'); r.rotation_mode = 'QUATERNION'; s.t = vide('tete', r); s.t.location = (0, 0, .10); s.m = vide('machoire', s.t); s.m.location = (0, .05, .0); V, F, c = machoire_haute(); peau('haut', V, F, c, s.t, M_TT); V, F = sculpte(fgorge, (-.75, -.65, -.5), (.75, .85, .3), .020); s.G0 = V.copy(); s.G = peau('gorge', V, F, mx(mx(T1(CR * .8, len(V)), T1(GR, len(V)), lisse(-.36, -.22, V[:, 2])), T1(OL, len(V)), .35 + .5 * lisse(.0, .6, bruit(V, 3.2, 4))), r, M_TT); V, F, c = machoire_basse(); peau('bas', V - V3(0, .05, 0), F, c, s.m, M_TT); ft = np.array(f_tuyau(10, 9)); rq = np.random.default_rng(2)
        def dents(ys, lg, par, sens, dec, tailles, y0):
            D = []
            for y, k in zip(ys, tailles):
                for c_ in (-1, 1): x = c_ * lg(y); z = ZJ(y); h = .030 + .085 * k; r_ = .012 + .021 * k; D.append(tuyau([(x * dec, y - y0, z - sens * .03), (x * dec + c_ * .012, y - y0, z + sens * h * .5), (x * dec - c_ * .004, y - y0 + .010, z + sens * h)], ([0, .3, .7, 1], [r_, r_ * .92, r_ * .55, .002]), 10, 9))
            VD = np.concatenate(D); return peau('dents', VD, np.concatenate([ft + i * 90 for i in range(len(D))]), mx(T1((.66, .60, .44), len(VD)), T1((.40, .31, .17), len(VD)), np.tile(np.repeat(np.linspace(1, 0, 10) ** 2, 9), len(D)) * .8), par, M_DE)
        yh = np.r_[-1.93, -1.86, -1.77, -1.68, np.linspace(-1.42, -.50, 12)]; dents(yh, lambda y: LG(y) * .97, s.t, -1, .985, [.35, .75, .55, .85, .45, .6, .85, 1., .8, .55, .5, .45, .42, .38, .32, .28], 0); yb = np.r_[-1.95, -1.84, -1.74, -1.545, np.linspace(-1.36, -.55, 10)]; dents(yb, lambda y: LG(y) * .90, s.m, 1, .97, [.8, .45, .45, 1.15, .4, .45, .6, .7, .55, .45, .4, .36, .3, .28], .05)
        def f_g(y0, y1, z0, w, col_, par, dy, bosse_):   # langue et palais
            Y, X = np.meshgrid(np.linspace(y0, y1, 60), np.linspace(-1, 1, 25), indexing='ij'); V = np.c_[(X * LG(Y) * w).ravel(), Y.ravel() - dy, (ZJ(Y) + z0 + bosse_ * (1 - X ** 2) * np.sin(np.pi * np.clip((Y - y0) / (y1 - y0), 0, 1)) ** .5).ravel()]; return peau('langue', V, [(i * 25 + j, (i + 1) * 25 + j, (i + 1) * 25 + j + 1, i * 25 + j + 1) for i in range(59) for j in range(24)], T1(col_, len(V)) * (1 + .12 * bruit(V, 9, 1))[:, None], par, M_GU)
        f_g(-1.80, .10, -.016, .90, (.60, .40, .27), s.m, .05, .060); f_g(-1.95, .12, .012, .92, (.62, .44, .31), s.t, 0, -.020)
        MB = matiere_attr('oeil_croco', .08, Coat_Weight=1., Coat_Roughness=.02); W, FF = sphere_q(); s.Y = []
        for c_ in (-1, 1):
            a = V3(c_ * .93, -.28, .24); a /= np.linalg.norm(a); h = np.array([0, 0, 1.]) - a * a[2]; h /= np.linalg.norm(h); l = np.cross(a, h); u, v, w = W @ l, W @ h, W @ a; q = np.hypot(u, v); c = mx(T1((.42, .30, .07), len(W)), T1((.17, .15, .045), len(W)), lisse(.2, .62, q)) * (1 + .35 * np.sin(np.arctan2(v, u) * 34 + 3 * bruit(W, 4, 1)))[:, None]; c = mx(c, T1((.02, .02, .015), len(W)), lisse(.60, .68, q)); c = mx(c, T1((.003, .003, .003), len(W)), (w > 0) * lisse(1.15, .85, np.sqrt((u / .085) ** 2 + (v / .50) ** 2))); e = vide('oeil', s.t); e.location = (c_ * .292, -.40, .398); peau('oeil', W * .082, FF, c, e, MB); s.Y.append(e)
            lp = [(c_ * .318, -.505, .385), (c_ * .350, -.43, .445), (c_ * .330, -.34, .455), (c_ * .30, -.285, .420)]; w_ = tuyau(lp, ([0, .3, .7, 1], [.018, .034, .034, .018]), 20, 9); peau('paupiere', w_, f_tuyau(20, 9), T1(OL * .8, len(w_)), s.t, M_TT); lp = [(c_ * .318, -.505, .375), (c_ * .352, -.42, .345), (c_ * .330, -.32, .360), (c_ * .30, -.285, .410)]; w_ = tuyau(lp, ([0, .3, .7, 1], [.012, .020, .020, .012]), 20, 9); peau('paupiere', w_, f_tuyau(20, 9), T1(OL * .7, len(w_)), s.t, M_TT)
        # corps : tube paramétrique (s, angle) avec cuirasse
        ns, na = 760, 150; s.S = np.linspace(-.25, 12, ns); a = np.linspace(-1, 1, na, endpoint=False); a = np.pi * np.sign(a) * np.abs(a) ** 1.12; S_, A_ = np.meshgrid(s.S, a, indexing='ij'); L, H, B = B_L(S_), B_H(S_), B_B(S_); x = L * np.sign(np.sin(A_)) * np.abs(np.sin(A_)) ** .86; ca = np.cos(A_); z = np.where(ca > 0, H * np.abs(ca) ** .80, -B * np.abs(ca) ** .75)
        arc = np.abs(x); larg_ = .155; per = .245; dos = lisse(.62, .50, arc / np.maximum(L, .3)) * (ca > 0) * lisse(.55, .85, S_) * lisse(6.6, 5.6, S_); k = np.floor(arc / larg_); v_ = np.mod(arc, larg_) / larg_ - .5; u_ = np.mod(S_ + .03 * np.sin(k * 2.1), per) / per; ec = np.clip(1 - np.abs(v_ * 2) ** 3, 0, 1) * np.clip(np.sin(np.pi * u_), 0, 1) ** .35; car = np.exp(-(v_ / .13) ** 2) * (.25 + .75 * u_) * np.clip((1 - u_) * 7, 0, 1); de = dos * (.030 * ec + .062 * car - .020)
        nu = np.zeros_like(S_)
        for sx, sy, k_ in ((.13, .62, 1.1), (.38, .66, 1.), (.15, .90, 1.), (.30, .18, .7), (.10, .14, .7)): nu += k_ * np.exp(-((arc - sx) / .075) ** 4 - ((S_ - sy) / .10) ** 4) * (ca > 0) * (.4 + .6 * np.exp(-((arc - sx) / .03) ** 2))
        de += .075 * nu; pq = .26; uq = np.mod(S_, pq) / pq; dent_ = np.clip(uq * 1.35, 0, 1) * np.clip((1 - uq) * 6, 0, 1); hq = np.interp(S_, [4.9, 5.8, 7.6, 9.2, 10.8, 11.9], [0, .10, .22, .30, .26, .05]); ac = np.interp(S_, [5, 7.4, 8.4], [.62, .30, .0]); cr = np.exp(-((np.abs(A_) - ac) / .115) ** 2); de += hq * cr * (.25 + .75 * dent_); fl_ = lisse(.45, .75, arc / np.maximum(L, .1)) * (np.abs(ca) < .75) * lisse(6, 5, S_); bz = bruit(np.c_[(S_ * 1.).ravel(), (A_ * .8).ravel(), 0 * S_.ravel()], 7, 3).reshape(S_.shape); de += .016 * fl_ * bz + (S_ > 5.2) * (.013 * (np.abs(np.sin(np.pi * S_ / pq)) ** .4 - 1) - .008 * (np.abs(np.sin(A_ * 9)) < .18))
        ve = (ca < -.25); de += ve * .010 * (np.abs(np.sin(np.pi * S_ / .17)) ** .35 - 1); nx, nz = np.sin(A_), ca; x = x + nx * de; z = z + nz * de; s.x, s.z = x, z; s.na, s.ns = na, ns; P = np.c_[x.ravel(), S_.ravel(), z.ravel()]; n = len(P); sr, ar, zr = S_.ravel(), A_.ravel(), z.ravel(); c = mx(T1(OL, n), T1(GR, n), .5 + .5 * bruit(P, 1.6, 2)); ba = lisse(.15, .55, np.sin(sr * 4.6 + 1.2 * bruit(P, 1.2, 5)) * .6 + .7 * bruit(P, 1.9, 9)); c = mx(c, T1(NO, n), .82 * ba); c = mx(c, T1(CR, n), lisse(.05, .75, -np.cos(ar) + .18 * bruit(P, 2, 3)) * .9); c = mx(c, T1(NO * .8, n), .55 * np.clip((dos * (ec < .45)).ravel(), 0, 1)); c = mx(c, T1(NO, n), .55 * (cr * (hq > .02)).ravel()); F = np.array([(i * na + j, (i + 1) * na + j, (i + 1) * na + (j + 1) % na, i * na + (j + 1) % na) for i in range(ns - 1) for j in range(na)]); s.B = peau('corps', P, F, c, r, M_PE); s.T = Tuyaux(r, M_PE, 24, 18); s.lids()
    def lids(s):   # paupières : deux calottes de peau qui basculent et se rejoignent
        V0, F0 = calotte(.0885, 40, 16); s.PA = []; F0 = np.array(F0)
        for c_, e in zip((-1, 1), s.Y):
            a = V3(c_ * .93, -.28, .24); a /= np.linalg.norm(a); h = V3(0, 0, 1) - a * a[2]; h /= np.linalg.norm(h); l = np.cross(a, h)
            for k in (1, -1):
                B = np.stack([l, a, h * k]); W = V0 @ B; pl = np.abs(np.sin(V0[:, 2] / .0885 * 11)); col_ = mx(T1(OL * 1.15, len(W)), T1(NO * 2, len(W)), .55 * lisse(.35, .0, pl) + .35 * lisse(.012, .0, V0[:, 2])); o = peau('paupiere_m', W * 1., F0, col_, e, M_TT); o.modifiers.new('s', 'SOLIDIFY').thickness = .010; s.PA.append((o, V0, l, a, h, k))
    def oeil_(s, f, lac=0.):   # f : 0 ouvert, 1 fermé
        for o, V0, l, a, h, k in s.PA:
            al = (.74 if k > 0 else .80) * (1 - f); p = h * k * math.cos(al) - a * math.sin(al); q = np.cross(l, p); maj(o, V0 @ np.stack([l, q, p]))
    def pose(s, t, pos=(0, 0, 0), q=qz(0), gueule=0., ond=0., fr=.55, tete=(0, 0), allure='nage', courbe=0., sol_=None, ferme=0., phase=0., muscle=0., souffle=0., pas_=.62, nuque=0.):
        s.r.location = pos; s.r.rotation_quaternion = q; S = s.S; ph = phase if allure == 'marche' else fr * t; amp = ond * (.10 + .55 * np.clip((S - 1.2) / 10.8, 0, 1) ** 1.15); th = courbe * lisse(3.5, 12, S) * 1.5 + nuque * lisse(1.6, 0, S) + amp * np.sin(1.05 * S - 2 * math.pi * ph); d = np.gradient(S); cx = np.cumsum(np.sin(th) * d); cy = S[0] + np.cumsum(np.cos(th) * d); i0 = int(np.argmin(np.abs(S - (2.6 if allure == 'nage' else 0)))); cx = cx - cx[i0] * (1 if allure == 'nage' else 1); cy = cy - cy[i0] + S[i0]
        gonf = 1 + souffle * np.exp(-((S - 3.0) / 1.5) ** 2); X = cx[:, None] + s.x * gonf[:, None] * np.cos(th)[:, None]; Y = cy[:, None] - s.x * gonf[:, None] * np.sin(th)[:, None]; Z = s.z * (1 + .5 * (gonf - 1))[:, None]
        k0 = int(np.argmin(np.abs(S))); s.t.location = (cx[k0], cy[k0], .10); s.t.rotation_euler = (tete[0] - gueule * .45, 0, tete[1] - th[k0]); s.m.rotation_euler = (gueule * .55, 0, 0); s.oeil_(ferme)
        g_ = s.G0.copy(); g_ *= 1 + V3(.055, .02, .045) * muscle * lisse(.15, .45, np.abs(g_[:, :1])); an = -th[k0] * .6 + tete[1] * .4; ca, sa = math.cos(an), math.sin(an); g_ = np.c_[g_[:, 0] * ca - g_[:, 1] * sa + cx[k0], g_[:, 0] * sa + g_[:, 1] * ca + cy[k0] + .05, g_[:, 2] + .08 - .035 * gueule]; maj(s.G, g_)
        if sol_: gz = np.array([sol_(x + pos[0], y + pos[1]) for x, y in zip(cx, cy)]) - pos[2]; bas = Z.min(1); Z = Z + np.minimum(0, gz - .02 - bas)[:, None] * lisse(4.2, 7.0, S)[:, None]; Z = np.maximum(Z, gz[:, None] + .06 * (Z - Z.min(1)[:, None]))
        W = np.stack([X, Y, Z], -1).reshape(-1, 3); maj(s.B, W); L = []; s.K = []; zg = lambda x, y: sol_(x + pos[0], y + pos[1]) - pos[2]
        for i, sy in enumerate((1.75, 4.85)):
            for c in (-1, 1):
                k = int(np.argmin(np.abs(S - sy))); e = 1.22 if i else 1.; l1, l2 = .80 * e, .78 * e; h = V3(cx[k] + c * B_L(sy) * .72, cy[k], -.10); leve = 0.
                if allure == 'marche':
                    dy, dz = foulee(ph + {(1, -1): 0, (0, 1): .45, (1, 1): .5, (0, -1): .95}[(i, c)], pas_, .22); p = V3(c * (1.12 if i else 1.02), sy + (.06 if i else -.12) + dy, 0); p[2] = zg(p[0], p[1]) + .10 + dz; leve = dz / .22; pole = V3(c * .75, -.55 if i else .65, .55); di = V3(c * (.42 if i else .30), -1, 0)
                elif allure == 'repos': xo = c * (1.62 if i else 1.36); p = V3(cx[k] + xo, cy[k] + (.42 if i else -.42), 0); p[2] = zg(p[0], p[1]) + .09; pole = V3(c * .6, -.7 if i else .8, .9); di = V3(c * .55, -.85, 0)
                else: b = .10 * math.sin(2 * math.pi * fr * t + 2 * i + c); tr = V3(-math.sin(th[k]), 0, 0); p = h + V3(c * (.42 if i else .34) + th[k] * .6, .98 * e, -.42 + b); pole = V3(c, -.1, -.1); di = V3(c * .15, 1, -.25)
                v = p - h; D_ = np.linalg.norm(v); D = min(D_, (l1 + l2) * .985); p = h + v / D_ * D if D_ > D else p; v = p - h; u = v / D; a = (l1 ** 2 - l2 ** 2 + D * D) / (2 * D); w = pole - u * (pole @ u); w /= np.linalg.norm(w); g = h + u * a + w * math.sqrt(max(0, l1 ** 2 - a * a))
                di = di / np.linalg.norm(di); lat = V3(-di[1], di[0], 0); lat /= np.linalg.norm(lat); piq = V3(0, 0, -.55 * leve); L += [([tuple(h - (g - h) * .15), tuple(h * .55 + g * .45 + V3(0, 0, .05)), tuple(g)], ([0, .15, .5, .85, 1], [.24 * e, .30 * e, .25 * e, .165 * e, .13 * e]), (1, 1)), ([tuple(g - (p - g) * .10), tuple(g * .6 + p * .4 + V3(0, .03, .03)), tuple(p)], ([0, .12, .35, .8, 1], [.12 * e, .165 * e, .165 * e, .095 * e, .085 * e]), (1, 1)), ([tuple(p + V3(0, 0, .03)), tuple(p + di * .10 * e), tuple(p + di * .26 * e + piq * .22)], ([0, .3, .75, 1], [.085 * e, .115 * e, .125 * e, .07 * e]), (1.15, .55))]; s.K += [0, 0, 0]; nd = 5 if i == 0 else 4
                for j in range(nd):
                    w_ = (j - (nd - 1) / 2) * (.40 if i == 0 else .30); dj = di * math.cos(w_) + lat * math.sin(w_); b0 = p + dj * .17 * e + piq * .14; lg = (.30 if i == 0 else .42) * e * (1 - .10 * abs(j - (nd - 1) / 2)); f_ = b0 + dj * lg + piq * lg
                    if sol_: f_[2] = max(zg(f_[0], f_[1]) + .025, f_[2] if leve > .05 else -9); m_ = (b0 + f_) / 2 + V3(0, 0, .030 + .02 * leve); b0[2] = max(b0[2], zg(b0[0], b0[1]) + .05)
                    else: m_ = (b0 + f_) / 2 + V3(0, 0, .02)
                    L.append(([tuple(b0), tuple(m_), tuple(f_)], ([0, .25, .70, .80, .90, 1], [.060 * e, .056 * e, .044 * e, .034, .022, .004]), (1, .85))); s.K.append(2 if j < 3 else 1)
        K = np.array(s.K); s.T.pose(L, lambda V, u, k_: mx(mx(mx(T1(OL, len(V)), T1(GR * 1.1, len(V)), .5 + .5 * bruit(V, 2.4, 2)), T1(NO, len(V)), .65 * lisse(.2, .6, bruit(V, 3, 4))), T1(NO * .8, len(V)), lisse(.76, .84, u) * (K[k_] == 2)))
# ---------------------------------------------------------------- repères de prise de vue
rq = np.random.default_rng(PC['s']); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); prof = lambda x, y: (np.asarray(x, float) - C0[0]) * dc[0] + (np.asarray(y, float) - C0[1]) * dc[1]; cote = lambda x, y: (np.asarray(x, float) - C0[0]) * la[0] + (np.asarray(y, float) - C0[1]) * la[1]
def br2(x, y, s, g): x, y = np.asarray(x, float), np.asarray(y, float); return bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), s, g).reshape(np.shape(x))
Q0 = PC.get('q0', {'eau': 13., 'berge': 21.}.get(LIEU, 30.))
def relief(x, y):
    q = prof(x, y); b, b2 = br2(x, y, .28, 2), br2(x, y, 1.4, 5)
    if PLAN == 'b_dessus': return -1.6 + 1.85 * lisse(-4.2, -8.5, np.asarray(x, float) + 1.3 * b) + .10 * b2
    if LIEU == 'eau': return -1.6 + 1.9 * lisse(Q0 - 2, Q0 + 5, q + 1.6 * b) + .10 * b2
    if LIEU == 'berge': return .17 + .24 * b * lisse(3, 7, np.hypot(x, np.asarray(y) - 3)) + .035 * b2 + .012 * br2(x, y, 4.6, 3) + .006 * br2(x, y, 11., 7) - 1.3 * lisse(8.5, 12, q + 1.2 * b) + 1.9 * lisse(Q0 - 3, Q0 + 3, q + 2 * b) - .20 * lisse(.35, .75, br2(x, y, .62, 11)) * lisse(2.6, 4.2, np.hypot(x, (np.asarray(y) - 3) * .5))
    if LIEU == 'plage':
        d = np.asarray(x, float) - rive(y); tr = .035 * (np.exp(-(cote_tr(x, y) / .16) ** 2)) * lisse(9.5, 10.5, np.asarray(y, float)); return .62 - .085 * d - .55 * lisse(4, 11, d) + .05 * b + .030 * br2(x, y, 1.3, 5) + .014 * br2(x, y, 3.1, 5) + .008 * br2(x, y, 7.5, 5) + .010 * np.sin(9 * (x + .35 * b2) + 1.5 * b) * lisse(-1, -5, d) - tr
    return -6. + .3 * b
rive = lambda y: .0125 * np.maximum(0, np.asarray(y, float) - 12) ** 2 * lisse(150, 60, y)
cote_tr = lambda x, y: np.asarray(x, float) - .25 * np.sin(np.asarray(y, float) * .9)
zs = lambda x, y: float(relief(x, y))
# ---------------------------------------------------------------- eau vivante : houle, clapot, sillage, écume
G_ = 27.; NC, NB_ = (300, 74) if not LEG else (120, 40); cc = {'mer': 7., 'plage': 5.}.get(LIEU, 9. if PLAN == 'b_dessus' else 4.6); ext = {'mer': 900., 'plage': 900.}.get(LIEU, 90.); gb = cc + (ext - cc) * (np.arange(1, NB_ + 1) / NB_) ** (3.6 if ext > 200 else 2.6); g = np.r_[-gb[::-1], np.linspace(-cc, cc, NC), gb]; GX, GY = np.meshgrid(g, g, indexing='ij'); ng = len(g); I_ = np.arange(ng * ng).reshape(ng, ng); FQ = np.stack([I_[:-1, :-1], I_[1:, :-1], I_[1:, 1:], I_[:-1, 1:]], -1).reshape(-1, 4)
rv = np.random.default_rng(4)
if LIEU in ('eau', 'berge', 'sous'): ON = [(lam, .0036 * lam ** .9 * (.6 + .8 * rv.random()), rv.random() * 6.28, rv.random() * 6.28) for lam in np.geomspace(.55, 6.5, 15)]
else: ON = [(lam, (.0050 if LIEU == 'mer' else .0055) * lam ** 1.02 * (.6 + .8 * rv.random()), 2.6 + .85 * rv.normal(), rv.random() * 6.28) for lam in np.geomspace(.6, 17., 22)]
def houle(X, Y, t):
    Z = 0 * X; r = np.hypot(X - GO[0], Y - GO[1])
    for lam, a, di, f in ON: k = 2 * np.pi / lam; Z = Z + a * np.sin(k * (X * math.cos(di) + Y * math.sin(di)) - math.sqrt(G_ * k) * t + f) * np.clip(1.4 - r / (lam * 22 + 6), 0, 1)
    return Z
GO = [0., 0.]
def m_eau():
    m = matiere('eau', MURK, .05, IOR=1.33); n = m.node_tree; N, L = n.nodes.new, n.links.new; studio.brume(m); vo = [x for x in n.nodes if x.type == 'MIX_SHADER'][0]
    tc = N('ShaderNodeNewGeometry'); H = []
    for ech, for_ in ((1.5, .5), (4.5, .35), (13., .15)) if LIEU != 'mer' else ((.7, .8), (2.4, .5), (8., .25)): no = N('ShaderNodeTexNoise'); no.noise_dimensions = '4D'; no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = 2; L(tc.outputs['Position'], no.inputs['Vector']); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = for_; L(no.outputs[0], mu.inputs[0]); H.append((no, mu.outputs[0], ech))
    a1 = N('ShaderNodeMath'); a1.operation = 'ADD'; L(H[0][1], a1.inputs[0]); L(H[1][1], a1.inputs[1]); a2 = N('ShaderNodeMath'); a2.operation = 'ADD'; L(a1.outputs[0], a2.inputs[0]); L(H[2][1], a2.inputs[1]); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .055 if LIEU != 'mer' else .10; L(a2.outputs[0], bp.inputs['Height'])
    at = N('ShaderNodeAttribute'); at.attribute_name = 'teinte'; fn = N('ShaderNodeTexNoise'); fn.noise_dimensions = '4D'; fn.inputs['Scale'].default_value = 7.; fn.inputs['Detail'].default_value = 6; fn.inputs['Roughness'].default_value = .72; L(tc.outputs['Position'], fn.inputs['Vector']); H.append((fn, None, 3.))
    sx = N('ShaderNodeSeparateColor'); L(at.outputs['Color'], sx.inputs[0]); ec = N('ShaderNodeMath'); ec.operation = 'ADD'; L(sx.outputs[0], ec.inputs[0]); L(fn.outputs[0], ec.inputs[1]); se = N('ShaderNodeMapRange'); se.interpolation_type = 'SMOOTHSTEP'; [setattr(se.inputs[i], 'default_value', x) for i, x in ((1, 1.02), (2, 1.30), (3, 0), (4, .80))]; L(ec.outputs[0], se.inputs[0])
    df = N('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value = (*MURK, 1); tr = N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.80, .84, .66, 1) if LIEU != 'mer' else (.62, .88, .90, 1); x1 = N('ShaderNodeMixShader'); x1.inputs[0].default_value = {'mer': .45, 'plage': .55}.get(LIEU, .52); L(tr.outputs[0], x1.inputs[1]); L(df.outputs[0], x1.inputs[2])
    gl = N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .045; L(bp.outputs[0], gl.inputs['Normal']); fr = N('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.33; L(bp.outputs[0], fr.inputs['Normal']); x2 = N('ShaderNodeMixShader'); L(fr.outputs[0], x2.inputs[0]); L(x1.outputs[0], x2.inputs[1]); L(gl.outputs[0], x2.inputs[2])
    me = N('ShaderNodeBsdfDiffuse'); me.inputs[0].default_value = (.56, .57, .49, 1) if LIEU in ('eau', 'berge') else (.86, .90, .92, 1); x3 = N('ShaderNodeMixShader'); L(se.outputs[0], x3.inputs[0]); L(x2.outputs[0], x3.inputs[1]); L(me.outputs[0], x3.inputs[2]); L(x3.outputs[0], vo.inputs[1]); return m, H
def m_dessous():   # surface vue par-dessous : fenêtre claire au-dessus de soi, miroir sombre au loin
    m = bpy.data.materials.new('surface'); m.use_nodes = True; n = m.node_tree; N, L = n.nodes.new, n.links.new; tc = N('ShaderNodeNewGeometry'); H = []; a = None
    for ech, f in ((.42, 1.), (1.2, .42), (3.4, .13)):
        no = N('ShaderNodeTexNoise'); no.noise_dimensions = '4D'; no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = 2; L(tc.outputs['Position'], no.inputs['Vector']); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = f; L(no.outputs[0], mu.inputs[0]); H.append((no, None, ech))
        if a is None: a = mu.outputs[0]
        else: ad = N('ShaderNodeMath'); L(a, ad.inputs[0]); L(mu.outputs[0], ad.inputs[1]); a = ad.outputs[0]
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.; bp.inputs['Distance'].default_value = .95; L(a, bp.inputs['Height']); dt = N('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; L(tc.outputs['Incoming'], dt.inputs[0]); L(bp.outputs[0], dt.inputs[1]); ab = N('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L(dt.outputs['Value'], ab.inputs[0]); r = N('ShaderNodeValToRGB'); E_ = r.color_ramp.elements; E_[0].position, E_[0].color = .30, (.006, .075, .088, 1); E_[1].position, E_[1].color = .97, (.80, 1.25, 1.15, 1); e = E_.new(.56); e.color = (.022, .20, .21, 1); e = E_.new(.74); e.color = (.14, .52, .50, 1); L(ab.outputs[0], r.inputs[0])
    em = N('ShaderNodeEmission'); em.inputs[1].default_value = 1.15; L(r.outputs[0], em.inputs[0]); cd = N('ShaderNodeCameraData'); mr = N('ShaderNodeMapRange'); [setattr(mr.inputs[i], 'default_value', x) for i, x in ((1, 6), (2, 42), (3, 0), (4, 1))]; L(cd.outputs['View Distance'], mr.inputs[0]); e2 = N('ShaderNodeEmission'); e2.inputs[0].default_value = (*studio.BR, 1); x = N('ShaderNodeMixShader'); L(mr.outputs[0], x.inputs[0]); L(em.outputs[0], x.inputs[1]); L(e2.outputs[0], x.inputs[2]); L(x.outputs[0], n.nodes['Material Output'].inputs[0]); return m, H
M_EA, HE = m_eau() if LIEU != 'sous' else m_dessous(); EA = peau('eau', np.c_[GX.ravel(), GY.ravel(), 0 * GX.ravel() + NIV], FQ, np.zeros((ng * ng, 3)), None, M_EA)
if LIEU == 'sous': EA.visible_shadow = False
def eau(t, centre=(0, 0), extra=None, mousse=None):   # extra(X, Y) : hauteur ajoutée ; mousse(X, Y) : 0..1
    GO[:] = centre; X, Y = GX + centre[0], GY + centre[1]; Z = houle(X, Y, t) + NIV
    XR = X - rive(Y) if LIEU == 'plage' else X
    if LIEU == 'plage': e_ = lisse(26, 9, XR); Z = Z * (1 - .6 * e_) - .0 + .16 * e_ * np.maximum(0, np.sin(.75 * XR + 1.9 * t + 1.1 * br2(X, Y, .12, 3))) ** 3 + .05 * math.sin(1.1 * t)
    if extra is not None: Z = Z + extra(X, Y)
    V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; maj(EA, V); c = np.zeros(X.shape)
    if LIEU == 'mer': c = np.maximum(c, .50 * lisse(.17, .36, Z + .10 * br2(X, Y, .5, 3)))
    if LIEU == 'plage': rv_ = relief(X, Y); c = np.maximum(.66 * lisse(.20, .02, Z - rv_) * (XR > 0), .60 * lisse(.45, .95, np.sin(.75 * XR + 1.9 * t + 1.1 * br2(X, Y, .12, 3) + .5)) * lisse(24, 10, XR))
    if mousse is not None: c = np.maximum(c, mousse(X, Y))
    couleurs(EA, np.repeat(c.ravel()[:, None], 3, 1))
    for no, _, ech in HE: no.inputs['W'].default_value = .55 * t * (1 if ech < 3 else 1.6)
def sillage(t, x0, y0, v, lar=.42):   # vague d'étrave en V et rides le long du corps (nage vers -Y)
    def f(X, Y): x, y = X - x0, Y - y0; der = np.clip(y + 2.0, 0, 40); a = np.abs(x); d = a - (lar + .33 * der ** .92); z = .055 * v * np.sin(4.6 * d + .8) * np.exp(-(d / (.42 + .11 * der)) ** 2) * lisse(0, .6, der) * np.exp(-der / 17); r = np.hypot(x, (y + 1.4) / 1.3); return z + .012 * v * np.sin(8 * r - 7 * t) * np.exp(-((r - .7) / .6) ** 2) + .010 * v * np.sin(5 * y - 6 * t + 3 * np.sign(x)) * np.exp(-((a - .75) / .5) ** 2) * lisse(0, 2, der) * lisse(14, 8, der)
    return f
def ecume_nage(t, x0, y0, v, fr, on): return lambda X, Y: v * (.50 * np.exp(-((np.abs(X - x0) - .62 - .05 * (Y - y0)) / .20) ** 2) * lisse(-1.4, .5, Y - y0) * lisse(8, 4, Y - y0) + .62 * np.exp(-((X - x0 - on * np.sin(1.05 * (Y - y0) - 2 * math.pi * fr * t)) / .42) ** 2) * lisse(7.5, 10.5, Y - y0) * lisse(24, 12, Y - y0))
# ---------------------------------------------------------------- gouttes et bulles
def ico():
    a = (1 + 5 ** .5) / 2; V = np.array([(-1, a, 0), (1, a, 0), (-1, -a, 0), (1, -a, 0), (0, -1, a), (0, 1, a), (0, -1, -a), (0, 1, -a), (a, 0, -1), (a, 0, 1), (-a, 0, -1), (-a, 0, 1)], float); F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]; V /= np.linalg.norm(V[0]); m = {}; F2 = []; V = list(V)
    def mi(i, j):
        k = (min(i, j), max(i, j))
        if k not in m: v = V[i] + V[j]; V.append(v / np.linalg.norm(v)); m[k] = len(V) - 1
        return m[k]
    for i, j, k in F: a_, b_, c_ = mi(i, j), mi(j, k), mi(k, i); F2 += [(i, a_, c_), (j, b_, a_), (k, c_, b_), (a_, b_, c_)]
    return np.array(V), np.array(F2)
class Gouttes:   # chaque goutte : naissance, position, vitesse, rayon ; étirée par sa vitesse
    def __init__(s, n0, p0, v0, r): s.a, s.p, s.v, s.r = map(lambda x: np.asarray(x, float), (n0, p0, v0, r)); W, F = ico(); W, F = (W[:12], np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])); s.W = W; n = len(s.a); m = matiere('goutte', (.46, .49, .42), .05, Alpha=.72, Specular_IOR_Level=.9, Coat_Weight=1., Coat_Roughness=.02); s.o = maille_np('gouttes', np.zeros((n * len(W), 3)) - V3(0, 0, 40), np.concatenate([F + i * len(W) for i in range(n)]), m, None)
    def pose(s, t):
        d = t - s.a; g_ = np.where(d > 0, d, 0)[:, None]; p = s.p + s.v * g_ - V3(0, 0, .5 * G_) * g_ ** 2; v = s.v - V3(0, 0, G_) * g_; sp = np.linalg.norm(v, axis=1, keepdims=True) + 1e-9; u = v / sp; et = 1 + np.minimum(3.2, sp * .010 / s.r[:, None]); vit = (d > 0) & (p[:, 2] > NIV - .02); r = np.where(vit, s.r, 0)[:, None, None]; W = np.tile(s.W[None], (len(p), 1, 1)); al = (W * u[:, None]).sum(2, keepdims=True); W = W + u[:, None] * al * (et[:, None] - 1); p = np.where(vit[:, None], p, V3(0, 0, -40)); maj(s.o, (p[:, None] + W * r / np.sqrt(et)[:, None]).reshape(-1, 3))
# ---------------------------------------------------------------- décors
n_ = lambda k: max(1, int(k * (.12 if LEG else 1)))
def soleil(az, el, force, coul, ang=.02):   # az : 0 = derrière la caméra, + = à droite, pi = contre-jour
    so = bpy.data.lights.new('soleil', 'SUN'); so.energy = force; so.color = coul; so.angle = ang; o = bpy.data.objects.new('soleil', so); col.objects.link(o); d = -dc * math.cos(az) + la * math.sin(az); v = V3(d[0] * math.cos(el), d[1] * math.cos(el), math.sin(el)); o.rotation_euler = Vector(-v).to_track_quat('-Z', 'Y').to_euler(); return o
def nuages(bas, milieu, haut, force, seuil=.52, ech=1.6, blanc=(1.05, 1.04, 1.0)):   # ciel de mer : dégradé et cumulus vers l'horizon
    ciel(bas, haut, force); N = sc.world.node_tree; L = N.links.new; bg = N.nodes['Background'] if 'Background' in N.nodes else [x for x in N.nodes if x.type == 'BACKGROUND'][0]; r = [x for x in N.nodes if x.type == 'VALTORGB'][0]; e = r.color_ramp.elements.new(.12); e.color = (*milieu, 1); tc = [x for x in N.nodes if x.type == 'TEX_COORD'][0]
    mp = N.nodes.new('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (1, 1, 3.6); L(tc.outputs['Generated'], mp.inputs[0]); no = N.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = 8; no.inputs['Roughness'].default_value = .56; L(mp.outputs[0], no.inputs['Vector']); p = N.nodes.new('ShaderNodeMapRange'); p.interpolation_type = 'SMOOTHSTEP'; [setattr(p.inputs[i], 'default_value', x) for i, x in ((1, seuil), (2, seuil + .16), (3, 0), (4, .85))]; L(no.outputs[0], p.inputs[0]); sx = [x for x in N.nodes if x.type == 'SEPXYZ'][0]; q = N.nodes.new('ShaderNodeMapRange'); [setattr(q.inputs[i], 'default_value', x) for i, x in ((1, .01), (2, .10), (3, .25), (4, 1))]; L(sx.outputs['Z'], q.inputs[0]); mu = N.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(p.outputs[0], mu.inputs[0]); L(q.outputs[0], mu.inputs[1]); x = N.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(mu.outputs[0], x.inputs[0]); A = [i for i in x.inputs if i.type == 'RGBA']; L(r.outputs[0], A[0]); A[1].default_value = (*blanc, 1); L([o for o in x.outputs if o.type == 'RGBA'][0], bg.inputs[0])
VENT = []
if LIEU in ('eau', 'berge'):
    M_EC = mat_nu(m_mele('ecorce', (.060, .046, .034), (.200, .165, .128)), .9); grain(M_EC, 9, .9); brume(M_EC); M_VG = m_vegetal('vg', .30, .36); TA = [(.030, .095, .018), (.055, .140, .026), (.10, .185, .038), (.16, .21, .05)]; RA = [rameau(M_VG, rq, TA, 15, 1., (.20, .080), (.12, .09, .06), .15, 1.05) for _ in range(6)]
    M_VA = realiste(matiere_attr('vase', .5, Coat_Weight=.55, Coat_Roughness=.18), 1.6, 9, 14, .40, 1.2, rug=.40); brume(M_VA); VA1, VA2 = A3(.040, .032, .020), A3(.098, .080, .050)
    sol(relief, 70, 230 if LEG else 420, lambda V: mx(mx(T1(VA1, len(V)), T1(VA2, len(V)), .5 + .5 * bruit(V, 1.4, 1)), T1((.045, .050, .022), len(V)), .5 * lisse(.2, .7, bruit(V, .8, 6))), M_VA, C0[1] * .5, 2.0)
    def paletuvier(x, y, H, k):
        z0 = zs(x, y); zb = z0 + H * .24; tete_ = (x + .5 * rq.normal(), y + .5 * rq.normal(), z0 + H); tronc_([(x, y, zb), (x + .25 * rq.normal(), y, zb + H * .35), tete_], .20 * k, .10 * k, M_EC, 30, 12, .12)
        for i in range(15): a = 6.283 * i / 15 + .3 * rq.normal(); R = (1.0 + 1.7 * rq.random()) * k; h = zb + H * (.02 + .17 * rq.random()); px, py = x + R * math.cos(a), y + R * math.sin(a); tronc_([(x, y, h), (x + .62 * R * math.cos(a), y + .62 * R * math.sin(a), h - .02), (px, py, z0 + H * .06), (px + .08 * math.cos(a), py + .08 * math.sin(a), min(z0, -.3) - .3)], .062 * k, .042 * k, M_EC, 26, 9, .12)
        for i in range(8): a = 6.283 * rq.random(); R = 2.6 * k * (.5 + rq.random()); w = zb + H * (.22 + .38 * rq.random()); tronc_([(x, y, w), (x + .5 * R * math.cos(a), y + .5 * R * math.sin(a), w + .8), (x + R * math.cos(a), y + R * math.sin(a), w + 1.3)], .07 * k, .03 * k, M_EC, 16, 7, .1); buisson(x + R * math.cos(a), y + R * math.sin(a), w + 1.0, 1.7 * k, 1.5 * k, RA, rq, n_(62), 1.10)
    nt = 6 if LEG else 26
    for i in range(nt): q = Q0 + 3 + 15 * rq.random() ** 1.4; p = C0 + dc * q + la * ((i % 13) / 12 - .5 + .06 * rq.normal()) * (q * 1.5 + 8); paletuvier(p[0], p[1], 6.5 + 4 * rq.random(), 1.0 + .5 * rq.random())
    if PLAN == 'b_dessus': [paletuvier(x, y, 6.5 + 1.6 * rq.random(), 1.05) for x, y in ((-8.2, -14), (-9.6, -7.5), (-8.8, -1.), (-10, 5.5), (-9, 12), (9.5, -17), (10.5, 11))]
    for i in range(n_(230)): q = Q0 + 13 + 16 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (q * 1.7 + 8); buisson(p[0], p[1], .3 + 14 * rq.random(), 3, 3, RA, rq, 13, 3.0)
    M_PN = mat_nu(m_mele('pneu', (.05, .04, .03), (.17, .135, .095)), .85); brume(M_PN)
    for i in range(n_(260)):   # racines aériennes dressées dans la vase
        q = (Q0 - 1.5 + 8 * rq.random()) if LIEU == 'eau' or i % 3 == 0 else 2.8 + 6.5 * rq.random(); u_ = (rq.random() - .5) * (8 + q * 1.4); p = C0 + dc * q + la * u_; z0 = zs(p[0], p[1]); h = max(.05, .22 + .42 * rq.random() + max(0, -z0))
        if LIEU == 'eau' or (abs(p[0]) > 2.6 or p[1] < -11 or p[1] > 14): tronc_([(p[0], p[1], z0 - .1), (p[0] + .03, p[1], z0 + h * .5), (p[0] + .05 * rq.normal(), p[1], z0 + h)], .045, .018, M_PN, 9, 6, .1)
    M_FM = m_vegetal('fm', .6, .12); FM = [feuille_morte(rq, [(.30, .20, .05), (.20, .11, .04), (.16, .13, .04)][i % 3], M_FM) for i in range(6)]; LF = []
    for i in range(n_(70)):
        x, y = rq.normal() * 5.5, 2 + rq.normal() * 6
        if LIEU == 'eau':
            if abs(x) > 1.8: LF.append((inst(FM[rq.integers(6)], (x, y, .02), (.05 * rq.normal(), .05 * rq.normal(), 6.28 * rq.random()), .18 + .20 * rq.random()), x, y))
        elif (abs(x) > 2.2 or y < -3.2) and zs(x, y) > .03: inst(FM[rq.integers(6)], (x, y, zs(x, y) + .012), (.05 * rq.normal(), .05 * rq.normal(), 6.28 * rq.random()), .16 + .16 * rq.random())
    if LIEU == 'berge':   # boulettes de vase des crabes, brindilles
        M_BO = realiste(matiere_attr('boulette', .7), 4, 26, 60, .3, .8); brume(M_BO); BO_ = []
        for k in range(4): W, F = ico(); W = W * (1 + .22 * bruit(W, 2.2, k))[:, None]; BO_.append(maille_c('boul', W, F, T1(VA2 * (.8 + .15 * k), len(W)), M_BO))
        for i in range(n_(26)):
            x0, y0 = rq.normal() * 5, 1 + rq.normal() * 6
            for j in range(26): a = 6.28 * rq.random(); d = .06 + .42 * rq.random() ** .7; x, y = x0 + d * math.cos(a), y0 + d * math.sin(a); (abs(x) > 1.9 or y < -3.4) and inst(BO_[j % 4], (x, y, zs(x, y) + .008), rq.random(3) * 6, .014 + .022 * rq.random())
        for i in range(n_(24)): x, y = rq.normal() * 5.5, 1 + rq.normal() * 6; a = 6.28 * rq.random(); l = .3 + .5 * rq.random(); (abs(x) > 2.3 or y < -3.6) and tronc_([(x, y, zs(x, y) + .015), (x + l * .5 * math.cos(a), y + l * .5 * math.sin(a), zs(x + l * .5 * math.cos(a), y + l * .5 * math.sin(a)) + .03), (x + l * math.cos(a + .2), y + l * math.sin(a + .2), zs(x + l * math.cos(a + .2), y + l * math.sin(a + .2)) + .015)], .018, .008, M_PN, 10, 6, .2)
    ciel((.13, .15, .10), (.86, .93, .95), .72 if EAU else .62); az = PC.get('az', 1.35); soleil(az, PC.get('el', .78), PC.get('sol', 5.2 if EAU else 4.4), (1, .90, .72)); lampe(tuple(C0 - dc * 7 - la * 6 + V3(0, 0, 8)), tuple(C0), 5, PC.get('app', 210), (.92, .97, 1)).visible_glossy = PLAN != 'b_dessus'; camera(PC, (7, PC.get('voile', 80))); cadre(RA, rq, PC['f'], PC.get('cad', []), .75, 4.)
    MR_ = set(m.name for m in RA); VENT = [(o, tuple(o.rotation_euler), 6.28 * rq.random(), .028 + .03 * rq.random()) for o in bpy.data.objects if o.type == 'MESH' and o.data.name in MR_][::1]
elif LIEU == 'mer':
    nuages((.46, .58, .68), (.32, .50, .72), (.08, .22, .50), .85); soleil(PC.get('az', 2.3), PC.get('el', .70), 4.2, (1, .93, .80)); lampe(tuple(C0 - dc * 7 - la * 6 + V3(0, 0, 8)), tuple(C0), 5, 160, (.85, .95, 1))
    M_IL = matiere_attr('ile', .9); brume(M_IL)
    for q, u_, R, H in ((190, -52, 46, 13), (240, 44, 60, 17), (320, -10, 50, 10)):   # îles couvertes de mangrove, à l'horizon
        p = C0 + dc * q + la * u_; W, F = sphere_q(60, 160); W = W * (1 + .22 * bruit(W * V3(1, 1, .6), 2.4, q) + .10 * bruit(W, 7, 2) + .05 * bruit(W, 19, 3))[:, None]; V = W * V3(1, 1, 1); V = np.outer(V[:, 0], la) * R + np.outer(V[:, 1], dc) * R * .5 + np.outer(V[:, 2], V3(0, 0, 1)) * H + V3(p[0], p[1], -.5); peau('ile', V, F, mx(T1((.020, .050, .018), len(V)), T1((.075, .12, .040), len(V)), .5 + .5 * bruit(W, 13, 4)), None, M_IL)
    maille('fond', np.array([(-900, -900, -4.), (900, -900, -4.), (900, 900, -4.), (-900, 900, -4.)]), [(0, 1, 2, 3)], matiere('fond', MURK, 1.)); camera(PC, (30, 520))
elif LIEU == 'plage':
    nuages((.62, .74, .82), (.40, .60, .82), (.10, .26, .58), .95); soleil(PC.get('az', -1.9), .80, 4.4, (1, .92, .78)); lampe(tuple(C0 - dc * 7 + la * 5 + V3(0, 0, 7)), tuple(C0), 5, 200, (.9, .96, 1))
    M_SA = realiste(matiere_attr('sable', .92, Specular_IOR_Level=.25), 1.1, 60, 90, .16, .7); brume(M_SA)
    def cs(V): n = len(V); g_ = np.random.default_rng(4).random(n); c = mx(T1((.42, .35, .25), n), T1((.54, .47, .36), n), .5 + .3 * bruit(V, .8, 1) + .25 * (g_ - .5)); mo = lisse(5.5, 8.0, V[:, 0] - rive(V[:, 1]) + .5 * bruit(V, .5, 3)); return mx(c, T1((.16, .13, .095), n), .85 * mo)
    sol(relief, 160, 230 if LEG else 460, cs, M_SA, 0, 2.2)
    M_BF = mat_nu(m_mele('boisflotte', (.20, .17, .14), (.42, .38, .32)), .9); grain(M_BF, 9, .8); brume(M_BF); M_PV = m_vegetal('ph', .5, .2); FO = [fronde(M_PV, rq, [(.06, .13, .03), (.10, .18, .045), (.14, .20, .05)], 34, 1., .30, .70, True) for _ in range(4)]; RA = [rameau(M_PV, rq, [(.05, .11, .03), (.09, .16, .04), (.13, .19, .05)], 14, 1., (.22, .09), (.2, .17, .12), .15, 1.) for _ in range(5)]
    def tronc_b(x, y, a, l, r): tronc_([(x, y, zs(x, y) + r * .6), (x + l * .5 * math.cos(a), y + l * .5 * math.sin(a), zs(x + l * .5 * math.cos(a), y + l * .5 * math.sin(a)) + r * .9), (x + l * math.cos(a), y + l * math.sin(a), zs(x + l * math.cos(a), y + l * math.sin(a)) + r * 1.6)], r, r * .5, M_BF, 40, 14, .16)
    tronc_b(4.6, 9.5, .5, 4.2, .20); tronc_b(-4.2, -4.6, .8, 1.3, .06); tronc_b(3.9, -3.2, 2.2, 1.0, .05)
    for i in range(n_(420)): y = 60 * (rq.random() - .3); x = 5.3 + .5 * rq.normal() + float(rive(y)); tronc_([(x, y, zs(x, y) + .012), (x + .12 * rq.normal(), y + .12 * rq.normal(), zs(x, y) + .035), (x + .26 * rq.normal(), y + .26 * rq.normal(), zs(x, y) + .012)], .012, .006, M_BF, 6, 5, .2)   # laisse de mer
    W, F = ico(); CQ = [maille_c('coq', W * V3(1, .75, .35) * (1 + .1 * bruit(W, 3, k))[:, None], F, T1([(.62, .56, .48), (.46, .36, .28), (.7, .66, .6)][k], len(W)), M_SA) for k in range(3)]
    for i in range(n_(260)): x, y = -4 + 10 * rq.random(), 1 + 7 * rq.normal(); (abs(x) > 1.7) and inst(CQ[i % 3], (x, y, zs(x, y) + .004), (0, 0, 6 * rq.random()), .018 + .05 * rq.random() ** 2)
    for x, y, H in [(-3.5 - 7 * rq.random() + float(rive(y)), y, 13 + 6 * rq.random()) for y in (30, 36, 41, 45, 49, 52, 56, 60, 63, 67, 71, 76)]:   # cocotiers au loin
        z0 = zs(x, y); lx = 2.5 + 2 * rq.random(); tronc_([(x, y, z0 - .3), (x + lx * .25, y, z0 + H * .4), (x + lx, y - 1, z0 + H)], .34, .20, M_BF, 40, 12, .06); [inst(FO[rq.integers(4)], (x + lx, y - 1, z0 + H), (.75 - 1.1 * rq.random(), 0, 6.28 * (j + rq.random() * .6) / 16), 5.6 * (.8 + .4 * rq.random())) for j in range(16)]
    for i in range(n_(130)): y = 36 + 60 * rq.random(); x = -5 - 9 * rq.random() + float(rive(y)); buisson(x, y, zs(x, y), 2.4, 2.2, RA, rq, 34, 1.7)
    camera(PC, (10, 420)); cadre(RA, rq, PC['f'], PC.get('cad', []), .75, 4.)
else:   # sous la mer
    ciel((.006, .060, .070), (.10, .62, .62), .80); SO_ = soleil_eau(5.2, (.80, 1, .90), (.35, .25, 0), 1.15, .35, 2.4); lampe((-7, -7, 2.0), (0, 1, 7.4), 6, 620, (.25, .85, .85)); camera(PC, (3.5, 44)); neige(n_(420), (22, 26, 9), (-13, -9, .5), .006, .022, (.35, .62, .58), rq)
co = sc.camera; AVANT = set(o.name for o in bpy.data.objects); B_ = Croco(); PLEIN = PC.get('plein', PLAN not in ('b_gueule', 'b_dents', 'b_machoire', 'b_ferme')); GT = None
# ---------------------------------------------------------------- jeu : une fonction par plan
if PLAN == 'b_claque':
    r = np.random.default_rng(3); A_, P0, V0, R0 = [], [], [], []
    def jet(n, t0, dt, f, vf, r0, r1):
        for _ in range(n): A_.append(t0 + dt * r.random()); p = f(); P0.append(p); V0.append(vf(p)); R0.append(r0 + (r1 - r0) * r.random() ** 3)
    bord = lambda y0, y1, k=1.: (lambda c, y: V3(c * LG(y) * k, y, 0))(r.choice((-1, 1)), y0 + (y1 - y0) * r.random())
    jet(1700, .62, .30, lambda: bord(-2.2, .2, 1.1) + V3(0, -.3, .02), lambda p: V3(np.sign(p[0]) * (1.0 + 2.6 * r.random()), -.8 + 2.0 * r.normal(), 2.6 + 4.6 * r.random()), .0035, .024)
    jet(1500, .72, .75, lambda: bord(-2.1, -.3) + V3(0, -.55, .30 + .75 * r.random()), lambda p: V3(.5 * r.normal(), .5 * r.normal(), .4 * r.random()), .003, .016)
    jet(1300, 1.02, .03, lambda: bord(-2.05, -.5) + V3(0, -.60, 1.02), lambda p: V3(np.sign(p[0]) * (1.8 + 4.2 * r.random()), -1.2 + 2.4 * r.normal(), .6 + 3.4 * r.random()), .003, .014)
    jet(3200, 1.46, .16, lambda: bord(-2.2, 1.6, 1.25) + V3(0, -.4, .02), lambda p: V3(np.sign(p[0]) * (1.0 + 4.0 * r.random()), 1.2 * r.normal(), 2.2 + 5.4 * r.random() ** 1.5), .0035, .026)
    GT = Gouttes(A_, P0, V0, R0)
if PLAN == 'b_plonge':
    r = np.random.default_rng(6); BU = [(1.9 + 1.9 * r.random(), .45 * r.normal(), -1.3 + .9 * r.normal(), .007 + .016 * r.random() ** 2, .35 + 1.0 * r.random()) for _ in range(230)]; W_, F_ = ico(); W_ = W_[:, :] * V3(1, 1, .8); mb = m_gelee('bulle', (.5, .55, .45), (.85, .9, .8), .10, .8, 2.0, .15); OB = maille_np('bulles', np.zeros((len(BU) * len(W_), 3)) - V3(0, 0, 40), np.concatenate([F_ + i * len(W_) for i in range(len(BU))]), mb, None)
    def bulles(t):
        V = []
        for a, x, y, r_, d in BU: k = E(t, (a, 0), (a + .12, 1), (a + d, 1), (a + d + .05, 0)); V.append(W_ * r_ * max(k, .001) + V3(x * (1 + .2 * (t - a)), y, float(np.interp(0, [0], [-.002])) if k > 0 else -40))
        maj(OB, np.concatenate(V))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
if PLEIN:   # toute l'image est vivante : la caméra peut bouger
    CO_ = maille('cadre_plein', np.zeros((4, 3)), [], M_EC if LIEU in ('eau', 'berge') else M_PE); ACTEURS += [CO_, EA] if MODE != 'animal_seul' else [CO_]
def cam(p, c, fl=None):
    if not PLEIN: return
    co.location = p; co.rotation_euler = (Vector(tuple(c)) - Vector(tuple(p))).to_track_quat('-Z', 'Y').to_euler(); f_ = Vector(tuple(fl if fl is not None else PC['fl'])); co.data.dof.focus_distance = (f_ - Vector(tuple(p))).length
def coins():
    if not PLEIN: return
    bpy.context.view_layer.update(); w = 18 / PC['f'] * 1.02; maj(CO_, np.array([tuple(co.matrix_world @ Vector((x * w * .9, y * w * .9 * 9 / 16, -.9))) for x in (-1, 1) for y in (-1, 1)]))
def vent(t):
    if not PLEIN: return
    raf = .6 + .4 * math.sin(.5 * t + 1)
    for o, (a, b, c), f, k in VENT: o.rotation_euler = (a + k * raf * math.sin(1.7 * t + f), b + k * raf * math.sin(2.3 * t + 2 * f), c)
def pose(t):
    if MODE == 'decor': cam(PC['p'], PC['c'])
    globals()['_' + PLAN](t); coins(); vent(t)
    if GT: GT.pose(t)
    if LIEU == 'eau': [setattr(o, 'location', (x, y, float(houle(np.array([[x]]), np.array([[y]]), t)[0, 0]) + .012)) for o, x, y in LF]
P0, CC, FL = V3(*PC['p']), V3(*PC['c']), V3(*PC['fl'])
def nage(t, y, v, z=-.27, ond=.8, fr=.55, ec=0., vs=None, **k):   # il nage vers -Y, corps presque immergé
    B_.pose(t, (0, y, z + NIV + .012 * math.sin(1.9 * t)), k.pop('q', qz(0)), ond=ond, fr=fr, **k); vs = v * .32 if vs is None else vs; eau(t, (0, y + 1), sillage(t, 0, y, vs), ecume_nage(t, 0, y, ec, fr, .25 * ond) if ec else None)
def _b_dessus(t): y = 1.6 - 2.1 * t; nage(t, y, 2.1, -.25, 1., .62, .62, vs=1.1, tete=(0, .05 * math.sin(1.5 * t))); d = V3(0, y - 1.0, 0); cam(P0 + d + V3(-.5 * t, 0, 0), CC + d, FL + d)
def _b_tronc(t): y = .5 - .16 * t; nage(t, y, .1, -.30, .06, .2, 0, .10, ferme=1., courbe=.10); d = V3(-.05 * t, .22 * t, 0); cam(P0 + d, CC + d)
def _b_oeil(t): f = E(t, (.95, 1), (1.25, 0), (3.0, 0), (3.10, 1), (3.22, 0)); nage(t, -.02 * t, .1, -.29, .05, .2, 0, .12, ferme=f, tete=(-.01, .015 * math.sin(.9 * t))); cam(P0 + V3(.10 * t, -.12 * t, -.02 * t), CC)
def _b_claque(t):
    z = E(t, (.50, -.29), (.98, .50), (1.10, .52), (1.62, -.42), (2.2, -.27)); p = E(t, (.48, 0), (.95, .52), (1.12, .50), (1.60, .04), (1.9, -.03), (2.3, 0)); g_ = E(t, (.50, 0), (.88, 1.02), (.96, 1.02)) if t < .96 else E(t, (.96, 1.02), (1.045, 0)); y = E(t, (.5, .35), (1.05, -.45), (1.7, -.35), (3, -.3)); tr = .018 * math.sin(60 * t) * E(t, (1.04, 0), (1.06, 1), (1.3, 0))
    B_.pose(t, (0, y, z + tr), qx(-p), g_, ond=.25, fr=.8, tete=(-.10 * g_, 0), muscle=E(t, (.9, 0), (1.05, 1), (1.6, 1), (2.2, 0)))
    def ex(X, Y):
        r = np.hypot(X, (Y - y + .6) * .8); h = 0
        for t0, a in ((.62, .10), (1.52, .17)):
            if t > t0: d = t - t0; h = h + a * np.sin(4.4 * (r - 2.7 * d)) * np.exp(-((r - 2.7 * d) / (.5 + .25 * d)) ** 2) * math.exp(-d * .75) * np.minimum(1, d * 6)
        return h + .05 * np.sin(6.5 * X + 9 * t) * np.sin(5.3 * Y - 8 * t) * np.exp(-(r / 1.9) ** 2) * E(t, (.6, 0), (1.0, .8), (1.6, 1), (3.6, .1))
    def mo(X, Y): r = np.hypot(X, (Y - y + .4) * .62); return E(t, (.6, 0), (1.0, .40), (1.45, .38), (1.65, .66), (4.2, .30)) * np.exp(-(r / (1.0 + .32 * max(0, t - .6))) ** 4)
    eau(t, (0, 0), ex, mo); k = .035 * E(t, (1.5, 0), (1.56, 1), (2.1, 0)); cam(P0 + V3(k * math.sin(40 * t), 0, k * math.cos(47 * t)) + V3(.10 * t, .10 * t, 0), CC + V3(0, 0, -.35 + .35 * E(t, (.5, 0), (.95, 1), (1.5, 1), (2.3, 0))), (-.3, y - .9, .5))
def _b_face(t): y = 1.7 - 1.0 * t; nage(t, y, 1.0, -.27, .55, .45, .12, .55, tete=(0, .03 * math.sin(1.4 * t)), ferme=E(t, (2.0, 0), (2.09, 1), (2.2, 0))); cam(P0 + V3(0, -.15 * t, -.03 * t), CC + V3(0, y * .6, 0), (0, y - 1.0, .2))
def _b_nage(t): y = 1.4 - 1.9 * t; nage(t, y, 1.9, -.25, 1., .60, .30, tete=(0, .04 * math.sin(1.5 * t))); d = V3(0, y - .6 + .22 * t, 0); cam(P0 + d + V3(.18 * t, 0, 0), CC + d, FL + d)
def _b_plonge(t):
    k = E(t, (.7, 0), (3.6, 1)); z = -.27 - 1.05 * k; y = .1 + .30 * k; B_.pose(t, (0, y, z), qx(.10 * math.sin(math.pi * k)), ond=.12, fr=.3, tete=(.05 * k, 0), ferme=E(t, (.9, 0), (1.2, .55), (2, 1)))
    def ex(X, Y): r = np.hypot(X * 1.1, (Y - y + .7) * .62); s_ = E(t, (.7, 0), (1.5, 1), (2.6, .9), (4.2, .25)); return s_ * (.030 * np.sin(6.2 * r - 8.5 * t) * np.exp(-((r - .4 - .9 * max(0, t - .8)) / 1.1) ** 2) - .06 * np.exp(-(r / .55) ** 2) * E(t, (1.5, 0), (2.0, 1), (2.6, 0)))
    eau(t, (0, 0), ex, lambda X, Y: .52 * E(t, (1.2, 0), (2.0, 1), (4.2, .5)) * np.exp(-(np.hypot(X, (Y - y + .8) * .5) / .62) ** 4)); bulles(t); cam(P0 + V3(.10 * t, .10 * t, .02 * t), CC)
def _b_mer(t):
    y = 1.5 - 1.7 * t; h = lambda a: float(houle(np.array([[0.]]), np.array([[y + a]]), t)[0, 0]); GO[:] = (0, y + 1); a, b = (h(-1.2) + h(0)) / 2, (h(2.5) + h(4.)) / 2; q = max(-.09, min(.09, math.atan2(a - b, 3.9))); nage(t, y, 1.7, -.22 + .85 * (a + b) / 2, 1., .58, .55, tete=(-.05, .04 * math.sin(1.5 * t)), q=qx(-q * .8)); d = V3(0, y - .8 + .2 * t, .10 * math.sin(1.3 * t)); cam(P0 + d, CC + d - V3(0, 0, .06 * math.sin(1.3 * t)), FL + d)
def _b_sous(t): y = 3.2 - 1.9 * t; B_.pose(t, (0, y, NIV - 1.35 + .05 * math.sin(1.2 * t)), qx(-.03), ond=1.15, fr=.62, tete=(-.03, .05 * math.sin(1.6 * t))); eau(t, (0, 0)); d = V3(0, (y - 1.2) * .55, 0); cam(P0 + d, CC + d, FL + V3(0, y - 1, 0))
def marche(t, y0, sol_, v=1.176, **k): y = y0 - v * t; z = (sol_(0, y) + sol_(0, y + 3) + sol_(0, y + 5)) / 3; w = 2 * math.pi * t / 1.7; B_.pose(t, (0, y, z + .93 + .020 * math.sin(2 * w)), qy(.022 * math.sin(w)), k.pop('gueule', 0), ond=.20, allure='marche', phase=t / 1.7, sol_=sol_, tete=(.02 + .02 * math.sin(2 * w + 1), .05 * math.sin(w)), **k); return y
def _b_plage(t): y = marche(t, 2.2, zs, gueule=.10); eau(t, (0, 0)); d = V3(0, (y - .6) * .62, 0); cam(P0 + d, CC + d, V3(-.5, y - .6, .9))
def _b_marche(t): y = marche(t, 2.4, zs, gueule=.06); eau(t, (0, 0)); d = V3(0, (y - .6) * .70, 0); cam(P0 + d, CC + d, V3(-.6, y - .3, .9))
def repos_(t, gueule=0., tete=(0, 0), courbe=.32, ferme=0., nuque=0., muscle=0., haut=0.): r_ = math.sin(2 * math.pi * t / 3.2); B_.pose(t, (0, 0, zs(0, .8) + .37 + haut), qz(0), gueule, allure='repos', courbe=courbe, sol_=zs, tete=(tete[0] + .006 * r_, tete[1]), ferme=ferme, souffle=.030 * r_, nuque=nuque, muscle=muscle)
def _b_large(t): repos_(t, E(t, (1.0, .06), (3.0, .55)), (-.05 - .06 * E(t, (1.0, 0), (3.0, 1)), 0), ferme=E(t, (.5, 0), (.6, 1), (.75, 0))); eau(t); cam(P0 + V3(0, -.16 * t, 0), CC + V3(0, -.10 * t, 0))
def _b_gueule(t): repos_(t, .78 + .05 * math.sin(.9 * t), (-.06, -.18), nuque=-.10)
def _b_dents(t): repos_(t, .30 + .16 * E(t, (.6, 0), (3.0, 1)), (-.05, 0))
def _b_ferme(t): k = E(t, (1.0, 0), (1.5, 1), (2.0, 1), (2.15, 0)) + .7 * E(t, (2.5, 0), (2.9, 1), (3.1, 1), (3.25, 0)); repos_(t, .055 * k, (-.02 - .02 * k + .006 * k * math.sin(21 * t), .08), nuque=.10, muscle=.25 * k, ferme=E(t, (3.3, 0), (3.4, 1), (3.55, 0)), courbe=-.3)
def _b_machoire(t):
    g_ = E(t, (.5, .04), (2.7, .92), (3.02, .95)) if t < 3.02 else E(t, (3.02, .95), (3.105, 0)); tr = .010 * math.sin(70 * t) * E(t, (3.09, 0), (3.11, 1), (3.4, 0)); repos_(t, g_, (-.03 - .06 * g_ + tr, 0), muscle=E(t, (2.98, 0), (3.10, 1), (3.7, 1), (4.2, .2)), ferme=E(t, (3.06, 0), (3.12, .8), (3.5, .8), (3.7, 0)))
rendu(pose, ACTEURS)
