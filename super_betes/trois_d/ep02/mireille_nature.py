# Mireille, pieuvre mimétique, sur un fond de sable d'Indonésie : python mireille_nature.py sortie/ plan mode images
from peaux import *
from nature import *
import studio
T0 = (0., 0., .30)
PLANS = dict(
 m_vide=dict(cl='large', p=(-.8, -12.5, 2.3), c=(.25, 0, .55), f=58, d=.05, fl=(0, -.1, .3), s=31, act='M', tr=T0),
 m_caillou=dict(cl='gros', p=(-1.4, -7.6, 1.7), c=(.32, 0, .42), f=84, d=.05, fl=(0, -.3, .4), s=32, act='P', ro=((0, 0, .50), (11, 5, 1.6), (15, -5, 2.)), co=((0, 0, .8),)),
 m_yeux=dict(cl='gros', p=(-1.5, -6.6, 1.05), c=(.0, 0, .30), f=118, d=.045, fl=(0, -.12, .3), s=31, act='M', tr=T0),
 m_sort=dict(cl='moyen', p=(-1.2, -9.6, 2.4), c=(.0, 0, .34), f=76, d=.05, fl=(0, -.2, .3), s=31, act='M', tr=T0),
 m_enfouit=dict(cl='moyen', p=(1.4, -9.0, 2.2), c=(.0, 0, .34), f=80, d=.05, fl=(0, -.2, .3), s=31, act='M', tr=T0, contre=-1),
 m_marche=dict(cl='moyen', p=(-1.0, -10.4, 2.1), c=(-.1, 0, .42), f=74, d=.05, fl=(0, -.2, .5), s=33, act='M', co=((0, 0, 2.2),)),
 m_large=dict(cl='large', p=(-2.4, -13.2, 3.3), c=(.0, 1.4, .55), f=42, d=.04, fl=(0, 0, .4), s=34, act='M', co=((0, 0, 2.6),)),
 m_gros=dict(cl='gros', p=(-2.3, -5.6, 1.55), c=(-.06, -.05, .60), f=116, d=.045, fl=(-.12, -.30, .72), s=33, act='M', co=((0, 0, 2.2),)),
 m_face=dict(cl='gros', p=(.5, -7.2, 1.15), c=(.0, 0, .46), f=92, d=.045, fl=(0, -.3, .6), s=36, act='M', co=((0, 0, 2.2),)),
 m_change=dict(cl='moyen', p=(-1.6, -8.4, 3.0), c=(-.05, 0, .36), f=84, d=.05, fl=(-.05, -.2, .5), s=37, act='M', co=((0, 0, 2.2),)),
 m_rasc=dict(cl='moyen', p=(-1.0, -11.0, 1.55), c=(-.10, 0, 1.30), f=52, d=.05, fl=(0, -.2, 1.4), s=38, act='M'),
 m_rascg=dict(cl='gros', p=(-1.9, -6.6, 1.75), c=(-.05, 0, 1.38), f=80, d=.045, fl=(0, -.3, 1.5), s=39, act='M'),
 m_sole=dict(cl='moyen', p=(-.8, -9.6, 2.9), c=(-.2, 0, .30), f=74, d=.05, fl=(0, -.1, .3), s=40, act='M', co=((0, 0, 2.4),)),
 m_solep=dict(cl='moyen', p=(-1.2, -4.6, 5.8), c=(.25, .05, .2), f=70, d=.05, fl=(0, -.1, .3), s=41, act='M', co=((0, 0, 2.4),)),
 m_serp=dict(cl='moyen', p=(-.6, -11.0, 1.35), c=(.0, 0, .62), f=57, d=.05, fl=(0, -.1, .3), s=42, act='M', tr=T0),
 m_serpg=dict(cl='gros', p=(3.2, -6.0, 1.25), c=(1.55, -.1, .30), f=96, d=.045, fl=(1.5, -.2, .3), s=42, act='M', tr=T0),
 m_approche=dict(cl='moyen', p=(-.6, -11.0, 2.0), c=(.35, 0, .72), f=62, d=.05, fl=(0, -.2, .6), s=43, act='MP', co=((0, 0, 2.2),)),
 m_poisson=dict(cl='gros', p=(-1.3, -6.0, 1.45), c=(-.02, 0, 1.28), f=170, d=.045, fl=(-.02, -.05, 1.3), s=44, act='P'),
 m_fuite=dict(cl='moyen', p=(.3, -11.0, 1.7), c=(.45, 0, 1.30), f=60, d=.05, fl=(0, -.2, 1.4), s=45, act='MP', contre=-1),
 m_fuites=dict(cl='moyen', p=(.4, -11.0, 1.7), c=(.10, 0, .62), f=58, d=.05, fl=(0, -.1, .4), s=46, act='MP', tr=T0, contre=-1),
 m_dos=dict(cl='moyen', p=(3.4, -7.0, 4.4), c=(-.05, .05, .30), f=70, d=.05, fl=(0, 0, .5), s=47, act='M', co=((0, 0, 2.2),)))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ACT = PC['act']; rq = np.random.default_rng(PC['s']); LEG_ = 'LEGER' in os.environ
import lembeh
relief = lembeh.terrain(PC); dc_, la_, z1 = lembeh.decor(PC, relief, rq); zs = lambda x, y: relief(np.asarray(x, float), np.asarray(y, float)) if np.ndim(x) else float(np.ravel(relief(np.array([x]), np.array([y])))[0])
AVANT = set(o.name for o in bpy.data.objects); exec(open('pieuvre_n.py').read())
if 'P' in ACT: exec(open('poisson_n.py').read())
M_ = PieuvreN(1. if PLAN in ('m_sole', 'm_solep') else 0.) if 'M' in ACT else None; P_ = Demoiselle(.60) if 'P' in ACT else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion()
def pose(t): globals()['_' + PLAN](t)
def oeil_(t, *K): a = 0.; return K[0][1] if len(K) == 1 else E(t, *[(x, y) for x, y in K])
def vers(x0, y0, cap, amp=.10): u = V3(math.sin(cap), -math.cos(cap), 0); w = V3(u[1], -u[0], 0); return lambda d: (x0 + u[0] * d + w[0] * amp * math.sin(1.1 * d), y0 + u[1] * d + w[1] * amp * math.sin(1.1 * d), cap + .12 * math.sin(1.1 * d + .6))
def marche(t, x0, y0, cap, v=.34, k=1., reg=None, **a): d = v * t + .05 * math.sin(2.2 * t); q, pos, B = ramper(t, vers(x0, y0, cap), zs, d=d, **a); M_.pose(t, q, pos, B, k, reg or (.12 * math.sin(.7 * t), .06 * math.sin(.9 * t)), bob=.05 * math.sin(1.9 * t))
def _m_marche(t): marche(t, .75, 0, -1.45)
def _m_large(t): marche(t, 1.0, .2, -1.25, .40)
def _m_dos(t): marche(t, .45, .1, -1.75, .32)
def _m_face(t): marche(t, .05, .45, .10, .20, L=3.2, h=.34)
def pose_sable(t, x, y, cap, k=1., h=.27, reg=(0, 0), bob=0., tang=.22):   # posée, bras étalés, à peine mobiles
    pos = V3(x, y, zs(x, y) + h + .010 * math.sin(1.9 * t)); q = qz(cap + .03 * math.sin(.6 * t)) @ qx(tang); R = np.array(q.to_matrix()); M_.pose(t, q, pos, [(raccord(au_fond(i, 2, (x, y), cap, t, zs, L=LB * .92), racine(i, R, pos), pos), V3(0, 0, -1)) for i in range(8)], k, reg, bob=bob + .03 * math.sin(1.7 * t))
def _m_gros(t): r = E(t, (.9, 0), (1.1, .35), (2.4, .35), (2.6, -.25)); pose_sable(t, 0, 0, -.50, 1., .30, (r, .05 * math.sin(1.3 * t)))
def _m_change(t): pose_sable(t, 0, 0, -.65, E(t, (1.7, 0.), (3.2, 1.)), .24 + .06 * E(t, (1.7, 0), (3.1, 1)), (.2 * math.sin(.8 * t), 0))
def terrier(t, h, ex, k=1., reg=(0, 0), cap=-.25, tang=-.05, n=1, serp=None):   # dans son trou : h hauteur du corps, ex(i) : sortie de chaque bras 0..1
    pos = V3(0, 0, h + .014 * math.sin(1.8 * t)); q = qz(cap) @ qx(tang); R = np.array(q.to_matrix()); B = []; fo = lisse(.0, .22, h)
    for i in range(8):
        e = ex(i); X = serp(i) if serp and serp(i) is not None else au_fond(i, n, (0, 0), cap, t, zs); b = racine(i, R, pos); o = X[0].copy(); dr = o - pos; dr[2] = 0; dr /= np.linalg.norm(dr) + 1e-9; Y = np.concatenate([bezier([tuple(V3(*(dr * .06)[:2], -.75 - .5 * (i % 3))), tuple(dr * .10 + V3(0, 0, -.35)), tuple(dr * .22 + V3(0, 0, .06)), tuple(dr * .40 + V3(0, 0, .235)), tuple(X[int(np.searchsorted(SB_, .70))])], 60), X[int(np.searchsorted(SB_, .72)):]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Y, axis=0), axis=1))]; c0 = 1.15; sg = c0 - .20 - (1 - e) * (LB + .2) + SB_; Z = np.stack([np.interp(np.clip(sg, 0, L[-1]), L, Y[:, j]) for j in range(3)], 1); bas = sg < 0; Z[bas] = V3(*(dr * .06)[:2], -.75) + np.c_[.05 * np.cos(9 * sg[bas]), .05 * np.sin(9 * sg[bas]), .25 * sg[bas]]
        if fo > 0: G = raccord(X, b, pos); Z = Z * (1 - fo) + G * fo if e > .98 else Z
        Z[0] = b if e > .9 else Z[0]; B.append((lissage(Z, 7), V3(0, 0, -1)))
    M_.pose(t, q, pos, B, k, reg)
def _m_vide(t): terrier(t, E(t, (0, -.62), (1.3, -.62), (2.0, -.20), (3.6, -.20), (3.9, -.42)), lambda i: 0., .6)
def _m_yeux(t): terrier(t, E(t, (0, -.52), (.5, -.52), (1.2, -.13), (2.9, -.13), (3.1, -.24), (3.9, -.24), (4.2, -.10)), lambda i: .30 * E(t, (1.6 + .2 * i, 0), (2.6 + .2 * i, 1)) if i in (0, 6) else 0., .85, (E(t, (1.3, 0), (1.45, .5), (2.2, .5), (2.35, -.45), (3.2, -.45), (3.4, .1)), 0))
def _m_sort(t): terrier(t, E(t, (0, -.16), (.9, -.16), (2.9, .24)), lambda i: E(t, (.0 + .13 * (i * 3 % 8), .12), (1.9 + .13 * (i * 3 % 8), 1.)), 1., (.2 * math.sin(1.1 * t), 0), tang=.05 + .12 * E(t, (1.5, 0), (3., 1)))
def _m_enfouit(t): t_ = 3.3 - t; terrier(t, E(t_, (.2, -.75), (1.0, -.16), (2.9, .24)), lambda i: E(t_, (.3 + .13 * (i * 3 % 8), 0), (2.0 + .13 * (i * 3 % 8), 1.)), E(t, (0, 1), (1.6, .55)), (.2 * math.sin(1.1 * t), 0), cap=.35, tang=.05 + .12 * E(t_, (1.5, 0), (3., 1)))
def rascasse(t, x, y, z, cap, k, reg=(0, 0), kl=1., bat=1.):   # rascasse volante : bras raides, ouverts en éventail, au-dessus du fond
    q = qz(cap) @ qx(-.04 + .03 * math.sin(1.4 * t)); pos = V3(x, y, z + .05 * math.sin(1.6 * t)); R = np.array(q.to_matrix()); B = []; u = SB_ / LB; Lb = 2.45
    for i in range(8):
        j = min(i, 7 - i); sgn = 1 if i < 4 else -1; el = (-.12, .42, .98, -.62)[j] + .05 * math.sin(1.9 * t + i); d1 = V3(sgn * math.cos(el) * .95, (-.50, -.12, .26, .42)[j], math.sin(el)); d0 = V3(sgn * .22, 1., -.10 + .10 * j); d = d0 * (1 - k) + d1 * k; d /= np.linalg.norm(d); b = racine(i, np.eye(3), V3(0, 0, 0)); X = b + d[None] * (u * Lb)[:, None] + V3(0, 0, 1)[None] * (.16 * np.sin(u * 3.1) - .42 * u ** 2.2 * (1 - .5 * math.sin(el)))[:, None] * k + V3(0, 1, 0)[None] * ((.10 + .20 * math.sin(2.2 * t + .8 * i) * bat) * u ** 2)[:, None] + V3(1, 0, 0)[None] * (.06 * np.sin(5 * u - 2.6 * t + i) * u)[:, None]; B.append((X @ R.T + pos, R @ V3(0, .35, -1)))
    M_.pose(t, q, pos, B, kl, reg)
def _m_rasc(t): rascasse(t, .55 - .24 * t, 0, .72 + .62 * E(t, (0, 0), (1.3, 1)), -.62, E(t, (.35, 0), (1.25, 1)))
def _m_rascg(t): rascasse(t, .10 - .06 * t, 0, 1.22, -.45, 1., (.25 * math.sin(.9 * t), 0))
def sole(t, x, y, cap, v=1.):   # poisson plat : bras serrés vers l'arrière, corps en feuille qui ondule au ras du sable
    q = qz(cap); u_ = V3(math.sin(cap), -math.cos(cap), 0); p = V3(x, y, 0) + u_ * v * t; pos = V3(p[0], p[1], zs(p[0], p[1]) + .19 + .025 * math.sin(3 * t)); R = np.array(q.to_matrix()); B = []; u = SB_ / LB; Lb = 2.35
    for i in range(8): j = 3 - min(i, 7 - i); sgn = 1 if i < 4 else -1; b = racine(i, np.eye(3), V3(0, 0, -.02)); yy = b[1] + (Lb - b[1] * .6) * u; pr = np.sin(np.pi * np.clip(.24 + .74 * u, 0, 1)) ** .75; tx = sgn * (.055 + .128 * j) * pr * 1.05; k = lisse(0, .17, u); xx = b[0] * (1 - k) + tx * k + sgn * .16 * np.sin(np.pi * np.clip(u / .17, 0, 1)) * (j > 1); on = .085 * np.sin(4.4 * yy - 7.5 * t) * (.25 + 1.1 * u); X = np.stack([xx, yy, b[2] * (1 - k) + (.012 * (3 - j) - .05) * k + on], 1); B.append((X @ R.T + pos, V3(0, 0, -1)))
    M_.pose(t, q, pos, B, 1., (0, 0), souffle=.6)
def _m_sole(t): sole(t, 2.3, .1, -1.50, 1.05)
def _m_solep(t): sole(t, 1.6, -.2, -1.35, .62)
def serpent(t):   # deux bras rayés, tendus en sens opposés, ondulent comme un serpent de mer
    def s_(i):
        if i not in (1, 6): return None
        c = 1 if i == 1 else -1; s = np.maximum(0, SB_ - .62); r = .52 + s * .93; am = .17 * lisse(.0, .9, s) * (1 - .25 * s / LB); y = -.12 + am * np.sin(4.4 * s - 4.2 * t * 1. + (0 if c > 0 else 1.2)) - .10 * s * .3; x = c * r; z = zs(x, y) + rayon(SB_) + .035 + .06 * (1 + np.sin(3.0 * s - 3.1 * t)) * lisse(.2, 1.2, s) + .16 * lisse(2.3, 2.9, s); return np.c_[x, y, z]
    return s_
def _m_serp(t, k=None): terrier(t, -.12, lambda i: (k or E(t, (.1, .30), (1.9, 1.))) if i in (1, 6) else 0., 1., (.3 * math.sin(.9 * t), 0), cap=0., serp=serpent(t))
def _m_serpg(t): _m_serp(t, 1.)
def nage(t, p, cap, f=2.6, amp=1., tang=0.): P_.pose(t, qz(cap) @ qx(tang), V3(*p) + V3(0, 0, .035 * math.sin(3.1 * t)), f=f, amp=amp)
def _m_approche(t): marche(t, -.15, 0, -1.50, .22); k = E(t, (0, 0), (2.6, 1)); nage(t, (3.0 - 1.35 * k + .05 * math.sin(1.7 * t), -.15, 1.30 - .12 * k), -1.45 + .06 * math.sin(2 * t), 2.4, 1.)
def _m_poisson(t): nage(t, (.06 * math.sin(1.1 * t), .0, 1.30), -1.12 + .16 * math.sin(.9 * t), 1.9, .55, .05 * math.sin(1.3 * t))
def _m_caillou(t): k = E(t, (0, 0), (1.5, 1)); nage(t, (2.15 - 1.18 * k, -.80, .60 - .10 * k), -1.35 + .35 * E(t, (1.6, 0), (2.0, 1)), 2.2, .8, .18 * k)
def fuit(t, tf, p0, z0):   # arrive, freine net, fait demi-tour et file
    k = E(t, (0, 0), (tf, 1)); v = max(0, t - tf - .22); dt = E(t, (tf + .02, 0), (tf + .20, 1)); return (p0[0] - 1.5 * k + 2.4 * v + 5 * v * v, p0[1] - .25 * v, z0 + .30 * v), -1.45 + 3.0 * dt, 2.4 + 5 * (t > tf + .1), 1. + .7 * (t > tf + .1)
def _m_fuite(t): p, c, f, a = fuit(t, 1.25, (3.55, -.25), 1.45); nage(t, p, c, f, a); rascasse(t, -.75, 0, 1.0 + .25 * E(t, (.5, 0), (1.3, 1)), .95, E(t, (.55, .15), (1.15, 1)))
def _m_fuites(t): p, c, f, a = fuit(t, 1.5, (3.9, -.55), 1.10); nage(t, p, c, f, a); terrier(t, -.12, lambda i: E(t, (.1, .35), (1.4, 1.)) if i in (1, 6) else 0., 1., (.4, 0), cap=.2, serp=serpent(t))
rendu(pose, ACTEURS, marge=.08)
