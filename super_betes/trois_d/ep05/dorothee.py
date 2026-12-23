# Dorothée la grenouille dorée (Phyllobates terribilis), forêt humide de Colombie : python dorothee.py sortie/ plan mode images   (1 unité = 3,5 cm)
from arthro import *
studio.BR = (.20, .31, .15)
PLANS = dict(
 pose=dict(cl='moyen', p=(-4.6, -6.6, 1.75), c=(.02, .02, .42), f=104, d=.060, fl=(-.1, -.45, .5), s=3),
 gros=dict(cl='gros', p=(-3.5, -4.9, 1.10), c=(-.03, -.32, .56), f=142, d=.052, fl=(-.12, -.50, .60), s=4),
 chasse=dict(cl='moyen', p=(-6.4, -4.4, 1.55), c=(0, -.50, .36), f=88, d=.060, fl=(-.15, -.6, .45), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']
M_GR = matiere_attr('peau_g', .36, Subsurface_Weight=.30, Subsurface_Radius=(.04, .028, .002), Subsurface_Scale=.4, Coat_Weight=.35, Coat_Roughness=.22); realiste(M_GR, 5, 44, 120, .14, .42, rug=.38)
BRUN, CLAIR, MASQ, VENT = A3(.72, .335, .004), A3(.84, .470, .006), A3(.10, .040, .006), A3(.74, .42, .030)
class Grenouille:
    """petite grenouille dressée, toute jaune d'or, peau lisse et brillante, yeux noirs ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('grenouille'); r.rotation_mode = 'QUATERNION'; s.b = vide('buste', r); s.b.rotation_mode = 'QUATERNION'
        def f(P):
            d = smin(ell(P, (0, .10, 0), (.245, .45, .185)), ell(P, (0, -.36, .015), (.215, .27, .145)), .12); d = smin(d, ell(P, (0, -.60, -.010), (.115, .125, .072)), .11); d = smin(d, ell(P, (0, .46, .02), (.13, .18, .10)), .12)
            for c in (-1, 1): d = smin(d, ell(P, (c * .145, -.415, .100), (.085, .100, .078)), .06)
            return d - .008 * np.exp(-((np.hypot((np.abs(P[..., 0]) - .235) * .6, P[..., 1] + .255, P[..., 2] * 0) ) / .05) ** 2)
        s.V0, F = sculpte(f, (-.45, -.85, -.35), (.45, .75, .35), .014); V = s.V0; x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V); s.N = normales(V, F)
        c = mx(T1(BRUN, n), T1(CLAIR, n), .55 + .45 * bruit(V, 2.2, 2)); c = mx(c, T1(VENT, n), lisse(-.015, -.085, z)); bo = lisse(.011, .001, np.abs(z + .036)) * lisse(-.20, -.26, y); c = mx(c, T1(MASQ, n), .75 * bo); V[:] -= s.N * (.003 * bo)[:, None]; ty = np.hypot(y + .245, z - .030); V[:] -= s.N * (.006 * lisse(.040, .030, ty) * lisse(.15, .18, x))[:, None]; c = mx(c, T1(BRUN * .7, n), .5 * lisse(.044, .038, ty) * lisse(.026, .034, ty) * lisse(.15, .18, x))
        s.c = c; s.B = peau('corps', V, F, c, s.b, M_GR); s.go = lisse(-.02, -.10, z) * np.exp(-((y + .40) / .20) ** 2) * lisse(.24, .10, x); s.fl = lisse(.12, .24, x) * np.exp(-((y - .12) / .22) ** 2)
        MI = matiere('iris_g', (.012, .008, .005), .10, Coat_Weight=1., Coat_Roughness=.02); MP = matiere('pup', (.002, .002, .002), .05, Coat_Weight=1.); s.Y = []; ML = realiste(matiere_attr('paup_g', .42, Coat_Weight=.3), 14, 60, 120, .35, .45)
        for c_ in (-1, 1):
            e = vide('oeil', s.b); e.location = (c_ * .172, -.425, .138); bosse('globe', (.074,) * 3, MI, e, (0, 0, 0)); bosse('pupille', (.034, .042, .030), MP, e, (c_ * .048, -.016, .004), (0, 0, c_ * -.30)); Vc, Fc = calotte(.0785, 26, 12, 1.42); p = peau('paup', Vc, Fc, T1(CLAIR, len(Vc)) * (1 + .2 * bruit(Vc, 30, 2))[:, None], e, ML); s.Y.append((e, p, c_))
        for c_ in (-1, 1): bosse('narine', (.007, .010, .006), MP, s.b, (c_ * .052, -.690, .022))
        s.T = Tuyaux(r, M_GR, 30, 14)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), ext=0., gorge=0., clig=0., assise=.42, bras=0.):   # ext : pattes arrière détendues (saut) ; bras : pattes avant rabattues
        s.r.rotation_quaternion = q; s.r.location = pos; a = assise * (1 - ext); s.b.rotation_quaternion = qx(-a) if ext < 1 else qx(0); ce = V3(0, 0, .335 + .05 * ext); s.b.location = ce
        V = s.V0 + s.N * (.030 * gorge * s.go + .008 * math.sin(2 * math.pi * .9 * t) * s.fl)[:, None]; maj(s.B, V)
        for e, p, c in s.Y: e.location = (c * (.172 - .012 * clig), -.425, .138 - .040 * clig); p.rotation_euler = (.22, c * (-1.05 + 1.35 * clig), 0)
        ca, sa = math.cos(a), math.sin(a); H = lambda x, y, z: V3(x, y * ca + z * sa, -y * sa + z * ca) + ce; L = []
        for c in (-1, 1):
            hi = H(c * .09, .42, .0); G0 = [hi, (c * .34, .20, .27), (c * .50, -.10, .25), (c * .47, .16, .16), (c * .37, .50, .075), (c * .46, .28, .035), (c * .53, .02, .025)]; G1 = [hi, hi + V3(c * .10, .26, -.04), hi + V3(c * .13, .50, -.10), hi + V3(c * .12, .78, -.16), hi + V3(c * .11, 1.02, -.21), hi + V3(c * .11, 1.18, -.25), hi + V3(c * .12, 1.33, -.29)]; G = melange(G0, G1, ext)
            L.append((G[:3], ([0, .10, .32, .65, .93, 1], [.05, .120, .132, .100, .064, .030]), (.80, 1))); L.append((G[2:5], ([0, .04, .12, .4, .8, 1], [.028, .056, .070, .082, .046, .040]), (1, 1))); L.append((G[4:7], ([0, .3, .8, 1], [.042, .038, .036, .026]), (1, .8)))
            an = V3(*G[6]); dv = V3(*G[6]) - V3(*G[5]); dv /= np.linalg.norm(dv); la = V3(-dv[1], dv[0], 0); la /= np.linalg.norm(la) + 1e-9
            for i, (w, lg) in enumerate(((-.62, .15), (-.30, .23), (0., .33), (.26, .43), (.55, .30))): w_ = w * -c * (1 - .75 * ext); d = dv * math.cos(w_) + la * math.sin(w_); st = V3(*G[5]) * .35 + an * .65; e1 = an + d * lg * .5 + V3(0, 0, .012 * (1 - ext)); e2 = an + d * lg; e2[2] = e2[2] if ext > .02 else .012; L.append(([st, e1, e2], ([0, .3, .92, 1], [.020, .015, .011, .017]), (1, .75)))
            ep = H(c * .125, -.13, -.045); A0 = [ep, (c * .355, -.13, .20), (c * .285, -.36, .05)]; A1 = [ep, ep + V3(c * .08, .16, -.05), ep + V3(c * .07, .36, -.07)]; A = melange(A0, A1, bras); L.append(([A[0], tuple((np.array(A[0]) + A[1]) / 2 + V3(c * .02, .02, 0)), A[1]], ([0, .10, .22, .45, .92, 1], [.012, .058, .084, .068, .044, .022]), (1, 1))); L.append(([A[1], tuple((np.array(A[1]) + A[2]) / 2 + V3(c * .015, 0, 0)), A[2]], ([0, .07, .35, 1], [.020, .043, .046, .027]), (1, 1)))
            po = V3(*A[2]); dm = V3(c * .12, -1, 0) if bras < .5 else V3(0, 1, -.2); dm /= np.linalg.norm(dm); lm = V3(-dm[1], dm[0], 0)
            for w, lg in ((-.75, .13), (-.22, .16), (.25, .19), (.80, .14)): d = dm * math.cos(w * c) + lm * math.sin(w * c); e = po + d * lg; e[2] = e[2] if bras > .02 else .012; L.append(([po - dm * .02, po + d * lg * .5 + V3(0, 0, .010), e], ([0, .3, .9, 1], [.020, .015, .011, .019]), (1, .75)))
        s.T.pose(L, s.teintes)
    def teintes(s, V, u, k):
        n = len(V); j = k % 14; c = mx(T1(BRUN, n), T1(CLAIR, n), .55 + .45 * bruit(V, 3, 1)); return mx(c, T1(MASQ, n), .7 * lisse(.93, 1., u) * (~np.isin(j, (0, 1, 2, 8, 9))))
# ---------------------------------------------------------------- grande feuille mouillée, sous-bois de forêt tropicale
rq = np.random.default_rng(9); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c']); LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1) * np.ones(len(P))); W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1)
M_VG = m_vegetal('vg', .34, .34); M_GF = realiste(m_vegetal('grande', .30, .25), 3, 16, 60, .22, .25, rug=.32)
def grande_feuille(Lg, l, teinte, plat=1.):   # limbe nervuré, axe +Y, posé à plat
    n, m = 230, 120; t = np.linspace(0, 1, n)[:, None]; u = np.linspace(-1, 1, m)[None]; w = l * np.sin(np.pi * np.clip(t * .93 + .035, 0, 1)) ** .62 * (1 - .25 * t); x = w * u; y = t * Lg + .28 * np.abs(x) * (1 - t); ne = np.abs(np.sin((y - .55 * np.abs(x)) * 2 * np.pi / .62 / 2)); ne = np.exp(-(ne / .075) ** 2) * (np.abs(x) > .03); mi = np.exp(-(x / .035) ** 2); z = -.030 * mi - .012 * ne + .020 * np.abs(np.sin((y - .55 * np.abs(x)) * np.pi / .62)) - .10 * plat * (np.abs(x) / l) ** 2.2 - .55 * plat * np.clip(np.abs(t - .52) - .22, 0, 1) ** 2 * 4 + .02 * np.sin(2.1 * y + 3 * x); V = np.stack([x, y * np.ones_like(x), z], -1).reshape(-1, 3); c = LI(V, np.array(teinte) * .8, np.array(teinte) * 1.25, .5 + .5 * bruit(V, 1.6, 2)); c = mx(c, T1(np.array(teinte) * A3(2.2, 1.7, 1.8), len(V)), .65 * np.maximum(mi, .7 * ne).ravel()); return maille_c('grande', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, M_GF)
GF = grande_feuille(7.4, 1.75, (.028, .098, .020)); CAP = .55; o = inst(GF, (3.95 * math.sin(CAP), -3.95 * math.cos(CAP), .0), (0, 0, CAP), 1.); bpy.context.view_layer.update(); Mi = np.array(o.matrix_world); PS = np.array([v.co for v in GF.vertices]) @ Mi[:3, :3].T + Mi[:3, 3]; o.location[2] = -float(np.median(PS[np.hypot(PS[:, 0], PS[:, 1]) < .6][:, 2])) + .004; PS[:, 2] += o.location[2]
def zf(x, y): return float(PS[np.argmin((PS[:, 0] - x) ** 2 + (PS[:, 1] - y) ** 2), 2])
M_GO = matiere('goutte', (1, 1, 1), .0, Transmission_Weight=1., IOR=1.33)
for i in range(150):   # gouttes de pluie
    x, y = rq.normal() * 1.3, rq.normal() * 1.5; k = .012 + .060 * rq.random() ** 3; q = PS[np.argmin((PS[:, 0] - x) ** 2 + (PS[:, 1] - y) ** 2)]; (np.hypot(q[0] - x, q[1] - y) < .06 and (abs(x) > .75 or y > .95 or y < -1.0)) and bosse('goutte', (k, k * (1 + .3 * rq.random()), k * .62), M_GO, None, (x, y, q[2] + k * .40))
relief = lambda x, y: -1.0 + .28 * bruit(W2(x, y), .5, 3).reshape(np.shape(x)); zs = lambda x, y: float(relief(x, y)); M_SO = realiste(matiere_attr('humus', .95), 3, 14, 22, .4, 1.); brume(M_SO); sol(relief, 60, 200, lambda V: LI(V, (.022, .016, .010), (.070, .048, .028), .5 + .5 * bruit(V, 2, 1)), M_SO, 6., 1.8); M_FM = m_vegetal('fm', .6, .12); FM_ = [feuille_morte(rq, [(.165, .085, .038), (.22, .13, .06), (.115, .060, .032), (.26, .17, .085)][i % 4], M_FM) for i in range(9)]
for i in range(420): q = -1 + 14 * rq.random() ** 1.3; p = C0 + dc * q + la * (rq.random() - .5) * (7 + q); inst(FM_[rq.integers(9)], (p[0], p[1], zs(p[0], p[1]) + .04 + .15 * rq.random()), (.3 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), 1.0 + 1.1 * rq.random())
TA = [(.026, .085, .018), (.045, .120, .026), (.080, .155, .038)]; FO = [fronde(M_VG, rq, TA, 30, 1., .25) for _ in range(4)]; RA = [rameau(M_VG, rq, TA, 9, 1., (.42, .15), (.10, .075, .045), .25, .95) for _ in range(4)]; G2 = [grande_feuille(1., .24, t, 0) for t in TA]; M_EL = realiste(matiere_attr('tronc_d', .85), 2, 9, 18, .45, 1.); brume(M_EL)
for i in range(34): q = 3.4 + 9 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (6 + q * 1.2); fougere(p[0], p[1], zs(p[0], p[1]), 1.9 + 1.8 * rq.random(), FO, rq, 11)
for i in range(26):   # plantes à larges feuilles
    q = 3.0 + 9 * rq.random(); w = ((i % 9) / 8 - .5 + .06 * rq.normal()) * (7 + q * 1.1); p = C0 + dc * q + la * w; [inst(G2[rq.integers(3)], (p[0], p[1], -.7), (.95 - .5 * rq.random(), .2 * rq.normal(), 6.28 * j / 6 + .4 * rq.normal()), 2.2 + 1.6 * rq.random()) for j in range(6)]
for i in range(11): q = 9 + 14 * rq.random(); p = C0 + dc * q + la * ((i % 6) / 5 - .5 + .06 * rq.normal()) * q * 1.3; r_ = .5 + .9 * rq.random(); P_ = [(p[0], p[1], -1.4), (p[0] + .1, p[1], 5), (p[0] + .7 * rq.normal(), p[1], 16)]; V = tuyau(P_, ([0, .2, 1], [r_ * 1.5, r_ * 1.05, r_ * .9]), 90, 40); V = V + .12 * bruit(V, .9, i)[:, None] * A3(1, 1, 0); peau('tronc', V, np.array(f_tuyau(90, 40)), mx(LI(V, (.050, .040, .026), (.17, .135, .09), .5 + .5 * bruit(V, 2.5, 3)), T1((.040, .075, .018), len(V)), lisse(0, .5, bruit(V, .8, 5)) * .7), None, M_EL)
for i in range(70): q = 10 + 14 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * q * 1.4; buisson(p[0], p[1], .3 + 7 * rq.random(), 2.0, 2.0, RA, rq, 13, 2.4)
neige(60, (8, 9, 4), (-4, -4, -.2), .003, .006, (.5, .55, .4), rq); ciel((.085, .120, .055), (.85, .98, .80), 1.35); lampe((-4.0, -5.4, 5.2), (0, -.3, .4), 2.2, 420, (1, .97, .90)); lampe((3.2, 4.4, 5.0), (0, 0, .4), 1.4, 1100, (1, .94, .74)); lampe((-5.2, 2, 3), (0, 0, .4), 1.5, 200, (.72, .90, 1)); camera(PC, (1.6, 15)); cadre(FO[:2] + RA, rq, PC['f'], dict(pose=[(1.18, 1.12, 3)], gros=[(1.22, -1.15, 3)], chasse=[(-1.2, 1.12, 3)])[PLAN], .7)
AVANT = set(o.name for o in bpy.data.objects); G_ = Grenouille(); CH = PLAN == 'chasse'
if CH:   # petite fourmi et langue
    M_FO = matiere('fourmi', (.035, .012, .006), .3, Coat_Weight=.4); FT = Tuyaux(None, M_FO, 8, 6); FB = [bosse('f', e, M_FO, None, (0, 0, 0)) for e in ((.026, .040, .024), (.018, .032, .018), (.026, .026, .022))]; LA_ = maille('langue', np.zeros((20 * 10, 3)), f_tuyau(20, 10), matiere('langue', (.62, .20, .20), .25, Coat_Weight=.8, Subsurface_Weight=.4))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    go = .5 + .5 * math.sin(2 * math.pi * 2.6 * t)
    if CH:
        a = E(t, (.9, 0), (1.02, 1), (1.14, 1), (1.28, 0)); mg = t > 1.10; yf = -1.52 + .10 * min(t, .95); G_.pose(t, qz(0), (0, -.06 * a, .0), 0, .2 * go, cli(t, 1.45, 1.6), .42 - .22 * a); bo = V3(0, -.66 - .10 * a, .40 - .10 * a); zf_ = zf(0, yf); F0 = V3(0, yf, zf_ + .045); F1 = bo * (1 - a) + F0 * a if mg else F0; F1 = F1 if t < 1.28 else V3(0, 0, -5)
        for o, dy, dz in zip(FB, (.055, 0, -.050), (.004, .0, .006)): o.location = tuple(F1 + V3(0, dy, dz))
        FT.pose([([tuple(F1 + V3(c * .012, .012 * (i - 1), 0)), tuple(F1 + V3(c * .045, .035 * (i - 1), .022)), tuple(F1 + V3(c * .075, .060 * (i - 1) + .012 * math.sin(30 * t + i * 2 + c), -.042))], ([0, 1], [.0060, .0035]), (1, 1)) for i in range(3) for c in (-1, 1)] + [([tuple(F1 + V3(c * .008, -.065, .01)), tuple(F1 + V3(c * .03, -.095, .030)), tuple(F1 + V3(c * .035, -.130, .010 + .01 * math.sin(20 * t + c)))], ([0, 1], [.0045, .0030]), (1, 1)) for c in (-1, 1)], lambda V, u, k: T1((.03, .01, .006), len(V))); e = bo * (1 - a) + (F0 + V3(0, .02, .02)) * a + V3(0, .04 * (1 - a), 0); maj(LA_, tuyau([tuple(bo + V3(0, .10, 0)), tuple((bo + e) / 2 + V3(0, 0, .04 * a)), tuple(e)], ([0, .8, 1], [.030, .024, .034 if a > .05 else .02]), 20, 10, (1, .6)) if a > .01 else np.zeros((200, 3)) + V3(0, 0, -5)); return
    G_.pose(t, qz(-.10 if PLAN == 'gros' else .10), (0, 0, 0), 0, go, cli(t, 1.2, 2.6), .42 + .02 * math.sin(1.1 * t))
rendu(pose, ACTEURS)
