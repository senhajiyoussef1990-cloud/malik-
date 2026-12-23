# Kévin l'axolotl (Ambystoma mexicanum), canal de Xochimilco : python kevin.py sortie/ plan mode images   (ROSE=1 : forme rose d'élevage)
from base1 import *
studio.BR = (.105, .150, .060); ROSE = os.environ.get('ROSE') == '1'
PLANS = dict(
 pose=dict(cl='moyen', p=(-4.6, -7.6, 1.55), c=(.06, .22, .42), f=88, d=.055, fl=(-.1, -.7, .4), s=3),
 gros=dict(cl='gros', p=(-2.6, -6.6, 1.05), c=(-.02, -.70, .42), f=128, d=.050, fl=(-.05, -1.0, .4), s=4),
 nage=dict(cl='moyen', p=(-7.8, -4.8, 1.7), c=(0, .15, 1.02), f=80, d=.050, fl=(0, -.3, 1.0), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']
M_AX = matiere_attr('peau_a', .36, Subsurface_Weight=.35 if ROSE else .2, Subsurface_Radius=(.10, .04, .03), Subsurface_Scale=.5, Coat_Weight=.12, Coat_Roughness=.35); realiste(M_AX, 9, 42, 120, .42, .30, rug=.44)
M_NA = matiere_attr('voile_a', .40, Subsurface_Weight=.3, Alpha=.80); M_BR = matiere_attr('branchie', .45, Subsurface_Weight=.3, Subsurface_Radius=(.06, .02, .02))
FONC, OLIV, CREM = (A3(.60, .33, .29), A3(.72, .44, .38), A3(.78, .55, .48)) if ROSE else (A3(.040, .034, .018), A3(.115, .098, .045), A3(.24, .20, .10)); BRA = (A3(.42, .050, .060), A3(.66, .13, .13)) if ROSE else (A3(.060, .022, .018), A3(.150, .048, .036))
class Axolotl:
    """tête large et plate, sourire, trois paires de branchies en panache, petits yeux sans paupières, nageoire du cou au bout de la queue ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('axolotl'); r.rotation_mode = 'QUATERNION'
        def f(P):
            y = P[..., 1]; R = np.interp(y, [-1.30, -.70, -.35, .10, .45, .80, 1.3, 1.75], [.17, .155, .185, .195, .150, .110, .060, .012]); kx = np.interp(y, [-.7, .3, .8, 1.75], [1., 1.05, 1.5, 2.4]); d = (np.hypot(P[..., 0] * kx, P[..., 2] * np.interp(y, [.3, 1.0], [1.05, .80])) - R) * .75; d = np.maximum(d, np.maximum(-.75 - y, y - 1.75))
            d = smin(d, ell(P, (0, -.93, .010), (.300, .285, .135)), .10); d = smin(d, ell(P, (0, -1.13, -.005), (.215, .160, .100)), .08)
            for c in (-1, 1): d = smin(d, ell(P, (c * .205, -.72, .02), (.115, .15, .11)), .08); d = smin(d, ell(P, (c * .180, -1.075, .085), (.050, .055, .040)), .035)
            return d + .007 * np.exp(-((np.mod(y + .02, .105) - .052) / .013) ** 2) * (y > -.45) * (y < .55) * lisse(.03, .10, np.abs(P[..., 0]))
        s.V0, F = sculpte(f, (-.45, -1.42, -.30), (.45, 1.80, .32), .0155); V = s.V0; n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; s.N = normales(V, F)
        ta = bruit(V, 6.5, 4) * .6 + bruit(V, 15, 2) * .4; c = mx(T1(OLIV, n), T1(FONC, n), lisse(-.15, .35, ta)); c = mx(c, T1(CREM, n), .75 * lisse(.42, .62, bruit(V, 13, 8)) * lisse(-.05, .05, z)); c = mx(c, T1(CREM * (1. if ROSE else .85), n), .8 * lisse(-.02, -.12, z))
        zb = -.020 + .055 * lisse(.13, .27, x) - .012 * lisse(.12, 0, x); bo = np.exp(-((z - zb) / .0075) ** 2) * lisse(-.84, -.90, y); V[:] -= s.N * (.013 * bo)[:, None]; c = mx(c, T1(FONC * (.55 if ROSE else .3), n), .75 * bo); s.go = lisse(.0, -.08, z) * np.exp(-((y + .85) / .22) ** 2); s.B = peau('corps', V, F, c, r, M_AX)
        # voile : dos, dessus et dessous de la queue
        m, h = 150, 9; yy = np.linspace(-.50, 1.93, m); hd = np.interp(yy, [-.5, -.2, .4, .9, 1.4, 1.75, 1.93], [0, .035, .10, .185, .20, .12, .0]); hb = np.interp(yy, [.42, .60, .9, 1.35, 1.75, 1.93], [0, .05, .13, .155, .09, 0]); Rz = np.interp(yy, [-.7, -.35, .10, .45, .80, 1.3, 1.75, 1.93], [.15, .18, .186, .150, .125, .070, .012, 0]) * .93; v = np.linspace(0, 1, h)[:, None]; L = []
        for sg, H_ in ((1, hd), (-1, hb)): zz = sg * (Rz[None] + H_[None] * v); L.append(np.stack([.006 * np.sin(yy * 34)[None] * v, np.tile(yy, (h, 1)) + .05 * v * (H_[None] > .01), zz], -1).reshape(-1, 3))
        fq = np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(h - 1) for j in range(m - 1)]); s.W0 = np.concatenate(L); cw = mx(T1(OLIV, len(s.W0)), T1(FONC, len(s.W0)), lisse(-.1, .5, bruit(s.W0, 7, 3))) * (1 + .08 * np.cos(s.W0[:, 1] * 60))[:, None]; s.W = peau('voile', s.W0, np.concatenate([fq, fq + m * h]), cw, r, M_NA); s.W.modifiers.new('e', 'SOLIDIFY').thickness = .006
        # branchies : tige et deux rangs de filaments
        s.G = []; rq = np.random.default_rng(5); ft, ff = np.array(f_tuyau(12, 7)), np.array(f_tuyau(6, 4))
        for c in (-1, 1):
            for i, (ya, za, lg, inc) in enumerate(((-.80, .060, .42, .95), (-.70, .050, .52, .55), (-.60, .025, .48, .15))):
                e = vide('branchie', r); e.location = (c * (.235 - .02 * i), ya, za); dr = V3(c * .80, .62, inc); dr /= np.linalg.norm(dr); P = [(0, 0, 0), tuple(dr * lg * .5 + V3(0, 0, .035)), tuple(dr * lg + V3(0, .10, -.02))]; V = [tuyau(P, ([0, .5, 1], [.030, .017, .005]), 12, 7)]; F = [ft]; C = [T1(OLIV * .45 if not ROSE else CREM * .8, len(V[0]))]; k = len(V[0]); ax = bezier(P, 40); up = np.cross(dr, V3(0, 1, .2)); up /= np.linalg.norm(up)
                for q in range(150): u = .10 + .88 * rq.random(); b = ax[int(u * 39)]; sg = 1 if q % 2 else -1; d = sg * up * .9 + (V3(0, 0, .5) if q % 5 == 0 else 0) + dr * (.35 + .5 * rq.random()) + rq.normal(size=3) * .30 + V3(0, .25, 0); d /= np.linalg.norm(d); l = (.125 - .06 * abs(u - .45)) * (.7 + .5 * rq.random()); w = tuyau([tuple(b), tuple(b + d * l * .5), tuple(b + d * l + V3(0, .03, -.02))], ([0, 1], [.0085, .0035]), 6, 4); V.append(w); F.append(ff + k); k += len(w); C.append(T1(BRA[0] * (1 - u) + BRA[1] * u, len(w)) * (.75 + .5 * rq.random()))
                peau('branchie', np.concatenate(V), np.concatenate(F), np.concatenate(C), e, M_BR); s.G.append((e, c, i))
        MO = matiere('oeil_n', (.004, .004, .005), .05, Coat_Weight=1.); MI = matiere('iris_a', (.19, .135, .035) if not ROSE else (.42, .20, .18), .2, Metallic=.3)
        for c in (-1, 1): bosse('iris', (.017, .032, .032), MI, r, (c * .208, -1.085, .098), (0, c * -.45, c * .35)); bosse('oeil', (.017, .025, .025), MO, r, (c * .2115, -1.088, .100), (0, c * -.45, c * .35)); bosse('narine', (.007, .006, .006), MO, r, (c * .085, -1.283, .020))
        s.T = Tuyaux(r, M_AX, 26, 12)
    def onde(s, V, y0, t, f, A, ph=0.): return A * np.clip((y0 + .75) / 2.5, 0, 1) ** 1.6 * np.sin(2 * np.pi * f * t - 3.3 * y0 + ph)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), f=.25, A=.05, nage=0., pas=None, gorge=0., bouffee=0.):   # pas : phase de marche ; bouffee : battement des branchies
        s.r.rotation_quaternion = q; s.r.location = pos; dx = lambda y: s.onde(None, np.asarray(y, float), t, f, A)
        V = s.V0 + s.N * (.020 * gorge * s.go)[:, None]; V[:, 0] += dx(V[:, 1]); maj(s.B, V); W = s.W0.copy(); W[:, 0] += dx(W[:, 1] + .02) + .02 * np.sin(5 * W[:, 1] - 3 * t) * np.abs(W[:, 2]) / .3; maj(s.W, W)
        for e, c, i in s.G: g = .07 * math.sin(1.3 * t + i + c) + .55 * bouffee; e.rotation_euler = (g * .35, .06 * math.sin(1.7 * t + 2 * i) * c, c * (.30 * nage + g))
        L = []; so = -.275
        for k, (c, y, av) in enumerate(((-1, -.48, 1), (1, -.48, 1), (-1, .42, 0), (1, .42, 0))):
            h = V3(c * .11 + float(dx(y)), y, -.06); ph = 0 if pas is None else 2 * math.pi * (pas + (0, .5, .5, 0)[k]); av_ = .13 * math.cos(ph) if pas is not None else (.03, -.05, .04, -.02)[k]; lev = max(0, .07 * math.sin(ph)) if pas is not None else 0
            m0 = V3(c * .40, y - (.10 if av else -.06) - av_, so + .02 + lev); m1 = V3(c * .24, y + .34, -.13 + .02 * math.sin(3 * t + k)); m = m0 * (1 - nage) + m1 * nage; cd = (h + m) / 2 + V3(c * .07, (.07 if av else -.09) * (1 - nage), .045); L.append(([h, tuple(cd), tuple(m)], ([0, .15, .5, .9, 1], [.050, .062, .050, .036, .030]), (1, 1)))
            d0 = V3(c * .55, -1, 0) if nage < .5 else V3(c * .15, 1, -.1); d0 /= np.linalg.norm(d0); l0 = V3(-d0[1], d0[0], 0); nb = 4 if av else 5
            for i in range(nb): w = (i / (nb - 1) - .5) * 1.7; d = d0 * math.cos(w) + l0 * math.sin(w); lg = .15 * (1 - .35 * abs(w)); e = m + d * lg; e[2] = e[2] - .012 if nage < .5 else e[2]; L.append(([tuple(m), tuple(m + d * lg * .55 + V3(0, 0, .012)), tuple(e)], ([0, .3, 1], [.020, .015, .008]), (1, .8)))
            if nb == 4: L.append(L[-1])
        s.T.pose(L, lambda V, u, k: mx(T1(OLIV, len(V)), T1(FONC, len(V)), lisse(-.1, .4, bruit(V, 9, 3))))
# ---------------------------------------------------------------- fond du canal
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); return .09 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .8, 3).reshape(np.shape(x)) * lisse(.6, 2.4, np.hypot(x, y)) + .02 * np.sin(3 * x + 2 * y) + .05 * np.clip(y - 3, 0, 9)
rq = np.random.default_rng(9); M_VA = matiere_attr('vase', .95); grain(M_VA, 45, .8); brume(M_VA); sol(relief, 26, 190, lambda V: mx(T1((.050, .040, .020), len(V)), T1((.092, .076, .040), len(V)), .5 + .5 * bruit(V, 4, 1)), M_VA, 4.)
M_VG = m_vegetal('vg', .45, .4); TA = [(.055, .130, .022), (.10, .18, .035), (.15, .20, .05)]; CE = [ceratophylle(M_VG, rq, TA) for _ in range(4)]; BA = [(.13, .085, .040), (.19, .13, .065), (.085, .060, .032)]; M_FM = m_vegetal('fm', .8, .12); FM = [feuille_morte(rq, BA[i % 3], M_FM) for i in range(9)]
for i in range(330):   # cératophylle : tiges plumeuses qui montent
    y = 1.6 + 10 * rq.random(); x = (rq.random() - .5) * (6 + y * 1.3); o = inst(CE[rq.integers(4)], (x, y, float(relief(x, y)) - .05), (1.05 + .35 * rq.random(), .3 * rq.normal(), 6.28 * rq.random()), 1.4 + 2.4 * rq.random())
for i in range(26): x = (-1) ** i * (1.7 + 2.5 * rq.random()); y = -1 + 4 * rq.random(); inst(CE[rq.integers(4)], (x, y, float(relief(x, y)) - .03), (1.0 + .4 * rq.random(), 0, 6.28 * rq.random()), .7 + .7 * rq.random())
for i in range(330): x, y = rq.normal() * 3, -3.5 + 9 * rq.random(); r_ = math.hypot(x, y); inst(FM[rq.integers(9)], (x, y, float(relief(x, y)) + .012 + .03 * rq.random() * (r_ > 1.2)), (.15 * rq.normal(), .15 * rq.normal(), 6.28 * rq.random()), .16 + .24 * rq.random())
if PLAN == 'nage':
    for i in range(230): x, y = 2.2 + 11 * rq.random(), -2.5 + 10 * rq.random(); inst(CE[rq.integers(4)], (x, y, float(relief(x, y)) - .05), (1.05 + .35 * rq.random(), .3 * rq.normal(), 6.28 * rq.random()), 1.4 + 2.6 * rq.random())
M_RA = mat_nu(m_mele('racine', (.055, .030, .016), (.17, .095, .050)), .9); brume(M_RA)
for i in range(70):   # rideau de racines de saule au bord du canal
    x = -5.5 + 9.5 * rq.random(); y = 5.5 + 3.5 * rq.random(); tronc_([(x, y, 6), (x + .25 * rq.normal(), y, 3.4), (x + .5 * rq.normal(), y - .3, 1.2 + rq.random()), (x + .8 * rq.normal(), y - .4, .1 + .8 * rq.random())], .035 + .04 * rq.random() ** 2, .008, M_RA, 26, 6, .15)
tronc_([(1.3, 1.15, .06), (2.6, 1.0, .20), (4.6, .6, .55)], .10, .15, M_RA, 50, 14, .2); n = 9000; x = (rq.random(n) - .5) * 12; y = -3 + 9 * rq.random(n); g = (bruit(np.c_[x, y, x * 0], .9, 6) > .15) & (np.hypot(x, y) > .9); x, y = x[g], y[g]; herbes(x, y, relief(x, y), .04 + .08 * rq.random(len(x)), TA, M_VG, rq, .005, 1., 'algue')
neige(330, (9, 9, 4), (-5, -6, .15), .003, .009, (.30, .34, .18), rq); ciel((.040, .060, .018), (.44, .54, .22), .95); soleil_eau(1.5, (1, .98, .66), (.40, -.35, 0), 1.3); lampe((-4, -6, 5), (0, 0, .4), 2.8, 230, (1, 1, .84)); lampe((3.5, 4, 4.5), (0, 0, .5), 1.7, 520, (.85, 1, .55)); camera(PC, (1.0, 11.5)); cadre(CE, rq, PC['f'], dict(pose=[(1.12, -1.0, 5), (-1.15, .9, 3)], gros=[(1.15, -.9, 4)], nage=[(-1.12, -1.05, 5)])[PLAN], .75)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); A_ = Axolotl(); A_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def pose(t):
    bf = E(t, (.5, 0), (.62, 1), (.95, 0)) + .8 * E(t, (1.9, 0), (2.0, 1), (2.35, 0)); go = E(t, (1.2, 0), (1.45, 1), (1.6, 0))
    if PLAN == 'nage': A_.pose(t, qz(.10) @ qx(.06), (0, .9 - .75 * t, 1.02 + .05 * math.sin(2 * t)), f=1.25, A=.34, nage=1., bouffee=0); return
    if PLAN == 'pose': A_.pose(t, qz(.42), (0, 0, .30), f=.18, A=.10, gorge=go, bouffee=bf); return
    A_.pose(t, qz(-.02 + .05 * math.sin(.8 * t)), (0, 0, .30 + .008 * math.sin(1.4 * t)), f=.18, A=.05, gorge=go, bouffee=bf)
rendu(pose, ACTEURS)
