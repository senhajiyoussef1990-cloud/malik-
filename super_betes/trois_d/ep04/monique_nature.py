# Monique le tisserin républicain (Philetairus socius) en reportage : python monique_nature.py sortie/ plan mode images
# plans n_* : 1 unité = 1 m (l'arbre et le nid géant) ; autres plans : 1 unité = 7 cm
from oiseau_base import *
import re as re_
VUE = PLAN; PLAN, NV = re_.match(r'(.*?)(\d*)$', VUE).groups(); NV = int(NV or 0); RV = np.random.default_rng(500 + sum(map(ord, VUE)))   # m_gros2 = deuxième prise : même scène, autre angle, autre moment, autres gestes
studio.BR = (.66, .48, .30); K = PLAN[0]; NID = K == 'n'; HEURE = dict(n_soleil='soleil', n_nuit='nuit', n_soir='soir', c_nuit='nuit').get(PLAN, 'jour')
if HEURE == 'nuit': studio.BR = (.010, .016, .034)
if HEURE == 'soir': studio.BR = (.80, .36, .12)
if HEURE == 'soleil': studio.BR = (.80, .62, .40)
PLANS = dict(
 n_vie=dict(cl='large', p=(-5.0, -15.5, 1.7), c=(.25, 0, 3.35), f=44, d=.04, fl=(0, 0, 3.4)),
 n_bas=dict(cl='large', p=(2.6, -6.4, .75), c=(.15, 0, 3.35), f=32, d=.012, fl=(0, -.9, 3.0)),
 n_soleil=dict(cl='large', p=(6.5, -14.0, 1.5), c=(-.9, 0, 3.5), f=40, d=.03, fl=(0, 0, 3.4)),
 n_nuit=dict(cl='large', p=(6.5, -14.0, 1.5), c=(-.9, 0, 3.5), f=40, d=.03, fl=(0, 0, 3.4)),
 n_soir=dict(cl='large', p=(-8.5, -19.0, 1.1), c=(1.4, 0, 3.2), f=46, d=.03, fl=(0, 0, 3.4)),
 m_perche=dict(cl='moyen', p=(-3.4, -8.4, 2.5), c=(.35, -.05, 2.72), f=86, d=.060, fl=(0, -.2, 2.7)),
 m_gros=dict(cl='gros', p=(-4.2, -6.2, 2.75), c=(.22, -.22, 2.90), f=128, d=.055, fl=(0, -.45, 3.0)),
 m_profil=dict(cl='gros', p=(6.6, -5.4, 2.9), c=(-.35, 0, 2.68), f=104, d=.055, fl=(0, -.25, 2.8)),
 m_voisins=dict(cl='moyen', p=(1.4, -11.2, 2.3), c=(.15, 0, 2.72), f=78, d=.060, fl=(0, -.2, 2.7)),
 m_vol=dict(cl='moyen', p=(-1.6, -9.6, 2.2), c=(.25, 0, 2.85), f=74, d=.055, fl=(0, -.1, 2.7)),
 m_sol=dict(cl='moyen', p=(-3.2, -7.6, .62), c=(.30, -.1, .56), f=84, d=.055, fl=(0, -.2, .6)),
 m_toit=dict(cl='moyen', p=(4.6, -9.0, 2.1), c=(-.25, 0, 1.05), f=78, d=.060, fl=(0, -.2, 1.2)),
 t_trous=dict(cl='moyen', p=(-2.6, -5.0, -5.6), c=(.12, -.05, -.10), f=60, d=.040, fl=(.1, -.2, -.5)),
 t_brin=dict(cl='gros', p=(3.4, -7.2, -2.7), c=(-.16, -.40, -1.10), f=84, d=.045, fl=(-.5, -.75, -1.2)),
 t_tete=dict(cl='gros', p=(-1.7, -5.6, -3.4), c=(.38, -.40, -.52), f=92, d=.045, fl=(.2, -.3, -.45)),
 c_jour=dict(cl='moyen', p=(.5, -7.4, .95), c=(.10, 0, -.10), f=76, d=.045, fl=(0, -.35, 0)),
 c_nuit=dict(cl='moyen', p=(.5, -7.4, .95), c=(.10, 0, -.10), f=76, d=.045, fl=(0, -.35, 0)),
 f_pose=dict(cl='moyen', p=(4.4, -9.8, 2.35), c=(-.20, 0, 2.95), f=82, d=.060, fl=(0, -.2, 3.0)),
 f_gros=dict(cl='gros', p=(-3.6, -7.2, 3.0), c=(.24, -.2, 3.22), f=128, d=.055, fl=(0, -.5, 3.3)),
 f_voisin=dict(cl='moyen', p=(-4.6, -7.8, 2.9), c=(.50, .3, 2.95), f=76, d=.070, fl=(.0, -.2, 3.0)))
AUTRES = dict(   # prises supplémentaires (aucune image ni aucun cadrage repris) ; t0 = moment de l'action, cap = orientation de l'oiseau
 m_gros2=dict(p=(5.4, -5.6, 3.3), c=(-.12, -.22, 2.92), f=118, cap=-1., t0=.3), m_gros3=dict(p=(-.9, -7.6, 2.0), c=(.0, -.2, 2.93), f=122, cap=.25, t0=1.1), m_gros4=dict(p=(-6.4, -3.6, 3.1), c=(.05, -.25, 2.90), f=112, cap=1.5, t0=.2, toilette=1),
 m_sol2=dict(p=(5.0, -5.8, .50), c=(.0, -.2, .50), f=70, t0=1.9), n_vie2=dict(p=(-11.0, -10.0, 2.4), c=(.1, 0, 3.4), f=40), m_voisins2=dict(p=(-5.0, -8.4, 3.2), c=(-.95, 0, 2.78), f=100, t0=1.2), m_voisins3=dict(p=(5.8, -9.0, 2.1), c=(.55, 0, 2.75), f=84, t0=2.),
 n_bas2=dict(p=(-3.2, -5.0, .5), c=(.1, 0, 3.4), f=25), n_bas3=dict(p=(.4, -8.6, 1.3), c=(0, 0, 3.4), f=30), t_trous2=dict(p=(3.2, -4.4, -5.0), c=(.1, 0, -.2), f=48, t0=.4), t_tete2=dict(p=(2.7, -5.2, -3.7), c=(.25, -.35, -.55), f=78, t0=.45),
 m_toit2=dict(p=(-5.4, -8.0, 2.7), c=(.2, 0, 1.15), f=72, t0=.6), c_jour2=dict(p=(-2.7, -6.9, .9), c=(-.02, 0, -.12), f=92, t0=.7), c_jour3=dict(p=(2.8, -6.9, .5), c=(.05, 0, -.10), f=66, t0=1.5), n_soleil2=dict(p=(12.0, -10.0, 1.2), c=(-.3, 0, 3.4), f=44),
 m_perche2=dict(p=(4.2, -8.0, 2.2), c=(.62, 0, 2.74), f=88, cap=-.8, t0=.5), m_perche3=dict(p=(-1.3, -9.4, 3.5), c=(.55, 0, 2.74), f=74, t0=1.3, toilette=-.5), f_gros2=dict(p=(4.6, -6.2, 2.7), c=(-.12, -.2, 3.2), f=112, cap=-1., t0=.4), f_pose2=dict(p=(-5.4, -8.8, 3.5), c=(.25, 0, 2.95), f=62, cap=-.9, t0=.9),
 f_voisin2=dict(p=(4.8, -8.4, 2.4), c=(1.35, .1, 2.88), f=84, t0=.8), m_profil2=dict(p=(-7.0, -5.0, 2.5), c=(.25, 0, 2.70), f=92, cap=-1., t0=.6), m_vol2=dict(p=(3.4, -9.0, 1.7), c=(-.35, 0, 2.85), f=64), t_brin2=dict(p=(-4.4, -6.4, -2.6), c=(-.62, -.45, -1.05), f=80, t0=.3), n_soir2=dict(p=(6.5, -21.0, 1.3), c=(-1.0, 0, 3.3), f=42))
AU = AUTRES.get(VUE, {}); T0, CF, TOI = AU.get('t0', 0.), AU.get('cap', 1.), AU.get('toilette', 0)
if NV: PLANS[PLAN] = dict(PLANS[PLAN], **{k: v for k, v in AU.items() if k in 'pcf'})
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); BRU, CRE, NOI, GRI = A3(.165, .092, .048), A3(.60, .47, .33), A3(.022, .017, .014), A3(.42, .33, .24)
def tc(P, t, u, W): bo = np.maximum(lisse(.80, .92, t), lisse(.72, .98, np.abs(u)) * lisse(.3, .6, t)); dos = lisse(.02, .14, P[:, 2] + .03 * bruit(P, 6, 2)); fl_ = lisse(.13, .19, np.abs(P[:, 0])) * lisse(-.15, .05, P[:, 1]) * lisse(.12, .02, P[:, 2]) * lisse(-.20, -.10, P[:, 2]); c = LI(P, CRE * 1.05, BRU * .75, dos); c = mx(c, T1(CRE, len(P)), dos * bo * .85); c = mx(c, T1(NOI, len(P)), fl_ * (1 - bo) * .9); return mx(c, T1(GRI, len(P)), lisse(-.38, -.55, P[:, 1]) * .5 * (1 - dos))
def te_ep(P, t, u, W):   # manteau : plumes brun sombre à liseré chamois
    n = len(P); c = mx(T1(BRU * .62, n), T1(BRU * 1.25, n), lisse(.1, .7, t)); bo = np.maximum(lisse(.80, .93, t + .10 * np.abs(u)), lisse(.80, 1., np.abs(u)) * lisse(.35, .7, t)); c = mx(c, T1(CRE * .92, n), bo * .85); c = mx(c, T1(GRI * 1.12, n), lisse(-.27, -.40, P[:, 1] + .03 * bruit(P, 14, 1)) * .8); return mx(c, tc(P, t, u, W), lisse(.10, -.02, P[:, 2]))
def tt(P, t, u, W): c = LI(P, CRE * .85, BRU * .95, lisse(.045, .085, P[:, 2] + .15 * P[:, 1])); m = lisse(.108, .080, np.linalg.norm((P - V3(0, -.225, -.055)) * A3(.95, 1, .85), axis=1)); return mx(c, T1(NOI, len(P)), m * .97)
te = uni(BRU * .55, CRE * .9, .72)
SP = espece(tc, tt, te, te, uni(BRU * .38, CRE * .55, .8), queue=(.56, .06, 9, .055), f=lambda P: smin(smin(ell(P, (0, .0, -.01), (.262, .47, .272)), ell(P, (0, -.30, .10), (.205, .28, .222)), .15), ell(P, (0, .38, .02), (.15, .30, .13)), .14), bout_nu=.585, nt=8200, Lt=lambda P: .026 + .045 * lisse(-.12, .2, P[:, 1]), leve_t=.02, leve=.02, cil=.86, Le=lambda P: np.full(len(P), .150), te_=te_ep, pq=(0, .44, .04), cou=(0, -.47, .28), bec=dict(p=(0, -.200, -.020), L=.150, l=.052, h=.060, crochet=.08, fuse=.62, coul=((.27, .27, .28), (.20, .21, .235)), mat=realiste(matiere_attr('bec_m', .55, Specular_IOR_Level=.3), 9, 40, 60, .3, .3)), aile=dict(y0=-.22, Lp=lambda f: .40 + .16 * math.sin(math.pi * min(1, f * .85 + .1)), Ls=lambda f: .38 + .05 * f, Lc=.26), **duo_yeux('m', (.045, .026, .016), (.018, .010, .007), .62, (.20, .15, .10), (.14, .09, .055)), **pattes_z((.27, .19, .13), (.07, .05, .04), 'm'))
if NID: SP = dict(SP, nc=900, nt=500)
# --- fauconnet d'Afrique (Polihierax semitorquatus), femelle : dos roux, dessous blanc, cire, cercle de l'œil et pattes rouge orangé
GF, BL, ROU, NF = A3(.205, .225, .265), A3(.80, .79, .76), A3(.215, .085, .045), A3(.028, .028, .032)
def fc(P, t, u, W): dos = lisse(-.02, .07, P[:, 2] - .30 * lisse(-.16, -.42, P[:, 1]) + .02 * bruit(P, 6, 2)); c = LI(P, BL, GF, dos); c = c * (1 - .30 * lisse(.12, .02, np.abs(u)) * dos)[:, None]; return mx(c, T1(ROU * 1.15, len(P)), dos * lisse(-.40, -.28, P[:, 1]) * lisse(.16, .02, P[:, 1]))
def fe_ep(P, t, u, W): n = len(P); return mx(mx(T1(ROU * .9, n), T1(ROU * 1.5, n), lisse(.5, 1, t)), fc(P, t, u, W), lisse(.15, -.02, P[:, 2] + .04 * bruit(P, 9, 3)))
def ft_(P, t, u, W): c = LI(P, BL, GF, lisse(.030, .062, P[:, 2] + .30 * np.maximum(P[:, 1] - .02, 0))); return mx(c, T1(BL, len(P)), lisse(-.13, -.165, P[:, 1]) * lisse(.115, .09, P[:, 2]))
def fr(t, u): n = len(t); c = T1(NF, n); p = lisse(.55, .85, np.sin(t * 21 + 1.2)) * lisse(.82, .6, np.abs(np.abs(u) - .45) * 2 + .1); return mx(c, T1(BL * .9, n), np.maximum(p, lisse(.955, .985, t)))
fcv = uni(GF * .62, GF * 1.25, .8)
SF = espece(fc, ft_, fr, fcv, fr, queue=(.62, .14, 10, .058), larg=.060, f=lambda P: smin(smin(ell(P, (0, .02, -.01), (.250, .50, .262)), ell(P, (0, -.30, .10), (.205, .30, .225)), .15), ell(P, (0, .42, .03), (.135, .30, .115)), .14), bout_nu=.62, nc=5600, nt=8200, Lt=lambda P: .028 + .045 * lisse(-.12, .2, P[:, 1]), leve_t=.02, leve=.02, cil=1.22, Le=lambda P: np.full(len(P), .150), te_=fe_ep, pq=(0, .50, .04), cou=(0, -.48, .29), rt=.20,
 ft=lambda P: smin(smin(ell(P, (0, .01, .005), (.172, .205, .168)), ell(P, (0, -.13, -.01), (.095, .11, .085)), .08), ell(P, (0, .14, -.12), (.145, .17, .16)), .1), oeil=((.118, -.100, .032), .046), bec=dict(p=(0, -.196, -.004), L=.118, l=.056, h=.076, crochet=.62, fuse=.42, coul=((.62, .20, .05), (.10, .11, .13)), mat=realiste(matiere_attr('bec_f', .42), 9, 40, 60, .15, .2)), aile=dict(y0=-.24, Lp=lambda f: .50 + .22 * math.sin(math.pi * min(1, f * .85 + .1)), Ls=lambda f: .42 + .05 * f, Lc=.28), **duo_yeux('f', (.040, .018, .010), (.016, .008, .005), .66, (.58, .14, .035), (.42, .12, .04)), **pattes_z((.62, .17, .045), (.03, .028, .026), 'f'))
# --- matières et végétation du Kalahari
M_PA = matiere_attr('paille', .75, Specular_IOR_Level=.25); poil_doux(M_PA); TP = [(.42, .30, .145), (.56, .43, .235), (.30, .20, .095), (.66, .54, .34), (.20, .13, .065)]; M_FO = realiste(matiere_attr('fond_n', .95), 3, 16, 22, .4, 1.); dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c'])
M_VG = m_vegetal('vg', .55, .35); M_EL = mat_nu(m_mele('ecorce_a', (.075, .055, .040), (.23, .175, .125)), .9); grain(M_EL, 7 if not NID else 5, .9); brume(M_EL); TA = [(.115, .150, .050), (.165, .190, .070), (.21, .21, .09)]; RA = [rameau(M_VG, rq, TA, 34, 1., (.085, .020), (.25, .20, .14), .12, 1.05) for _ in range(5)]
M_EC = realiste(matiere_attr('ecorce_f', .92, Specular_IOR_Level=.2), 4, 26, 60, .35, 1.); brume(M_EC)
def ecorce(P, r0, r1, n=420, m=120, mat=None, g=0.):   # écorce d'acacia : crevasses longues, plaques grises
    V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2, r1]), n, m); C = np.repeat(bezier(P, n), m, 0); a = np.tile(np.linspace(0, 2 * np.pi, m, endpoint=False), n); lg = np.repeat(np.cumsum(np.r_[0, np.linalg.norm(np.diff(bezier(P, n), axis=0), axis=1)]), m) / r0; w = a + .30 * np.sin(1.1 * lg + g) + .16 * np.sin(2.9 * lg + 2 * a + g)
    q = np.c_[2.2 * np.cos(w), 2.2 * np.sin(w), .42 * lg]; z1 = np.abs(bruit(q, 1.15, g)) ; z2 = np.abs(bruit(q * [1, 1, 1.7], 2.6, g + 3)); cr = lisse(0, .16, z1) * (.45 + .55 * lisse(0, .22, z2)); fi = bruit(q * [1, 1, 3.], 5.5, g); d = .17 * (cr - .8) + .035 * fi + .07 * bruit(V, .9 / r0, g); V = C + (V - C) * (1 + d)[:, None]; c = mx(T1((.105, .078, .056), len(V)), LI(V, (.205, .160, .118), (.31, .262, .205), .5 + .5 * bruit(V, 1.2 / r0, g + 2)), lisse(.15, .8, cr)) * (1 + .12 * fi)[:, None]; return peau('ecorce', V, np.array(f_tuyau(n, m)), c, None, mat or M_EC)
M_EP = matiere('epine_b', (.50, .43, .33), .5)
def epines(b, r, rq):   # paire de longues épines droites et pâles
    a = 6.283 * rq.random(); u = V3(.15 * rq.normal(), math.cos(a), math.sin(a)); u /= np.linalg.norm(u)
    for s in (-1, 1): d = u + V3(s * .75, .1 * rq.normal(), .1 * rq.normal()); d /= np.linalg.norm(d); l = .26 + .20 * rq.random(); maille('epine', tuyau([tuple(b + u * r * .8), tuple(b + u * r * .8 + d * l * .5), tuple(b + u * r * .8 + d * l)], ([0, .15, 1], [.016, .010, .0015]), 16, 8), f_tuyau(16, 8), M_EP)
def galet(x, y, z, k, g): return bosse('galet', (k * 1.15, k, k * .74), M_RO, None, (x, y, z), (.15 * math.sin(9 * g), .2 * math.sin(5 * g), g), extra=lambda W: W * (1 + .13 * bruit(W, 1.3, g) + .05 * bruit(W, 3.4, g) + .012 * bruit(W, 12, g))[:, None])
def masse(f, lo, hi, pas, trous, n, L, ray, parent=None, et=.40, haut=0., pend=.75):   # gros nid de paille ; trous = [(centre, rayon)] ; et : étirement des tunnels vers le haut
    def g(P):
        d = f(P)
        for c, r in trous: d = np.maximum(d, -(np.linalg.norm((P - V3(*c)) * A3(1, 1, et), axis=-1) - r))
        return d
    V, F = sculpte(g, lo, hi, pas); F = oriente(V, F); N = studio.normales(V, F); k = np.full(len(V), 9.)
    for c, r in trous: k = np.minimum(k, np.linalg.norm((V - V3(*c)) * A3(1, 1, et), axis=1) / r)
    peau('nid', V, F, mx(T1((.018, .012, .007), len(V)), LI(V, (.13, .085, .042), (.27, .19, .10), .5 + .5 * bruit(V, 3, 1)), lisse(1.02, 1.3, k)), parent, M_FO); A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); q = rq.choice(len(F), n, p=A / A.sum()); b = rq.dirichlet((1, 1, 1), n); P = (V[F[q]] * b[..., None]).sum(1); N_ = (N[F[q]] * b[..., None]).sum(1); kk = (k[F[q]] * b).sum(1); g_ = kk > 1.04; g_ &= np.array([(np.linalg.norm(P[:, None, :2] - np.array([c[:2] for c, r in trous])[None], axis=2) / np.array([r for c, r in trous])[None]).min(1) > 1.10]).ravel() if K == 't' else True; P, N_, kk = P[g_], N_[g_], kk[g_]; T = rq.normal(size=P.shape); bas = lisse(-.2, -.8, N_[:, 2]); T -= (T * N_).sum(1, keepdims=True) * N_; T /= np.linalg.norm(T, axis=1, keepdims=True)
    if trous:   # autour d'une entrée, les brins suivent le bord du trou
        C_ = np.array([c for c, r in trous]); R_ = np.array([r for c, r in trous]); D2 = np.linalg.norm(P[:, None, :2] - C_[None, :, :2], axis=2) / R_[None]; j = D2.argmin(1); ra = P - C_[j]; ra[:, 2] = 0; ra /= np.linalg.norm(ra, axis=1, keepdims=True) + 1e-9; tg = np.c_[-ra[:, 1], ra[:, 0], 0 * ra[:, 0]] * np.sign(rq.random(len(P)) - .5)[:, None]; w = lisse(1.9, 1.15, D2.min(1)) * bas; T = T * (1 - w)[:, None] + tg * w[:, None]
    else: w = 0 * bas
    if K == 't':   # l'intérieur des tunnels est garni aussi
        A2 = V[F].mean(1); k2 = k[F].mean(1); qi = np.where((k2 < 1.05) & (A2[:, 2] < 1.6))[0]; qi = qi[rq.integers(len(qi), size=16000)]; pi_ = A2[qi]; ni = N[F[qi]].mean(1); ti = np.cross(ni, V3(0, 0, 1)) + .45 * rq.normal(size=pi_.shape); ti -= (ti * ni).sum(1, keepdims=True) * ni; ti /= np.linalg.norm(ti, axis=1, keepdims=True); paille(pi_ - ti * .14, ti + ni * .10, .34 * (.4 + rq.random(len(qi))), ray, [(.13, .085, .040), (.09, .06, .028), (.17, .115, .058)], M_PA, rq, .05, 'brins_tun')
    D = T * (1 - .55 * (bas * (1 - w))[:, None]) + N_ * (.16 + pend * (bas * (1 - w))[:, None] + .2 * rq.random((len(P), 1))); L_ = L * (.4 + rq.random(len(P))) * (1 - .55 * bas); return paille(P - D * L_[:, None] * .35, D, L_, ray, TP, M_PA, rq, .30, 'brins_nid')
rel = 1. if K != 'm' or PLAN != 'm_sol' else .35
relief = lambda x, y: rel * (.10 * np.sin(np.asarray(x) * .22 + np.asarray(y) * .15) + .05 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .5, 3).reshape(np.shape(x))); zs = lambda x, y: float(relief(x, y))
M_SB = realiste(matiere_attr('sable_k', .95), .8, 6, 18, .30, .8); brume(M_SB)
def savane(arbres_, n, touf, qw, haut, ray, et): 
    sol(relief, 150, 230, lambda V: LI(V, (.33, .165, .080), (.50, .28, .145), .5 + .5 * bruit(V, .7, 1)), M_SB, 30., 1.8)
    for q, w, H, a in arbres_: p = C0 + dc * q + la * w; arbre(p[0], p[1], zs(p[0], p[1]) - a, H, H * (.6 if NID else .55), RA, M_EL, rq, 420, .22 if NID else .25, .18 if NID else .5, 0, 8, 1.2 if NID else 2.6)
    k = rq.integers(touf, size=n); q, w = qw(rq.random(touf), rq.random(touf) - .5); P = (C0[None] + dc[None] * q[:, None] + la[None] * w[:, None])[k] + rq.normal(size=(n, 3)) * et; g = np.hypot(P[:, 0], P[:, 1]) > (1.2 if PLAN != 'm_sol' else 0); P = P[g]; herbes(P[:, 0], P[:, 1], relief(P[:, 0], P[:, 1]), (haut * (.30 + .55 * rq.random(touf)))[k][g] * (.5 + .7 * rq.random(len(P))), [(.52, .36, .15), (.66, .50, .25), (.42, .31, .13)], M_VG, rq, ray, .5)
TU, BP = [], [(-7.4, 1.6, 1.35), (-3.6, .7, 1.75), (-1.8, .25, 2.05), (-.6, .02, 2.16), (.5, -.02, 2.20), (1.7, .15, 2.42), (3.4, .7, 3.1), (6.6, 1.6, 4.3)]
BP = [(-7, -.2, -1.75), (-3, -.75, -2.02), (-.5, -.55, -1.97), (2.5, -.2, -1.80), (7, .6, -1.2)] if PLAN == 't_brin' else BP
bz = bezier(BP, 800); RB = lambda x: .13 - .055 * (x + 7.4) / 14
pied = lambda x: tuple(bz[int(np.argmin(np.abs(bz[:, 0] - x)))] + V3(0, 0, RB(x) + .004))
if NID:   # le vieil acacia et sa meule géante
    TR = [(.3, .1, -.3), (.2, .1, 1.1), (-.05, 0, 2.2), (.1, 0, 3.0)]; ecorce(TR, .30, .24, 300, 110)
    for e, m in (((-3.6, .5, 4.9), (-1.6, .1, 3.0)), ((3.9, -.2, 5.0), (1.9, 0, 3.1)), ((-1.4, 1.6, 5.6), (-.7, .8, 4.0)), ((1.6, 1.3, 5.9), (.9, .6, 4.2)), ((.3, -1.0, 5.7), (.2, -.4, 4.2))): ecorce([(.05, 0, 2.3), m, e], .17, .05, 160, 60, None, e[0]); [pose_r(RA[rq.integers(5)], tuple(V3(*e) + rq.normal(size=3) * A3(1.15, 1.0, .32) + V3(0, 0, .25)), (rq.normal(), rq.normal(), .4), .75 + .4 * rq.random(), rq) for _ in range(250)]; [tronc_([tuple(V3(*m) * .4 + V3(*e) * .6), tuple(V3(*e) + rq.normal(size=3) * .3), tuple(V3(*e) + rq.normal(size=3) * A3(1.1, 1., .4))], .045, .012, M_EL, 12, 6, .2) for _ in range(6)]
    def f(P): d = ell(P, (.1, 0, 3.75), (2.25, 1.35, .80)); d = smin(d, ell(P, (-1.5, .1, 3.35), (1.15, 1.0, .62)), .35); d = smin(d, ell(P, (1.7, -.1, 3.45), (1.2, 1.05, .66)), .35); d = smin(d, ell(P, (.3, -.2, 4.35), (1.2, .95, .45)), .4); W = P.reshape(-1, 3); d = d + (.10 * bruit(W, 1.5, 3) + .05 * bruit(W, 4, 5)).reshape(d.shape); return np.maximum(d, 2.95 + .12 * np.sin(2.4 * P[..., 0]) - P[..., 2])
    TU = [(x + .06 * rq.normal(), y + .06 * rq.normal(), 2.95) for x in np.arange(-2.3, 2.6, .30) for y in np.arange(-.9, .95, .30)]; bas_ = PLAN == 'n_bas'; masse(f, (-3.2, -1.8, 2.5), (3.5, 1.8, 5.2), .055 if not bas_ else .04, [(c, .068) for c in TU], 60000 if not bas_ else 150000, .30, .0062 if not bas_ else .0042)
    savane([(26, 9, 5.6, 0), (33, -12, 6.2, 0), (46, 2, 6.4, 0), (55, 22, 7, 0), (62, -26, 7, 0), (76, -8, 7.5, 0), (84, 17, 8, 0), (98, -38, 8, 0)], 36000, 800, lambda a, b: (-11 + 70 * a ** 1.5, b * (14 + np.clip(-11 + 70 * a ** 1.5, 0, 99) * 1.4)), 1., .0085, .18)
elif PLAN == 'm_sol':   # sable rouge et cailloux bruns, exactement de la couleur de Monique
    savane([(60, -16, 17, 0), (80, 20, 19, 0), (110, -40, 20, 0)], 26000, 420, lambda a, b: (3.5 + 80 * a ** 1.5, b * (9 + (3.5 + 80 * a ** 1.5) * 1.3)), 2.0, .016, .30); M_RO = realiste(matiere_attr('caillou', .85), 3, 18, 60, .5, .8)
    for i in range(260): r = .05 + .30 * rq.random() ** 3; x, y = rq.normal() * 3.2, rq.normal() * 2.2 + .5; (math.hypot(x - .1, y + .1) > .75 + r and not (y < -.6 and abs(x + 1.0) < 1.6 and r > .1)) and (lambda o: couleurs(o, T1(A3(*[(.30, .19, .115), (.42, .30, .20), (.24, .155, .10), (.50, .39, .28)][rq.integers(4)]) * (.8 + .4 * rq.random()), len(o.data.vertices))))(galet(x, y, zs(x, y) + r * .30, r, 9 * rq.random()))
    for x, y, r, c in ((1.15, .28, .36, (.36, .25, .165)), (1.62, -.10, .24, (.45, .33, .225)), (-.98, .62, .30, (.31, .205, .13)), (2.2, .75, .42, (.40, .29, .20))): o = galet(x, y, zs(x, y) + r * .42, r, r * 50); couleurs(o, T1(c, len(o.data.vertices)))
elif K in 'tc': pass
else:
    if PLAN == 'm_toit': zs = lambda x, y: 0.
    if PLAN != 'm_toit': ecorce(BP, .13, .075, 700, 90); [epines(bz[int(230 + 340 * z)], RB(bz[int(230 + 340 * z), 0]), rq) for z in (.03, .13, .24, .30, .72, .80, .90, .97)]
    if PLAN != 'm_toit':
        for i in range(16): b = bz[int(180 + 440 * rq.random())]; (abs(b[0]) > 1.75) and pose_r(RA[rq.integers(5)], tuple(b), (rq.normal(), rq.normal(), .9), 1.0 + .7 * rq.random(), rq)
    savane([(34, -13, 15, 1), (44, 9, 16, 1), (62, -4, 17, 1), (75, 27, 19, 1), (84, -34, 20, 1)], 30000, 700, lambda a, b: (6 + 80 * a ** 1.3, b * (10 + (6 + 80 * a ** 1.3) * 1.4)), 2.4, .02, .35) if PLAN != 'm_toit' else [arbre(*(C0 + dc * q + la * w)[:2], -9, H, H * .55, RA, M_EL, rq, 420, .25, .5, 0, 8, 2.6) for q, w, H in ((44, -9, 15), (60, 14, 15), (90, 2, 18))]
    def f(P): d = ell(P, (0, 0, 0), (4.6, 2.4, 1.75)); W = P.reshape(-1, 3); return np.maximum(d + (.16 * bruit(W, .8, 3) + .06 * bruit(W, 2.4, 5)).reshape(d.shape), -1.35 + .14 * np.sin(1.5 * P[..., 0] + P[..., 1]) - P[..., 2])
    if PLAN == 'm_toit':   # le toit : une colline de paille
        ft2 = lambda P: P[..., 2] - (.72 - .035 * P[..., 0] ** 2 - .05 * np.maximum(P[..., 1], 0) ** 2 - .02 * P[..., 1] ** 2 + .16 * np.sin(.9 * P[..., 0] + 1) + .07 * bruit(P.reshape(-1, 3) * [1, 1, 0], 1.3, 2).reshape(P.shape[:-1])); f3 = lambda P: np.maximum(ft2(P), -1.8 - P[..., 2]); masse(f3, (-6, -4.5, -2), (6, 4.5, 1.6), .10, [], 90000, .95, .0125); ht = lambda x, y: float(-ft2(V3(x, y, 0.)[None])[0])
    else:
        gp = PLAN in ('m_gros', 'f_gros', 'm_profil'); PN = C0 + dc * (1.75 if gp else 2.6) + la * (1.6 if gp else 1.0); PN[2] = (5.95 if PLAN == 'f_gros' else 5.75) if gp else 5.55 if K == 'm' else 5.85; H0 = vide('masse'); H0.location = tuple(PN); H0.rotation_euler = (0, 0, math.atan2(la[1], la[0])); TU = [(x + .1 * rq.normal(), y + .1 * rq.normal(), -1.4) for x in np.arange(-3.6, 3.8, 1.02) for y in np.arange(-1.6, 1.7, .98)]; masse(f, (-5.2, -2.9, -1.8), (5.2, 2.9, 2.2), .095, [(c, .31) for c in TU], 60000, 1.05, .0150, H0).parent = H0
if PLAN == 't_brin': ecorce(BP, .13, .075, 700, 90); [epines(bz[int(230 + 340 * z)], RB(bz[int(230 + 340 * z), 0]), rq) for z in (.05, .30, .86)]
if K == 't':   # le dessous du nid : un plafond de paille percé d'entrées
    TU = [((0.10, -.25), .43), ((1.55, .30), .40), ((-1.45, .55), .41), ((.55, 1.45), .40), ((-.85, -1.35), .39), ((2.75, -.75), .40), ((-2.75, -.55), .40), ((2.1, 1.75), .40), ((-2.3, 1.95), .40), ((1.55, -1.55), .38), ((-.6, 2.7), .40), ((3.6, .8), .4)]; TU = [((x, y, .05), r) for (x, y), r in TU]
    zp = lambda x, y: .16 * np.sin(.9 * x + .5) + .12 * np.sin(1.1 * y + .7 * x)
    def f(P): W = P.reshape(-1, 3); d = ell(P, (0, .6, 2.6), (6.0, 4.4, 3.1)); lev = sum(.16 * np.exp(-((np.hypot(P[..., 0] - c[0], P[..., 1] - c[1]) - r * 1.35) / .22) ** 2) for c, r in TU); return np.maximum(d, zp(P[..., 0], P[..., 1]) - lev - P[..., 2]) + (.05 * bruit(W, 2.2, 5)).reshape(d.shape)
    masse(f, (-6.2, -4.2, -1.0), (6.2, 5.2, 3.2), .085, TU, 170000, .62, .0100, None, .15, pend=.30); [arbre(*(V3(0, 0, 0) + dc * q + la * w)[:2], -11, H, H * .55, RA, M_EL, rq, 420, .25, .5, 0, 8, 2.6) for q, w, H in ((30, -12, 15), (38, 10, 15), (55, 0, 17))]; [tronc_([(-6, 2.5 + i, 1.5), (0, 1.6 + 1.5 * i, -.05 + .5 * i), (6, 2.8, 1.4)], .16, .12, M_EL, 60, 18) for i in range(0)]
if K == 'c':   # la chambre, vue en coupe naturelle : boule creuse garnie de brins, lumière qui monte du tunnel d'entrée
    def f(P): W = P.reshape(-1, 3); c = -ell(P, (0, .15, .22), (1.80, 1.45, 1.12)); c = np.maximum(c, -(np.linalg.norm((P - V3(1.42, .10, -1.35)) * A3(1, 1, .42), axis=-1) - .42)); return np.maximum(c + (.05 * bruit(W, 2.4, 4)).reshape(c.shape), np.maximum(-.36 - P[..., 1] + .10 * np.sin(2.3 * P[..., 0]) + .08 * np.sin(3.1 * P[..., 2] + 1), ell(P, (0, .3, .2), (4.2, 2.6, 2.8))))
    V, F = sculpte(f, (-4.4, -1.0, -2.8), (4.4, 3.0, 3.2), .07); F = oriente(V, F); N = studio.normales(V, F); N = N if (N * (V3(0, .15, .18) - V))[np.linalg.norm(V - V3(0, .15, .18), axis=1) < 1.3].sum() > 0 else -N; peau('chambre', V, F, LI(V, (.10, .062, .030), (.20, .135, .07), .5 + .5 * bruit(V, 3, 1)), None, M_FO)
    A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); n = 120000; q = rq.choice(len(F), n, p=A / A.sum()); b = rq.dirichlet((1, 1, 1), n); P = (V[F[q]] * b[..., None]).sum(1); N_ = (N[F[q]] * b[..., None]).sum(1); de = np.linalg.norm((P - V3(0, .15, .18)) / A3(1.62, 1.35, 1.0), axis=1) < 1.12; r_ = P - V3(0, .15, .18); T = np.cross(r_, V3(0, .25, 1) + .55 * rq.normal(size=P.shape)); T /= np.linalg.norm(T, axis=1, keepdims=True); T *= np.sign(rq.random(n) - .5)[:, None]; T2 = rq.normal(size=P.shape); T = np.where(de[:, None], T, T2 / np.linalg.norm(T2, axis=1, keepdims=True)); D = T + N_ * (.05 + .25 * rq.random((n, 1)) ** 2); L_ = .55 * (.4 + rq.random(n)) * np.where(de, 1, 1.3); paille(P - D * L_[:, None] * .4, D, L_, .0095, TP, M_PA, rq, .02, 'brins_ch')
    m = 9000; a = 6.283 * rq.random(m); r = 1.05 * rq.random(m) ** .5; X = np.c_[r * np.cos(a), .15 + .8 * r * np.sin(a), 0 * a]; X[:, 2] = .18 - np.sqrt(np.clip(1 - (X[:, 0] / 1.62) ** 2 - ((X[:, 1] - .15) / 1.35) ** 2, .02, 1)) + .05 + .10 * rq.random(m) * lisse(.3, 1., r); D = np.c_[-np.sin(a), np.cos(a), .25 * rq.random(m)] + rq.normal(size=(m, 3)) * .4; paille(X, D, .30 * (.4 + rq.random(m)), .0055, [(.70, .60, .42), (.80, .72, .56), (.60, .50, .34)], M_PA, rq, .05, 'garniture')
if HEURE == 'nuit': ciel((.020, .032, .075), (.004, .007, .020), 1.)
elif HEURE == 'soir': ciel((1.25, .50, .14), (.22, .20, .34), .80)
elif HEURE == 'soleil': ciel((1.05, .84, .56), (.42, .58, .84), 1.0)
else: ciel((.92, .70, .46), (.30, .50, .84), .85)
def soleil(e, c, rot, an=.02): so = bpy.data.lights.new('soleil', 'SUN'); so.energy = e; so.color = c; so.angle = an; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = rot
if NID:
    if HEURE == 'jour': soleil(3.6, (1, .82, .58), (1.02, 0, -.75))
    if HEURE == 'soleil': soleil(6.6, (1, .90, .70), (.42, 0, .55), .012)
    if HEURE == 'nuit':
        soleil(2.1, (.50, .66, 1.), (.95, 0, .85), .02); M_ET = matiere('etoile', (0, 0, 0), 1); b_ = M_ET.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.75, .85, 1, 1); b_.inputs['Emission Strength'].default_value = 1.7
        for i in range(900): a, h = 1.5 * (rq.random() - .5), .02 + .75 * rq.random(); d = dc * math.cos(a) + la * math.sin(a); p = V3(*PC['p']) + (d * math.cos(h) + V3(0, 0, math.sin(h))) * 400; o = bosse('etoile', (.07 + .30 * rq.random() ** 7,) * 3, M_ET, None, tuple(p)); o.visible_shadow = False
    if HEURE == 'soir':
        soleil(4.2, (1, .50, .20), (1.44, 0, math.atan2(-la[1], -la[0]) + .30), .02); M_SO = matiere('disque', (0, 0, 0), 1); b_ = M_SO.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (1, .62, .25, 1); b_.inputs['Emission Strength'].default_value = 6; d = dc * math.cos(-.17) + la * math.sin(-.17); o = bosse('disque', (7.5,) * 3, M_SO, None, tuple(V3(*PC['p']) + d * 420 + V3(0, 0, 24))); o.visible_shadow = False
elif K == 't': soleil(2.6, (1, .84, .62), (1.05, 0, -.5 if PLAN != 't_brin' else .7)); lampe((-3.5, -5.5, -4.5), (0, 0, 0), 3.5, 620, (1, .80, .56)); lampe((4.5, -2.5, -3.0), (0, 0, -.2), 2., 300, (1, .88, .70))
elif K == 'c':
    if HEURE == 'jour': lampe((1.45, -.10, -2.5), (.55, .1, .2), .5, 210, (1, .82, .56)); lampe((-1.8, -5.5, 3.2), (0, .2, 0), 1.6, 330, (1, .80, .55)); lampe((2.8, -4.0, -.8), (0, .2, .1), 1.4, 150, (1, .72, .45))
    else: lampe((1.45, -.10, -2.5), (.5, .1, .2), .5, 190, (.45, .62, 1.)); lampe((-1.8, -5.5, 3.2), (0, .2, 0), 1.6, 260, (.42, .56, 1.)); lampe((2.8, -4.0, -.8), (0, .2, .1), 1.4, 70, (1, .66, .36))
elif PLAN == 'm_sol': soleil(3.4, (1, .82, .58), (.95, 0, -.65)); lampe((3.5, 4., 3.2), (0, 0, .5), 1.6, 380, (1, .80, .52)); lampe((-3, -5, 1.8), (0, 0, .5), 2.4, 90, (1, .86, .70))
elif PLAN == 'm_toit': soleil(3.4, (1, .84, .60), (.85, 0, .55)); lampe((-3.6, 3.6, 3.4), (0, 0, 1), 1.6, 620, (1, .80, .52))
else: sg = 1 if PC['p'][0] < 1.2 else -1; lampe((-4.6 * sg, -6.2, 6.0), (0, -.2, 2.7), 2.2, 520, (1, .93, .80)); lampe((4.0 * sg, 3.4, 4.4), (0, 0, 2.7), 1.6, 760, (1, .78, .50)); lampe((-3 * sg, -4, .6), (0, 0, 2.7), 2.4, 120, (1, .80, .60))
camera(PC, (22, 170) if NID else (7, 85))
CADRE = dict(n_vie=[(-1.12, -1.12, 5)], m_perche=[(-1.16, -1.10, 4)], m_gros=[(1.2, -1.15, 3)], m_profil=[(-1.2, -1.12, 3)], m_voisins=[(1.16, -1.14, 4)], m_vol=[(-1.2, -1.15, 3)], f_pose=[(1.18, -1.12, 4)], f_gros=[(-1.2, -1.15, 3)], f_voisin=[(1.2, -1.15, 3)], m_sol=[(1.22, -1.2, 3)])
PLAN in CADRE and cadre(RA, rq, PC['f'], CADRE[PLAN], .55)
# --- acteurs
AVANT = set(o.name for o in bpy.data.objects); NO = dict(n_vie=7, n_bas=7, n_soleil=3, n_nuit=0, n_soir=6, m_perche=2, m_voisins=4, t_trous=3, c_jour=1, c_nuit=2, f_voisin=2, f_pose=0, f_gros=0).get(PLAN, 1); O_ = [Oiseau(SP) for _ in range(NO)]; FA = Oiseau(SF) if K == 'f' else None
M_BR = matiere('brin_b', (.60, .46, .24), .6); BRI = [maille('brin', tuyau([(0, 0, 0), (0, 0, .2), (0, 0, .4)], ([0, 1], [.01, .01]), 30, 7), f_tuyau(30, 7), M_BR) for _ in range(3)] if PLAN in ('m_perche', 'm_gros', 'm_toit', 'm_vol', 't_brin', 't_trous') else []
MUET = PLAN == 'n_nuit'; TEM = bosse('temoin', (.002,) * 3, M_BR, None, (0, 0, 3.3)) if MUET else None
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
for o in O_:
    if NID:
        for ta, D_, G, c in o.P: [setattr(x, 'hide_render', True) for x in [ta] + D_ + G]
sa = lambda t, a, b, d=.09: E(t, (a, 0), (a + d, 1), (b, 1), (b + d, 0))
def saccades(t, L):
    if NV: q = np.random.default_rng(900 + sum(map(ord, VUE)) + int(100 * L[0][0])); d, L_ = 0., []; L = [L_.append(((a := .25 + d + .7 * q.random()), (b_ := a + .5 + 1.0 * q.random()), (1 if (k_ + NV) % 2 else -1) * (.25 + .35 * q.random()))) or (d := b_) and L_[-1] for k_ in range(9)]   # autres regards, sur toute la durée
    return sum(v * sa(t, a, b, .085) for a, b, v in L)   # mouvements de tête brefs, comme un vrai passereau
def sur_branche(o, t, x, cap, incl=.50, tete=(.36, 0, 0), dz=0., k=1., ecart=.10, av=None, **kw):
    if NV and o is (FA or O_[0]): cap = cap * CF
    if TOI and o is O_[0]: z_ = E(t, (T0 + .5, 0), (T0 + .85, 1), (T0 + 2.0, 1), (T0 + 2.3, 0)); tete = (tete[0] * (1 - z_) + (.75 + .10 * math.sin(26 * t)) * z_, tete[1] * (1 - z_), tete[2] * (1 - z_) + TOI * (1.75 + .06 * math.sin(13 * t)) * z_); kw['gonfle'] = .05 * z_   # lisse ses plumes
    a = av if av is not None else V3(math.sin(cap), -math.cos(cap), 0); p = V3(*pied(x)); o.r.scale = (k,) * 3; o.pose(t, qz(cap) @ qx(-incl), tuple(p + V3(-.05 * math.sin(cap), .03, (.285 + dz) * k)), tete=((0, 0, .01), tete), perchoir=[(pied(x + e * k), tuple(a), (0, 0, 1)) for e in (-ecart * (1 if math.cos(cap) > 0 else -1), ecart * (1 if math.cos(cap) > 0 else -1))], **kw)
def porte(o, t, brs, tremble=.03):   # brins tenus en travers du bec
    bpy.context.view_layer.update(); M = o.r.matrix_basis @ o.T.matrix_basis; p = np.array(M @ Vector((0, -.330, -.038))); R3 = M.to_3x3(); l = np.array(R3 @ Vector((1, 0, 0))); av = np.array(R3 @ Vector((0, -1, 0)))
    for i, b in enumerate(brs): s_ = tremble * math.sin(5 * t + i); e = (.62, .46, .36)[i]; d1, d2 = l * e + av * (.05 + .10 * i) + V3(0, 0, -.12 - .05 * i + s_), -l * (e * .7) + av * (.06 - .05 * i) + V3(0, 0, -.07 - .10 * i - s_); bouge(b, tuyau([p + d2 + V3(0, 0, -.06), p + d2 * .5, p + V3(0, .008 * i, .010 * i), p + d1 * .5, p + d1 + V3(0, 0, -.07)], ([0, .1, .8, 1], [.0025, .0055, .0055, .002]), 30, 7))
def vol_nid(o, t, i, per=3.6):   # va-et-vient : arrive, disparaît dans une entrée, ressort
    r = np.random.default_rng(40 + i + 100 * NV); u = (t / per + r.random()) % 1; T_ = TU[int(r.integers(len(TU)))]; h = V3(*T_) + V3(0, 0, .02); a0, a1 = 6.283 * r.random(), 6.283 * r.random(); R0 = 5.5 + 3 * r.random(); far = lambda a: h + V3(R0 * math.cos(a), R0 * .8 * math.sin(a) - 1.5, .1 + 1.6 * r.random())
    f0, f1 = far(a0), far(a1); m = lambda f: h + (f - h) * .22 + V3(0, 0, -.75); dv = lambda P, s: (bezier(P, 200)[int(s * 199)], bezier(P, 200)[min(199, int(s * 199) + 3)] - bezier(P, 200)[max(0, int(s * 199) - 3)])
    if u < .42: s = 1 - (1 - u / .42) ** 1.5; p, v = dv([f0, m(f0), h + V3(0, 0, -.10), h + V3(0, 0, .22)], s)
    elif u < .58: p, v = h + V3(0, 0, .6), V3(0, -1, .1)
    else: s = ((u - .58) / .42) ** 1.4; p, v = dv([h + V3(0, 0, .22), h + V3(0, 0, -.12), m(f1), f1], s)
    b = math.sin(2 * math.pi * 11 * t + 2 * i); v = v / (np.linalg.norm(v) + 1e-9); o.r.scale = (.125,) * 3; o.pose(t, qz(math.atan2(v[0], -v[1])) @ qx(-math.asin(np.clip(v[2], -.8, .9)) - .15), tuple(p), aile=1, batt=.10 + .85 * b, bout=.35 * math.sin(2 * math.pi * 11 * t + 2 * i - .9), queue=(.25, 0, 0))
def grimpe(o, t, x, y, z, cap, inc, tete, bord=None, **kw):   # agrippé au bord d'une entrée, corps dressé
    q = qz(cap) @ qx(-inc); M = q.to_matrix(); up = np.array(M @ Vector((0, 0, 1))); av = np.array(M @ Vector((0, -1, 0))); la_ = np.array(M @ Vector((1, 0, 0))); c = V3(x, y, z); P = bord or [tuple(c - up * .30 + av * .02 + la_ * .11 * s) for s in (-1, 1)]; o.pose(t, q, tuple(c), tete=((0, 0, .01), tete), perchoir=[(p, tuple(av), tuple(up)) for p in P], **kw)
def pose(t):
    t = t + T0
    if MUET: TEM.location = (0, 0, 3.3 + .001 * math.sin(t)); return
    if NID: [vol_nid(o, t, i + (10 if PLAN == 'n_bas' else 0), 3.2 + .35 * (i % 3)) for i, o in enumerate(O_)]; return
    if PLAN == 'm_perche':
        y = saccades(t, [(.55, 1.3, .50), (1.7, 2.5, -.45), (3.0, 3.6, .30)]); ho = .14 * sa(t, 1.35, 1.6); sur_branche(O_[0], t, 0, .62, .50 - ho, (.42 - .5 * ho, .12 * y, y), bec=.10, queue=(.04, .06 + .12 * ho, 0), clig=cli(t, 1.5, 2.6)); porte(O_[0], t, BRI)
        z = saccades(t, [(.9, 1.9, -.45), (2.3, 3.2, .35)]); sur_branche(O_[1], t + .7, 1.35, -1.05, .46, (.36, 0, .10 + z), queue=(.04, .04 + .08 * sa(t, 2.0, 2.2), 0), clig=cli(t, 2.1, 3.3))
    if PLAN == 'm_gros': y = saccades(t, [(.45, 1.25, .42), (1.8, 2.6, -.55), (3.1, 3.9, .25)]); sur_branche(O_[0], t, 0, .75, .48, (.40 - .10 * sa(t, 1.8, 2.6), .22 * sa(t, .45, 1.25), y), bec=.10, clig=cli(t, 1.4, 1.62, 2.9)); porte(O_[0], t, BRI)
    if PLAN == 'm_profil': y = saccades(t, [(.5, 1.4, .55), (1.75, 2.3, -.35), (2.7, 3.6, .30)]); ho = sa(t, 2.35, 2.55); sur_branche(O_[0], t, 0, -1.25, .46 + .10 * ho, (.36 - .12 * sa(t, 1.75, 2.3), .15 * y, y), queue=(.05, .05 + .20 * ho, 0), clig=cli(t, 1.55, 2.45))
    if PLAN == 'm_voisins':
        for i, (x, cap, tt_) in enumerate(((-1.62, 1.0, [(.4, 1.2, .45), (2.2, 3.2, -.35)]), (-.55, -.95, [(.9, 1.7, -.45), (2.5, 3.3, .35)]), (.32, .95, [(.2, .9, .40), (1.5, 2.6, -.35)]), (1.28, -1.15, [(.7, 2.0, .35), (2.8, 3.5, -.4)]))):
            y = saccades(t, tt_); b = sa(t, .35 + .8 * i, .50 + .8 * i, .06) * (i % 2 == 0) + sa(t, .62 + .55 * i, .78 + .55 * i, .06) * (i % 2); sur_branche(O_[i], t + .6 * i, x, cap, .46 + .03 * i, (.36 - .10 * b, 0, y), bec=.55 * b, queue=(.04 + .10 * b, .05 + .10 * b, 0), clig=cli(t, .8 + .6 * i, 2.7 + .2 * i), gonfle=.05 * (i == 3))
    if PLAN == 'm_vol':   # arrive de la gauche, se pose, replie ses ailes, garde son brin
        a = E(t, (0., 0), (1.05, 1)); u = 1 - (1 - min(1, t / 1.05)) ** 1.6; fin = V3(*pied(.15)) + V3(-.03, .03, .285); p = bezier([fin + V3(-4.6, 1.0, .1), fin + V3(-2.2, .4, -.25), fin + V3(-.7, .1, .02), fin], 300)[int(u * 299)]; k = E(t, (1.02, 1), (1.28, 0)); b = math.sin(2 * math.pi * 10.5 * t); cap = E(t, (.75, 1.45), (1.05, .85)); inc = E(t, (0, .10), (.70, .35), (1.0, .85), (1.35, .50)); q = qz(cap) @ qx(-inc); M = q.to_matrix(); s = E(t, (.80, 0), (1.03, 1)); P = []
        for c in (-1, 1): r0 = np.array(M @ Vector((c * .10, .30, -.27))) + p; P.append((tuple(r0 * (1 - s) + V3(*pied(.15 + .10 * c)) * s), tuple(V3(.75, -.66, 0)), (0, 0, 1)))
        y = saccades(t, [(1.6, 2.3, -.6), (2.7, 3.5, .4)]); O_[0].pose(t, q, tuple(p), tete=((0, 0, .01), (E(t, (0, .10), (1.0, .62), (1.35, .38)), 0, y)), aile=k, batt=.15 + .85 * b, bout=.35 * math.sin(2 * math.pi * 10.5 * t - .9), queue=(.45 * k * a + .04, -.25 * k * a + .05, 0), perchoir=P, bec=.10, clig=cli(t, 2.45)); porte(O_[0], t, BRI, .02)
    if PLAN == 'm_sol':   # posée parmi les cailloux : regarde, picore, deux petits sauts
        pi = max(sa(t, 1.15, 1.35, .10), sa(t, 1.62, 1.78, .10)); s1, s2 = np.clip((t - 2.55) / .20, 0, 1), np.clip((t - 3.05) / .20, 0, 1); av = .30 * (s1 + s2); h = .13 * (4 * s1 * (1 - s1) + 4 * s2 * (1 - s2)); cap = .85; x, y = av * math.sin(cap), -av * math.cos(cap); yw = saccades(t, [(.35, .95, .55), (2.0, 2.45, -.5), (3.4, 4.2, .45)]) * (1 - pi); P = [(tuple(V3(x, y, 0) + V3(math.cos(cap), math.sin(cap), 0) * .11 * c + V3(0, 0, zs(x, y) + .015 + h * .9)), (math.sin(cap), -math.cos(cap), 0), (0, 0, 1)) for c in (-1, 1)]
        O_[0].pose(t, qz(cap) @ qx(-.42 + .80 * pi), (x, y, zs(x, y) + .315 + h - .02 * pi), tete=((0, 0, .01), (.32 + .35 * pi, 0, yw)), perchoir=P, bec=.35 * pi, queue=(.04, .04 + .10 * (h > .02), 0), clig=cli(t, 1.05, 2.3))
    if PLAN == 'm_toit':
        pi = max(sa(t, .9, 1.15, .12), sa(t, 1.5, 1.72, .12)); y = saccades(t, [(.25, .8, -.5), (2.1, 2.7, .5), (3.0, 3.7, -.4)]) * (1 - pi); cap = -.75; z0 = ht(0, 0) + .05; P = [((.11 * c * math.cos(cap), .11 * c * math.sin(cap), z0), (math.sin(cap), -math.cos(cap), 0), (0, 0, 1)) for c in (-1, 1)]; O_[0].pose(t, qz(cap) @ qx(-.44 + .55 * pi), (0, 0, z0 + .30 - .03 * pi), tete=((0, 0, .01), (.34 + .25 * pi, .25 * math.sin(20 * t) * pi, y)), perchoir=P, bec=.10, queue=(.05, .05 + .12 * pi, 0), clig=cli(t, 1.95, 2.9)); porte(O_[0], t, BRI, .03)
    if PLAN == 't_trous':   # l'une monte dans son entrée, une autre sort la tête, une troisième attend
        c, r = TU[0]; zb = float(zp(c[0], c[1])) - .12; u = E(t, (1.5, 0), (2.15, 1)); y = saccades(t, [(.3, .9, .6), (1.0, 1.35, -.4)]); cap = .5; x, yy = c[0] - .20 * (1 - u), c[1] - .16 * (1 - u); bord = [(c[0] + .30 + .08 * s, c[1] - .10 + .10 * s, zb + .02 + 1.6 * u) for s in (-1, 1)]; grimpe(O_[0], t, x - .12 * (1 - u), yy, zb - .34 + 2.3 * u, 1.15, .72 + .60 * u, (.55 * (1 - u), 0, y), queue=(.10, -.10, 0), clig=cli(t, .95)); porte(O_[0], t, BRI, .02)
        c, r = TU[1]; zb = float(zp(c[0], c[1])) - .10; s = .10 * math.sin(1.3 * t) + E(t, (0, -.10), (.8, 0), (2.8, 0), (3.3, -.25)); y = saccades(t, [(.9, 1.6, .7), (2.0, 2.6, -.6)]); grimpe(O_[1], t, c[0], c[1] + .02, zb + .10 - s, .15, -1.0, (-.12, 0, y), clig=cli(t, 1.8, 2.7))
        c, r = TU[2]; zb = float(zp(c[0], c[1])) - .10; y = saccades(t, [(.2, 1.1, -.6), (1.7, 2.4, .7)]); grimpe(O_[2], t, c[0], c[1] + .02, zb + .12 + .05 * math.sin(1.7 * t), -.75, -1.0, (-.12, 0, y), clig=cli(t, 1.3, 2.9))
    if PLAN == 't_brin':   # agrippée sous le nid, elle enfonce son brin par petits coups
        f_ = sum(sa(t, a, a + .10, .10) for a in (.45, .85, 1.25, 2.1, 2.5)); y = saccades(t, [(1.62, 2.0, .40), (3.0, 3.8, .45)]); sur_branche(O_[0], t, -.45, -.78, .80 + .10 * f_, (.10 - .18 * f_ + .30 * sa(t, 3.0, 3.8), .10 * y, y), dz=.02 + .05 * f_, queue=(.05, .06 + .08 * f_, 0), bec=.10, clig=cli(t, 1.6, 2.9)); bpy.context.view_layer.update(); M = O_[0].r.matrix_basis @ O_[0].T.matrix_basis; p = np.array(M @ Vector((0, -.335, -.038)))
        for i, b in enumerate(BRI): lache = E(t, (2.85, 0), (2.95, 1)); p0 = V3(-.90, -1.05, -.98); h = V3(-1.06 - .08 * i, -1.02 + .06 * i, -.22); q_ = p * (1 - lache) + (p0 + V3(0, 0, -.05 * i)) * lache; bouge(b, tuyau([q_ + (q_ - h) * (.32 - .10 * i) + V3(.06 * (i - 1), -.05, -.08), q_, (q_ + h) / 2 + V3(.03 * i, -.03, .02), h], ([0, .1, .9, 1], [.003, .006, .006, .005]), 30, 7))
    if PLAN == 't_tete': c, r = TU[0]; zb = float(zp(c[0], c[1])) - .12; s = E(t, (.0, -.50), (.55, 0), (3.3, 0), (3.8, -.45)); y = saccades(t, [(.7, 1.3, -.22), (1.6, 2.3, .30), (2.7, 3.2, -.20)]); grimpe(O_[0], t, c[0] + .05, c[1] - .10, zb - .08 - s + .012 * math.sin(4 * t), .62, -1.10, (-.50, .10 * y, y + .36), clig=cli(t, .65, 1.45, 2.5))
    if K == 'c':
        r = 1.6 * math.sin(2 * math.pi * t / 2.6)
        if PLAN == 'c_jour': y = saccades(t, [(.5, 1.4, .6), (2.1, 3.0, -.5)]); O_[0].pose(t, qz(.55) @ qx(-.24), (-.12, .05, -.32), tete=((0, 0, .0), (.22, 0, y)), perchoir=[((-.12 + .1 * s, .0, -.62), (.5, -.85, 0), (0, 0, 1)) for s in (-1, 1)], clig=cli(t, .9, 1.9, 3.1), respire=1.6, gonfle=.04)
        else:
            for i, (x, y, cap, yw) in enumerate(((-.40, .02, -.55, -.10), (.34, .12, .50, .20))): O_[i].pose(t * .6 + 1.3 * i, qz(cap) @ qx(-.16), (x, y, -.33 + .03 * i), tete=((0, .10, -.05), (.30 + .04 * math.sin(1.4 * t + i), .05, yw + .10 * math.sin(.5 * t + 2 * i))), perchoir=[((x + .1 * s, y, -.62), (math.sin(cap), -math.cos(cap), 0), (0, 0, 1)) for s in (-1, 1)], clig=E(t, (1.0 + i, .55), (1.7 + i, 1)), respire=2.2, gonfle=.10)
    if K == 'f':
        y = saccades(t, [(.6, 1.5, .55), (2.0, 2.9, -.60), (3.3, 4.0, .30)]); ho = .10 * sa(t, 1.62, 1.80); cap = dict(f_pose=-.55, f_gros=.70, f_voisin=.55)[PLAN]; sur_branche(FA, t, 0, cap, .72 - ho, (.58 - .6 * ho, .05, y), dz=.06, k=1.28, queue=(.03, .02 + .25 * ho, 0), clig=cli(t, .55, 1.95, 3.2))
        if PLAN == 'f_voisin':
            for i, (x, cp) in enumerate(((1.75, -1.85), (2.60, -1.65))): y = saccades(t, [(.3 + .5 * i, 1.2 + .5 * i, .35), (2.0, 2.9 + .2 * i, -.35)]); sur_branche(O_[i], t + i, x, cp, .44, (.34, 0, y), clig=cli(t, 1.2 + i, 2.8))
rendu(pose, ACTEURS)
