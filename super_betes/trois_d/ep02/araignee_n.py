FT = f_tuyau(30, 12); FT3 = np.array([g for a in FT if len(a) == 4 for g in ((a[0], a[1], a[2]), (a[0], a[2], a[3]))]); D_a = np.random.default_rng(4)
class Araignee:   # épeire : gros abdomen feuillu, pattes annelées
    def __init__(s):
        r = s.r = vide('araignee'); r.rotation_mode = 'QUATERNION'; tA = lambda P: mx(mx(T1((.26, .155, .070), len(P)) * (1 + .5 * bruit(P, 8))[:, None], T1((.07, .035, .020), len(P)), lisse(.10, .04, np.abs(np.abs(P[:, 0]) - .15 - .035 * np.sin(P[:, 1] * 26)))), T1((.66, .52, .32), len(P)), lisse(.045, .02, np.abs(P[:, 0]) + .06 * np.abs(np.sin(P[:, 1] * 13))) * lisse(.0, .1, P[:, 2]))
        V, F = sculpte(lambda P: ell(P, (0, .38, .06), (.31, .38, .28)), (-.5, -.2, -.4), (.5, .9, .5), .026); Piece('abd', V, F, tA, 12000, .045, (0, 1, 0), r, ray=.0030); V, F = sculpte(lambda P: smin(ell(P, (0, -.14, 0), (.17, .22, .11)), ell(P, (0, -.30, .015), (.095, .10, .085)), .06), (-.35, -.5, -.25), (.35, .2, .25), .018); Piece('ceph', V, F, lambda P: T1((.20, .115, .055), len(P)) * (1 + .4 * bruit(P, 9))[:, None], 7000, .04, (0, -.5, .2), r, ray=.0028)
        MO = matiere('oa', (.006, .005, .006), .08, Coat_Weight=1.); MC = matiere('chel', (.10, .045, .025), .35)
        for x, y, z, k in ((.030, -.395, .045, .021), (.034, -.380, .085, .018), (.080, -.355, .055, .016), (.088, -.330, .085, .015)):
            for c in (-1, 1): bosse('oeil', (k,) * 3, MO, r, (c * x, y, z))
        for c in (-1, 1): bosse('chel', (.042, .05, .095), MC, r, (c * .045, -.375, -.075), (.2, 0, 0)); tube('croc', [(c * .045, -.39, -.155), (c * .035, -.40, -.19), (c * .012, -.385, -.21)], .009, MO, r); tube('pal', [(c * .09, -.33, -.03), (c * .13, -.46, .02), (c * .10, -.52, -.12)], .017, MC, r)
        def tp(P): return T1((.24, .145, .070), len(P))
        s.P = []
        for c in (-1, 1):
            for k in range(4):
                X = []
                for q, (r0, r1) in enumerate(((.034, .026), (.026, .017), (.015, .008))):
                    o = Piece('pat', tuyau([(0, 0, 0), (0, 0, .15), (0, 0, .3)], ([0, 1], [r0, r1]), 30, 12), FT3, lambda P: mx(T1((.27, .165, .080), len(P)), T1((.050, .028, .018), len(P)), lisse(.35, .7, np.cos(P[:, 2] * 45))), 1500, .035, (0, 0, 1), r, ray=.0026); X.append((o, r0, r1))
                s.P.append((X, c, k))
    def sur(s, t, sup, s_, v=0., sens=1, d=0., h=.25, tate=0., defense=0.):   # huit pattes en deux groupes alternés, appuis collés à la feuille
        P, T, S, N = sup.rep(s_, v); f = T * sens; X = np.cross(-f, N); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = X, -f, N, P + N * (h + .01 * math.sin(3 * t)); M = Matrix(M.tolist()) @ Matrix.Rotation(-.22 * defense, 4, 'X'); D = {}; St = .42
        for c in (-1, 1):
            for k in range(4):
                u = d / St + (.5 if (k + (c > 0)) % 2 else 0.) + .05 * k; fr = u - math.floor(u); ap = .62
                if fr < ap: of, le = St * (ap / 2 - fr), 0
                else: g = (fr - ap) / (1 - ap); g = g * g * (3 - 2 * g); of, le = St * ap * (g - .5), .11 * math.sin(math.pi * (fr - ap) / (1 - ap))
                a = (.74, .34, -.22, -.74)[k] + of; b = c * (.38, .46, .46, .36)[k]; p, _, _, n_ = sup.rep(s_ + sens * a, v + sens * b); D[c, k] = p + n_ * le
                if k == 0: m = (tate if c < 0 else .25 * tate) + defense; D[c, k] = D[c, k] + f * (.20 * tate * (c < 0) - .05 * defense) + N * ((.16 + .07 * math.sin(7 * t)) * tate * (c < 0) + .52 * defense)
                if k == 1 and defense: D[c, k] = D[c, k] + N * .25 * defense
        s.pose(t, M.to_quaternion(), M.to_translation(), D)
    def pose(s, t, q, pos, prises, leve=0):
        s.r.rotation_quaternion = q; s.r.location = pos; I = (Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4()).inverted()
        for X, c, k in s.P:
            a = (-.95, -.35, .30, .95)[k]; h = V3(c * .12, -.14 + .09 * (k - 1.5), .0); p = fz(I @ Vector(prises[c, k]));
            if k == 0 and leve: p = p + V3(0, -.08, .30 + .05 * math.sin(5 * t + c)) * leve
            m = V3(c * math.cos(a), math.sin(a), 0); g1 = h + m * .36 + V3(0, 0, .27); g2 = g1 * .42 + p * .58 + V3(0, 0, .12) + m * .08; Z = [(h, g1), (g1, g2), (g2, p)]
            for (o, r0, r1), (x, y) in zip(X, Z): o.pose(tuyau([x, (x + y) / 2 + V3(0, 0, .015), y], ([0, .15, .5, 1], [r0 * .8, r0 * 1.15, r0, r1]), 30, 12))
