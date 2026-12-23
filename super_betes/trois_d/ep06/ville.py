# Vieille ville d'Europe vue des toits : maisons à fenêtres et volets, toits de tuiles ou d'ardoise, cheminées, clocher, arbres
from base1 import *
def _q(V, F, C, p, u, v, c): k = len(V); V += [tuple(p), tuple(p + u), tuple(p + u + v), tuple(p + v)]; F.append((k, k + 1, k + 2, k + 3)); C += [c] * 4
def _boite(V, F, C, p, a, b, h, c): X, Y, Z = V3(a, 0, 0), V3(0, b, 0), V3(0, 0, h); p = V3(*p); _q(V, F, C, p, X, Z, c); _q(V, F, C, p + X, Y, Z, c); _q(V, F, C, p + X + Y, -X, Z, c); _q(V, F, C, p + Y, -Y, Z, c); _q(V, F, C, p + Z, X, Y, c)
def maison(rq, mm, mt):
    L, l, h = 1.3 + 1.3 * rq.random(), 1.1 + .5 * rq.random(), 1.5 + 1.3 * rq.random(); mur = np.array([(.62, .53, .40), (.70, .64, .54), (.58, .43, .29), (.66, .50, .38), (.55, .50, .43)][rq.integers(5)]); V, F, C = [], [], []; _boite(V, F, C, (-L / 2, -l / 2, 0), L, l, h, tuple(mur)); vo = np.array([(.10, .16, .20), (.20, .10, .07), (.14, .18, .12), (.42, .40, .36)][rq.integers(4)])
    for sg in (-1, 1):
        for i in range(int(L / .42)):
            for j in range(int(h / .55)):
                x = -L / 2 + .16 + i * .42; z = .16 + j * .55; y = sg * (l / 2 + .006); _q(V, F, C, V3(x, y, z), V3(.13, 0, 0), V3(0, 0, .27), (.030, .035, .045)); [_q(V, F, C, V3(x + d, y * 1.004, z - .01), V3(.066, 0, 0), V3(0, 0, .29), tuple(vo)) for d in (-.072, .136)]
    o1 = maille_c('murs', V, F, C, mm); V, F, C = [], [], []; e, ht = .09, l * (.42 + .16 * rq.random()); te = np.array([(.25, .085, .045), (.20, .075, .045), (.075, .085, .105), (.27, .125, .070)][rq.integers(4)]); n = 26
    for sg in (-1, 1):   # pans de toit ondulés comme des tuiles
        k = len(V); X = np.linspace(-L / 2 - e, L / 2 + e, n * 3); T = np.linspace(0, 1, 9)
        for i, t in enumerate(T):
            for x in X: V.append((x, sg * (l / 2 + e) * (1 - t), h - .05 + ht * t + .012 * math.sin(x * 60) + .012 * (i % 2))); C.append(tuple(te * (.75 + .5 * rq.random())))
        F += [(k + i * len(X) + j, k + i * len(X) + j + 1, k + (i + 1) * len(X) + j + 1, k + (i + 1) * len(X) + j) for i in range(8) for j in range(len(X) - 1)]
    for s_ in (-1, 1): k = len(V); V += [(s_ * L / 2, -l / 2, h), (s_ * L / 2, l / 2, h), (s_ * L / 2, 0, h + ht)]; F.append((k, k + 1, k + 2)); C += [tuple(mur)] * 3
    for i in range(1 + rq.integers(2)): _boite(V, F, C, (-L / 2 + .2 + rq.random() * (L - .5), -.08, h + ht * .75), .20, .15, .36, (.30, .17, .12)); x_ = V[-1][0]; _boite(V, F, C, (x_ + .03, -.02, h + ht * .75 + .36), .06, .06, .09, (.36, .15, .08))
    return o1, maille_c('toit', V, F, C, mt)
def ville(C0, dc, la, z0, rq, q0=10, q1=70, n=170, ech=2.2, larg=1.5, clocher=None):
    mm = realiste(matiere_attr('murs', .85), 1.2, 6, 20, .25, .5); mt = realiste(matiere_attr('tuiles', .8), 1.5, 9, 30, .35, .7); brume(mm); brume(mt); H = [maison(rq, mm, mt) for _ in range(9)]
    for i in range(n): q = q0 + (q1 - q0) * rq.random() ** 1.25; p = C0 + dc * q + la * (rq.random() - .5) * (q * larg + 6); a = .25 * rq.normal() + (1.57 if rq.random() < .35 else 0) + math.atan2(la[1], la[0]); e = ech * (.85 + .35 * rq.random()); [inst(m, (p[0], p[1], z0 + .5 * rq.normal()), (0, 0, a), e) for m in H[rq.integers(9)]]
    M_VG = m_vegetal('arbres_v', .5, .35); RA = [rameau(M_VG, rq, [(.055, .105, .030), (.085, .140, .040), (.13, .17, .05)], 15, 1., (.20, .085), (.14, .11, .08), .2, .95) for _ in range(4)]
    for i in range(int(n * .12)): q = q0 + (q1 - q0) * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (q * larg); buisson(p[0], p[1], z0 + 2.2, 2.4, 2.8, RA, rq, 60, 1.5)
    if clocher:
        q, w, h = clocher; p = C0 + dc * q + la * w; V, F, C = [], [], []; st = (.52, .47, .38); a = 1.7; _boite(V, F, C, (-a, -a, 0), 2 * a, 2 * a, h * .55, st); [_q(V, F, C, V3(x, -a - .02, z), V3(.7, 0, 0), V3(0, 0, 2.2), (.03, .03, .035)) for z in (h * .30, h * .42) for x in (-1.0, .3)]; [_q(V, F, C, V3(-a - .02, x, z), V3(0, .7, 0), V3(0, 0, 2.2), (.03, .03, .035)) for z in (h * .30, h * .42) for x in (-1.0, .3)]; k = len(V); V += [(a * 1.12 * math.cos(b + math.pi / 4) * 1.41, a * 1.12 * math.sin(b + math.pi / 4) * 1.41, h * .55) for b in np.arange(4) * math.pi / 2] + [(0, 0, h)]; F += [(k + i, k + (i + 1) % 4, k + 4) for i in range(4)]; C += [(.10, .115, .135)] * 5; inst(maille_c('clocher', V, F, C, mm), (p[0], p[1], z0), (0, 0, .5), 1.); tube('croix', [(p[0], p[1], z0 + h - .1), (p[0], p[1], z0 + h + .9)], .06, matiere('fer', (.03, .03, .03), .6), None)
