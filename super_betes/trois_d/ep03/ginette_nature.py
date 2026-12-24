# Ginette, puce du chat, dans le pelage (chat, chien, canapé) : python ginette_nature.py sortie/ plan mode images   (1 unité = 1 mm)
import studio, sys
_P = sys.argv[2]; studio.BR = (.66, .57, .43) if _P in ('g_chien', 'g_chienf') else (.16, .25, .30) if _P == 'g_canape' else (.34, .27, .19)
from puce import *
SK = (0, 0, -H0)
# p : caméra ; c : point visé ; f : focale ; d : ouverture ; fl : point net ; e : décor ; h : hauteur du corps au repos (sol z = 0) ; ps : lumière principale (côté, hauteur) ; plein : tout le pelage bouge
PLANS = dict(
 g_saut=dict(cl='moyen', p=(-9.0, -2.6, 1.55), c=(0, -.10, 1.15), f=88, d=.055, fl=(-.15, -.3, .9), s=11, e='chat'),
 g_large=dict(cl='large', p=(-10, -78, 13), c=(1, -4, 7.6), f=78, d=2.4, fl=(0, -8, 3), s=12, e='dos'),
 g_vol=dict(cl='moyen', p=(-8.6, -3.2, 17.4), c=(0, 0, 13.95), f=84, d=.075, fl=(0, -.1, 14.0), s=13, e='chat'),
 g_marche=dict(cl='moyen', p=(-9.4, -1.2, 1.05), c=(0, .02, .74), f=104, d=.055, fl=(-.15, -.2, .8), s=14, e='chat'),
 g_face=dict(cl='gros', p=(-1.1, -8.6, 1.25), c=(.0, 0, .80), f=118, d=.050, fl=(0, -.85, .8), s=15, e='chat', plein=1),
 g_glisse=dict(cl='moyen', p=(-1.6, 3.6, 9.6), c=(0, -.05, .70), f=92, d=.055, fl=(0, 0, 1.0), s=16, e='chat', plein=1, fen=(.24, .50), ma=-.1, li=.42),
 g_tete=dict(cl='gros', p=(-5.4, -4.0, 1.25), c=(0, -.80, .80), f=196, d=.034, fl=(-.09, -.80, .82), s=17, e='chat'),
 g_soies=dict(cl='gros', p=(-5.8, 3.2, 1.75), c=(0, .28, .90), f=150, d=.036, fl=(-.15, .20, .92), s=18, e='chat'),
 g_ressort=dict(cl='gros', p=(-6.6, -.5, .95), c=(0, .16, .52), f=146, d=.040, fl=(-.17, -.05, .7), s=19, e='chat'),
 g_arme=dict(cl='moyen', p=(-7.6, -5.0, .80), c=(0, .0, .74), f=100, d=.050, fl=(-.12, -.4, .75), s=20, e='chat'),
 g_detente=dict(cl='moyen', p=(-9.8, 1.6, 1.5), c=(0, -.45, 1.55), f=86, d=.060, fl=(-.15, -.2, 1.2), s=21, e='chat'),
 g_secoue=dict(cl='moyen', p=(-9.0, -3.8, 2.0), c=(0, 0, .95), f=88, d=.060, fl=(-.12, -.3, .9), s=22, e='chat', plein=1),
 g_grimpe=dict(cl='moyen', p=(-8.8, -3.6, 1.9), c=(0, -.10, 3.05), f=92, d=.055, fl=(-.12, -.2, 3.0), s=23, e='chat'),
 g_griffe=dict(cl='gros', p=(-5.2, -4.2, .75), c=(-.28, -1.02, .20), f=186, d=.034, fl=(-.30, -1.05, .12), s=24, e='chat'),
 g_chien=dict(cl='moyen', p=(-9.4, -2.4, 1.9), c=(0, -.1, 1.15), f=88, d=.060, fl=(-.12, -.2, .9), s=25, e='chien'),
 g_canape=dict(cl='moyen', p=(-9.2, -4.6, 2.3), c=(0, -.05, .85), f=84, d=.070, fl=(-.12, -.3, .8), s=26, e='canape'),
 g_fin=dict(cl='moyen', p=(-6.8, -6.2, 1.15), c=(0, -.18, .92), f=112, d=.050, fl=(-.10, -.75, .85), s=27, e='chat', plein=0))
PC = PLANS[PLAN]; DE_ = PC['e']; ETAT['cl'] = PC['cl']; LEG = 'LEGER' in os.environ; rq = np.random.default_rng(PC['s']); Pc, Cc, Fc = V3(*PC['p']), V3(*PC['c']), V3(*PC['fl'])
CZ = nz(Cc - Pc); CX = nz(np.cross(CZ, V3(0, 0, 1))); CY = np.cross(CX, CZ); K_ = PC['f'] / 18; DF = float((Fc - Pc) @ CZ)
def vue(X): d = X - Pc; z = np.maximum(d @ CZ, 1e-3); return (d @ CX) / z * K_, (d @ CY) / z * K_ * 16 / 9, d @ CZ   # u, v dans l'image (-1..1), profondeur
relief = (lambda x, y: .085 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .7, 2).reshape(np.shape(x)))
sol_ = lambda x, y: float(relief(np.array(x, float), np.array(y, float)))
# ---------------------------------------------------------------- mouvement : définitions utiles au décor (couloir laissé libre)
VIT = 1.15   # vitesse de marche, mm/s d'image
def chemin_droit(y0, cap=0.): return lambda d: (d * math.sin(cap), y0 - d * math.cos(cap), cap)
CH = {'g_marche': chemin_droit(1.75), 'g_face': chemin_droit(2.6), 'g_glisse': lambda d: (.22 * math.sin(1.5 * (d - 2.2)), 2.4 - d, math.atan(.33 * math.cos(1.5 * (d - 2.2)))), 'g_saut': chemin_droit(.75), 'g_canape': chemin_droit(1.3)}.get(PLAN, lambda d: (0, 0, 0))
LIBRE = [CH(d)[:2] for d in np.linspace(-.3, 5.2 if PLAN in ('g_marche', 'g_face', 'g_glisse') else 2.4 if PLAN in ('g_canape',) else 1.0, 24)] if PLAN in ('g_marche', 'g_face', 'g_glisse', 'g_saut', 'g_canape') else [(0, 0)]
LAMP = [Cc - CZ * 3.6 - CX * 3.2 + V3(0, 0, 4.2), Cc + CZ * 3.4 + CX * 2.2 + V3(0, 0, 6.4)]
# ---------------------------------------------------------------- poils
class Poils:
    """gerbe de poils : X (n, k, 3), rayon, couleur par point (bandes de l'agouti) ; anime() les déplace"""
    def __init__(s, X, ray, C, mat, nom='pelage'):
        s.X = X; n, k = X.shape[:2]; s.h = bpy.data.hair_curves.new(nom); s.h.add_curves([k] * n); s.h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); s.h.points.foreach_set('radius', ray.ravel().astype(np.float32)); a = s.h.attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.clip(C, 0, 1), np.ones((n, k, 1))], -1).ravel().astype(np.float32)); s.h.materials.append(mat); s.o = bpy.data.objects.new(nom, s.h); col.objects.link(s.o); s.u = np.linspace(0, 1, k)[None, :, None]; s.g = np.random.default_rng(3).random(n) * 6.28
    def mets(s, X): s.h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); s.h.update_tag()
def m_poil(nom, trans=.30, rug=.36):   # kératine : translucide, écailles fines en travers, racine plus sombre
    m = matiere_attr(nom, rug, Specular_IOR_Level=.5); poil_doux(m); n = m.node_tree; b = n.nodes['Principled BSDF']; hi = [x for x in n.nodes if x.type == 'HAIR_INFO'][0]; mx_ = [x for x in n.nodes if x.type == 'MIX_SHADER'][0]; mx_.inputs[0].default_value = trans
    w = n.nodes.new('ShaderNodeMath'); w.operation = 'MULTIPLY'; w.inputs[1].default_value = 95; f = n.nodes.new('ShaderNodeMath'); f.operation = 'FRACT'; mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 0, 1, .27, .52; L = n.links.new; L(hi.outputs['Intercept'], w.inputs[0]); L(w.outputs[0], f.inputs[0]); L(f.outputs[0], mr.inputs[0]); L(mr.outputs[0], b.inputs['Roughness']); return m
def gerbe(n, boite, L0, L1, penche, ray, teintes, prob, k=10, boucle=.10, meche=.35, sens=(0, 1), droit=1.35, devant_=.0, libre=(.42, 1.25), touffe=0):
    x0, x1, y0, y1 = boite; x, y = rq.uniform(x0, x1, n), rq.uniform(y0, y1, n)
    if touffe: i = rq.integers(touffe, size=n); cx, cy = rq.uniform(x0, x1, touffe), rq.uniform(y0, y1, touffe); x, y = cx[i] + .10 * rq.normal(size=n), cy[i] + .10 * rq.normal(size=n)
    Q = np.stack([x, y, 0 * x], 1); L = rq.uniform(L0, L1, n); t = np.linspace(0, 1, k); la = .09 * rq.normal(size=n) + meche * bruit(Q, .55, 3); av = penche * (1 + .20 * rq.normal(size=n) + .35 * bruit(Q, .45, 8)); cr = boucle * rq.normal(size=n); ph = rq.random(n) * 6.28; on = boucle * .55 * L[:, None] * np.sin(t[None] * (5 + 3 * rq.random((n, 1))) + ph[:, None]) * t[None] ** 1.3 * .5
    a = L[:, None] * av[:, None] * t ** droit; b = L[:, None] * (la[:, None] * t + cr[:, None] * t * t) + on; sx, sy = sens; X = np.stack([x[:, None] + a * sx + b * sy, y[:, None] + a * sy - b * sx, relief(x, y)[:, None] - .06 + L[:, None] * t * (1 - .22 * t) / np.sqrt(1 + (.6 * av[:, None] * t) ** 2)], -1)
    # tri : rien devant l'animal, rien à travers lui, rien d'inutile hors champ
    w = np.linspace(0, k - 1.001, 34); i = w.astype(int); f = (w - i)[None, :, None]; Z = X[:, i] * (1 - f) + X[:, i + 1] * f; u, v, d = vue(Z.reshape(-1, 3)); u, v, d = (q.reshape(n, -1) for q in (u, v, d)); fu, fv = PC.get('fen', (.97, 1.0)); av_ = d < DF + PC.get('ma', .12); ko = (av_ & (d > .02) & (np.abs(u) < fu) & (np.abs(v) < fv)).any(1); ko |= ((d < DF * .55) & (d > .02) & (np.abs(u) < fu * 1.9) & (np.abs(v) < fv * 1.9)).any(1); ko &= rq.random(n) >= devant_
    for i_, (La, ra_, pr) in enumerate(((LAMP[0], 1.15, .94), (LAMP[1], 1.0, .72))):   # la lumière doit arriver jusqu'à elle
        ax_ = nz(La - Cc); W = Z - Cc; s0 = W @ ax_; ko |= ((np.linalg.norm(W - s0[..., None] * ax_, axis=-1) < ra_ + .12 * s0) & (s0 > .5)).any(1) & (rq.random(n) < pr)
    vu = ((np.abs(u) < 1.25) & (np.abs(v) < 1.35) & (d > 0)).any(1); ko |= ~vu & (rq.random(n) < .75)
    for (px, py) in LIBRE:
        if DE_ == 'dos': break
        dx, dy, z = Z[..., 0] - px, Z[..., 1] - py, Z[..., 2]; ko |= (((dx / libre[0]) ** 2 + ((dy - .02) / libre[1]) ** 2 + ((z - .75) / .80) ** 2) < 1).any(1); ko |= ((np.abs(dx) < .46) & (np.abs(dy) < 1.25) & (z < .32)).any(1)
    if 'g_vol' == PLAN: ko |= (Z[..., 2] > 10.5).any(1)
    X, L, t2 = X[~ko], L[~ko], np.linspace(0, 1, k); n = len(X); te = np.array(teintes, float); q = rq.choice(len(te), n, p=prob); c = te[q]   # chaque teinte : (racine, milieu, bande, pointe)
    s_ = np.clip(t2[None] + .10 * rq.normal(size=(n, 1)), 0, 1); C = np.stack([np.stack([np.interp(s_[:, j], [0, 1], [0, 1]) for j in range(k)], 1)] * 3, -1); pts = np.array([0, .38, .66, .97]); C = sum(c[:, None, j] * np.clip(1 - np.abs(s_ - pts[j]) / .33, 0, 1)[..., None] for j in range(4)) / (sum(np.clip(1 - np.abs(s_ - pts[j]) / .33, 0, 1) for j in range(4))[..., None] + 1e-6); C = C * (.72 + .56 * rq.random((n, 1, 1)))
    R = ray * (.72 + .56 * rq.random((n, 1))) * (1 - .80 * t2[None] ** 3) * np.clip(t2[None] * 9 + .8, 0, 1); return X, R, C
G_ = []
def pelage(*a, mat, **k): X, R, C = gerbe(*a, **k); G_.append(Poils(X, R, C, mat)); return G_[-1]
N_ = lambda n: int(n * (.35 if LEG else 1)); D0 = DF; XB = (-8, 11, -9, 15)
FAUVE = [((.16, .10, .06), (.44, .30, .17), (.66, .52, .35), (.20, .12, .07)), ((.12, .075, .05), (.20, .125, .070), (.55, .40, .24), (.050, .030, .020)), ((.34, .26, .19), (.68, .56, .42), (.80, .70, .56), (.46, .33, .21)), ((.05, .032, .024), (.085, .052, .034), (.17, .105, .062), (.030, .020, .015))]
DORE = [((.70, .55, .36), (.88, .70, .44), (.92, .76, .50), (.86, .64, .36)), ((.56, .38, .19), (.78, .53, .26), (.84, .60, .31), (.70, .44, .19)), ((.76, .72, .65), (.90, .86, .78), (.92, .88, .80), (.86, .78, .66))]
PEAU_ = dict(chat=(.52, .315, .255), chien=(.50, .37, .33)).get(DE_, (.4, .3, .25)); M_PE = realiste(matiere_attr('peau_', .50, Subsurface_Weight=.4, Subsurface_Radius=(.3, .12, .08)), 1.2, 7, 14, .24, .55, rug=.58)
if DE_ in ('chat', 'chien'):
    sol(relief, 40, 180, lambda V: T1(PEAU_, len(V)) * (1 + .16 * bruit(V, 1.5, 3) - .10 * lisse(.2, .6, bruit(V, 6, 1)))[:, None], M_PE, 3.)
    if PLAN == 'g_vol': XB = (-4, 34, -14, 26)
    if DE_ == 'chat': SE = (0, -1) if PLAN == 'g_grimpe' else (0, 1); M_PC = m_poil('poil_chat'); pelage(N_(15000), XB, 4.6, 9.0, .62, .040, FAUVE, [.38, .24, .24, .14], mat=M_PC, sens=SE); pelage(N_(15000), XB, 2.0, 5.2, .60, .0165, FAUVE, [.34, .10, .50, .06], mat=M_PC, sens=SE, boucle=.30, touffe=2600)
    else: M_PC = m_poil('poil_chien', .34); pelage(N_(11000), XB, 5.0, 10.0, .52, .050, DORE, [.45, .25, .30], mat=M_PC, boucle=.42, meche=.5); pelage(N_(13000), XB, 2.2, 5.5, .5, .019, DORE, [.4, .1, .5], mat=M_PC, boucle=.55, touffe=2200)
    M_SQ = matiere('squame', (.70, .60, .50), .6)
    for i in range(70): x, y = rq.normal() * 2.2, rq.normal() * 3; k = .018 + .05 * rq.random() ** 2; bosse('squame', (k * 1.6, k, k * .22), M_SQ, None, (x, y, sol_(x, y) + .012), (.3 * rq.normal(), .3 * rq.normal(), 6 * rq.random()))
if DE_ == 'canape':   # toile du canapé : gros fils tissés et fibres folles
    relief = lambda x, y: .30 + 0 * np.asarray(x, float); sol_ = lambda x, y: .40; pas = 1.05; M_FI = realiste(matiere_attr('fil', .8, Sheen_Weight=.5, Sheen_Roughness=.4), 3, 30, 60, .2, .6, rug=.8); BL = [(.045, .150, .185), (.060, .185, .215), (.030, .105, .140)]; V, F, C = [], [], []; k0 = 0; ff = np.array(f_tuyau(150, 10)); W0 = np.linspace(-15, 15, 150)
    for s_ in (0, 1):
        for i in range(-13, 15):
            o_ = i * pas; sg = 1 if (i % 2 == 0) == (s_ == 0) else -1; z = .19 * sg * np.cos(np.pi * W0 / pas); b = o_ + .05 * np.sin(W0 * .7 + i * 2.1); P = np.stack([W0, 0 * W0 + b, z], 1) if s_ == 0 else np.stack([0 * W0 + b, W0 + 1.5, -z], 1); T_ = np.gradient(P, axis=0); T_ = nz(T_); B1 = nz(np.cross(T_, V3(0, 0, 1))); B2 = np.cross(B1, T_); q = np.linspace(0, 2 * np.pi, 10, endpoint=False); tw = 1 + .07 * np.sin(3 * (q[None] + W0[:, None] * 5)); V.append((P[:, None] + B1[:, None] * (np.cos(q)[None] * tw)[..., None] * .47 + B2[:, None] * (np.sin(q)[None] * tw)[..., None] * .23).reshape(-1, 3)); F.append(ff + k0); k0 += 1500; C.append(T1(BL[rq.integers(3)], 1500) * (.8 + .4 * rq.random()))
    V, F, C = map(np.concatenate, (V, F, C)); dv_ = np.maximum(0, (V[:, :2] - Cc[:2]) @ nz(CZ[:2]) - 4.5); V[:, 2] += .055 * dv_ ** 2; peau('toile', V, F, C * (1 + .25 * bruit(V, 7, 1))[:, None], None, M_FI); M_FB = m_poil('fibre', .3, .6); n = N_(5200); x, y = rq.uniform(-9, 11, n), rq.uniform(-10, 13, n); L = .20 + .85 * rq.random(n) ** 2.6; a = rq.random(n) * 6.28; t = np.linspace(0, 1, 7); cu = rq.normal(size=(n, 2)) * .5; X = np.stack([x[:, None] + L[:, None] * (np.cos(a)[:, None] * t + cu[:, :1] * t * t), y[:, None] + L[:, None] * (np.sin(a)[:, None] * t + cu[:, 1:] * t * t), .28 + np.maximum(0, (np.stack([x, y], 1) - Cc[:2]) @ nz(CZ[:2]) - 4.5)[:, None] ** 2 * .055 + L[:, None] * (.75 * rq.random((n, 1)) + .15) * np.sin(np.pi * t * (.5 + .5 * rq.random((n, 1))))], -1); u, v, d = vue(X[:, -1]); ok = ~((d < DF - .3) & (np.abs(u) < .7) & (np.abs(v) < .7) & (X[:, :, 2].max(1) > .75)); X = X[ok]; n = len(X); c = np.array(BL)[rq.integers(3, size=n)] * (1.2 + 1.3 * rq.random((n, 1))); G_.append(Poils(X, np.tile(.0085 * (1 - .5 * t), (n, 1)), np.repeat(c[:, None], 7, 1), M_FB, 'fibres'))
if DE_ == 'dos':   # le dos du chat vu de loin : pelage tigré couché, oreilles floues au fond
    dosz = lambda x, y: -.0052 * (np.asarray(y) - 6) ** 2 - .0012 * np.asarray(x) ** 2 + .9 * np.sin(np.asarray(x) * .11 + 1) + .5 * np.sin(np.asarray(y) * .13 + np.asarray(x) * .05); relief = dosz; sol(lambda x, y: dosz(x, y) - 1.0, 120, 160, lambda V: T1((.16, .10, .06), len(V)), M_PE, 0., 1.); M_PC = m_poil('poil_dos', .28, .42)
    def nappe(n, L0, L1, ray, ti, k=9):
        x, y = rq.uniform(-62, 62, n), -46 + 112 * rq.random(n) ** 1.25; Q = np.stack([x, y, 0 * x], 1); L = rq.uniform(L0, L1, n); t = np.linspace(0, 1, k); az = .30 * bruit(Q, .035, 2) + .13 * rq.normal(size=n) + .22 * bruit(Q, .16, 5); le = .20 + .07 * rq.normal(size=n) + .10 * bruit(Q, .21, 1); dx, dy = np.cos(az), np.sin(az) - .12; h = le[:, None] * L[:, None] * np.sin(np.pi * .62 * t) + .5 * t; X = np.stack([x[:, None] + dx[:, None] * L[:, None] * t, y[:, None] + dy[:, None] * L[:, None] * t, 0 * x[:, None] + t], -1); X[..., 2] = dosz(X[..., 0], X[..., 1]) - 1.0 + h
        ra = np.sin(x * .33 + 2.6 * bruit(Q, .028, 4) + .018 * y); r_ = lisse(.05, .50, ra + .22 * rq.normal(size=n))[:, None, None]; cl = np.array([(.30, .20, .12), (.56, .42, .27), (.70, .56, .39), (.40, .27, .16)]); so = np.array([(.06, .037, .024), (.075, .045, .028), (.12, .075, .045), (.030, .020, .015)]); f = np.interp(t, [0, .4, .7, 1], [0, 1, 2, 3]); i = np.minimum(f.astype(int), 2); f = (f - i)[:, None]; A_ = cl[i] * (1 - f) + cl[i + 1] * f; B_ = so[i] * (1 - f) + so[i + 1] * f; C = (A_[None] * (1 - r_) + B_[None] * r_) * (.70 + .6 * rq.random((n, 1, 1))); return X, ray * (.7 + .6 * rq.random((n, 1))) * (1 - .8 * t[None] ** 2.5), C
    for a in ((N_(150000), 13, 24, .070, 0), (N_(60000), 7, 14, .040, 0)): X, R, C = nappe(*a); G_.append(Poils(X, R, C, M_PC))
# ---------------------------------------------------------------- lumière : clé douce côté caméra, contre-jour chaud, ciel
LI = PC.get('li', 1.)
def lum(cle, contre, fond_, coul=(1, .95, .87), coulc=(1, .83, .60), k=1., cote=-1):
    lampe(tuple(Cc + (-CZ * 3.6 + CX * 3.2 * cote + V3(0, 0, 4.2)) * k), tuple(Cc), 2.4 * k, cle * k * k, coul); lampe(tuple(Cc + (CZ * 3.4 - CX * 2.2 * cote + V3(0, 0, 6.4)) * k), tuple(Cc), 1.8 * k, contre * k * k, coulc); lampe(tuple(Cc + (-CZ * 3.2 - CX * 3.6 * cote + V3(0, 0, .8)) * k), tuple(Cc), 2.6 * k, fond_ * k * k, (.86, .92, 1.))
if DE_ == 'chat': ciel((.12, .085, .055), (.92, .82, .68), .80); lum(330 * LI, 1900 * LI, 90 * LI); lampe((3.5, 9, 13), (0, 5, 2), 5, 4200, (1, .88, .70)); lampe(tuple(Pc + V3(0, 0, 2.5)), tuple(Cc + CZ * 3), 4, 230 * LI, (1, .93, .84))
elif DE_ == 'chien': ciel((.16, .17, .18), (.84, .93, 1.0), .85); lum(380, 1300, 100, (1, .96, .90), (1, .90, .74)); lampe((3.5, 9, 13), (0, 5, 2), 5, 4200, (1., .95, .86)); lampe(tuple(Pc + V3(0, 0, 2.5)), tuple(Cc + CZ * 3), 4, 220, (1, .98, .95))
elif DE_ == 'canape': ciel((.10, .10, .11), (.95, .88, .78), .75); lum(330, 1100, 70, (1, .96, .9), (1, .78, .52)); lampe((3.5, 9, 13), (0, 5, 2), 5, 1300, (1, .85, .66))
else:
    for x, z, l, h_, co_, fo in ((-20, 26, 30, 70, (.80, .92, 1.), 1.5), (17, 26, 30, 70, (.80, .92, 1.), 1.35), (118, 20, 26, 26, (1., .62, .30), 1.6)):   # au fond, très flous : une fenêtre et une lampe
        me_ = matiere('fond', (0, 0, 0), 1.); me_.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*co_, 1); me_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = fo; o_ = maille_np('fond', np.array([(x + a * l / 2, 330, z + b * h_ / 2) for a in (-1, 1) for b in (-1, 1)], float), np.array([(0, 1, 3, 2)]), me_)
    ciel((.30, .22, .15), (.95, .84, .68), .8); lum(170, 1700, 20, k=9.5)
camera(PC, (1.6, 17) if DE_ != 'dos' else (30, 110))
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); P_ = Puce(); P_.pose(qz(0), V3(0, 0, H0), {(i, c): (P_.pied_repos(i, c), None, None) for i in range(3) for c in (-1, 1)}, locaux=True)
if DE_ == 'dos': P_.r.scale = (1.15,) * 3
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
if PC.get('plein'): ACTEURS += [g.o for g in G_]; zz = maille_np('zone', np.array([Pc + CZ * DF + CX * a * DF / K_ * 1.2 + CY * b * DF / K_ * .8 for a in (-1, 1) for b in (-1, 1)]), np.array([(0, 1, 3, 2)]), M_SP); zz.hide_viewport = False; zz.visible_camera = zz.visible_shadow = zz.visible_diffuse = zz.visible_glossy = zz.visible_transmission = False; ACTEURS.append(zz)
wv = lambda f, t, p=0.: math.sin(2 * math.pi * f * t + p); so2 = lambda t: .012 * wv(.75, t)
AIR = {0: V3(.34, -.95, -.50), 1: V3(.46, .10, -.62), 2: V3(.30, .98, -.72)}   # pattes en vol
def air(k=1., t=0., d=None): return {(i, c): ((d or AIR)[i] * V3(c, 1, 1) + V3(.02 * wv(3.1, t, i + c), .03 * wv(2.3, t, 2 * i + c), .03 * wv(2.7, t, i * 1.7 - c)) * k, None, None) for i in range(3) for c in (-1, 1)}
def melpieds(A, B, k): R = np.array(P_.r.rotation_quaternion.to_matrix()); return {q: (A[q][0] * (1 - k) + B[q][0] * k, None, None) for q in A}
def saut_(t, t0, y0=0., x0=0., v=(0, -1.9, 4.2), g=3.4, tour=-.9, plie=.24, arme=.55, tenir=.5, duree=.34, cap=0.):   # accroupie, tenue, détente au ralenti, envol
    a = E(t, (t0 - tenir - arme, 0), (t0 - tenir, 1)); dt = t - t0; f = 1 + .02 * a * wv(9, t); z0 = sol_(x0, y0)
    if dt <= 0: P_.debout(sol_, x0, y0, cap, dz=-plie * a * f + so2(t) * (1 - a), dy=.07 * a, tang=-.05 * a, cambre=.18 * a, tete=.06 * a, pouls=so2(t), palpes=1 - a, t=t); return
    V_ = V3(*v); ex = min(1, dt / duree); L_ = .62   # course d'appui : les pattes arrière poussent jusqu'à être tendues
    s = L_ * ex ** 2 if ex < 1 else L_ + (dt - duree) * 2 * L_ / duree * .62; dr = nz(V_); q = V3(x0, y0 + .07 * (1 - ex), z0 + H0 - plie) + dr * s - V3(0, 0, g * .5 * max(0, dt - duree) ** 2 * .35); ta = -.05 + (tour * .42) * lisse(0, 1, ex) + tour * max(0, dt - duree) * 1.5; Q = qz(cap) @ qx(ta); R = np.array(Q.to_matrix()); PI = {}; B = air(1, t, {0: V3(.30, -.72, -.70), 1: V3(.36, .30, -.86), 2: V3(.20, 1.02, -1.02)}); la = [lisse(.12, .5, ex), lisse(.30, .75, ex), lisse(0, .22, dt - duree)]
    for (i, c), (b, _, _) in B.items():
        p = V3(*(P_.pied_repos(i, c))) + V3(x0, y0, H0); p = V3(p[0], p[1], sol_(p[0], p[1]) + .012); lo = (p - q) @ R; m = V3(c, 1, 1); k = la[i]; td = P_.TD[i] * m; e = ex if i == 2 else 0; td = nz(nz(td) * (1 - .75 * e) + nz(V3(0, -.42, 1.)) * .75 * e); PI[(i, c)] = (lo * (1 - k) + b * k, td, None)
    P_.pose(Q, q, PI, cambre=.18 * (1 - ex) - .06 * ex, tete=.06 * (1 - ex), heriss=.95 * lisse(0, .5, ex), vib=1.2 * lisse(0, .4, ex), t=t, locaux=True)
def sway(t, f):   # tout le pelage ondule : f(t, X) -> déplacement de la pointe
    for g in G_: g.mets(g.X + f(t, g) * g.u ** 1.6)
def ecarte(t, x, y, cap, hx=.30, hy=1.10):   # les poils s'écartent sur son passage puis se referment
    ca, sa = math.cos(cap), math.sin(cap)
    for g in G_:
        dx, dy = g.X[..., 0] - x, g.X[..., 1] - y; lx, ly = dx * ca + dy * sa, -dx * sa + dy * ca; k = np.exp(-(np.abs(lx) / .75) ** 2.2) * np.exp(-(np.abs(ly) / hy) ** 3) * lisse(3.6, 1.2, g.X[..., 2]); s_ = np.where(lx > 0, 1., -1.); d = s_ * .30 * k * np.clip(g.X[..., 2] / .6, 0, 1); X = g.X.copy(); X[..., 0] += d * ca; X[..., 1] += d * sa; g.mets(X)
def pose(t): globals()['_' + PLAN](t)
def _g_marche(t): P_.marche(VIT * t, CH, sol_, t=t, palpes=1, pouls=so2(t), tete=.05 * wv(.9, t))
def _g_face(t): d = .9 * t; P_.marche(d, CH, sol_, t=t, palpes=1, pouls=so2(t), tete=.06 * wv(.7, t)); x, y, a = CH(d); ecarte(t, x, y, a)
def _g_glisse(t): d = VIT * t; P_.marche(d, CH, sol_, t=t, palpes=1, ampl=.8); x, y, a = CH(d); ecarte(t, x, y, a)
def _g_saut(t):   # elle avance, s'arrête, disparaît d'un bond en une image ou deux (vitesse réelle)
    d = .75 * E(t, (0, 0), (.9, 1)); T0 = 1.70
    if t < 1.0: P_.marche(d, CH, sol_, t=t, palpes=1)
    else: x, y, a = CH(.75); saut_(t if t < T0 else T0 + (t - T0) * 9, T0, y, x, tenir=.22, arme=.35)
def _g_detente(t): saut_(t, 1.15, .55, tenir=.35, arme=.55, duree=.62)
def _g_arme(t): a = E(t, (.5, 0), (2.1, 1)); P_.debout(sol_, dz=-.25 * a + so2(t) * (1 - a) + .004 * a * wv(7, t), dy=.08 * a, tang=-.05 * a, cambre=.20 * a, tete=.07 * a, pouls=so2(t) * .8, palpes=1 - a, t=t)
def _g_ressort(t): a = E(t, (.6, 0), (2.7, 1)); P_.debout(sol_, dz=-.24 * a + .5 * so2(t) + .003 * a * wv(7, t), dy=.06 * a, tang=-.03 * a, cambre=.15 * a, pouls=so2(t), t=t)
def _g_tete(t): P_.debout(sol_, dz=so2(t) * .8, tete=.05 * wv(.55, t) + .05 * E(t, (1.2, 0), (1.5, 1), (2.2, 1), (2.6, 0)), roul=.012 * wv(.4, t), palpes=1.4, pouls=so2(t), t=t)
def _g_soies(t): P_.debout(sol_, dz=so2(t), pouls=1.5 * so2(t), roul=.015 * wv(.45, t), heriss=.75 * E(t, (0, 1), (.9, 1), (2.4, .12)), vib=.5 * E(t, (0, 1), (1.2, .15), (2.4, 0)), t=t)
def _g_fin(t): r = E(t, (.8, 0), (1.15, 1), (2.0, 1), (2.4, 0)); P_.debout(sol_, dz=so2(t) + .02 * r, dy=-.02 * r, tete=-.10 * r + .03 * wv(.6, t), roul=.02 * wv(.35, t), palpes=1.2, pouls=so2(t), t=t)
def _g_griffe(t): r = E(t, (.9, 0), (1.15, 1), (1.35, 1), (1.6, 0)); P_.debout(sol_, dz=so2(t), roul=.02 * wv(.4, t), palpes=1, t=t)
def _g_vol(t):   # en l'air, elle tourne sur elle-même, pattes écartées
    P_.pose(qz(.25 + .35 * t) @ qx(.55 - 1.45 * t), V3(.05 * wv(.3, t), .12 - .06 * t, 14.0 + .12 * wv(.25, t)), air(1.6, t), cambre=-.05, heriss=.6, vib=.8, t=t, locaux=True)
def _g_secoue(t):   # le chat se gratte : le pelage est balayé, elle tient bon
    am = E(t, (0, .25), (.5, 1), (3.2, 1), (4., .4)); w = 2 * math.pi * 1.45 * t; a = am * (math.sin(w) + .4 * wv(3.1, t, 1)); b = am * math.sin(w + 1.1)
    def f(t, g): x, y = g.X[:, 0, 0], g.X[:, 0, 1]; d = np.stack([.75 * am * np.sin(w + .12 * y + .10 * x) + .28 * am * np.sin(2 * math.pi * 3.1 * t + g.g * .3), .95 * am * np.sin(w + 1.1 + .15 * y), -.35 * am * np.abs(np.sin(w + .1 * x))], 1); return np.repeat(d[:, None], g.X.shape[1], 1)
    sway(t, f); P_.debout(sol_, dz=-.13 + .03 * a, dy=.10 * b, roul=.16 * a, tang=.05 * b, tete=.05 * b, heriss=.25 * am, vib=.4 * am, t=t)
def _g_chien(t):   # elle tombe du ciel, s'accroche, le corps oscille et se pose
    T0 = .55
    if t < T0:
        u = t / T0; R = qz(0) @ qx(.95 * (1 - u) ** 1.2); q = V3(0, 1.25 * (1 - u), sol_(0, 0) + H0 - .12 + 3.3 * (1 - u) + .5 * u * (1 - u)); Rm = np.array(R.to_matrix()); A = air(1, t); k = lisse(.45, 1, u); PI = {(i, c): (A[(i, c)][0] * (1 - k) + ((V3(*P_.pied_repos(i, c)) + V3(0, 0, H0 + sol_(*(P_.pied_repos(i, c)[:2])) + .012) - q) @ Rm) * k, None, None) for i, c in A}; P_.pose(R, q, PI, heriss=.7, vib=1, t=t, locaux=True)
    else: w = t - T0; o = math.exp(-3.6 * w); P_.debout(sol_, dz=-.24 * o * math.cos(9 * w) - .12 * (o - math.exp(-9 * w)) * 0 + so2(t) * (1 - o), dy=.05 * o * math.sin(9 * w), tang=.10 * o * math.sin(9 * w + .5), heriss=.8 * math.exp(-1.6 * w) + .05, vib=1.2 * math.exp(-2.2 * w), tete=.05 * wv(.7, t) * (1 - o), palpes=1 - o, t=t)
def _g_canape(t): P_.marche(.62 * min(t, 2.6) if t < 2.6 else .62 * 2.6, CH, sol_, t=t, palpes=1, tete=.05 * wv(.9, t))
def bonds(t, B):   # B : (départ, arrivée, début, durée, hauteur) ; entre deux bonds elle est posée sur le pelage
    p, cap, tg, vole = None, 0, 0, 0
    for a, b, t0, du, h in B:
        a, b = A3(*a), A3(*b); a = np.r_[a, dosz(*a) + 4.1]; b = np.r_[b, dosz(*b) + 4.1]; d = b - a
        if p is None or t >= t0: u = min(1, max(0, (t - t0) / du)); p = a + d * u + V3(0, 0, 4 * h * u * (1 - u)); cap = math.atan2(d[0], -d[1]); vole = 0 < u < 1; tg = (-.9 + 1.8 * u - 9 * u) if vole else 0
    return p, cap, tg, vole
def _g_large(t):
    p, cap, tg, vo = bonds(t, [((-15, -6), (-1, -10), .55, .50, 9), ((-1, -10), (9, -3), 1.55, .46, 8), ((9, -3), (27, -14), 2.75, .55, 13)]); P_.pose(qz(cap) @ qx(tg), p, air(1, t) if vo else {(i, c): (P_.pied_repos(i, c), None, None) for i in range(3) for c in (-1, 1)}, locaux=True)
if PLAN == 'g_grimpe':   # trois longs poils serrés, qu'elle remonte griffe après griffe
    AG = 1.02; qG = qx(-AG); RG = np.array(qG.to_matrix()); dG = RG @ V3(0, -1, 0); oG = V3(0, .85, 2.05); s_ = np.linspace(-3.4, 7.5, 24); XG = np.stack([(oG + RG @ V3(x_, 0, -.66 - .035 * abs(x_) * 9))[None] + dG[None] * s_[:, None] + np.stack([.05 * np.sin(s_ * .5 + k_), 0 * s_, 0 * s_], 1) * (np.abs(s_ - 1) / 4)[:, None] for k_, x_ in enumerate((-.13, .015, .15))]); te = np.array(FAUVE[2]); tt = np.linspace(0, 1, 24); CG = np.stack([np.interp(tt, [0, .3, .7, 1], te[:, j]) for j in range(3)], 1); Poils(XG, np.tile(.062 * (1 - .5 * tt ** 3), (3, 1)), np.stack([CG * k_ for k_ in (.75, 1.05, .85)]), M_PC, 'prises')
    ACTEURS = [o for o in ACTEURS]
def _g_grimpe(t):
    D = .72 * t; S = .46; PI = {}; m_ = lambda f: f * f * (3 - 2 * f)
    for i in range(3):
        for c in (-1, 1):
            f = D / S + (.5 if (i + (c > 0)) % 2 else 0) + .06 * i; f -= math.floor(f); p = V3(c * .15, (-.92, .24, .80)[i], -.60); da, lv = ((.31 - f) * S, 0) if f < .62 else ((-.31 + .62 * m_((f - .62) / .38)) * S, .13 * math.sin(math.pi * (f - .62) / .38)); PI[(i, c)] = (p + V3(c * lv * .5, -da, lv), None, V3(c * .9, (-1., .5, .6)[i], .7))
    w = 2 * math.pi * D / S; P_.pose(qG @ qy(.06 * math.sin(w)) @ qz(.05 * math.sin(w + 1)), oG + dG * D + RG @ V3(0, 0, .012 * math.sin(2 * w)), PI, t=t, palpes=1, pouls=so2(t), tete=.05 * wv(.8, t), locaux=True)
rendu(pose, ACTEURS, marge=.10)
