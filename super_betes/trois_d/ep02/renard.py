# Renard roux réaliste : corps fin, pattes à coude, poignet et jarret, museau étroit (exécuté dans gilbert.py, remplace la classe Renard)
def roux(P, k=1.):   # poils roux, quelques pointes brunes ou claires
    r = hz(P)[:, None]; c = np.where(r < .70, np.array([[.47, .185, .055]]), np.where(r < .86, np.array([[.24, .095, .035]]), np.array([[.66, .43, .24]]))); return c * (.80 + .40 * hz(P))[:, None] * (1 + .20 * bruit(P, 5, 3))[:, None] * k
BL_ = np.array([.80, .765, .70]); NR_ = np.array([.026, .019, .017]); YR, RR = np.array([.158, -.315, .062]), .060
cote_ = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
def f_rt(P):
    Q = cote_(P); d = ell(P, (0, .06, .02), (.315, .40, .285)); d = smin(d, ell(Q, (.20, .02, -.10), (.165, .27, .18)), .12); d = smin(d, ell(P, (0, -.38, -.085), (.150, .34, .150)), .14); d = smin(d, ell(P, (0, -.72, -.130), (.082, .32, .076)), .10); d = smin(d, ell(Q, (.13, -.24, .125), (.075, .13, .045)), .07)
    d = np.maximum(d, -(np.linalg.norm(Q - YR, axis=-1) - RR * .95)); return np.maximum(d, -np.maximum(ell(P, (0, -.60, -.26), (.10, .46, .12)), P[..., 2] + .200))
def tc_rt(P):
    b = bruit(P, 8) * .03; q = np.abs(P[:, 0]); y, z = P[:, 1], P[:, 2]; c = roux(P); bas_ = -.105 + .10 * lisse(-.15, .15, y) * lisse(.18, .30, q); c = mix(c, BL_, lisse(.02, -.05, z + b - bas_) * lisse(.42, .22, y)); c = mix(c, BL_, .85 * lisse(.045, .015, np.abs(z + .085 + .0 * y) + b) * lisse(-.42, -.55, y) * lisse(.03, .05, q))
    c = mix(c, NR_ * 1.6, .85 * lisse(.040, .016, np.abs(z - (.035 + .24 * (y + .37))) + .3 * np.abs(b)) * lisse(-.70, -.56, y) * lisse(-.34, -.38, y) * lisse(.03, .06, q)); return mix(c, NR_, lisse(RR * 1.30, RR * 1.05, pres(P * np.array([1, .80, 1.05]) + np.array([0, .20 * YR[1], -.05 * YR[2]]), YR)) * .92)
def deux_os(a, b, l1, l2, sens):   # articulation entre a et b, pliée vers « sens » (axe y)
    v = b - a; D = np.linalg.norm(v); D_ = min(D, .995 * (l1 + l2)); x = (D_ * D_ + l1 * l1 - l2 * l2) / (2 * D_); h = math.sqrt(max(0, l1 * l1 - x * x)); u = v / D; n = V3(0, sens, 0) - u * (u[1] * sens); n /= np.linalg.norm(n); return a + u * x * D / D_ + n * h
R_AV, R_AR = ([0, .10, .32, .50, .70, .86, 1], [.17, .175, .115, .082, .072, .064, .066]), ([0, .10, .34, .52, .70, .86, 1], [.25, .27, .165, .095, .072, .064, .066])
def jambe_r(a, lo, av, bas=0, lev=0):
    if av: w = lo + V3(0, .04 + .30 * bas, .33 - .08 * bas); return tuyau([a, deux_os(a, w, .60, .58, 1), w, lo], R_AV, NU, NV, up=(1, 0, 0))
    h = lo + V3(0, .17 + .20 * bas, .50 - .06 * bas); return tuyau([a, deux_os(a, h, .62, .60, -1), h, lo], R_AR, NU, NV, up=(1, 0, 0))
class Renard(Quad):
    def __init__(s):
        def f(P):
            Q = cote_(P); d = ell(P, (0, -.42, 1.92), (.34, .76, .45)); d = smin(d, ell(P, (0, .36, 1.98), (.285, .78, .34)), .2); d = smin(d, ell(P, (0, .92, 1.97), (.30, .45, .39)), .2); d = smin(d, ell(Q, (.185, -.74, 1.72), (.145, .28, .46)), .14); d = smin(d, ell(Q, (.20, .94, 1.70), (.145, .38, .44)), .14); return smin(d, ell(P, (0, -1.02, 2.10), (.26, .38, .36)), .22)
        def teinte(P): y, z, q = P[:, 1], P[:, 2], np.abs(P[:, 0]); b = bruit(P, 6) * .05; c = roux(P, 1.); c = mix(c, roux(P, .72), .7 * lisse(2.18, 2.34, z + b) * lisse(.24, .08, q)); return mix(c, BL_, np.clip(lisse(1.74, 1.60, z + b) * lisse(.24, .12, q) + lisse(-1.12, -1.28, y + b) * lisse(.24, .14, q) * lisse(2.36, 2.2, z), 0, 1))
        def tp(P): return mix(roux(P), np.tile(NR_, (len(P), 1)), lisse(1.12, .82, P[:, 2] + .08 * bruit(P, 5)) * (P[:, 1] < 0) + lisse(.70, .45, P[:, 2] - .3 * lisse(.95, 1.10, P[:, 1])) * (P[:, 1] >= 0))
        def pied():
            e = vide('pas'); Fp = lambda P: np.maximum(smin(smin(ell(P, (0, .01, .085), (.085, .12, .085)), np.minimum(ell(cote_(P), (.030, -.115, .052), (.036, .085, .052)), ell(cote_(P), (.080, -.075, .048), (.034, .080, .048))), .035), ell(P, (0, .03, .16), (.070, .075, .11)), .04), -P[..., 2])
            if 'patte_r' not in SPH: SPH['patte_r'] = sculpte(Fp, (-.2, -.28, -.04), (.2, .2, .32), .013)
            V, F = SPH['patte_r']; Piece('pied_r', V, F, lambda P: np.tile(NR_, (len(P), 1)), 4200, .030, (0, -.5, -.4), e, fin=1.)
            for x, y in ((-.080, -.150), (-.030, -.195), (.030, -.195), (.080, -.150)): g = griffe(e); g.location = (x, y, .040); g.scale = (.55,) * 3; g.rotation_euler = (.35, 0, 0)
            return e
        super().__init__(dict(f=f, boite=((-.7, -1.6, .95), (.7, 1.6, 2.6)), pas=.036, teinte=teinte, nb=90000, long=lambda P: .165 + .06 * lisse(-.7, -1.2, P[:, 1]) + .03 * lisse(1.8, 1.6, P[:, 2]), zb=1.6, hanches=((-.17, -.74, 1.55, .25, 1), (.17, -.74, 1.55, .75, 1), (-.18, .96, 1.62, 0, 0), (.18, .96, 1.62, .5, 0)), zp=.14, ra=R_AV, rr=R_AR, tp=tp, lp=lambda P: .042 + .09 * lisse(1.0, 1.5, P[:, 2]), pied=pied, cycle=1.0, haut=0., ec=1.0, lev=.20, jambe=jambe_r))
        T = s.T = vide('tete_r'); T.scale = (.86,) * 3; s.Vt, F = sculpte(f_rt, (-.6, -1.12, -.5), (.6, .6, .5), .0195)
        s.TP = Piece('tete_r', s.Vt, F, tc_rt, 80000, lambda P: .068 * (1 - .72 * np.maximum(lisse(-.25, -.6, P[:, 1]), lisse(.18, .09, pres(P, YR)))) + .13 * lisse(.22, .36, np.abs(P[:, 0])) * lisse(.10, -.10, P[:, 2]) * lisse(-.25, .0, P[:, 1]), lambda P: (P - V3(0, -1.0, -.02)) * V3(1, 1, .8) + V3(0, .4, -.12), T, chauve=lambda P: (pres(P, YR) < RR * 1.05) | (np.linalg.norm(P - V3(0, -1.035, -.105), axis=1) < .055), meche=.5)
        s.nez = bosse('truffe', (.050, .046, .040), M_TRUFFE, T, (0, -1.030, -.105), extra=lambda V: V); s.O = []
        for c in (-1, 1):   # oreilles triangulaires, noires derrière, claires dedans
            e = vide('oreille', T); e.location = (c * .185, .12, .20); et = lambda P: np.concatenate([P[..., :1] / (1 - .52 * np.clip(P[..., 2:] / .50, 0, 1)), P[..., 1:]], -1); Vo, Fo = sculpte(lambda P: np.maximum(np.maximum(ell(et(P), (0, 0, .0), (.185, .085, .50)), -P[..., 2] - .10), -ell(et(P), (0, -.085, .0), (.140, .085, .42))), (-.26, -.16, -.16), (.26, .16, .58), .0135)
            Piece('oreille_r', Vo, Fo, lambda P: mix(mix(roux(P), np.tile(BL_ * .9, (len(P), 1)), (P[:, 1] < -.012) * lisse(.17, .08, np.abs(P[:, 0]))), np.tile(NR_, (len(P), 1)), lisse(.12, .26, P[:, 2]) * (P[:, 1] > -.028)), 14000, lambda P: .028 + .055 * (P[:, 1] < -.01) * lisse(.30, .0, P[:, 2]), (0, .1, 1), e); s.O.append((e, c))
        J = s.MJ = vide('mach_r', T); J.location = (0, -.12, -.19); Vj, Fj = sculpte(lambda P: np.maximum(smin(ell(P, (0, -.40, -.035), (.074, .45, .044)), ell(P, (0, .0, -.05), (.15, .22, .10)), .07), P[..., 2] + .010), (-.3, -.92, -.25), (.3, .3, .1), .015); Piece('mach', Vj, Fj, lambda P: mix(np.tile(BL_, (len(P), 1)), NR_, lisse(-.026, -.012, P[:, 2])), 14000, .032, (0, .6, -.4), J, chauve=lambda P: P[:, 2] > -.016)
        bosse('gueule', (.070, .36, .05), M_BOUCHE, T, (0, -.48, -.205)); mi = m_iris('oeil_r', (.62, .330, .060), (.10, .045, .012), pup=.30, blanc=(.05, .03, .02)); s.YX = [oeil(T, (c * YR[0], YR[1], YR[2]), RR, mi, c, .62, (.030, .020, .016), 1600, .009) for c in (-1, 1)]
        rv = np.random.default_rng(4)
        for c in (-1, 1):
            for k in range(9): a0 = V3(c * (.065 + .02 * rv.random()), -.70 - .16 * rv.random(), -.125 - .03 * rv.random()); d0 = V3(c, .1 + .5 * rv.random(), -.3 + .5 * rv.random()); l0 = .18 + .20 * rv.random(); tube('vib', [a0, a0 + d0 * l0 * .5, a0 + d0 * l0 + V3(0, .03, -.05)], .0008, M_LEVRE, T)
        s.RC = ([0, .3, .65, 1], [.34, .315, .265, .235]); s.N = Piece('cou_r', membre((0, .25, 0), (0, 0, .5), (0, -.2, 1), s.RC), FM, lambda P: mix(roux(P), BL_, lisse(.0, -.16, P[:, 1])), 36000, .19, (0, .3, -1.), None)
        s.RQ = ([0, .10, .35, .65, .86, .95, 1], [.085, .13, .21, .22, .17, .09, .02]); s.K = Piece('queue_r', s.tq((0, 0, 0), (.0, .6, -.3), (.1, 1.2, -.6), (.2, 1.8, -.8)), FM, lambda P: roux(P), 44000, .22, (0, .9, -.3), None); u_ = np.repeat(U, NV); k_ = lisse(.80, .88, (u_[s.K.F[s.K.tri]] * s.K.bar).sum(1) + .03 * rng.normal(size=s.K.n)); c = mix(mix(roux(s.K.R0), roux(s.K.R0, .45), .5 * (hz(s.K.R0) < .5)), BL_, k_); s.K.h.attributes['teinte'].data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(s.K.n)].ravel().astype(np.float32))
    def tq(s, *P): return tuyau(P, s.RQ, NU, NV, up=(1, 0, .2))
    def joue(s, t, dep, cap, vit, tl=(0, -1.62, 2.72), rot=(0, 0, 0), lx=0, lz=0, clig=0, plisse=0, ouvre=0, oreille=0, abaisse=0, queue_=0):
        s.pose(t, dep, cap, vit, tl); T = s.T; p = s.monde(tl) + V3(0, 0, .018 * math.sin(2 * s.w - .6) * (vit != 0)); T.location = p; T.rotation_mode = 'XYZ'; T.rotation_euler = (Euler((0, 0, s.CAP + s.lac)).to_matrix() @ Euler(rot).to_matrix()).to_euler(); M = np.array(T.rotation_euler.to_matrix())
        b = s.monde((0, -.80, 2.05)); h = p + M @ V3(0, .16, -.07); s.N.pose(cou(b, h, s.monde((0, -1.12 + .10 * (tl[1] + 1.62), 2.22 + .55 * (tl[2] - 2.72))), s.RC, s.monde((0, 1, 0)) - s.monde((0, 0, 0))))
        o = math.sin(1.1 * t); s.K.pose(s.tq(s.monde((0, 1.18, 2.02)), s.monde((.05 * math.sin(s.w), 1.55, 1.84 - .10 * queue_)), s.monde((.12 * math.sin(s.w - .6) + .04 * o, 2.15, 1.42 - .30 * queue_)), s.monde((.20 * math.sin(s.w - 1.2) + .09 * o, 2.85, 1.08 - .45 * queue_)), s.monde((.24 * math.sin(s.w - 1.7) + .14 * o, 3.45, .98 - .50 * queue_ + .04 * math.sin(1.6 * t)))))
        V = s.Vt.copy(); Q = np.abs(V[:, 0]); mu = lisse(-.40, -.85, V[:, 1]); V[:, 2] += mu * (.030 * plisse + .025 * ouvre); ri = np.exp(-((Q / .08) ** 2 + ((V[:, 1] + .55) / .16) ** 2)) * (V[:, 2] > -.1); V[:, 2] += ri * .016 * plisse * np.sin(V[:, 1] * 50); s.TP.pose(V); s.nez.location = (0, -1.030, -.105 + .030 * plisse + .025 * ouvre); s.MJ.rotation_euler = (.005 + .45 * ouvre, 0, 0)
        for o_, c in s.O: k = E(oreille, (0, 0), (.1, 1), (.22, -.3), (.35, .5), (.5, 0)) if oreille > 0 else 0; o_.rotation_euler = (.02 + .2 * k - .85 * abaisse, c * (.26 + .50 * abaisse), c * (.10 + .5 * abaisse + .15 * k))
        for O in s.YX: c = O[3]; regard(O, lx - c * .10, lz, max(0, (.83 - .40 * plisse) * (1 - clig)), (.55 - .30 * plisse) * (1 - .5 * clig))
