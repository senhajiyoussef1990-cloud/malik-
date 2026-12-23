# Jean-Michel le coucou gris, la rousserolle, le nid et le poussin géant : python jeanmichel.py sortie/ plan mode images
from oiseaux import *
from nature import *
import studio
studio.BR = (.42, .50, .36)
PLANS = dict(
 perche=dict(cl='moyen', p=(-1.6, -9.0, 2.75), c=(.12, 0, 2.72), f=84, d=.06, fl=(0, -.2, 2.9), s=3),
 gros=dict(cl='gros', p=(-4.6, -5.0, 3.22), c=(-.16, -.35, 3.22), f=140, d=.05, fl=(-.14, -.45, 3.35), s=4),
 vol=dict(cl='moyen', p=(-.6, -10.5, 2.3), c=(.05, 0, 3.15), f=58, d=.06, fl=(0, 0, 3.1), s=6),
 nid=dict(cl='moyen', p=(-1.2, -7.6, 2.55), c=(-.30, 0, 2.45), f=92, d=.06, fl=(0, -.3, 2.3), s=7))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(21); NID = PLAN == 'nid'
M_P = matiere_attr('plume', .62, Specular_IOR_Level=.22, Sheen_Weight=.15); fy = lambda j, n: (j / (n - 1) - .5) * 2; A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]
GRI, ARD, BLA, BRU = A3(.170, .190, .215), A3(.052, .058, .070), A3(.72, .70, .65), A3(.24, .150, .075)
# ---------------------------------------------------------------- coucou gris adulte : tête et dos gris, ventre blanc rayé de noir, longue queue étagée, oeil et pattes jaunes
def tc_c(P, t, u, W):
    v = lisse(-.30, -.16, P[:, 1]) * lisse(.09, .0, P[:, 2] + .02); c = np.tile(GRI, (len(P), 1)); b = lisse(.10, .55, np.sin(W[:, 1] * 62 + 5 * np.abs(W[:, 0]) + .6 * u * u)); return mx(c, mx(np.tile(BLA, (len(P), 1)), np.tile(A3(.045, .045, .050), (len(P), 1)), b), v)
def tt_c(P, t, u, W): return mx(np.tile(GRI * 1.02, (len(P), 1)), np.tile(GRI * 1.25, (len(P), 1)), lisse(0, -.10, P[:, 2]))
def te_ac(t, u): c = np.tile(ARD, (len(t), 1)) * (1 + .3 * t)[:, None]; return mx(c, np.tile(A3(.02, .02, .025), (len(t), 1)), lisse(.12, .03, np.abs(u)) * .8)
def te_rc(t, u): c = te_ac(t, u); b = lisse(.55, .8, np.sin(t * 34)) * lisse(-.15, -.35, u) * lisse(.92, .8, t); return mx(c, np.tile(BLA, (len(t), 1)), b * .8)
def te_qc(t, u): c = np.tile(A3(.030, .032, .038), (len(t), 1)); ta = lisse(.80, .95, np.sin(t * 40)) * (np.abs(u) < .4); return mx(mx(c, np.tile(BLA, (len(t), 1)), ta * .9), np.tile(BLA, (len(t), 1)), lisse(.945, .965, t))
def pattes_z(c, g): return dict(m_patte=matiere('patte', c, .5), m_griffe=matiere('ongle', g, .4))
JAU = (.62, .40, .04)
COUC = dict(mat=M_P, f=lambda P: smin(smin(ell(P, (0, .02, 0), (.255, .62, .265)), ell(P, (0, -.38, .10), (.195, .34, .215)), .15), ell(P, (0, .52, .035), (.145, .42, .115)), .14), boite=((-.5, -.95, -.5), (.5, 1.1, .6)), pas=.035, tc=tc_c, nc=5200, Lc=lambda P: .07 + .13 * lisse(-.62, .2, P[:, 1]), lc=.36, fond=(.10, .11, .12), leve=.03,
 cou=(0, -.635, .245), rt=.19, ft=lambda P: smin(smin(ell(P, (0, .02, 0), (.160, .215, .160)), ell(P, (0, -.15, -.015), (.090, .13, .078)), .08), ell(P, (0, .14, -.12), (.135, .17, .16)), .1), boite_t=((-.35, -.4, -.35), (.35, .5, .35)), tt=tt_c, nt=4200, Lt=lambda P: .034 + .05 * lisse(-.15, .2, P[:, 1]), fond_t=(.10, .11, .12),
 oeil=((.100, -.108, .034), .038), lacet=1.15, iris=m_iris('iris_c', (.78, .50, .05), (.42, .20, .02), pup=.50, blanc=(.10, .06, .02)), cercle=matiere('cercle', (.72, .44, .03), .45), paup=matiere('paup', (.16, .17, .18), .6),
 bec=dict(p=(0, -.212, -.022), L=.215, l=.050, h=.042, crochet=.16, fuse=.60, coul=((.55, .36, .05), (.030, .030, .032)), mat=matiere_attr('bec', .35, Coat_Weight=.2)),
 aile=dict(plie=((.20, -.36, .13), (.285, .04, .02), (.275, -.30, -.03), (.285, -.10, -.05)), ouvert=((.17, -.30, .15), (.55, -.10, .19), (1.02, -.40, .19), (1.36, -.16, .17)), ev=(.10, 1.28), pente=.07, np=10, ns=9, Lp=lambda f: .84 + .42 * math.sin(math.pi * min(1, f * .85 + .12)), Ls=lambda f: .60 + .10 * f, Lc=.36, rem=[(.066, 'pointe' if j < 10 else 'ronde', .10, .02, te_rc if j < 10 else te_ac) for j in range(19)], couv=[(.062, 'ronde', 0, 0, te_ac) for _ in range(20)]),
 queue=dict(p=(0, .62, .06), defs=[(.074, 'ronde', 0, 0, te_qc) for j in range(10)], ouv=.10, L=lambda a: 1.20 - .42 * a ** 1.5),
 hanche=(.095, .10, -.19), tarse=.020, doigts=((-.25, .13), (.25, .15), (math.pi - .3, .12), (math.pi + .3, .13)), gr=.55, **pattes_z(JAU, (.05, .04, .03)))
# ---------------------------------------------------------------- rousserolle effarvatte : petite, brun chaud, gorge blanche
def tc_r(P, t, u, W): return mx(np.tile(BRU, (len(P), 1)), np.tile(A3(.66, .54, .38), (len(P), 1)), lisse(.07, -.05, P[:, 2]))
def tt_r(P, t, u, W): c = mx(np.tile(BRU * .95, (len(P), 1)), np.tile(A3(.80, .74, .62), (len(P), 1)), lisse(-.02, -.07, P[:, 2]) * lisse(.08, -.02, P[:, 1])); return mx(c, np.tile(A3(.60, .48, .32), (len(P), 1)), lisse(.030, .012, np.abs(P[:, 2] - .070)) * lisse(.06, -.06, P[:, 1]) * .6)
def te_ar(t, u): return mx(np.tile(BRU * .62, (len(t), 1)), np.tile(BRU * 1.1, (len(t), 1)), lisse(.6, 1, np.abs(u)))
ROUS = dict(COUC, f=lambda P: smin(smin(ell(P, (0, .0, 0), (.27, .50, .28)), ell(P, (0, -.32, .10), (.215, .30, .235)), .15), ell(P, (0, .42, .02), (.15, .34, .13)), .14), tc=tc_r, fond=(.10, .07, .045), leve=.06, cou=(0, -.52, .27), tt=tt_r, fond_t=(.10, .07, .045), leve_t=.08, nt=4600, ymax=.52,
 oeil=((.108, -.110, .030), .042), iris=m_iris('iris_r', (.060, .034, .018), (.022, .012, .008), pup=.60, blanc=(.02, .015, .01)), cercle=matiere('cercle_r', (.30, .22, .14), .6), paup=matiere('paup_r', (.20, .13, .07), .6),
 bec=dict(p=(0, -.212, -.020), L=.235, l=.042, h=.032, crochet=.05, fuse=.75, coul=((.42, .27, .15), (.09, .065, .05)), mat=matiere_attr('bec_r', .4)),
 aile=dict(COUC['aile'], ouvert=((.18, -.26, .16), (.50, -.10, .20), (.84, -.32, .20), (1.05, -.14, .18)), Lp=lambda f: .50 + .22 * math.sin(math.pi * min(1, f * .85 + .1)), Ls=lambda f: .44 + .06 * f, Lc=.28, y0=-.24, rem=[(.056, 'ronde', .10, .02, te_ar) for j in range(19)], couv=[(.054, 'ronde', 0, 0, te_ar) for _ in range(20)]),
 queue=dict(p=(0, .50, .04), defs=[(.056, 'ronde', 0, 0, te_ar) for j in range(9)], ouv=.10, L=lambda a: .66 - .12 * a ** 1.5), hanche=(.09, .06, -.20), tarse=.015, gr=.45, doigts=((-.42, .11), (0, .14), (.42, .11), (math.pi, .12)), **pattes_z((.22, .15, .10), (.08, .06, .05)))
# ---------------------------------------------------------------- jeune coucou : brun barré de crème, gosier orange vif, commissures jaunes
def tc_j(P, t, u, W): b = lisse(.0, .5, np.sin(W[:, 1] * 44 + 5 * np.abs(W[:, 0]))); hb = lisse(.10, -.02, P[:, 2]); c = mx(np.tile(A3(.105, .080, .062), (len(P), 1)), np.tile(A3(.52, .42, .30), (len(P), 1)), lisse(.86, .95, t) * .8); return mx(c, mx(np.tile(A3(.62, .54, .42), (len(P), 1)), np.tile(A3(.07, .055, .045), (len(P), 1)), b), hb)
def tt_j(P, t, u, W): c = mx(np.tile(A3(.095, .075, .060), (len(P), 1)), np.tile(A3(.50, .42, .32), (len(P), 1)), lisse(.84, .95, t) * .7); return mx(c, np.tile(BLA, (len(P), 1)), lisse(.055, .035, np.linalg.norm(P - A3(0, .20, .05), axis=1) - .03) * .9)
def te_aj(t, u): return mx(mx(np.tile(A3(.075, .055, .042), (len(t), 1)), np.tile(A3(.30, .15, .07), (len(t), 1)), lisse(.5, .8, np.sin(t * 26))), np.tile(A3(.6, .5, .38), (len(t), 1)), lisse(.95, .98, t))
JEUN = dict(COUC, f=lambda P: smin(smin(ell(P, (0, .0, -.02), (.33, .56, .33)), ell(P, (0, -.38, .08), (.25, .32, .26)), .15), ell(P, (0, .50, .02), (.17, .34, .13)), .14), tc=tc_j, fond=(.05, .04, .032), leve=.09, tt=tt_j, fond_t=(.05, .04, .032), leve_t=.12, cou=(0, -.62, .25), iris=m_iris('iris_j', (.075, .045, .03), (.03, .018, .012), pup=.55, blanc=(.02, .015, .01)), cercle=matiere('cercle_j', (.30, .24, .10), .6), paup=matiere('paup_j', (.10, .08, .065), .6),
 bec=dict(p=(0, -.200, -.020), L=.180, l=.078, h=.046, gor=1.55, crochet=.10, fuse=.60, coul=((.80, .46, .06), (.05, .04, .035)), mat=matiere_attr('bec_j', .4), m_gorge=matiere('gosier', (.90, .20, .02), .35, Subsurface_Weight=.3, Subsurface_Radius=(.05, .02, .01))),
 aile=dict(COUC['aile'], Lp=lambda f: .62 + .18 * math.sin(math.pi * min(1, f * .85 + .1)), rem=[(.070, 'ronde', .10, .02, te_aj) for j in range(19)], couv=[(.064, 'ronde', 0, 0, te_aj) for _ in range(20)]), queue=dict(p=(0, .58, .04), defs=[(.070, 'ronde', 0, 0, te_aj) for j in range(9)], ouv=.14, L=lambda a: .56 - .12 * a ** 1.5))
# ---------------------------------------------------------------- bord d'étang : roseaux, saule
M_VE = [matiere(f've{i}', c, .5) for i, c in enumerate(((.10, .19, .035), (.16, .26, .05), (.24, .30, .07), (.34, .31, .11)))]; [brume(m) for m in M_VE]; M_TI = matiere_attr('tige', .5); brume(M_TI); M_EC = mat_nu(m_mele('ecorce', (.085, .070, .052), (.24, .21, .165)), .9); grain(M_EC, 14, .7); MF = feuilles(M_VE, .22)
def ruban(P, w, mat, n=16):   # feuille de roseau : ruban plié qui retombe
    C = bezier(P, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.cross(T, V3(.15, -.1, 1)); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-6; N = np.cross(S, T); t = np.linspace(0, 1, n); q = (w * np.minimum(1, t * 8 + .3) * (1 - t ** 2.2))[:, None] + .001; V = np.stack([C - S * q + N * q * .35, C, C + S * q + N * q * .35], 1).reshape(-1, 3); return maille('ruban', V, [(i * 3 + j, i * 3 + j + 1, (i + 1) * 3 + j + 1, (i + 1) * 3 + j) for i in range(n - 1) for j in range(2)], mat)
def roseau(x, y, H, r=.022, nf=5, pen=0):
    b, p1, h = V3(x, y, -.5), V3(x + pen * .3, y, H * .5), V3(x + pen, y + .1 * D.normal(), H); C = bezier([b, p1, h], 40); o = maille('tige', tuyau([b, p1, h], ([0, 1], [r, r * .7]), 40, 10), f_tuyau(40, 10), M_TI); k = np.repeat(np.linspace(0, 1, 40), 10); ve = A3(.22, .27, .07) * (1 - .3 * D.random()) + A3(.18, .08, .0) * D.random(); nb = lisse(.02, .006, np.abs((k * H * 1.3) % 1 - .5)); couleurs(o, ve[None] * (1 - .55 * nb[:, None]))
    for j in range(nf): q = C[int(8 + 29 * (j + D.random()) / nf)]; a = D.random() * 6.28; L = .9 + .9 * D.random(); d = V3(math.cos(a), math.sin(a) * .8, 0); ruban([q, q + d * L * .4 + V3(0, 0, L * .42), q + d * L * .95 + V3(0, 0, L * .30 - .5 * L * D.random())], .034 + .02 * D.random(), M_VE[D.integers(3)])
    if H > 3.6 and D.random() < .5: n = 500; t = D.random(n); a = D.random(n) * 6.28; q = h + np.c_[np.cos(a) * .06 * (1 - t), np.sin(a) * .06 * (1 - t), t * .45]; e = q + np.c_[np.cos(a) * .10, np.sin(a) * .10, .10 + .05 * D.random(n)] * (1.1 - t)[:, None]; hh = bpy.data.hair_curves.new('plumeau'); hh.add_curves([2] * n); hh.position_data.foreach_set('vector', np.stack([q, e], 1).ravel().astype(np.float32)); hh.points.foreach_set('radius', np.tile([.006, .002], n).astype(np.float32)); at = hh.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.tile([.26, .17, .11, 1], n).astype(np.float32)); hh.materials.append(M_TI); col.objects.link(bpy.data.objects.new('plumeau', hh))
for i in range(150): y = 2.2 + 13 * D.random() ** 1.4; roseau((D.random() - .5) * (7 + y * 1.0), y, 3.2 + 2.2 * D.random(), nf=4, pen=.5 * D.normal())
EAU = matiere('eau', (.02, .035, .03), .08, Specular_IOR_Level=.6); brume(EAU); maille('eau', np.array([(-60, -14, 0), (60, -14, 0), (60, 80, 0), (-60, 80, 0)], float), [(0, 1, 2, 3)], EAU)
rq = np.random.default_rng(9); M_VG = m_vegetal('vg'); TA = [(.10, .19, .035), (.17, .27, .06), (.26, .32, .09), (.07, .13, .03)]; RM = [rameau(M_VG, rq, TA, 20, 1., (.26, .034), (.22, .19, .10), .35, .75) for _ in range(5)]; M_EL = mat_nu(m_mele('ecorce_l', (.06, .05, .035), (.15, .13, .09)), .9); brume(M_EL)
for x, y, H, R in ((-6.5, 15, 7.5, 3.6), (0.5, 18, 8.5, 4.0), (7.2, 16, 8, 3.8), (-12, 21, 9, 4.6), (13, 22, 9.5, 4.8), (-4, 25, 9.5, 4.6), (5, 27, 10, 5)): arbre(x, y, 0, H, R, RM, M_EL, rq, 460, .55, .26, .55, 9, 1.35)
for i in range(16): y = 12 + 9 * rq.random(); buisson((rq.random() - .5) * 26, y, 0, 1.3 + rq.random(), 1.4 + 1.6 * rq.random(), RM, rq, 60, .95)
if not NID:
    PB = [(-3.4, .5, 1.75), (-1.9, .22, 2.08), (-.7, .02, 2.20), (.5, 0, 2.26), (1.6, .16, 2.44), (2.7, .4, 2.95)]
    def branche(P, r0, r1, n=60): V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2 * 1.05, r1]), n, 18); C = np.repeat(bezier(P, n), 18, 0); d = V - C; V = C + d * (1 + .12 * bruit(V, 3.2, r0 * 50) + .08 * bruit(V, 9, 2))[:, None]; return maille('branche', V, f_tuyau(n, 18), M_EC)
    branche(PB, .15, .055); RA = [PB[3:], [(-1.9, .22, 2.08), (-2.2, .4, 2.7), (-2.0, .6, 3.4), (-2.5, .7, 4.0)], [(1.6, .16, 2.44), (2.1, -.1, 2.35), (3.0, -.2, 2.2)], [(2.0, .24, 2.6), (2.1, .5, 3.2), (2.6, .6, 3.8)]]
    for R_ in RA[1:]: branche(R_, .055, .014, 30)
    for R_ in RA:
        C = bezier(R_, 60)
        for j in range(17):
            q = C[D.integers(12, 60)]
            if (q[0] > 1.05 or q[0] < -1.9): a = D.random() * 6.28; pose_r(RM[D.integers(5)], tuple(q), (math.cos(a), math.sin(a) * .7, .25 + .5 * D.random()), .42 + .25 * D.random(), D)
else:   # coupe tressée accrochée à trois tiges
    for x, y in ((-.42, .10), (.44, .16), (.05, .46), (-1.35, .8), (1.3, .5), (1.75, 1.0), (-1.9, 1.2)): roseau(x, y, 4.2 + .6 * D.random(), .030, 4, .10 * D.normal())
    n = 5200; a = D.random(n) * 6.28; z = D.random(n) ** .8; r = .27 + .19 * z ** .55 + .055 * D.normal(size=n) * .7; t = np.linspace(-1, 1, 6); L = .35 + .55 * D.random(n); inc = D.normal(size=n) * .22; w = a[:, None] + L[:, None] * t; rr = r[:, None] + .018 * np.sin(w * 7 + a[:, None] * 9); q = np.stack([rr * np.cos(w), rr * np.sin(w), 1.62 + .50 * z[:, None] + inc[:, None] * .16 * t + .02 * np.sin(5 * w)], -1); h = bpy.data.hair_curves.new('nid'); h.add_curves([6] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.0085 * np.array([.4, 1, 1, 1, 1, .4]), n).astype(np.float32)); c = A3(.40, .29, .15) * (.5 + .9 * D.random((n, 1))) + A3(.02, .03, 0) * D.random((n, 1)); at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[c, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_TI); col.objects.link(bpy.data.objects.new('nid', h)); bosse('fond', (.40, .40, .30), matiere('fond', (.10, .07, .04), .9), None, (0, 0, 1.86))
if NID: POS_R = V3(-1.02, -.44, 2.95); PT = [(-2.6, -.3, 2.86), (-1.6, -.42, 2.73), (-1.02, -.44, 2.73), (-.82, -.44, 2.69)]; CT = bezier(PT, 200); PR_ = lambda dx: CT[np.argmin(np.abs(CT[:, 0] - POS_R[0] - dx))] + V3(0, 0, .030); o = maille('tige_c', tuyau(PT, ([0, 1], [.028, .022]), 40, 10), f_tuyau(40, 10), M_TI); couleurs(o, np.tile(A3(.30, .28, .09), (400, 1)))
ciel((.42, .52, .30), (.70, .84, .95), .95); lampe((-5, -5, 8), (0, 0, 2.6), 2.2, 760, (1, .95, .84)); lampe((4.5, 4.5, 7), (0, 0, 2.8), 1.6, 1200, (1, .90, .70)); lampe((-4, 4, 5), (0, 0, 2.8), 1.8, 420, (.80, .92, 1)); camera(PC, (2.0, 26)); cadre(RM, rq, PC['f'], dict(perche=[(-1.1, -1.0, 5), (1.12, -.95, 4)], gros=[(-1.12, -1.05, 4)], vol=[(1.1, -1.05, 6)], nid=[(1.12, .95, 4), (-1.1, -1.05, 6)])[PLAN], .55)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects)
if NID:
    J_ = Oiseau(JEUN); R_ = Oiseau(ROUS); M_CH = matiere('chenille', (.22, .42, .06), .4); CHN = maille('chenille', tuyau([(0, 0, 0), (0, 0, .1), (0, 0, .2)], ([0, 1], [.02, .02]), 20, 10), f_tuyau(20, 10), M_CH)
else: O_ = Oiseau(COUC)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
if not NID: Cb = bezier(PB, 400); patte = lambda x: Cb[np.argmin(np.abs(Cb[:, 0] - x))] + V3(0, 0, .102)
def pose(t):
    if PLAN == 'vol': b = math.sin(2 * math.pi * 2.8 * t); O_.pose(t, qzz(-.80) @ qy(-.42) @ qx(-.10), (0, 0, 3.05 - .05 * b), tete=((0, -.03, -.05), (.05, 0, 0)), aile=1, batt=.10 + .55 * b, bout=.30 * math.sin(2 * math.pi * 2.8 * t - .9), queue=(.22, -.02, 0)); return
    if NID:   # le jeune coucou, énorme, réclame ; la rousserolle, minuscule, se tient sur son dos et le nourrit
        fr = math.sin(2 * math.pi * 7 * t); k = E(t, (.8, 0), (1.05, 1), (1.4, 1), (1.7, 0)); J_.r.scale = (.92,) * 3; J_.pose(t, qzz(-1.05) @ qx(-.42), (.02, .0, 2.17), tete=((0, -.02, .05), (-.30 + .05 * math.sin(3 * t), 0, .38)), bec=1.3 + .12 * math.sin(9 * t), aile=.10 + .025 * fr, batt=-.3, perchoir=[((-.1, 0, 1.75), (0, -1, 0), (0, 0, 1))] * 2, gonfle=.03, queue=(.1, .05, 0))
        R_.r.scale = (.46,) * 3; av = V3(.96, .25, .0); base = POS_R + V3(.05 * k, 0, -.02 * k); pc = [PR_(-.05), PR_(.06)]; R_.pose(t, qzz(1.40) @ qx(-.55 + .30 * k), base, tete=((0, -.02 * k, 0), (.55 + .22 * k, 0, 0)), bec=.20, queue=(.05, .12 * k, 0), perchoir=[(q_, av, (0, 0, 1)) for q_ in pc]); M = R_.T.matrix_basis; p = R_.r.matrix_basis @ M @ Vector((0, -.42, -.05)); l_ = R_.r.matrix_basis.to_3x3() @ M.to_3x3() @ Vector((1, 0, 0)); print('BEC_R', p, 'GUEULE', J_.r.matrix_basis @ J_.T.matrix_basis @ Vector((0, -.36, -.02))) if t < 2 else 0; p, l_ = np.array(p), np.array(l_) / .46; s_ = .02 * math.sin(6 * t); bouge(CHN, tuyau([p - l_ * .10 - V3(0, 0, .07 + s_), p, p + l_ * .11 - V3(0, 0, .06 - s_)], ([0, .1, .9, 1], [.006, .021, .021, .006]), 20, 10)); return
    lac = dict(perche=-.75, gros=-.55)[PLAN]; sa = lambda a, b: E(t, (a, 0), (a + .08, 1), (b, 1), (b + .08, 0)); tr = .50 * sa(.6, 1.5) - .35 * sa(1.9, 2.8); av = V3(math.sin(lac) * .5, -math.cos(lac * .5), 0); av /= np.linalg.norm(av); bal = .02 * math.sin(1.9 * t)
    O_.pose(t, qzz(lac) @ qx(-.52), (.02 - .10 * math.sin(lac), .08, 2.70 + bal * .3), tete=((0, .0, .01), (.44 + .04 * math.sin(1.7 * t), .10 * tr, tr)), queue=(.05, .10 + .04 * math.sin(1.9 * t), 0), perchoir=[(patte(x), av, (0, 0, 1)) for x in (-.11, .11)], clig=cli(t, 1.72, 3.1))
rendu(pose, ACTEURS)
