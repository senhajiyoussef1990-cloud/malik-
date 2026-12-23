# Mimi l'acarien des mousses (Archegozetes longisetosus) : python mimi.py sortie/ plan mode images   (1 unité = 0,4 mm)
from arthro import *
studio.BR = (.10, .17, .045)
from mousse import *
from arthro import *
PLANS = dict(
 marche=dict(cl='moyen', p=(-5.2, -6.2, 1.7), c=(0, -.05, .62), f=88, d=.055, fl=(-.2, -.45, .65), s=3),
 gros=dict(cl='gros', p=(-3.0, -5.6, 1.35), c=(0, -.35, .66), f=112, d=.052, fl=(-.12, -.6, .65), s=4),
 vent=dict(cl='moyen', p=(-4.9, -6.5, 1.35), c=(0, -.05, .66), f=88, d=.055, fl=(-.3, -.1, .65), s=5))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; M_CU = carapace('carapace_m', .16, .95, .30, .16, 5, 34, 80, Subsurface_Weight=.15, Subsurface_Radius=(.10, .03, .01)); C1, C2, C0_ = A3(.115, .036, .012), A3(.27, .100, .032), A3(.030, .010, .005); M_SM = matiere('soie_m', (.46, .30, .14), .3)
class Acarien:
    """boule vernie couleur noisette, longues soies blondes, avant en pointe, huit pattes trapues à une seule griffe ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('acarien'); r.rotation_mode = 'QUATERNION'
        def f(P): d = ell(P, (0, .22, .06), (.52, .62, .47)); e = ell(P, (0, -.46, -.02), (.30, .36, .235)); e = smin(e, ell(P, (0, -.72, -.07), (.17, .16, .13)), .07); return smin(d, e, .035)
        V, F = sculpte(f, (-.62, -.98, -.5), (.62, .94, .62), .0165); N = normales(V, F); y, z = V[:, 1], V[:, 2]; n = len(V); s.V0 = V; c = mx(T1(C1, n), T1(C2, n), .5 + .45 * bruit(V, 2.4, 2)); c = mx(c, T1(C2 * 1.25, n), .55 * lisse(-.28, -.5, y)); c = mx(c, T1(C0_, n), .7 * np.exp(-((y + .335 + .10 * (V[:, 0] / .4) ** 2) / .022) ** 2) * (z > -.2)); c = mx(c, T1(C0_, n), .4 * lisse(.2, .5, z) * (y > -.3)); s.B = peau('corps', V, F, c, r, M_CU)
        P, D_, L = [], [], []
        for c_ in (-1, 1):
            for yy, zz, l in ((-.12, .42, .42), (.10, .50, .46), (.34, .48, .50), (.56, .36, .50), (.72, .16, .46), (-.05, .22, .36), (.22, .25, .40), (.48, .10, .42), (-.55, .16, .34), (-.70, .02, .26)):
                xx = c_ * (.10 + .30 * (1 - zz / .5) if yy > -.3 else .13); q = V[np.argmin(np.sum((V - V3(xx, yy, zz)) ** 2, 1))]; k = N[np.argmin(np.sum((V - V3(xx, yy, zz)) ** 2, 1))]; P.append(q); D_.append(k + V3(0, .55 if yy > -.3 else -.5, .12)); L.append(l)
        s.SP, s.SD, s.SL = np.array(P), np.array(D_), np.array(L); s.S = soies(r, s.SP, s.SD, s.SL, .0082, M_SM, .3); [bosse('bothridie', (.030, .030, .022), M_SM, r, (c_ * .19, -.40, .175)) for c_ in (-1, 1)]; [bosse('cheliceres', (.040, .075, .035), M_CU, r, (c_ * .045, -.88, -.10)) for c_ in (-1, 1)]; s.T = Tuyaux(r, M_CU, 14, 11); s.G = Tuyaux(r, matiere('griffe_m', (.10, .04, .015), .3), 8, 6); s.so = None
    def pose(s, t, q=qz(0), pos=(0, 0, 0), pas=0., vent=0., amp=.15):   # vent : soies couchées
        s.r.rotation_quaternion = q; s.r.location = pos; u = np.linspace(0, 1, 5)[None, :, None]; D_ = s.SD / np.linalg.norm(s.SD, axis=1, keepdims=True); fr = np.array([.05 * math.sin(3 * t), .04 * math.sin(2.3 * t), 0]) + vent * np.array([.35 + .25 * math.sin(17 * t), 1.1 + .3 * math.sin(23 * t), -.2]); X = s.SP[:, None] + D_[:, None] * s.SL[:, None, None] * u + (fr - np.array([0, 0, .3])) * s.SL[:, None, None] * u ** 2; bouge_soies(s.S, X); L, G, S0, S1 = [], [], [], []
        for i, (y0, yp, x0, xp) in enumerate(((-.60, -1.18, .15, .34), (-.42, -.62, .23, .66), (-.16, .24, .30, .74), (.06, .80, .28, .62))):
            for c in (-1, 1):
                a, lv = foulee(pas + .5 * ((i + (c > 0)) % 2), amp, .12); h = V3(c * x0, y0, -.16); p = V3(c * xp, yp + a, -.58 + lv); d = p - h; g = h + d * .42 + V3(c * .03, 0, .15); P = [h, h + d * .22 + V3(0, 0, .10), g, h + d * .70 + V3(0, 0, .10), p + V3(0, 0, .03)]; L += segs(P, (.082, .090, .070, .052), 1.05); e = d / np.linalg.norm(d); e[2] = 0; G.append(([tuple(p + V3(0, 0, .04)), tuple(p + e * .055 + V3(0, 0, .035)), tuple(p + e * .085 + V3(0, 0, -.03))], ([0, .5, 1], [.024, .017, .004]), (1, 1)))
                for w in (.30, .55, .80, .95):
                    for sg in (-1, 1): b = h + d * w + V3(0, 0, .12 * (1 - w) + .04); S0.append(b); S1.append(d * .5 + V3(sg * .35 * d[1], -sg * .35 * d[0], .28))
        s.T.pose(L, lambda V, u, k: mx(T1(C1 * 1.3, len(V)), T1(C2 * 1.2, len(V)), .5 + .5 * bruit(V, 7, 1))); s.G.pose(G, lambda V, u, k: T1((.1, .04, .015), len(V))); S0, S1 = np.array(S0), np.array(S1); S1 /= np.linalg.norm(S1, axis=1, keepdims=True)
        if s.so is None: s.so = soies(s.r, S0, S1, np.full(len(S0), .17), .0055, M_SM)
        bouge_soies(s.so, S0[:, None] + S1[:, None] * .17 * u)
# débris, mycélium et gouttes : le décor de la mousse
M_DB = mat_nu(m_mele('debris', (.08, .045, .022), (.26, .17, .09)), .85); grain(M_DB, 14, .7)
for i in range(110): x, y = rq.normal() * 1.9, rq.normal() * 2.4; k = .012 + .055 * rq.random() ** 2.4; (math.hypot(x, y) > .95) and rocher(x, y, zf(x, y) + k * .5, k, M_DB, i, (1.4, 1, .8))
M_HY = matiere('hyphe', (.55, .50, .38), .4, Subsurface_Weight=.3)
for i in range(26): x, y = rq.normal() * 2, .6 + rq.normal() * 2; a = 6.28 * rq.random(); l = .5 + 1.2 * rq.random(); tube('hyphe', [(x + l * w * math.cos(a) + .06 * rq.normal(), y + l * w * math.sin(a) + .06 * rq.normal(), zf(x + l * w * math.cos(a), y + l * w * math.sin(a)) + .02 + .05 * rq.random()) for w in (0, .33, .66, 1)], .008, M_HY, None)
bosse('fond', (60, 60, 1), matiere('terre', (.020, .016, .008), .9), None, (0, 10, -7)); neige(120, (9, 10, 5), (-4.5, -5, .4), .004, .012, (.45, .50, .30), rq); ciel((.030, .050, .012), (.62, .80, .40), .90); lampe((-3.5, -5, 5), (0, 0, .5), 2.2, 300, (1, .97, .88)); lampe((3, 4.2, 3.4), (0, 0, .5), 1.5, 270, (1, .97, .80)); lampe((0, 2, -4), (0, 0, 0), 3, 260, (.9, 1, .75)); camera(PC, (1.0, 19)); cadre(FE, rq, PC['f'], dict(marche=[(1.28, -1.3, 1)], gros=[(1.3, -1.25, 1)], vent=[(1.3, -1.3, 1)])[PLAN], .16)
AVANT = set(o.name for o in bpy.data.objects); A_ = Acarien(); A_.pose(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
if PLAN == 'vent': VO = [bosse('poussiere', (.02 + .04 * rq.random(), .015 + .02 * rq.random(), .012), M_DB, None, (0, 0, 0)) for _ in range(34)]; VP = rq.random((34, 4)); ACTEURS += VO
def pose(t):
    if PLAN == 'vent':
        A_.pose(t, qz(.05) @ qx(.10 + .015 * math.sin(21 * t)), (0, 0, zf(0, 0) + .53), vent=1., amp=0.)
        for o, v in zip(VO, VP): u = (v[0] + t * (.9 + .8 * v[3])) % 1; o.location = (-2.2 + 4.4 * v[1], -4 + 8.5 * u, .3 + 1.9 * v[2] + .15 * math.sin(9 * u + 6 * v[3])); o.rotation_euler = (9 * t + 6 * v[1], 7 * t, 5 * t)
        return
    v = .42 if PLAN == 'marche' else .06; y = (.5 if PLAN == 'marche' else .05) - v * t; A_.pose(t, qz(.12 if PLAN == 'marche' else -.05) @ qy(.02 * math.sin(9 * t)), (0, y, zf(0, y) + .585), pas=v * t / .484, amp=.15)
rendu(pose, ACTEURS)
