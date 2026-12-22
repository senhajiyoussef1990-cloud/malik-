# Suricate debout en sentinelle
from studio import *
def mix_(a, b, k): k = np.clip(k, 0, 1)[:, None]; return a * (1 - k) + np.asarray(b) * k
def pr_(P, y): Q = P.copy(); Q[:, 0] = np.abs(Q[:, 0]); return np.linalg.norm(Q - np.array(y), axis=1)
SABLE_, PALE_, NOIR_ = np.array([.40, .265, .150]), np.array([.68, .56, .42]), np.array([.022, .015, .012])
YS, RS = np.array([.185, -.315, .055]), .080
def f_ts(P):
    Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1); d = ell(P, (0, .06, .03), (.34, .42, .32)); d = smin(d, ell(Q, (.18, -.04, -.10), (.19, .28, .19)), .14); d = smin(d, ell(P, (0, -.38, -.10), (.165, .36, .145)), .14); d = smin(d, ell(P, (0, -.68, -.115), (.080, .20, .080)), .09); d = smin(d, ell(P, (0, -.40, -.21), (.115, .34, .07)), .06)
    return np.maximum(d, -(np.linalg.norm(Q - YS, axis=-1) - RS * .92))
def t_ts(P):
    n = len(P); c = np.tile(PALE_ * .98, (n, 1)) * (1 + .12 * bruit(P, 6))[:, None]; c = mix_(c, SABLE_ * .95, lisse(-.02, .22, P[:, 2]) * lisse(-.62, -.15, P[:, 1])); q = np.c_[np.abs(P[:, 0]), P[:, 1:]] - YS; k = np.linalg.norm(q * np.array([1.0, .75, 1.15 ]) - np.array([.02, .01, -.012]), axis=1); c = mix_(c, NOIR_, lisse(.165, .115, k + .012 * bruit(P, 14)) * .96); return mix_(c, np.array([.16, .10, .07]), lisse(-.62, -.80, P[:, 1]) * lisse(-.16, -.08, P[:, 2]))
def corps(P):
    Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1); d = ell(P, (0, .03, .56), (.235, .235, .40)); d = smin(d, ell(P, (0, .01, 1.02), (.185, .180, .42)), .16); d = smin(d, ell(P, (0, .00, 1.45), (.125, .130, .28)), .12); d = smin(d, ell(Q, (.13, -.01, 1.22), (.075, .10, .14)), .08); d = smin(d, ell(Q, (.145, -.01, .24), (.105, .155, .26)), .10); return d
def t_c(P):
    dos = lisse(-.04, .12, P[:, 1]); b = .5 + .5 * np.sin(P[:, 2] * 34 + 1.2 * bruit(P, 4)); c = np.tile(SABLE_, (len(P), 1)) * (1 + .18 * bruit(P, 7))[:, None]; c = mix_(c, SABLE_ * .42, dos * lisse(.55, .95, b) * lisse(1.15, .95, P[:, 2]) * lisse(.15, .35, P[:, 2]) * .75); return mix_(c, PALE_ * .92, lisse(.03, -.12, P[:, 1]) * lisse(.21, .10, np.abs(P[:, 0])) * .85)
class Suricate:
    def __init__(s, k=1.):
        r = s.r = vide('sur'); s.k = k; r.scale = (k,) * 3; s.Vc, F = sculpte(corps, (-.45, -.45, -.05), (.45, .5, 1.85), .026); s.C = Piece('sur_c', s.Vc, F, t_c, 52000, lambda P: .085 - .03 * lisse(1.2, 1.5, P[:, 2]), (0, .10, -1.), r, ray=.0021, meche=.8)
        T = s.T = vide('sur_t', r); T.scale = (.47,) * 3; s.Vt, F = sculpte(f_ts, (-.6, -1.0, -.5), (.6, .6, .5), .021); Piece('sur_t', s.Vt, F, t_ts, 42000, lambda P: .078 * (1 - .72 * np.maximum(lisse(-.25, -.62, P[:, 1]), lisse(.19, .10, pr_(P, YS)))), lambda P: (P - V3(0, -.85, -.05)) + V3(0, .35, -.05), T, chauve=lambda P: (pr_(P, YS) < RS * 1.03) | (np.linalg.norm(P - V3(0, -.87, -.105), axis=1) < .055), meche=.5, ray=.0036)
        bosse('truffe', (.056, .050, .044), M_TRUFFE, T, (0, -.875, -.100)); mi = m_iris('oeil_s', (.085, .036, .014), (.022, .010, .006), pup=.50, blanc=(.03, .02, .015)); s.Y = [oeil(T, (c * YS[0], YS[1], YS[2]), RS, mi, c, .62, (.016, .012, .010), 1300, .014) for c in (-1, 1)]
        tube('levre', [(-.10, -.52, -.215), (0, -.80, -.180), (.10, -.52, -.215)], .0065, M_LEVRE, T); s.O = []
        for c in (-1, 1): e = vide('or', T); e.location = (c * .325, .12, .06); e.rotation_euler = (0, 0, c * .5); Vo, Fo = sculpte(lambda P: np.maximum(ell(P, (0, 0, 0), (.075, .13, .125)), -ell(P, (c * .07, -.03, -.01), (.055, .085, .08))), (-.2, -.25, -.25), (.2, .25, .25), .014); Piece('sur_o', Vo, Fo, lambda P: np.tile(NOIR_ * 1.5, (len(P), 1)), 4000, .035, (0, .6, .6), e); s.O.append(e)
        rv = np.random.default_rng(8)
        for c in (-1, 1):
            for j in range(9): a0 = V3(c * (.06 + .04 * rv.random()), -.68 + .1 * rv.random(), -.12 - .04 * rv.random()); d0 = V3(c, .1 + .4 * rv.random(), -.3 + .6 * rv.random()); l0 = .16 + .16 * rv.random(); tube('vib', [a0, a0 + d0 * l0 * .5, a0 + d0 * l0 + V3(0, .03, -.05)], .0016, M_LEVRE, T)
        tp = lambda P: np.tile(SABLE_ * 1.02, (len(P), 1)) * (1 + .15 * bruit(P, 8))[:, None]; s.B = []
        for c in (-1, 1): s.B.append((Piece('sur_b', membre((c * .15, -.06, 1.27), (c * .21, -.12, 1.02), (c * .085, -.24, .86), s.RB), FM, tp, 9000, .045, (0, .1, -1.), r, ray=.0021), [griffe(r) for _ in range(4)], c))
        for c in (-1, 1):
            Vp, Fp = sculpte(lambda P: smin(ell(P, (c * .15, -.10, .055), (.070, .20, .052)), ell(P, (c * .15, .04, .10), (.075, .09, .10)), .05), (-.35, -.4, -.05), (.35, .3, .3), .016); Piece('sur_p', Vp, Fp, tp, 6000, .035, (0, -.5, -.3), r, ray=.0021)
            for j in range(4): g = griffe(r); g.location = (c * .15 + (j - 1.5) * .034, -.285 - .012 * (j in (1, 2)), .045); g.scale = (.85,) * 3
        s.RQ = ([0, .2, .6, .9, 1], [.095, .070, .042, .026, .012]); s.K = Piece('sur_q', membre((0, .14, .20), (.05, .55, .02), (.22, 1.15, .06), s.RQ), FM, lambda P: mix_(tp(P), NOIR_, lisse(.90, 1.02, P[:, 1])), 15000, .050, (0, 1, 0), r, ray=.0021)
    RB = ([0, .25, .6, .85, 1], [.085, .065, .044, .036, .038])
    def pose(s, t, pos, cap, tete=(0, 0, 0), penche=0, clig=0, lx=0, lz=0, dt=0):
        r = s.r; r.location = pos; r.rotation_euler = (0, 0, cap); re = math.sin(2 * math.pi * (t + dt) / 1.4); V = s.Vc.copy(); g = np.exp(-((V[:, 2] - .8) / .35) ** 2); V[:, :2] *= (1 + .016 * re * g)[:, None]; q = np.clip(V[:, 2] - .45, 0, 2); V[:, 0] += penche * q ** 1.5 * .5; V[:, 1] += -.02 * q; s.C.pose(V); dx = penche * 1.15 ** 1.5 * .5
        s.T.location = (dx, -.055, 1.665 + .006 * re); s.T.rotation_euler = tete
        for (p, gs, c), h in zip(s.B, (0, 1)):
            e = penche * .8 ** 1.5 * .5; m = V3(c * .085 + e * .6, -.245 + .01 * re, .85 + .01 * math.sin(1.7 * (t + dt) + h)); p.pose(membre((c * .15 + e, -.06, 1.27), (c * .22 + e, -.13, 1.03), m, s.RB))
            for j, g_ in enumerate(gs): g_.location = m + V3((j - 1.5) * .020, -.012, -.030); g_.rotation_euler = (1.25, 0, 0); g_.scale = (.75,) * 3
        for O in s.Y: regard(O, lx, lz, .78 * (1 - clig), .62 * (1 - clig))
