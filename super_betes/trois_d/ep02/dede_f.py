# Dédé le drongo brillant, dans le Kalahari : python dede.py sortie/ plan decor|animal|tout images
from oiseaux import *
from nature import *
import studio
if os.environ.get('FIN'): exec(open('plume_fine.py').read())
studio.BR = (.62, .46, .27)
PLANS = dict(
 perche=dict(cl='moyen', p=(-1.6, -9.0, 2.7), c=(.10, 0, 2.75), f=88, d=.06, fl=(0, -.2, 2.9), s=3),
 gros=dict(cl='gros', p=(-4.6, -5.0, 3.22), c=(-.16, -.35, 3.24), f=150, d=.05, fl=(-.12, -.45, 3.35), s=4),
 cri=dict(cl='moyen', p=(2.2, -8.8, 2.4), c=(0, 0, 2.80), f=92, d=.06, fl=(0, -.2, 2.9), s=5),
 vol=dict(cl='moyen', p=(-.6, -10.5, 1.9), c=(.05, 0, 3.15), f=60, d=.06, fl=(0, 0, 3.1), s=6),
 suri=dict(cl='moyen', p=(-1.6, -12.6, 1.25), c=(.05, -5, .98), f=68, d=.07, fl=(-.3, -5.3, 1.7), s=7))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(11); BR = (.62, .50, .36)
# ---------------------------------------------------------------- l'oiseau
M_N = matiere_attr('plume_noire', .42, Coat_Weight=.0, Specular_IOR_Level=.30)
def noir(P, t, u, W): k = (.5 + .5 * np.sin(W @ np.array([3.1, 2.2, 4.0]) + 1.2))[:, None]; return np.array([.0035, .006, .011]) * (1 - k) + np.array([.006, .007, .008]) * k + np.array([.0015, .004, .008]) * lisse(.5, 1, t)[:, None]
te_l = lambda t, u: np.tile(np.array([.005, .006, .008]), (len(t), 1)) * (1 + .5 * lisse(.0, .9, t))[:, None] + np.array([.006, .005, .004]) * (np.abs(u) < .1)[:, None]
fy = lambda j, n: (j / (n - 1) - .5) * 2
DEDE = dict(mat=M_N, f=lambda P: smin(smin(ell(P, (0, .02, 0), (.275, .60, .285)), ell(P, (0, -.38, .10), (.215, .34, .235)), .15), ell(P, (0, .50, .035), (.15, .42, .115)), .14), boite=((-.5, -.95, -.5), (.5, 1.0, .6)), pas=.035, tc=noir, nc=4200, Lc=lambda P: .075 + .15 * lisse(-.62, .2, P[:, 1]), lc=.36, fond=(.004, .004, .005), leve=.045,
 cou=(0, -.635, .255), rt=.21, ft=lambda P: smin(smin(ell(P, (0, .02, 0), (.185, .235, .178)), ell(P, (0, -.17, -.02), (.105, .14, .085)), .08), ell(P, (0, .15, -.13), (.150, .17, .17)), .1), boite_t=((-.35, -.4, -.35), (.35, .5, .35)), tt=noir, nt=4200, Lt=lambda P: .036 + .05 * lisse(-.15, .2, P[:, 1]), fond_t=(.004, .004, .005),
 oeil=((.112, -.122, .036), .042), lacet=1.12, iris=m_iris('iris_d', (.36, .030, .012), (.12, .008, .005), pup=.62, blanc=(.02, .01, .01)), cercle=matiere('cercle', (.012, .012, .013), .5), paup=matiere('paup', (.016, .016, .018), .6),
 bec=dict(p=(0, -.235, -.022), L=.250, l=.068, h=.062, crochet=.22, fuse=.60, coul=((.012, .012, .013), (.020, .020, .022)), mat=matiere_attr('bec', .30, Coat_Weight=.3), soies=16),
 aile=dict(plie=((.20, -.36, .13), (.285, .04, .02), (.275, -.30, -.03), (.285, -.10, -.05)), ouvert=((.18, -.30, .16), (.55, -.12, .20), (.98, -.38, .20), (1.30, -.18, .18)), ev=(.12, 1.30), pente=.07, np=10, ns=9, Lp=lambda f: .86 + .30 * math.sin(math.pi * min(1, f * .85 + .1)) , Ls=lambda f: .66 + .10 * f, Lc=.38, rem=[(.072, 'pointe' if j < 10 else 'ronde', .10, .02, te_l) for j in range(19)], couv=[(.066, 'ronde', 0, 0, te_l) for _ in range(20)]),
 queue=dict(p=(0, .60, .06), defs=[(.072, 'pointe', 0, .16 * np.sign(fy(j, 10)) * abs(fy(j, 10)) ** 2, te_l) for j in range(10)], ouv=.16, L=lambda a: .92 + .34 * a ** 1.6),
 hanche=(.10, .10, -.20), tarse=.021, doigts=((-.42, .13), (0, .16), (.42, .13), (math.pi, .13)), m_patte=matiere('patte', (.016, .015, .015), .5), m_griffe=matiere('ongle', (.02, .018, .018), .35), gr=.62)
# ---------------------------------------------------------------- le Kalahari
def relief(x, y): return .10 * np.sin(x * .35 + y * .22) + .05 * np.sin(y * .9 - x * .4) + .25 * lisse(8, 40, y) * np.sin(x * .12)
M_SA = mat_nu(m_mele('sable', (.185, .090, .040), (.30, .165, .080)), .95); grain(M_SA, 9, .35); brume(M_SA)
GN = 200; GX = np.linspace(-60, 60, GN); GY = np.concatenate([np.linspace(-14, 12, 130), np.linspace(12.5, 110, 70)]); X, Y = np.meshgrid(GX, GY, indexing='ij'); maille('sol', np.c_[X.ravel(), Y.ravel(), relief(X, Y).ravel()], [(i * GN + j, (i + 1) * GN + j, (i + 1) * GN + j + 1, i * GN + j + 1) for i in range(GN - 1) for j in range(GN - 1)], M_SA)
M_HER = matiere_attr('herbe', .6); brume(M_HER); n = 60000; tx, ty = (D.random(900) - .5) * 60, -3 + 45 * D.random(900) ** 1.2; k = D.integers(900, size=n); x = tx[k] + D.normal(size=n) * .22; y = ty[k] + D.normal(size=n) * .22; L = (.5 + .9 * D.random(900))[k] * (.5 + .6 * D.random(n)); a = np.arctan2(y - ty[k], x - tx[k]) + D.normal(size=n) * .5; b = L * (.25 + .5 * D.random(n)); t = np.linspace(0, 1, 4)
q = np.stack([x[:, None] + np.cos(a)[:, None] * b[:, None] * t ** 1.7, y[:, None] + np.sin(a)[:, None] * b[:, None] * t ** 1.7, relief(x, y)[:, None] + L[:, None] * t * (1 - .12 * t)], -1); h = bpy.data.hair_curves.new('herbe'); h.add_curves([4] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.011 * (1 - .85 * t), n).astype(np.float32)); r_ = D.random((n, 1)); ch = np.array([.42, .30, .12]) * (1 - r_) + np.array([.62, .50, .25]) * r_; at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[ch, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_HER); col.objects.link(bpy.data.objects.new('herbe', h))
M_EC = mat_nu(m_mele('ecorce', (.13, .095, .070), (.33, .275, .22)), .9); grain(M_EC, 14, .7); M_EL = mat_nu(m_mele('ecorce_loin', (.09, .06, .04), (.18, .13, .09)), .9); brume(M_EL); M_AC = [matiere(f'ac{i}', c, .6) for i, c in enumerate(((.10, .13, .035), (.17, .18, .055), (.25, .21, .07)))]; [brume(m) for m in M_AC]; MAC = feuilles(M_AC, .30)
def branche(P, r0, r1, mat=None, n=60, bos=.10): V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2 * 1.05, r1]), n, 18); C = np.repeat(bezier(P, n), 18, 0); d = V - C; V = C + d * (1 + bos * bruit(V, 3.2, r0 * 50) + .7 * bos * bruit(V, 9, 2))[:, None]; return maille('branche', V, f_tuyau(n, 18), mat or M_EC)
brs = branche if PLAN != "suri" else (lambda *a, **k: None); DZ = 6 if PLAN == 'suri' else 0; PB = [(-3.4, .5, 1.55), (-1.9, .22, 2.02), (-.7, .02, 2.20), (.5, 0, 2.26), (1.6, .16, 2.42), (2.7, .4, 2.85)]; PB = [(x, y + 60 * (DZ > 0), z) for x, y, z in PB]; brs(PB, .15, .055); brs([(-1.9, .22, 2.02), (-2.2, .5, 2.7), (-2.1, .8, 3.4), (-2.4, 1.0, 4.0)], .075, .02); brs([(1.6, .16, 2.42), (2.1, -.2, 2.35), (2.8, -.35, 2.5)], .045, .012); brs([(-3.4, .5, 1.55), (-4.2, .7, .8), (-4.6, .8, -.3)], .20, .30); brs([(2.0, .24, 2.55), (2.1, .5, 3.1), (2.5, .7, 3.5)], .035, .010)
rq = np.random.default_rng(9); M_VG = m_vegetal('vg')
if PLAN == 'suri':   # brindilles et herbes sèches autour d'eux
    n = 1500; x = rq.normal(size=n) * 3; y = -5.6 + rq.normal(size=n) * 1.5; g = np.hypot(x, y + 5.1) > 0; x, y = x[g], y[g]; herbes(x, y, relief(x, y) + .004, .05 + .16 * rq.random(len(x)), [(.40, .30, .16), (.24, .16, .09)], M_HER, rq, .006, 3.5, 'paille'); k = rq.integers(26, size=5200); cx, cy = rq.normal(size=26) * 3.2, -5.2 + rq.normal(size=26) * 1.7; ok = (np.abs(cx) > 1.35) & (cy > -8); x = cx[k] + rq.normal(size=5200) * .11; y = cy[k] + rq.normal(size=5200) * .11; x, y = x[ok[k]], y[ok[k]]; herbes(x, y, relief(x, y), .18 + .38 * rq.random(len(x)), [(.46, .32, .13), (.62, .48, .24)], M_HER, rq, .007)
TA = [(.13, .17, .045), (.20, .23, .07), (.30, .27, .09), (.10, .12, .04)]; RA = [rameau(M_VG, rq, TA, 22, 1., (.15, .040), (.28, .22, .16), .15, 1.05) for _ in range(5)]
for x, y, H, R in ((-4.6, 11, 5.4, 3.0), (4.4, 13, 6.2, 3.4), (.4, 19, 6.6, 3.6), (-9.5, 18, 7.0, 4.0), (9.8, 21, 7.4, 4.2), (-4.5, 30, 7.5, 4.4), (5.5, 34, 8, 4.8), (-15, 34, 8, 4.8), (17, 38, 8.5, 5), (0, 48, 8.5, 5.5), (-10, 52, 9, 5.5), (12, 56, 9, 5.5)): arbre(x, y, float(relief(np.array(x), np.array(y))), H, R, RA, M_EL, rq, 620 if y < 25 else 300, .26, .17, 0, 8, .95 if y < 25 else 1.4)
if PLAN == 'gros':   # le gros plan regarde vers la droite : arbres et buissons dans cet axe
    for x, y, H, R in ((7.4, 9.2, 4.6, 2.4), (10.4, 9.6, 5.0, 2.6), (10.6, 14.0, 5.4, 2.8), (15.5, 15.5, 6.0, 3.2), (15, 19.5, 6.4, 3.4)): arbre(x, y, float(relief(np.array(x), np.array(y))), H, R, RA, M_EL, rq, 420, .42, .15, 0, 8, .9)
for i in range(34): y = 6 + 38 * rq.random() ** 1.3; x = (rq.random() - .5) * (9 + y * 1.1); buisson(x, y, float(relief(np.array(x), np.array(y))), .8 + .7 * rq.random(), .7 + .9 * rq.random(), RA, rq, 46, .62, M_EL)
n = 26000; k = rq.integers(520, size=n); cx, cy = (rq.random(520) - .5) * 15, 1.2 + 15 * rq.random(520) ** 1.4; x = cx[k] + rq.normal(size=n) * .16; y = cy[k] + rq.normal(size=n) * .16; herbes(x, y, relief(x, y), (.9 + 1.1 * rq.random(520))[k] * (.5 + .6 * rq.random(n)), [(.46, .32, .13), (.66, .52, .26), (.52, .42, .20)], M_HER, rq, .012)
ciel((.92, .72, .48), (.42, .60, .86), .85); lampe((-5, -5, 8), (0, 0, 2.6), 2.2, 640, (1, .93, .80)); lampe((4.5, 5.5, 5.6), (0, 0, 2.8), 1.4, 2000, (1, .76, .46)); lampe((-4, 4, 5), (0, 0, 2.8), 1.8, 420, (.80, .90, 1))
for i in range(70): o_ = bosse('caillou', (.012 + .03 * D.random() ** 2,) * 3, M_EC, None, (D.normal() * 2.5, -5 + 2.2 * D.normal(), .0)); o_.scale = (1, .8, .55); o_.location[2] = float(relief(np.array(o_.location[0]), np.array(o_.location[1]))) + .005
if PLAN == 'suri':
    for p_, c_ in (((-5, -10, 7), (1, .92, .78)), ((4.5, -1, 6), (1, .84, .60)), ((-4, -1, 4), (.8, .9, 1))): lampe(p_, (0, -5, 1), 2., 420, c_)
camera(PC, (4, 62)); cadre(RA, rq, PC['f'], dict(perche=[(-1.1, -1.0, 5), (1.12, .9, 4)], gros=[(1.1, -1.05, 4)], cri=[(-1.12, .95, 5), (1.1, -1.1, 4)], vol=[(-1.1, -1.05, 6)], suri=[(1.1, -1.02, 6), (-1.12, .98, 3)])[PLAN], .60)
# ---------------------------------------------------------------- acteurs et jeu
AVANT = set(o.name for o in bpy.data.objects); exec('from suricate import *\nSU = [Suricate(1.), Suricate(.90)]') if PLAN == 'suri' else exec('O_ = Oiseau(DEDE)'); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
Cb = bezier(PB, 400)
def patte(x): i = np.argmin(np.abs(Cb[:, 0] - x)); return Cb[i] + V3(0, 0, .102)
def pose(t):
    if PLAN == 'suri':
        z_ = lambda x, y: (x, y, float(relief(np.array(x), np.array(y)))); k = E(t, (.5, 0), (.75, 1), (1.7, 1), (1.95, 0)); k2 = E(t, (1.0, 0), (1.2, 1), (2.6, 1), (2.9, 0))
        SU[0].pose(t, z_(-.42, -5.2), -.25, (.04, .10 * k, -.45 + .95 * k), .04 * math.sin(1.1 * t), clig=cli(t, 1.4)); SU[1].pose(t, z_(.52, -4.9), .30, (-.10 * k2, 0, .55 - 1.1 * k2), .05 * math.sin(.9 * t + 1), clig=cli(t, .5, 2.2), dt=.6); return
    if PLAN == 'vol': b = math.sin(2 * math.pi * 3.2 * t); O_.pose(t, qzz(-.80) @ qy(-.42) @ qx(-.22), (0, 0, 3.05 - .05 * b), tete=((0, -.02, -.04), (.12, 0, 0)), aile=1, batt=.18 + .62 * b, bout=.30 * math.sin(2 * math.pi * 3.2 * t - .9), queue=(.42, -.02, 0), regard_=(0, 0)); return
    lac = dict(perche=-.75, gros=-.55, cri=.85)[PLAN]; inc = -.80; sa = lambda a, b: E(t, (a, 0), (a + .07, 1), (b, 1), (b + .07, 0)); tr = (.55 * sa(.6, 1.5) - .35 * sa(1.9, 2.8)) if PLAN != 'cri' else 0; cr = max(E(t, (.45, 0), (.55, 1), (.75, 1), (.85, 0)), E(t, (1.05, 0), (1.12, 1), (1.4, 1), (1.5, 0))) if PLAN == 'cri' else 0
    av = V3(math.sin(lac) * .5, -math.cos(lac * .5), 0); av /= np.linalg.norm(av); q = qzz(lac) @ qx(inc - .10 * cr); pe = [(patte(x), av, (0, 0, 1)) for x in ((-.11, .11) if lac < 0 else (-.11, .11))]; bal = .02 * math.sin(2.1 * t)
    O_.pose(t, q, (.02 - .10 * math.sin(lac), .10, 2.80 + bal * .3), tete=((0, .02, .02), (.74 - .25 * cr + .04 * math.sin(1.7 * t), .10 * tr, tr)), bec=cr, queue=(.10 * cr + .05, .02 + .16 * cr + .03 * math.sin(2.1 * t), 0), perchoir=pe, gonfle=.05 * cr, clig=cli(t, 1.72, 3.1), regard_=(0, 0))
rendu(pose, ACTEURS)
