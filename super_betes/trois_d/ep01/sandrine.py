# Sandrine la grenouille des bois (Rana sylvatica), sol de forêt nordique : python sandrine.py sortie/ plan mode images
from base1 import *
GEL = sys.argv[2] == 'gel'; studio.BR = (.34, .40, .42) if GEL else (.27, .33, .20)
PLANS = dict(
 pose=dict(cl='moyen', p=(-3.6, -7.4, 1.15), c=(.05, .02, .50), f=112, d=.055, fl=(-.05, -.45, .55), s=3),
 gros=dict(cl='gros', p=(-3.9, -4.6, .95), c=(-.04, -.30, .60), f=150, d=.050, fl=(-.14, -.50, .62), s=4),
 saut=dict(cl='moyen', p=(-6.8, -5.2, 1.3), c=(.0, -.9, .80), f=74, d=.045, fl=(0, -.9, .6), s=5),
 gel=dict(cl='moyen', p=(-3.0, -6.8, 1.9), c=(.05, .05, .34), f=112, d=.055, fl=(-.05, -.35, .45), s=6))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(21)
M_GR = matiere_attr('peau_g', .40, Subsurface_Weight=.22, Subsurface_Radius=(.05, .03, .015), Subsurface_Scale=.4, Coat_Weight=.28 if not GEL else .1, Coat_Roughness=.28); realiste(M_GR, 6, 34, 95, .30, .45, rug=.42)
BRUN, CLAIR, MASQ, VENT = A3(.165, .092, .042), A3(.285, .180, .092), A3(.020, .013, .009), A3(.50, .45, .34)
class Grenouille:
    """corps trapu à museau pointu, deux plis le long du dos, masque noir de l'oeil à l'épaule, lèvre blanche, cuisses rayées ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('grenouille'); r.rotation_mode = 'QUATERNION'; s.b = vide('buste', r); s.b.rotation_mode = 'QUATERNION'
        def f(P):
            d = smin(ell(P, (0, .10, 0), (.285, .47, .20)), ell(P, (0, -.36, .015), (.245, .27, .150)), .12); d = smin(d, ell(P, (0, -.60, -.010), (.115, .125, .072)), .11); d = smin(d, ell(P, (0, .46, .02), (.13, .18, .10)), .12)
            for c in (-1, 1): d = smin(d, ell(P, (c * .150, -.415, .115), (.085, .095, .075)), .05); d = smin(d, ell(P, (c * .175, .02, .125), (.026, .42, .046)), .022)
            return d - .008 * np.exp(-((np.hypot((np.abs(P[..., 0]) - .235) * .6, P[..., 1] + .255, P[..., 2] * 0) ) / .05) ** 2)
        s.V0, F = sculpte(f, (-.45, -.85, -.35), (.45, .75, .35), .014); V = s.V0; x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V); s.N = normales(V, F)
        c = mx(T1(BRUN, n), T1(CLAIR, n), .5 + .5 * bruit(V, 3.2, 2)); c = mx(c, T1(CLAIR * 1.25, n), .75 * np.exp(-((x - .175) / .026) ** 2) * lisse(.02, .10, z) * lisse(-.36, -.24, y)); ta = lisse(.45, .72, bruit(V, 7.5, 5)) * lisse(.02, .1, z); c = mx(c, T1(MASQ * 2, n), .75 * ta)
        c = mx(c, T1(VENT, n), lisse(-.015, -.085, z + .05 * bruit(V, 6, 3))); lig = .075 + .20 * (y + .45) * (y > -.45); ma = lisse(.05, .035, np.abs(z - (.060 - .02 * lisse(-.25, 0, y)))) * lisse(-.02, -.10, y) * lisse(-.72, -.64, y) * lisse(.03, .075, x); ma = np.maximum(ma, lisse(.085, .065, np.hypot(y + .24, z - .050)) * lisse(.15, .2, x)); c = mx(c, T1(MASQ, n), ma); lev = lisse(.018, .010, np.abs(z + .012 - .01 * np.sin(y * 4))) * lisse(-.10, -.18, y); c = mx(c, T1((.66, .60, .46), n), lev); bo = lisse(.007, .003, np.abs(z + .036)) * lisse(-.20, -.26, y); c = mx(c, T1(MASQ, n), .85 * bo); V[:] -= s.N * (.012 * bo)[:, None]
        ty = np.hypot(y + .245, z - .045); c = mx(c, T1(BRUN * .35, n), .8 * lisse(.050, .042, ty) * lisse(.028, .036, ty) * lisse(.18, .21, x)); s.c = c; s.B = peau('corps', V, F, c if not GEL else mx(c, T1((.62, .68, .74), n), np.clip(.45 * lisse(-.1, .5, s.N[:, 2]) + .55 * lisse(.1, .6, bruit(V, 14, 3)) * lisse(-.2, .4, s.N[:, 2]), 0, .85)), s.b, M_GR); s.go = lisse(-.02, -.10, z) * np.exp(-((y + .40) / .20) ** 2) * lisse(.24, .10, x); s.fl = lisse(.12, .24, x) * np.exp(-((y - .12) / .22) ** 2)
        MI = matiere('iris_g', (.30, .165, .045), .10, Coat_Weight=1., Coat_Roughness=.02); MP = matiere('pup', (.002, .002, .002), .05, Coat_Weight=1.); s.Y = []; ML = realiste(matiere_attr('paup_g', .42, Coat_Weight=.3), 14, 60, 120, .35, .45)
        for c_ in (-1, 1):
            e = vide('oeil', s.b); e.location = (c_ * .172, -.425, .138); bosse('globe', (.074,) * 3, MI, e, (0, 0, 0)); bosse('pupille', (.030, .040, .026), MP, e, (c_ * .048, -.016, .004), (0, 0, c_ * -.30)); Vc, Fc = calotte(.0785, 26, 12, 1.42); p = peau('paup', Vc, Fc, T1(BRUN * 1.25, len(Vc)) * (1 + .2 * bruit(Vc, 30, 2))[:, None], e, ML); s.Y.append((e, p, c_))
        for c_ in (-1, 1): bosse('narine', (.007, .010, .006), MP, s.b, (c_ * .052, -.690, .022))
        s.T = Tuyaux(r, M_GR, 30, 14)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), ext=0., gorge=0., clig=0., assise=.42, bras=0.):   # ext : pattes arrière détendues (saut) ; bras : pattes avant rabattues
        s.r.rotation_quaternion = q; s.r.location = pos; a = assise * (1 - ext); s.b.rotation_quaternion = qx(-a) if ext < 1 else qx(0); ce = V3(0, 0, .335 + .05 * ext); s.b.location = ce
        V = s.V0 + s.N * (.030 * gorge * s.go + .008 * math.sin(2 * math.pi * .9 * t) * s.fl * (not GEL))[:, None]; maj(s.B, V)
        for e, p, c in s.Y: e.location = (c * (.172 - .012 * clig), -.425, .138 - .040 * clig); p.rotation_euler = (.22, c * (-1.05 + 1.35 * clig), 0)
        ca, sa = math.cos(a), math.sin(a); H = lambda x, y, z: V3(x, y * ca + z * sa, -y * sa + z * ca) + ce; L = []
        for c in (-1, 1):
            hi = H(c * .09, .42, .0); G0 = [hi, (c * .34, .20, .27), (c * .50, -.10, .25), (c * .47, .16, .16), (c * .37, .50, .075), (c * .46, .28, .035), (c * .53, .02, .025)]; G1 = [hi, hi + V3(c * .10, .26, -.04), hi + V3(c * .13, .50, -.10), hi + V3(c * .12, .78, -.16), hi + V3(c * .11, 1.02, -.21), hi + V3(c * .11, 1.18, -.25), hi + V3(c * .12, 1.33, -.29)]; G = melange(G0, G1, ext)
            L.append((G[:3], ([0, .10, .32, .65, 1], [.08, .125, .132, .100, .062]), (.80, 1))); L.append((G[2:5], ([0, .12, .4, .8, 1], [.062, .070, .082, .046, .040]), (1, 1))); L.append((G[4:7], ([0, .3, .8, 1], [.042, .038, .036, .026]), (1, .8)))
            an = V3(*G[6]); dv = V3(*G[6]) - V3(*G[5]); dv /= np.linalg.norm(dv); la = V3(-dv[1], dv[0], 0); la /= np.linalg.norm(la) + 1e-9
            for i, (w, lg) in enumerate(((-.62, .15), (-.30, .23), (0., .33), (.26, .43), (.55, .30))): w_ = w * -c * (1 - .75 * ext); d = dv * math.cos(w_) + la * math.sin(w_); st = V3(*G[5]) * .35 + an * .65; e1 = an + d * lg * .5 + V3(0, 0, .012 * (1 - ext)); e2 = an + d * lg; e2[2] = e2[2] if ext > .02 else .012; L.append(([st, e1, e2], ([0, .3, .92, 1], [.020, .015, .010, .012]), (1, .85)))
            ep = H(c * .125, -.13, -.045); A0 = [ep, (c * .355, -.13, .20), (c * .285, -.36, .05)]; A1 = [ep, ep + V3(c * .08, .16, -.05), ep + V3(c * .07, .36, -.07)]; A = melange(A0, A1, bras); L.append(([A[0], tuple((np.array(A[0]) + A[1]) / 2 + V3(c * .02, .02, 0)), A[1]], ([0, .12, .45, 1], [.060, .088, .066, .042]), (1, 1))); L.append(([A[1], tuple((np.array(A[1]) + A[2]) / 2 + V3(c * .015, 0, 0)), A[2]], ([0, .35, 1], [.044, .046, .027]), (1, 1)))
            po = V3(*A[2]); dm = V3(c * .12, -1, 0) if bras < .5 else V3(0, 1, -.2); dm /= np.linalg.norm(dm); lm = V3(-dm[1], dm[0], 0)
            for w, lg in ((-.75, .13), (-.22, .16), (.25, .19), (.80, .14)): d = dm * math.cos(w * c) + lm * math.sin(w * c); e = po + d * lg; e[2] = e[2] if bras > .02 else .012; L.append(([po - dm * .02, po + d * lg * .5 + V3(0, 0, .010), e], ([0, .3, .9, 1], [.020, .014, .010, .013]), (1, .85)))
        s.T.pose(L, s.teintes)
    def teintes(s, V, u, k):
        n = len(V); j = k % 14; c = mx(T1(BRUN * 1.05, n), T1(CLAIR, n), .5 + .5 * bruit(V, 5, 1)); ba = lisse(.35, .75, np.cos(u * 15 + 1)) * np.isin(j, (0, 1)) + lisse(.4, .8, np.cos(u * 11)) * np.isin(j, (2, 8, 9)) * .8; c = mx(c, T1(MASQ * 2.2, n), .75 * ba); c = mx(c, T1(BRUN * .8, n), .5 * (~np.isin(j, (0, 1, 2, 8, 9)))); return mx(c, T1((.62, .68, .74), n), .45 * lisse(0, .8, bruit(V, 16, 2))) if GEL else c
# ---------------------------------------------------------------- sol de forêt
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x, y); return (.10 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .55, 3).reshape(np.shape(x)) + .05 * y * (y > 0)) * lisse(.8, 2.6, r)
GX = np.linspace(-1, 1, 170); GX = np.sign(GX) * np.abs(GX) ** 1.7 * 26; X, Y = np.meshgrid(GX, GX + 0, indexing='ij'); Y = Y + 4; N_ = 170; V = np.c_[X.ravel(), Y.ravel(), relief(X, Y).ravel() - .03]; M_SO = matiere_attr('humus', .95); grain(M_SO, 30, .9); brume(M_SO); F = [(i * N_ + j, (i + 1) * N_ + j, (i + 1) * N_ + j + 1, i * N_ + j + 1) for i in range(N_ - 1) for j in range(N_ - 1)]; peau('sol', V, F, mx(T1((.040, .026, .015), len(V)), T1((.095, .062, .036), len(V)), .5 + .5 * bruit(V, 3, 1)), None, M_SO)
M_VG = m_vegetal('vg', .5, .35); M_FM = m_vegetal('fm', .82, .12); rq = np.random.default_rng(9); BR_ = [(.150, .078, .036), (.205, .122, .060), (.105, .058, .032), (.255, .165, .082), (.075, .046, .030), (.18, .085, .030)] if not GEL else [(.26, .20, .16), (.34, .30, .27), (.20, .15, .12)]
FM = [feuille_morte(rq, BR_[i % len(BR_)], M_FM) for i in range(14)]; n = 5200
for i in range(n):
    y = -4.2 + 15 * rq.random() ** 1.25; x = (rq.random() - .5) * (7 + max(0, y) * 1.3); r_ = math.hypot(x, y - .1); k = .20 + .24 * rq.random(); z = float(relief(x, y)) + .015 + .07 * rq.random() ** 2 * (r_ > 1.) - .01 * (r_ <= 1.)
    inst(FM[rq.integers(14)], (x, y, z), (rq.normal() * (.22 if r_ > 1. else .04), rq.normal() * (.22 if r_ > 1. else .04), 6.28 * rq.random()), k)
TA = [(.050, .115, .022), (.085, .165, .035), (.13, .20, .05)] if not GEL else [(.20, .24, .20), (.28, .32, .30)]; FO = [fronde(M_VG, rq, TA, 26, 1., .25) for _ in range(4)]; RA = [rameau(M_VG, rq, TA, 13, 1., (.26, .085), (.10, .07, .04), .25, .95) for _ in range(4)]; M_EL = mat_nu(m_mele('tronc_b', (.050, .042, .034), (.16, .14, .115)), .95); grain(M_EL, 8, .9); brume(M_EL)
for i in range(30): y = 3.2 + 9 * rq.random(); x = (rq.random() - .5) * (6 + y * 1.2); fougere(x, y, float(relief(x, y)), 1.5 + 1.3 * rq.random(), FO, rq, 10)
for x, y, r_ in ((-3.6, 9, .55), (1.4, 12, .7), (5.6, 10, .6), (-8, 14, .8), (-1.6, 18, .9), (9.5, 17, .9), (4.4, 22, 1.), (-6, 25, 1.1)): tronc_([(x, y, -.5), (x + .1, y, 3), (x + .4 * rq.normal(), y, 11)], r_ * 1.25, r_, M_EL, 60, 24, .14)
for i in range(60): y = 9 + 14 * rq.random(); buisson((rq.random() - .5) * (8 + y * 1.1), y, .3 + 4 * rq.random(), 1.2, 1.2, RA, rq, 14, 1.5)
if PLAN == 'saut':   # la caméra regarde vers la droite : sous-bois dans cet axe
    for i in range(56): a = .15 + .95 * rq.random(); q_ = 4 + 11 * rq.random(); fougere(q_ * math.cos(a - .1), q_ * math.sin(a - .1), float(relief(q_ * math.cos(a), q_ * math.sin(a))), 1.4 + 1.2 * rq.random(), FO, rq, 10)
    for x, y, r_ in ((7, 4.5, .5), (9, 8, .7), (13, 7, .8), (15, 12, .9), (12, 14, .8)): tronc_([(x, y, -.5), (x + .1, y, 3), (x + .4 * rq.normal(), y, 11)], r_ * 1.25, r_, M_EL, 60, 24, .14)
    for i in range(110): a = .2 + .9 * rq.random(); q_ = 9 + 8 * rq.random(); buisson(q_ * math.cos(a), q_ * math.sin(a), .3 + 5 * rq.random(), 1.4, 1.4, RA, rq, 14, 1.6)
tronc_([(1.2, 2.3, .02), (3.2, 1.9, .24), (6.5, 1.5, .35)], .26, .34, M_EL, 60, 22, .16); tronc_([(-6, 3.6, .25), (-3.4, 3.0, .18), (-1.7, 2.9, .02)], .22, .13, M_EL, 50, 18, .16)   # bois mort
n = 21000; k = rq.integers(60, size=n); cx = np.r_[rq.normal(size=40) * 3.6, rq.uniform(1.4, 6, 20)]; cy = np.r_[1.4 + 5 * rq.random(40), 2.15 - .11 * cx[40:] + .1 * rq.normal(size=20)]; cz = np.r_[np.zeros(40), .50 * np.ones(20)]; ok = (np.hypot(cx, cy) > 1.5) | (cy > 1.2); x = cx[k] + rq.normal(size=n) * .20; y = cy[k] + rq.normal(size=n) * .15; g = ok[k]; herbes(x[g], y[g], relief(x[g], y[g]) + cz[k][g] * np.exp(-((y[g] - cy[k][g]) / .3) ** 2), .05 + .08 * rq.random(g.sum()), TA, M_VG, rq, .009, .6, 'mousse')
n = 260; x, y = rq.normal(size=n) * 3, 1.0 + 5 * rq.random(n); herbes(x, y, relief(x, y), .5 + 1.0 * rq.random(n), TA, M_VG, rq, .013, .55, 'brins')
for i in range(26): x, y = rq.normal() * 2.4, -2.4 + 5 * rq.random(); a = 6.28 * rq.random(); l = .3 + .6 * rq.random(); (math.hypot(x, y) > 1.15) and tronc_([(x, y, float(relief(x, y)) + .07), (x + l * math.cos(a) * .5, y + l * math.sin(a) * .5, float(relief(x, y)) + .10), (x + l * math.cos(a), y + l * math.sin(a), float(relief(x, y)) + .06)], .022, .012, M_EL, 14, 6)
if GEL:   # givre, neige légère
    M_NE = matiere('neige_', (.70, .76, .84), .7, Subsurface_Weight=.2); P_ = rq.random((420, 3)) * A3(9, 9, 5) + A3(-5.5, -5, .1); [bosse('flocon', (.005 + .007 * rq.random(),) * 3, M_NE, None, tuple(p)) for p in P_]
    n = 60000; y = -4 + 13 * rq.random(n); x = (rq.random(n) - .5) * 11; herbes(x, y, relief(x, y) + .02 + .07 * rq.random(n), .02 + .045 * rq.random(n), [(.75, .82, .90)], M_NE, rq, .005, 1.2, 'givre'); FEU = [inst(FM[i], (.15 * rq.normal(), .34 + .16 * i, .44 - .05 * i), (.15, .2 * rq.normal(), 1.2 * i), .62) for i in range(3)]
ciel((.10, .12, .07), (.80, .90, .84) if not GEL else (.70, .80, .95), .80); lampe((-4.5, -5, 6), (0, 0, .4), 3.4, 420, (1, .95, .86) if not GEL else (.82, .91, 1)); lampe((3.5, 5, 4.5), (0, 0, .5), 1.6, 900, (1, .90, .66) if not GEL else (.70, .84, 1)); camera(PC, (1.2, 15)); cadre(FO[:2] + RA, rq, PC['f'], dict(pose=[(1.12, -1.05, 5), (-1.15, .9, 3)], gros=[(1.15, -1.05, 4)], saut=[(-1.15, -1.1, 5)], gel=[(1.15, -1.1, 4)])[PLAN], .55)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); G_ = Grenouille(); G_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    if PLAN == 'gel': G_.pose(t, qz(.30), pos=(0, 0, -.07), clig=1., assise=.06); return
    go = .5 + .5 * math.sin(2 * math.pi * 2.3 * t) * (.6 + .4 * math.sin(1.7 * t)); cl = max(E(t, (1.10, 0), (1.18, 1), (1.24, 1), (1.36, 0)), E(t, (2.5, 0), (2.58, 1), (2.62, 1), (2.74, 0)))
    if PLAN == 'saut':   # ramassée, détente, vol, réception
        k = E(t, (.55, 0), (.72, 1)); re = E(t, (1.02, 0), (1.18, 1)); u = np.clip((t - .62) / .52, 0, 1); y = .75 - 2.9 * u; z = 4 * .80 * u * (1 - u); ar = E(t, (.62, 0), (.74, 1)) * (1 - E(t, (.90, 0), (1.04, 1))); tasse = .10 * E(t, (.30, 0), (.52, 1), (.60, 0)) + .12 * E(t, (1.12, 0), (1.20, 1), (1.45, 0)); inc = .55 * E(t, (.55, 0), (.70, 1)) - .95 * E(t, (.72, 0), (1.10, 1)) + .40 * re; G_.pose(t, qx(-inc), (0, y, z - tasse * .3 + float(relief(0, y)) * 0), ext=k * (1 - re), gorge=go * (u in (0, 1)), clig=E(t, (1.05, 0), (1.12, 1), (1.3, 0)), bras=ar, assise=.42 - 1.0 * tasse); return
    G_.pose(t, qz((.22 if PLAN == 'pose' else -.05) + (.06 * E(t, (1.6, 0), (1.75, 1)))), gorge=go, clig=cl)
rendu(pose, ACTEURS)
