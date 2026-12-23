# Sabine la cécilie de Taita (Boulengerula taitana), chambre sous la terre, Kenya : python sabine.py sortie/ plan mode images   (1 unité = 3 cm)
from gaine import *
studio.BR = (.018, .010, .006)
PLANS = dict(
 pose=dict(cl='moyen', p=(-4.6, -7.4, 3.7), c=(0, -.05, .30), f=82, d=.060, fl=(-.2, -1.1, .3), s=3),
 gros=dict(cl='gros', p=(-2.6, -6.2, 1.70), c=(-.16, -1.00, .50), f=112, d=.055, fl=(-.2, -1.35, .55), s=4),
 repas=dict(cl='gros', p=(-3.0, -5.8, 2.9), c=(.05, -.30, .34), f=88, d=.055, fl=(0, -.7, .3), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; REPAS = PLAN == 'repas'
GR, GF, RO, CL = (A3(.36, .285, .275), A3(.25, .185, .185), A3(.50, .33, .30), A3(.60, .50, .45)) if REPAS else (A3(.205, .150, .160), A3(.115, .080, .092), A3(.42, .255, .235), A3(.50, .385, .35)); BA, BB_ = A3(.62, .355, .325), A3(.50, .245, .225)
M_CE = realiste(matiere_attr('peau_c', .26, Subsurface_Weight=.25, Subsurface_Radius=(.06, .03, .02), Coat_Weight=.55, Coat_Roughness=.14), 6, 40, 150, .18, .28, rug=.24); M_BE = realiste(matiere_attr('peau_be', .26, Subsurface_Weight=.55, Subsurface_Radius=(.07, .03, .02), Coat_Weight=.55, Coat_Roughness=.12), 6, 40, 150, .15, .25, rug=.24)
def dense(P, n): C = bezier(P, n * 5); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = np.linspace(0, d[-1], n); return np.stack([np.interp(q, d, C[:, k]) for k in range(3)], 1), d[-1]
class Cecilie:
    """long corps annelé et luisant, tête en ogive, bouche en dessous, pas d'yeux visibles, petit tentacule ; tête au début du chemin"""
    def __init__(s, r0, nan, bebe=False, n=900, m=36):
        s.r0, s.n, s.m, s.b = r0, n, m, bebe; s.o = None; s.nan = nan; s.T = None
    def pose(s, P, t=0., gonfle=0.):
        n, m = s.n, s.m; C, L = dense(P, n); u = np.linspace(0, 1, n); d = u * L; r0 = s.r0; R = r0 * np.interp(d / r0, [0, .15, .5, 1.1, 2.2, 5], [0, .36, .62, .80, .88, .97]) * np.interp(d, [L * .5, L * .93, L - r0 * .6, L - r0 * .12, L], [1.03, .92, .72, .40, .0]) * (1 + .035 * np.sin(d / r0 * 1.1 - 2.6 * t) + gonfle); an = d / L * s.nan; f = np.mod(an, 1); cp = lisse(2.3, 3.2, d / r0) * lisse(L - r0 * .4, L - r0, d); sil = np.exp(-((f - .5) / .10) ** 2) * cp; R = R * (1 + (.055 * np.sin(np.pi * f) ** .5 - .040) * cp - .055 * sil); a = np.linspace(0, 2 * np.pi, m, endpoint=False); sec = 1 - .10 * np.abs(np.cos(a)); RR = R[:, None] * sec[None]
        q = d / r0; bo = np.exp(-((np.cos(a)[None] + .40 + .10 * np.clip(q, 0, 2)[:, None]) / .07) ** 2) * (lisse(.30, .42, q) * lisse(1.75, 1.5, q))[:, None]; RR = RR - r0 * .075 * bo; V, _ = gaine(C, RR, m); s.C = C
        if s.o is None:
            re = np.c_[np.repeat(d, m), np.tile(np.cos(a) * r0, n), np.tile(np.sin(a) * r0, n)]; h = np.tile(np.cos(a), n)
            if s.b: c = LI(re, BA, BB_, .5 + .6 * bruit(re, 7, 1) + .2 * h)
            else: c = LI(re, GR, GF, .35 + .5 * h + .5 * bruit(re, 5, 1)); c = mx(c, T1(RO, len(V)), .85 * lisse(-.15, -.75, h)); c = mx(c, T1(RO, len(V)), .60 * np.repeat(lisse(1.6, .3, q), m))
            c = mx(c, T1(CL if not s.b else BA * 1.15, len(V)), .60 * np.repeat(sil, m)); c = mx(c, T1(GF * .5 if not s.b else BB_ * .5, len(V)), .75 * bo.ravel()); s.o = peau('cecilie', V, anneaux(n, m), c, None, M_BE if s.b else M_CE); at = s.o.data.attributes['repos']; W, FF = sphere_q(10, 12); s.W = W; s.T = peau('tentacule', np.r_[W, W, W, W] + np.repeat(np.eye(4)[:, :3], len(W), 0), np.concatenate([FF + i * len(W) for i in range(4)]), np.repeat(np.array([tuple(CL * 1.1)] * 2 + [(.03, .015, .012)] * 2), len(W), 0), None, M_CE)
        else: maj(s.o, V)
        i = int(np.searchsorted(q, 1.0)); j = int(np.searchsorted(q, .36)); T, A, B = repere(C); X = [C[i] + (A[i] * -.05 + B[i] * c_ * .985) * R[i] + s.W * r0 * A3(.085, .085, .085) for c_ in (-1, 1)] + [C[j] + (A[j] * .30 + B[j] * c_ * .93) * R[j] + s.W * r0 * .045 for c_ in (-1, 1)]; maj(s.T, np.concatenate(X)); return C, A, B, R
def chemin(t):   # maman enroulée, tête posée sur ses anneaux, vers la caméra
    q = np.linspace(0, 1, 34); th = -2.05 + 2 * np.pi * 1.62 * q; r = 1.20 - .10 * q - .20 * (1 - q) * 0 + .13 * np.sin(2 * th + 1) * .5; r = np.where(q < .35, r - .02, r); z = .185 + .30 * lisse(.42, .16, q); b = .012 * math.sin(1.4 * t); P = [V3(r_ * math.cos(a), r_ * math.sin(a) * .92, z_ + b * (z_ > .3)) for r_, a, z_ in zip(r, th, z)]; k = P[0]; s_ = .10 * math.sin(.9 * t); return [k + V3(-.10 + .30 * s_, -.62 - 0 * t, .10 + .05 * math.sin(1.2 * t)), k + V3(-.16 + .2 * s_, -.36, .13), k + V3(-.13 + .08 * s_, -.12, .08)] + [k + V3(-.02, .10, .02)] + P[2:]
def petit(i, t, g):   # chaque bébé : un petit serpentin rose qui remue
    a = 6.283 * i / NB_ + .3 * g[0]; c = V3(.34 * math.cos(a), .32 * math.sin(a), .10 + .10 * (i % 3)); K = []
    for k in range(9): u = k / 8; b = a + 1.2 + 3.6 * u * (1 if i % 2 else -1); r = .16 + .34 * (1 - u) ** .8 * (.8 + .4 * g[1]); K.append(c * (1 - .3 * u) + V3(r * math.cos(b) + .03 * math.sin(2.2 * t + 3 * u + i), r * math.sin(b) + .03 * math.cos(1.9 * t + 4 * u + i), .02 + .05 * math.sin(5 * u + i) + .10 * g[2] * (1 - u)))
    if REPAS:   # tête collée au flanc de la mère, petits mouvements de râpe
        d = V3(math.cos(a), math.sin(a) * .92, 0); e = .035 * max(0, math.sin(9 * t + 2 * i)); f = d * (.985 - e); K[0] = f + V3(0, 0, .30 + .06 * (i % 2)); K[1] = d * .80 + V3(.05 * math.sin(i), .05 * math.cos(i), .36); K[2] = d * .60 + V3(.10 * math.sin(3 * i), .1 * math.cos(3 * i), .24)
    return K
NB_ = 7 if REPAS else 6
# ---------------------------------------------------------------- chambre creusée dans la terre : parois, racines, cailloux, poussière
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); M_TE = realiste(matiere_attr('terre', .92), 1.8, 11, 34, .45, 1.6); brume(M_TE); gr = np.random.default_rng(3)
def relief(x, y): q = (np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1]; w = (np.asarray(x) - C0[0]) * la[0] + (np.asarray(y) - C0[1]) * la[1]; B = W2(x, y); return -.03 + (.16 * bruit(B, 1.3, 3) + .06 * bruit(B, 4, 5)).reshape(np.shape(x)) * lisse(1.3, 2.2, np.hypot(x, y)) + .018 * bruit(B, 6, 2).reshape(np.shape(x)) + 4.6 * lisse(1.9, 4.6, q + .4 * bruit(B, .8, 8).reshape(np.shape(x))) + 2.6 * lisse(2.4, 5, np.abs(w))
zs = lambda x, y: float(relief(x, y)); sol(relief, 15, 420, lambda V: LI(V, (.060, .030, .016), (.170, .088, .046), .45 * (.5 + .5 * bruit(V, 2.2, 1)) + .55 * gr.random(len(V))), M_TE, 0., 1.35); M_MO = realiste(matiere_attr('motte', .92), 3, 14, 40, .4, 1.4); brume(M_MO); W, FF = sphere_q(12, 14); n = 3600; a = 6.283 * rq.random(n); d = 1.42 + 5 * rq.random(n) ** 1.5; x, y = d * np.cos(a), d * np.sin(a); k = .014 + .10 * rq.random(n) ** 3.5; S = np.stack([W * (1 + .30 * bruit(W, 2.1, i % 40) + .12 * bruit(W, 6, i % 40))[:, None] * k_ * rq.uniform(.7, 1.2, 3) for i, k_ in enumerate(k)]) + np.stack([x, y, relief(x, y) + k * .4], 1)[:, None]; P_ = np.array([(.10, .052, .028), (.17, .092, .050), (.065, .034, .020), (.24, .17, .12)]); peau('mottes', S.reshape(-1, 3), np.concatenate([FF + i * len(W) for i in range(n)]), np.repeat(P_[rq.choice(4, n, p=[.4, .3, .22, .08])], len(W), 0), None, M_MO)
M_RA = realiste(matiere_attr('racine', .7), 3, 18, 60, .35, .9); brume(M_RA); L_ = []
for i in range(80):   # racines pâles qui traversent la chambre
    q = 1.7 + 2.4 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * 7; z = zs(p[0], p[1]) + .3 + 1.6 * rq.random(); r = .012 + .05 * rq.random() ** 2.5; K = [V3(p[0], p[1], z)]; v = V3(rq.normal() * .5, rq.normal() * .3, -.6) - dc * .3
    for _ in range(4): v = v + rq.normal(size=3) * .45 * A3(1, .6, .8); K.append(K[-1] + v * .42)
    L_.append(([tuple(k) for k in K], ([0, 1], [r, r * .4]), (1, 1)))
RT = Tuyaux(None, M_RA, 40, 9); RT.pose(L_, lambda V, u, k: LI(V, (.30, .19, .11), (.46, .33, .21), .5 + .5 * bruit(V, 3, 1)))
ciel((.006, .004, .003), (.030, .018, .012), .8); lampe((-3.8, -3.4, 4.6), (0, 0, .3), 1.1, 260, (1, .88, .72)); lampe((2.8, 2.2, 3.4), (0, 0, .3), .7, 130, (1, .74, .50)); lampe((-1.5, -5.5, 1.6), (0, -.6, .3), 1.6, 50, (1, .92, .84)); camera(PC, (4, 16))
AVANT = set(o.name for o in bpy.data.objects); S_ = Cecilie(.182, 132); GB = np.random.default_rng(5).random((9, 4)); PE = [Cecilie(.066, 74, True, 260, 20) for _ in range(NB_)]
if REPAS:   # lambeaux de peau pâle, déjà raclés
    M_LB = m_vegetal('lambeau', .4, .5, False); LB = []; gl = np.random.default_rng(8)
    for i in range(46): m_ = 9; U, W_ = np.meshgrid(np.linspace(-1, 1, m_), np.linspace(0, 1, m_), indexing='ij'); l, w = .05 + .07 * gl.random(), .03 + .04 * gl.random(); X = np.stack([U * w * (1 - .4 * W_ + .2 * np.sin(9 * W_ + i)), W_ * l, .5 * l * W_ ** 2 * (1 + gl.random()) + .012 * np.sin(5 * U + i)], -1).reshape(-1, 3); LB.append((peau('lambeau', X, grille(m_, m_), T1(A3(.74, .60, .54) * (.85 + .3 * gl.random()), 81), None, M_LB), gl.random(4)))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    C, A, B, R = S_.pose(chemin(t), t); [p.pose(petit(i, t, GB[i]), t + i) for i, p in enumerate(PE)]
    if REPAS:
        for i, (o, g) in enumerate(LB): k = int(200 + 650 * g[0]); w = .5 + 1.1 * g[1]; e = 1 if (C[k] + B[k])[0] ** 2 + (C[k] + B[k])[1] ** 2 < (C[k] - B[k])[0] ** 2 + (C[k] - B[k])[1] ** 2 else -1; nn = A[k] * math.cos(w) + B[k] * e * math.sin(w); o.location = tuple(C[k] + nn * R[k] * .985); z = Vector(nn); y = Vector(T1(1, 1)[0] * 0 + (A[k] * -math.sin(w) + B[k] * e * math.cos(w)) * (1 if g[2] > .5 else -1)); x = y.cross(z); o.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
rendu(pose, ACTEURS)
