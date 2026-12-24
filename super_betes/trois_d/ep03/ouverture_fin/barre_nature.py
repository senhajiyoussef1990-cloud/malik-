# Ouverture de l'épisode 3 : la barre d'un champion (240 kg) retombe dans l'herbe ; aucun humain à l'image (1 unité = 10 cm)
import sys, studio
studio.BR = (.40, .47, .30)
from arthro import *
P = dict; PLANS = dict(h_tombe=P(cl='large', p=(-15.5, -19.5, 2.6), c=(.3, -5.6, 2.35), f=50, d=.030, fl=(-1.6, -8.8, 2.2)))
PC = PLANS[PLAN]; ETAT['cl'] = 'large'; rq = np.random.default_rng(5); R = 2.25; TAU = 2 * math.pi
def tour(nom, prof, mat, parent, m=128):   # solide de révolution autour de Y ; prof = [(y, rayon)…], arêtes adoucies
    p = [np.array(q, float) for q in prof]; Q = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]): e = .035; u, v = (a - b) / (np.linalg.norm(a - b) + 1e-9), (c - b) / (np.linalg.norm(c - b) + 1e-9); k = min(e, .4 * np.linalg.norm(a - b)), min(e, .4 * np.linalg.norm(c - b)); Q += [b + u * k[0], b + (u * k[0] + v * k[1]) * .29, b + v * k[1]]
    Q.append(p[-1]); Q = np.array(Q); a = np.linspace(0, TAU, m, endpoint=False); V = np.stack([Q[:, 1:] * np.cos(a), np.repeat(Q[:, :1], m, 1), Q[:, 1:] * np.sin(a)], -1).reshape(-1, 3); F = [tuple(int(z) for z in f[::-1]) for f in f_tuyau(len(Q), m)]; return maille(nom, V, F, mat, parent)
CA = lambda n, c, r: (lambda m: (grain(m, 14, .25), m)[1])(matiere(n, c, r, Specular_IOR_Level=.4)); M_R, M_G, M_N = CA('rouge', (.42, .018, .016), .50), CA('vert', (.02, .19, .06), .50), CA('noirc', (.018, .018, .020), .55); M_AC = matiere('acier', (.62, .62, .64), .24, Metallic=1.); M_AM = matiere('acier_m', (.42, .42, .44), .42, Metallic=1.); M_BL = matiere('blanc', (.80, .79, .74), .55)
B_ = vide('barre'); n = 90; yb = np.linspace(-6.55, 6.55, n); G = {}
def tige(fl): return tuyau([(0, y, fl * (1 - (y / 6.55) ** 2)) for y in np.linspace(-6.55, 6.55, 9)], ([0, 1], [.14, .14]), n, 20)
G['t'] = maille('tige', tige(0), f_tuyau(n, 20), M_AM, B_)
for s in (-1, 1):
    Y = lambda y: s * y; o_ = lambda pr: [(s * a, b) for a, b in (pr if s < 0 else pr)]
    tour('manchon', o_([(6.45, .001), (6.45, .36), (6.78, .36), (6.78, .25), (11.0, .25), (11.0, .001)]), M_AC, B_, 48); y = 6.80
    for k, (e, r, m) in enumerate([(.64, R, M_R)] * 4 + [(.36, 1.60, M_G)]):
        q = r * .82; tour('disque', o_([(y, .26), (y, .55), (y + .07, .60), (y + .07, q), (y, q + .10), (y, r - .05), (y + .05, r), (y + e - .05, r), (y + e, r - .05), (y + e, q + .10), (y + e - .07, q), (y + e - .07, .60), (y + e, .55), (y + e, .26)]), m, B_); tour('moyeu', o_([(y - .004, .255), (y - .004, .50), (y + e + .008, .50), (y + e + .008, .255)]), M_AC, B_, 64); y += e + .012
    tour('collier', o_([(y, .25), (y, .52), (y + .34, .52), (y + .34, .25)]), M_AM, B_, 48)
    if s < 0:
        import bpy
        for a, tx in ((math.pi / 2, '10 KG'), (-math.pi / 2, '10 KG')):
            f = bpy.data.curves.new('txt', 'FONT'); f.body = tx; f.size = .52; f.align_x = 'CENTER'; f.align_y = 'CENTER'; f.extrude = .006; f.materials.append(M_BL); t_ = bpy.data.objects.new('txt', f); col.objects.link(t_); t_.parent = B_; d = .93; t_.location = (d * math.cos(a), -(y - .012 - .07 + .012), d * math.sin(a)); t_.rotation_euler = (math.pi / 2, 0 if a > 0 else math.pi, 0)
# ---------------------------------------------------------------- prairie
fz = lambda x, y: .10 * np.sin(np.asarray(x) * .31 + 1) * np.cos(np.asarray(y) * .27) + .05 * np.sin(np.asarray(x) * .9 + np.asarray(y) * .7)
M_TE = matiere_attr('terre_h', .95, Specular_IOR_Level=.2); brume(M_TE); M_VG = m_vegetal('vg', .45, .38); TA = [(.055, .140, .020), (.090, .190, .032), (.150, .225, .050), (.24, .22, .10)]
sol(fz, 90, 160, lambda V: T1((.050, .062, .022), len(V)) * (.7 + .5 * bruit(V, .8, 1))[:, None], M_TE, 3.)
C0 = V3(*PC['c']); dc = C0 - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0)
N1 = int(90000 * max(.3, DENS)); q = -13 + 75 * rq.random(N1) ** 1.6; w = (rq.random(N1) - .5) * (16 + 1.0 * (q + 13)); X, Y_ = C0[0] + dc[0] * q + la[0] * w, C0[1] + dc[1] * q + la[1] * w; L = (.42 + .50 * rq.random(N1) ** 1.5) * (1 + .35 * np.sin(X * .5) * np.cos(Y_ * .43)); pr = (np.abs(np.abs(Y_) - 8.3) < 1.9) & (np.abs(X) < 1.3); L = np.where(pr, L * .45, L); herbes(X, Y_, fz(X, Y_) - .03, L, TA[:3] + TA[:2] + [TA[3]], M_VG, rq, .022, .55)
MF = [matiere(f'fl{i}', c, .5, Subsurface_Weight=.3) for i, c in enumerate(((.85, .62, .03), (.80, .80, .78)))]
for i in range(150):
    q_ = -8 + 45 * rq.random(); p = C0 + dc * q_ + la * (rq.random() - .5) * (14 + q_)
    if abs(p[0]) < 3 and abs(p[1]) < 12: continue
    H_ = .7 + .7 * rq.random(); j2 = i % 2; herbes(np.array([p[0]]), np.array([p[1]]), np.array([0.]), np.array([H_ * 1.1]), TA[:2], M_VG, rq, .02, .04, 'tige'); bosse('coeur', (.055, .055, .035), MF[0], None, (p[0], p[1], H_ + .02))
    if j2: [bosse('petale', (.085, .024, .008), MF[1], None, (p[0] + .10 * math.cos(a), p[1] + .10 * math.sin(a), H_), (0, -.2, a)) for a in np.linspace(0, TAU, 11, endpoint=False)]
M_AR = matiere_attr('haie', .7); brume(M_AR); MR = [rameau(M_VG, rq, TA[:3], 15, 1., (.26, .10)) for _ in range(5)]
for i in range(9): p = C0 + dc * (62 + 14 * rq.random()) + la * (-38 + 9.5 * i + 3 * rq.normal()); buisson(p[0], p[1], -.5, 6 + 3 * rq.random(), 8 + 5 * rq.random(), MR, rq, 170, 3.4)
ciel((.13, .16, .09), (.80, .90, 1.), .85); lampe(tuple(C0 + dc * 26 + la * 20 + V3(0, 0, 20)), tuple(C0), 5, 26000, (1, .86, .60)); lampe(tuple(C0 - dc * 15 - la * 14 + V3(0, 0, 14)), tuple(C0), 9, 7500, (1, .97, .92)); camera(PC, (24, 150))
# ---------------------------------------------------------------- la barre tombe, rebondit, vibre ; un peu de terre saute
AVANT = set(o.name for o in bpy.data.objects) - {o.name for o in bpy.data.objects if o.parent == B_}; M_MO = matiere('motte', (.09, .058, .030), .9); r9 = np.random.default_rng(3); MT = []
for i in range(70): o = bosse('motte', (.04 + .06 * r9.random() ** 2,) * 3, M_MO, None, (0, 0, -9)); s = -1 if i % 3 else 1; MT.append((o, V3((-1 if r9.random() < .5 else 1) * (.5 + .5 * r9.random()), s * (6.6 + 3.1 * r9.random()), .02), V3(0, r9.normal() * 2.5, 6 + 13 * r9.random() ** 1.5), 3 + 7 * r9.random()))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]; H0, GR, REB = 9.5, 98., .40; TI = .12 + math.sqrt(2 * H0 / GR)
def hauteur(t):
    if t < TI: u = max(0, t - .12); return H0 - GR / 2 * u * u, None
    v = math.sqrt(2 * GR * H0) * REB; u = t - TI; k = 0
    while v > 1.2 and u > 2 * v / GR: u -= 2 * v / GR; v *= .36; k += 1
    return (max(0, v * u - GR / 2 * u * u) if v > 1.2 else 0.), t - TI
def _h_tombe(t):
    h, u = hauteur(t); f = 0. if u is None else -.42 * math.exp(-3.2 * u) * math.cos(TAU * 5.2 * u) * (1 - math.exp(-30 * u)); r = 0. if u is None else .55 * (1 - math.exp(-1.6 * u)); B_.location = (r, 0, R + h - .06); B_.rotation_euler = (.012 * math.exp(-4 * u) * math.sin(20 * u) if u is not None else .02, r / R, 0); bouge(G['t'], tige(f))
    for o, p, v, w in MT:
        if u is None or u < 0: o.location = (0, 0, -9); continue
        q = p + V3(np.sign(p[0]) * (1.5 + .3 * w) * min(u, 2 * v[2] / GR), v[1] * min(u, 2 * v[2] / GR), max(0, v[2] * u - GR / 2 * u * u)); o.location = tuple(q); o.rotation_euler = (w * min(u, .4), 0, w)
_h_tombe(0.); rendu(_h_tombe, ACTEURS, ombre=1.0)
