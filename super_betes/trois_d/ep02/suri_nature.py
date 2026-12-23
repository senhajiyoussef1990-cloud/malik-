# Suricates au naturel : sentinelle (mains libres), à quatre pattes, course, fouille, sable projeté. À exécuter dans drongo.py (relief défini)
from suricate import *
_S = open('suricate.py').read().split('\n'); _i = [k for k, l in enumerate(_S) if l.startswith("        T = s.T = vide('sur_t', r)")][0]; _j = [k for k, l in enumerate(_S) if l.strip().startswith('tp = lambda P')][0]; exec('def tete_sur(s, r):\n' + '\n'.join(_S[_i:_j]))
SABLE_ *= np.array([1.45, 1.42, 1.36]); PALE_ *= 1.18   # pelage blond argenté, plus clair que l'ancien modèle
class Sentinelle(Suricate):
    def pose(s, t, pos, cap, tete=(0, 0, 0), penche=0, clig=0, lx=0, lz=0, dt=0, mains=None, avant=0., enf=0.):   # mains = (y, z) : ce qu'il tient devant la bouche ; avant : il se penche
        super().pose(t, (pos[0], pos[1], pos[2] - enf), cap, tete, penche, clig, lx, lz, dt); re = math.sin(2 * math.pi * (t + dt) / 1.4)
        if avant: V = np.empty(len(s.Vc) * 3, np.float32); s.C.obj.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3).astype(float); q = np.clip(V[:, 2] - .35, 0, 2); V[:, 1] -= avant * q ** 1.4 * .55; V[:, 2] -= avant * q ** 2 * .16; s.C.pose(V); d = V3(0, -avant * 1.31 ** 1.4 * .55, -avant * 1.31 ** 2 * .16); s.T.location = np.array(s.T.location) + d
        av = lambda z: V3(0, -avant * max(0, z - .35) ** 1.4 * .55, -avant * max(0, z - .35) ** 2 * .16)
        if mains is not None or avant:
            for (p, gs, c), h in zip(s.B, (0, 1)):
                m = V3(c * (.085 if mains is None else .055), -.245 if mains is None else mains[0], .85 if mains is None else mains[1]) + (av(.85) if mains is None else 0) + V3(0, .006 * math.sin(5 * t + h), .010 * math.sin(7 * (t + dt) + h * 2) * (mains is not None)); ep = V3(c * .15, -.06, 1.27) + av(1.27); co = (ep + m) / 2 + V3(c * .085, .05, -.10); p.pose(membre(tuple(ep), tuple(co), tuple(m), s.RB))
                for j, g_ in enumerate(gs): g_.location = m + V3((j - 1.5) * .020, -.012, -.030 if mains is None else .012); g_.rotation_euler = (1.25 if mains is None else .3, 0, 0)
f_sq = lambda P: smin(smin(smin(smin(smin(ell(P, (0, .10, .60), (.205, .58, .215)), ell(P, (0, .50, .58), (.215, .30, .245)), .14), ell(P, (0, -.36, .62), (.180, .32, .205)), .14), ell(P, (0, -.66, .74), (.125, .27, .150)), .14), ell(cote_(P), (.115, -.36, .48), (.075, .11, .17)), .08), ell(cote_(P), (.125, .52, .44), (.090, .16, .20)), .09)
cote_ = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
def t_sq(P):   # dos rayé de bandes sombres courtes, ventre clair
    b = .5 + .5 * np.sin(P[:, 1] * 27 + 1.4 * bruit(P, 4)); c = np.tile(SABLE_, (len(P), 1)) * (1 + .18 * bruit(P, 7))[:, None]; c = mix_(c, SABLE_ * .40, lisse(.55, .95, b) * lisse(.60, .72, P[:, 2]) * lisse(-.30, .02, P[:, 1]) * .75); return mix_(c, PALE_ * .92, lisse(.50, .38, P[:, 2]) * .85)
def pied_sur():
    e = vide('pied_s'); tp = lambda P: np.tile(SABLE_ * 1.02, (len(P), 1)) * (1 + .15 * bruit(P, 8))[:, None]
    if 'ps' not in SPH: SPH['ps'] = sculpte(lambda P: smin(ell(P, (0, -.045, .045), (.056, .115, .042)), ell(P, (0, .02, .075), (.048, .055, .060)), .04), (-.12, -.22, -.03), (.12, .14, .18), .013)
    V, F = SPH['ps']; Piece('pied_s', V, F, tp, 3600, .030, (0, -.5, -.3), e, ray=.0021)
    for j in range(4): g = griffe(e); g.location = ((j - 1.5) * .028, -.150 - .010 * (j in (1, 2)), .036); g.scale = (.78,) * 3
    return e
R_A, R_P = ([0, .35, .75, 1], [.090, .066, .044, .040]), ([0, .35, .72, 1], [.135, .088, .050, .043])
class SuriQ:   # à quatre pattes : marche, bond, fouille
    HA = ((-.12, -.38, .52, 0, 1), (.12, -.38, .52, .5, 1), (-.135, .52, .48, .5, 0), (.135, .52, .48, 0, 0))
    def __init__(s, k=1.):
        s.k = k; r = s.q = vide('sq'); r.rotation_mode = 'XYZ'; r.scale = (k,) * 3; s.V, F = sculpte(f_sq, (-.45, -1.05, .1), (.45, 1.0, 1.1), .027); s.C = Piece('sq_c', s.V, F, t_sq, 52000, lambda P: .088, lambda P: np.c_[P[:, 0] * .4, np.full(len(P), .8), np.full(len(P), -.35)], r, ray=.0021, meche=.8); s.Y, s.O = [], []; tete_sur(s, r); tp = lambda P: np.tile(SABLE_ * 1.0, (len(P), 1)) * (1 + .15 * bruit(P, 8))[:, None]
        s.J = [(Piece('sq_j', membre((x, y, z), (x, y + (.05 if a else -.08), z * .5), (x, y, .06), R_A if a else R_P), FM, tp, 8000, .042, (0, .3, -.8), r, ray=.0021), pied_sur(), x, y, z, f, a) for x, y, z, f, a in s.HA]
        s.RQ = Suricate_RQ; s.K = Piece('sq_q', membre((0, .72, .62), (0, 1.2, .5), (0, 1.8, .4), s.RQ), FM, lambda P: mix_(tp(P), NOIR_, lisse(1.45, 1.62, P[:, 1])), 15000, .050, (0, 1, 0), r, ray=.0021)
    def pose(s, t, pos, cap, pieds, haut=0., tang=0., roul=0., tete=(0, -.86, .92), rt=(0, 0, 0), queue=(.10, .0), courbe=0., clig=0, lx=0, lz=0, zs=None):
        """pieds : 4 x (dx, dy, levée, bascule) par rapport à l'aplomb des hanches ; tang > 0 : avant baissé ; courbe : dos rond"""
        k = s.k; zs = zs or (lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0])); z0 = pos[2] if len(pos) > 2 else zs(pos[0], pos[1]); R = np.array((Euler((0, 0, cap)).to_matrix() @ Euler((tang, roul, 0)).to_matrix())); Rz = np.array(Euler((0, 0, cap)).to_matrix()); piv = V3(0, .45, .50); O = V3(pos[0], pos[1], z0 + haut) + Rz @ (piv * k) - R @ (piv * k); s.q.location = O; s.q.rotation_euler = Matrix(R).to_euler(); W = s.W = lambda p: O + R @ (V3(*p) * k)
        V = s.V.copy(); re = math.sin(2 * math.pi * t / 1.3); V[:, 0] *= 1 + .014 * re * np.exp(-((V[:, 1]) / .4) ** 2); V[:, 2] += courbe * (np.exp(-((V[:, 1] - .1) / .45) ** 2) - .35); s.C.pose(V); s.T.location = tete; s.T.rotation_euler = rt
        for (J, e, x, y, z, f, a), (dx, dy, lv, ba) in zip(s.J, pieds):
            p = V3(pos[0], pos[1], 0) + Rz @ (V3(x + dx, y + dy, 0) * k); p[2] = (z0 if len(pos) > 2 else zs(p[0], p[1])) + lv * k; e.location = p; e.rotation_euler = (ba, 0, cap); e.scale = (k,) * 3; lo = np.array(R.T @ (p - O)) / k + V3(0, .015, .065); h = V3(x, y, z + courbe * (np.exp(-((y - .1) / .45) ** 2) - .35)); L = np.linalg.norm(lo - h); pl = max(.0, .62 - L) * .55 + .03; mi = (h + lo) / 2 + V3(0, pl if a else -pl * 1.25, 0); J.pose(membre(tuple(h), tuple(mi), tuple(lo), R_A if a else R_P))
        o = .08 * math.sin(1.9 * t); s.K.pose(membre((0, .70, .60), (.04 + o * .4, 1.18, .60 + queue[0]), (.10 + o, 1.72, .56 + queue[0] * 1.6 + queue[1]), s.RQ))
        for O_ in s.Y: regard(O_, lx, lz, .78 * (1 - clig), .62 * (1 - clig))
    def marche(s, t, dep, cap, vit, cyc=.62, tete=(0, -.88, .90), **k):   # pas croisé
        A = .62; d = V3(math.sin(cap), -math.cos(cap), 0); P = V3(*dep, 0) + d * vit * t; ph = t / cyc; pas = vit * cyc / s.k; F = []
        for x, y, z, f, a in s.HA:
            q = (ph + f + (.25 if a else 0)) % 1; F.append((0, -(pas * A * (.5 - q / A)), 0, .5 * lisse(.8 * A, A, q)) if q < A else (lambda u: (0, -(pas * A * (-.5 + u * u * (3 - 2 * u))), .10 * math.sin(math.pi * u), .5 * (1 - u) - .3 * math.sin(math.pi * u)))((q - A) / (1 - A)))
        w = 2 * math.pi * ph; s.pose(t, (P[0], P[1]), cap, F, .008 * math.sin(2 * w), .015 * math.sin(2 * w), .03 * math.sin(w), tete=V3(*tete) + V3(0, 0, .012 * math.sin(2 * w + .5)), **k); return P
    def galop(s, t, dep, cap, vit, cyc=.36, chemin=None, **k):   # bonds : arrières ensemble, avants ensemble, dos qui se tend et s'arrondit
        d = V3(math.sin(cap), -math.cos(cap), 0); P = V3(*dep, 0) + d * vit * t; ph = t / cyc; w = 2 * math.pi * ph; F = []; amp = min(.34, vit * cyc * .30 / s.k)
        for x, y, z, f, a in s.HA:
            q = (ph + (.0 if a else .42) + .05 * (x > 0)) % 1; F.append((0, -amp * (1 - 2 * q / .36), 0, 0) if q < .36 else (lambda u: (0, -amp * (-1 + 2 * u * u * (3 - 2 * u)), .20 * math.sin(math.pi * u), .7 * math.sin(math.pi * u) * (1 if not a else -.4)))((q - .36) / .64))
        s.pose(t, (P[0], P[1]), cap, F, .055 * math.sin(w + .6), .13 * math.sin(w + 1.7), 0, courbe=.055 * math.sin(w - .4), tete=(0, -.90, .80 - .03 * math.sin(w + 1.7)), queue=(.10 + .10 * math.sin(w), 0), **k); return P
    def fouille(s, t, pos, cap, prof=1., cyc=.26, tete=None, **k):   # l'avant est baissé dans le trou, les pattes de devant raclent en alternance
        F = []; ph = t / cyc
        for x, y, z, f, a in s.HA:
            if a: q = (ph + (.5 if x > 0 else 0)) % 1; b = math.cos(2 * math.pi * q); F.append((-.35 * x * prof, -.13 - .13 * b, (-.16 + .08 * max(0, math.sin(2 * math.pi * q))) * prof, .5 - .5 * b))
            else: F.append((.25 * x, .02, 0, 0))
        w = 2 * math.pi * ph; s.pose(t, pos, cap, F, -.02 + .008 * math.sin(2 * w), .36 * prof + .012 * math.sin(2 * w), .03 * math.sin(w), tete=tete or (0, -.88, .74), rt=k.pop('rt', (.30, .05 * math.sin(w), 0)), courbe=.05, queue=(.02, .03 * math.sin(w)), **k)
Suricate_RQ = ([0, .2, .6, .9, 1], [.095, .070, .042, .026, .012])
class Jet:   # sable projeté vers l'arrière par la fouille
    def __init__(s, n, mat, rq, g=9.):
        W, FF = sphere_q(5, 6); s.W, s.n, s.g = W, n, g; s.r = .006 + .016 * rq.random(n) ** 2; s.ph, s.d, s.v = rq.random(n), rq.normal(size=(n, 3)), .6 + .6 * rq.random(n); s.o = peau('jet', np.zeros((n * len(W), 3)) + np.tile(W, (n, 1)) * .001, np.concatenate([FF + i * len(W) for i in range(n)]), np.repeat(np.array([[.50, .25, .115]]) * (.7 + .6 * rq.random((n, 1))), len(W), 0), None, mat)
    def pose(s, t, orig, dirv, force=1., T=.55, cyc=.26):
        a = ((t / T + np.floor(s.ph * 4) / 4 * (cyc * 2 / T)) + s.ph * .15) % 1 * T; d = V3(*dirv); v = d[None] * (s.v * 2.6 * force)[:, None] + s.d * .42 * force; P = V3(*orig)[None] + s.d * .05 + v * a[:, None]; P[:, 2] -= .5 * s.g * a ** 2; k = np.where(force > .02, 1., 0.) * np.where(P[:, 2] > relief(P[:, 0], P[:, 1]) - .01, 1, .0); maj(s.o, (P[:, None] + s.W[None] * (s.r * k)[:, None, None]).reshape(-1, 3))
