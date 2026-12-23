# Odile la fourmi à mâchoires-piège (Odontomachus bauri), litière d'une forêt du Costa Rica : python odile.py sortie/ plan mode images   (1 unité = 4 mm)
from arthro import *
from litiere import litiere
studio.BR = (.13, .19, .085)
PLANS = dict(
 pose=dict(cl='moyen', p=(-3.7, -7.6, 3.3), c=(.02, -.62, .62), f=88, d=.055, fl=(-.2, -.9, .7), s=3),
 gros=dict(cl='gros', p=(-1.9, -6.6, 2.35), c=(-.0, -1.25, .72), f=108, d=.055, fl=(-.05, -1.3, .75), s=4),
 saut=dict(cl='moyen', p=(-8.0, -3.4, 1.9), c=(0, .05, 1.55), f=50, d=.045, fl=(-.1, -.3, .9), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; M_CU = carapace('cuticule_o', .30, .45, .24, .24, 6, 46, 110, Subsurface_Weight=.10, Subsurface_Radius=(.06, .02, .01)); RX, NR, RC = A3(.175, .046, .015), A3(.030, .012, .007), A3(.340, .110, .032); LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1) * np.ones(len(P)))
def corps():
    def f(P):
        x = np.abs(P[..., 0]); h = ell(P, (0, -1.10, .05), (.225, .42, .165)); h = smin(h, ell(P, (0, -1.32, .04), (.265, .20, .135)), .10); 
        for c in (-1, 1): h = smin(h, ell(P, (c * .10, -.80, .05), (.115, .16, .125)), .06)
        t = ell(P, (0, -.50, .06), (.145, .22, .150)); t = smin(t, ell(P, (0, -.20, .015), (.105, .22, .125)), .07); t = smin(t, ell(P, (0, .10, -.01), (.115, .22, .140)), .06); d = smin(h, ell(P, (0, -.68, .04), (.06, .10, .06)), .04); d = smin(d, t, .025); pe = ell(P, (0, .385, .02), (.085, .075, .165)); pe = smin(pe, ell(P, (0, .44, .22), (.022, .035, .110)), .05); d = smin(d, pe, .03); return smin(d, ell(P, (0, .92, .03), (.265, .44, .255)), .02)
    V, F = sculpte(f, (-.42, -1.65, -.35), (.42, 1.5, .45), .0155); N = normales(V, F); x, y, z = V.T; n = len(V); g = lisse(.47, .53, y); q = (y - .50) / .25; u = np.mod(q, 1); V = V + N * ((.012 * u ** 3 - .003) * g)[:, None]; st = np.sin(np.arctan2(z, x) * 46 + 5 * y) * (1 - g); V = V + N * (.0022 * st)[:, None]; V = V - N * (.030 * np.exp(-((np.abs(x) - .10) / .045) ** 2) * lisse(-1.02, -1.15, y) * lisse(-1.46, -1.36, y) * lisse(.08, .14, z))[:, None]; c = LI(V, RX, RC, .45 + .45 * bruit(V, 3.4, 2)); c = mx(c, T1(NR, n), .92 * g); c = mx(c, T1((.16, .08, .035), n), .6 * g * lisse(.90, .98, u)); c = mx(c, T1(NR * 1.6, n), .45 * lisse(.05, .18, z) * (1 - g) * lisse(.6, -.1, bruit(V, 2, 1))); return V, F, N, c
class Piege:
    """longue tête, deux mâchoires droites ouvertes à 180°, trois dents au bout, poils-détente entre elles ; avant = -Y"""
    def __init__(s):
        V, F, N, c = corps(); r = s.r = vide('odile'); r.rotation_mode = 'QUATERNION'; s.V0 = V; s.B = peau('corps', V, F, c, r, M_CU); s.t = vide('tete', r); MO = matiere('oeil_f', (.006, .005, .005), .2, Coat_Weight=.8); s.M = []; ft = np.array(f_tuyau(40, 12)); fd = np.array(f_tuyau(10, 8))
        for c_ in (-1, 1):
            bosse('oeil', (.040, .062, .055), MO, s.t, (c_ * .238, -1.24, .085), (0, c_ * .3, 0)); e = vide('mand', s.t); e.location = (c_ * .055, -1.485, .025); w = tuyau([(0, .05, 0), (0, -.25, .008), (c_ * .012, -.55, .010), (0, -.76, .0)], ([0, .08, .5, .85, 1], [.050, .056, .046, .052, .040]), 40, 12, (.72, 1)); peau('mand', w, ft, LI(w, RC, RX * .7, np.repeat(np.linspace(0, 1, 40), 12)), e, M_CU)
            for y_, z_, l in ((-.735, .035, .15), (-.755, -.005, .11), (-.735, -.040, .16)): w = tuyau([(0, y_ + .02, z_ * .4), (-c_ * l * .55, y_ - .015, z_), (-c_ * l, y_ + .010, z_ * 1.3)], ([0, .4, 1], [.034, .022, .004]), 10, 8); peau('dent', w, fd, T1(NR * 1.5, 80), e, M_CU)
            for j in range(9): y_ = -.16 - .055 * j; w = tuyau([(-c_ * .02, y_, 0), (-c_ * .05, y_, 0), (-c_ * .068, y_ - .01, 0)], ([0, .5, 1], [.014, .010, .002]), 10, 8); peau('dent', w, fd, T1(NR * 2, 80), e, M_CU)
            s.M.append((e, c_)); soies(s.t, [(c_ * .035, -1.50, .0)], [(c_ * .10, -1, .02)], np.array([.50]), .0060, matiere('detente', (.62, .42, .20), .35) if c_ < 0 else bpy.data.materials['detente'], .02)
        rq = np.random.default_rng(3); k_ = rq.choice(len(V), 330); soies(r, V[k_], N[k_] + np.array([0, .6, 0]), .04 + .08 * rq.random(330), .0030, matiere('duvet', (.55, .42, .26), .4), .1); s.T = Tuyaux(r, M_CU, 14, 9); s.A = Tuyaux(s.t, M_CU, 14, 8)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., tete=(0, 0), ouv=1., sol_=None, vol=0., amp=.26):   # ouv : 1 = mâchoires armées ; vol : pattes repliées
        s.r.rotation_quaternion = q; s.r.location = pos; piv = V3(0, -.70, .04); R = np.array((qz(tete[1]) @ qx(tete[0])).to_matrix()); V = s.V0.copy(); k = lisse(-.66, -.74, V[:, 1])[:, None]; V = V + ((V - piv) @ R.T + piv - V) * k; maj(s.B, V); s.t.matrix_local = Matrix.Translation(Vector(piv)) @ Matrix(R.tolist()).to_4x4() @ Matrix.Translation(-Vector(piv)); L = []; Rq = np.array(q.to_matrix())
        for e, c in s.M: e.rotation_euler = (0, 0, c * (.03 + 1.47 * ouv))
        for i, (y0, yp, xp) in enumerate(((-.52, -1.02, .70), (-.18, -.10, .92), (.10, 1.02, .84))):
            for c in (-1, 1):
                a, lv = foulee(pas + (.5 if (i + (c > 0)) % 2 else 0), amp, .16); h = V3(c * .09, y0, -.06); p = V3(c * xp, yp + a, -.62)
                if vol: p = p * (1 - vol) + V3(c * (xp * .72), yp * .75 + .16 * math.sin(9 * t + i + c), -.36 + .10 * math.sin(7 * t + 2 * i)) * vol
                else: p[2] = -.62 + lv
                g = genou(h, p, c, .36 + .10 * (i == 2), .06, .42); ch = g * .16 + p * .84 + V3(c * .01, 0, .08); L += segs([h, h + V3(c * .07, .0, -.05), g, ch, p + V3(c * .05, .05 * (i - .8), .0), p + V3(c * .13, .16 * (i - .8), -.01)], (.054, .048, .031, .020, .016))
        s.T.pose(L, lambda V, u, k_: LI(V, RX, RC, .55 + .3 * bruit(V, 5, 1))); A = []
        for c in (-1, 1): b = 1.9 * t + c * 1.3; e1 = V3(c * .42, -1.52, .52 + .05 * math.sin(b)); e2 = V3(c * (.66 + .10 * math.sin(1.3 * b)), -2.15, .34 + .16 * math.sin(1.7 * b + 1)); b0 = V3(c * .10, -1.34, .12); A.append(([tuple(b0), tuple((b0 + e1) / 2 + V3(c * .03, 0, .02)), tuple(e1)], ([0, .08, .8, 1], [.028, .020, .024, .022]), (1, 1))); A.append(([tuple(e1), tuple((e1 + e2) / 2 + V3(0, -.03, .08)), tuple(e2)], ([0, .1, .3, .5, .7, .9, 1], [.016, .021, .018, .021, .018, .020, .010]), (1, 1)))
        s.A.pose(A, lambda V, u, k_: LI(V, RC, RX, .5))
W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); relief = lambda x, y: .30 * bruit(W2(x, y), .45, 3).reshape(np.shape(x)) * lisse(1.6, 4, np.hypot(x, np.asarray(y) - .1)) + .035 * bruit(W2(x, y), 2.6, 5).reshape(np.shape(x)); rq = np.random.default_rng(12); FM_, FO, dc, la, C0 = litiere(PC, relief, rq)
ciel((.050, .072, .030), (.72, .92, .66), .95); lampe((-4.5, -5.0, 6), (0, -.3, .6), 2.2, 480, (1, .96, .86)); lampe((3.8, 4.6, 5), (0, 0, .6), 1.5, 900, (1, .92, .66)); lampe((-5, 3.5, 3), (0, 0, .6), 1.6, 260, (.78, .92, 1)); camera(PC, (2.2, 24)); cadre(FM_[:3], rq, PC['f'], dict(pose=[(1.55, -1.6, 1)], gros=[(-1.65, -1.65, 1)], saut=[(1.55, -1.65, 1)])[PLAN], 1.2)
AVANT = set(o.name for o in bpy.data.objects); B_ = Piege(); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    Z = .66
    if PLAN == 'saut':   # tête baissée, claquement contre le sol, envol en arrière en tournoyant (ralenti)
        if t < .6: b = E(t, (.1, 0), (.55, 1)); B_.pose(t, qx(.16 * b), (0, -.55, Z + .06 * b), .1 * t, (.50 * b, 0), 1.); return
        u = t - .6; B_.pose(t, qx(.16 - 2.9 * u) @ qy(.5 * u), (.10 * u, -.55 + 1.05 * u, Z + .06 + 1.7 * u - .75 * u * u), 0, (.50 * (1 - min(1, 3 * u)), 0), max(0., 1 - 40 * u), vol=min(1, 5 * u)); return
    v = .16 if PLAN == 'pose' else .03; B_.pose(t, qx(-.05), (0, (.22 if PLAN == 'pose' else 0) - v * t, Z + .012 * math.sin(2.1 * t)), v * t / (.52 / .62), (-.04 + .06 * math.sin(1.7 * t), .16 * math.sin(1.2 * t)), 1. - .02 * math.sin(3 * t) ** 2)
rendu(pose, ACTEURS)
