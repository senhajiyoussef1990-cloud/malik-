# ============================================================ DÉCOR : bord de route, forêt d'Amérique du Nord
YR_ = 1.15 if ROUTE else -99   # y < YR_ : asphalte
D = np.random.default_rng(11); BR = (.30, .34, .27)
def relief(x, y): return (.06 * np.sin(x * .7 + y * .5) + .04 * np.sin(y * 1.3 - x * .8) + .12 * np.clip(y - 3, 0, 9) - .02) * lisse(YR_, YR_ + 1.2, y) + .0 * x
M_FO = [matiere(f'fo{i}', c, .5) for i, c in enumerate(((.050, .115, .020), (.095, .165, .028), (.030, .075, .016), (.21, .19, .035), (.36, .15, .025)))]; M_MO = [matiere(f'mo{i}', c, .75) for i, c in enumerate(((.24, .12, .045), (.38, .17, .04), (.13, .07, .03), (.30, .22, .07)))]
M_TR = [mat_nu(m_mele(f'tr{i}', a, b), .9) for i, (a, b) in enumerate((((.040, .031, .024), (.115, .090, .066)), ((.055, .050, .042), (.150, .135, .110)), ((.030, .026, .018), (.085, .085, .050))))]
for m in M_TR: grain(m, 7, .9); [setattr(n.inputs['Distance'], 'default_value', .08) for n in m.node_tree.nodes if n.type == 'BUMP']
for m in M_FO + M_MO + M_TR: brume(m)
MFO, MMO = feuilles(M_FO), feuilles(M_MO, .34)
def tronc(k):   # tronc rugueux, un peu tordu
    n, m = 26, 22; z = np.linspace(-.6, 26, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); Z, A = np.meshgrid(z, a, indexing='ij'); R = (1 + .9 * np.exp(-np.clip(Z, 0, 99) / .7) * (.55 + .45 * np.cos(A * 5 + k))) * (1 + .05 * np.sin(A * 7 + Z) + .04 * np.sin(A * 13 - Z * 2.3)) * (1 - Z / 60)
    V = np.c_[(R * np.cos(A) + .10 * np.sin(Z * .35 + k)).ravel(), (R * np.sin(A) + .10 * np.cos(Z * .3 + k)).ravel(), Z.ravel()]; F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]; o = maille('tronc', V, F, M_TR[k]); o.location = (0, 90, 0); return o.data
TRC = [tronc(k) for k in range(3)]
YC = 0 if not BORD else 1.5   # le décor recule quand l'animal traverse le champ
for i in range(64):
    y = 5.2 + YC + 34 * D.random() ** 1.15; x = (D.random() - .5) * (17 + y * 1.5); r = .28 + D.random() ** 2 * .75; inst(TRC[D.integers(3)], (x, y, float(relief(x, y))), (D.normal() * .03, D.normal() * .04, D.random() * 6), (r, r, 1))
for i in range(2600): y = 6 + 26 * D.random(); x = (D.random() - .5) * (18 + y * 1.4); inst(MFO[D.choice(5, p=(.34, .30, .20, .10, .06))], (x, y, 5.2 + D.random() * 8), rng.random(3) * 6.28, .55 + D.random() * .75)   # branches basses au loin
def buisson(x, y, n, R, h, t=.42):
    for k in range(n): a = D.random() * 6.28; q = D.random() ** .6 * R; z = float(relief(x, y)) + h * D.random() ** .9 * (1 - .5 * (q / R) ** 2); inst(MFO[D.choice(5, p=(.38, .34, .20, .06, .02))], (x + q * math.cos(a), y + q * math.sin(a), z), (-.1 - D.random() * .9, D.normal() * .5, a - 1.57 + D.normal() * .5), t * (.55 + D.random() * .8))
for x, y, n, R, h in ((-6.2, 4.4, 240, 1.7, 2.0), (6.6, 4.8, 260, 1.8, 2.3), (-2.9, 6.6, 220, 1.6, 1.7), (2.6, 7.0, 220, 1.6, 1.9), (-9.8, 6.2, 240, 2.0, 2.7), (10.4, 6.4, 240, 2.0, 2.7), (0, 9.5, 220, 2.0, 2.2), (-5.5, 10, 200, 2.0, 2.6), (6, 10.5, 200, 2.0, 2.6), (13.5, 9, 160, 2.2, 3), (-13.5, 9, 160, 2.2, 3)): buisson(x, y + YC, n, R, h)
GN = 190; GX = np.linspace(-26, 26, GN); GY = np.concatenate([np.linspace(-14, 6, 120), np.linspace(6.3, 46, 70)]); X, Y = np.meshgrid(GX, GY, indexing='ij'); Vs = np.c_[X.ravel(), Y.ravel(), np.asarray(relief(X, Y)).ravel()]; Fs = [(i * GN + j, (i + 1) * GN + j, (i + 1) * GN + j + 1, i * GN + j + 1) for i in range(GN - 1) for j in range(GN - 1)]
M_SOL = mat_nu(m_mele('sol', (.040, .029, .015), (.055, .066, .020)), .95); brume(M_SOL); sol_ = maille('sol', Vs, Fs, M_SOL)
if ROUTE:   # asphalte mouillé, gravillons, ligne blanche
    M_AS = mat_nu(m_mele('asphalte', (.016, .017, .019), (.032, .033, .036)), .34); grain(M_AS, 26, .28); brume(M_AS); sol_.data.materials.append(M_AS); sol_.data.polygons.foreach_set('material_index', [int(GY[j + 1] < YR_ + .1) for i in range(GN - 1) for j in range(GN - 1)])
    M_LI = mat_nu(m_mele('ligne', (.42, .41, .37), (.66, .65, .60)), .5); brume(M_LI); xl = np.linspace(-26, 26, 200); maille('ligne', np.r_[np.c_[xl, .42 + .012 * np.sin(xl * 5), np.full(200, .006)], np.c_[xl, .60 + .012 * np.sin(xl * 7), np.full(200, .006)]], [(i, i + 1, i + 201, i + 200) for i in range(199)], M_LI)
    M_GR = [mat_nu(m_mele(f'gr{i}', a, b), .8) for i, (a, b) in enumerate((((.10, .095, .085), (.22, .21, .19)), ((.05, .05, .05), (.13, .12, .11))))]
    for m in M_GR: brume(m)
    cail = [bosse('caillou', (1, .8, .6), M_GR[i % 2], None, (0, 90, 0), extra=lambda V, i=i: V * (1 + .2 * bruit(V, 2.2, i))[:, None]).data for i in range(4)]
    for i in range(1500): x = (D.random() - .5) * 26; y = YR_ + D.normal() * .20; s_ = .015 + .06 * D.random() ** 2.5; inst(cail[D.integers(4)], (x, y, float(relief(x, y)) + s_ * .3), rng.random(3) * 6.28, s_)
M_ROC = mat_nu(m_mele('roc', (.060, .070, .040), (.17, .165, .145)), .9); brume(M_ROC)
for x, y, a_, h in ((-3.3, 1.9, .55, .36), (-2.6, 2.4, .32, .25), (3.9, 2.5, .7, .5), (5.2, 1.8, .4, .28), (-5.6, 2.4, .6, .45)): bosse('roc', (a_, a_ * .8, h), M_ROC, None, (x, y + YC, float(relief(x, y)) + h * .25), extra=lambda V, g=x: V * (1 + .16 * bruit(V, 2.2, g) + .06 * bruit(V, 6, g))[:, None])
# herbe haute, rase sous l'animal
M_HER = matiere_attr('herbe', .6, Specular_IOR_Level=.3); brume(M_HER); n = 90000; y = -9 + 24 * D.random(n) ** 1.15; x = (D.random(n) - .5) * (14 + np.clip(y + 4, 0, 14) * 1.3); touffe = bruit(np.c_[x, y, x * 0], .8, 3); g = (touffe + D.normal(size=n) * .2 > -.25) & (y > YR_ + .15 + .25 * D.random(n)); x, y = x[g], y[g]; n = len(x)
L = (.16 + .50 * D.random(n) ** 1.7) * (.7 + .5 * lisse(1, 4, y)); tour = (np.abs(x + .35) < 2.4) & (np.abs(y + .1) < 1.35); devant_ = y < -1.2
L[tour] *= .16; L[devant_ & ~tour] *= .42
if 'R' in ACT: L[(np.abs(x - 1.5) < 4) & (np.abs(y - .4) < 1.3)] *= .45
if BORD: L[np.abs(y - (.2 if PC['cap'] < 90 else 9)) < 1.6] *= .35
if PLAN == 'loin': L[np.abs(x - .4) < 1.3] *= .35
a = D.random(n) * 6.28; b = L * (.35 + .8 * D.random(n)); t = np.linspace(0, 1, 4); q = np.stack([x[:, None] + np.cos(a)[:, None] * b[:, None] * t ** 2, y[:, None] + np.sin(a)[:, None] * b[:, None] * t ** 2, np.asarray(relief(x, y))[:, None] + L[:, None] * t], -1)
h = bpy.data.hair_curves.new('herbe'); h.add_curves([4] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.0095 * (1 - .9 * t ** 1.5), n).astype(np.float32)); k = D.random((n, 1)) ** 1.4; ch = np.array([.040, .090, .014]) * (1 - k) + np.array([.23, .22, .065]) * k; at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[ch, np.ones(n)].ravel().astype(np.float32)); h.materials.append(M_HER); col.objects.link(bpy.data.objects.new('herbe', h))
for i in range(1500):   # feuilles mortes
    y = -8 + 20 * D.random() ** 1.2; x = (D.random() - .5) * (16 + max(0, y))
    if ROUTE and y < YR_ and D.random() < .90: continue
    inst(MMO[D.integers(4)], (x, y, float(relief(x, y)) + .03 + .05 * D.random() * (y > YR_)), (D.normal() * .3, D.normal() * .35, D.random() * 6.28), .24 + D.random() * .22)
M_BOIS = mat_nu(m_mele('bois', (.10, .080, .060), (.23, .195, .155)), .85); grain(M_BOIS, 5, .5); brume(M_BOIS); YB = 4.1 + YC; r3 = np.random.default_rng(6)   # clôture de ferme
for i in range(-5, 6): x = i * 3.9 + .8; planche('poteau', .34, .34, 4.2, (x, YB, float(relief(x, YB)) + 1.5), (r3.normal() * .03, r3.normal() * .04, r3.normal() * .2), None, M_BOIS)
for z in (1.35, 2.65):
    for i in range(-3, 3): x = i * 7.8 + 4.7; planche('lisse', 7.9, .10, .34, (x, YB - .2, float(relief(x, YB)) + z + r3.normal() * .05), (0, r3.normal() * .012, 0), None, M_BOIS)
M_NOIRC = matiere('noirc', (.008, .007, .006), .8); D2 = np.random.default_rng(31)
def poubelle(p, rot):   # poubelle en métal renversée, avec son contenu
    M_ME = matiere('metal', (.33, .36, .37), .38, Metallic=.85); grain(M_ME, 12, .15); n = 60; z = np.linspace(0, 3.0, 46); a = np.linspace(0, 2 * np.pi, n, endpoint=False); Z, A = np.meshgrid(z, a, indexing='ij'); R = 1.02 + .10 * Z / 3 + .025 * np.sin(A * 20) * (Z > .3) * (Z < 2.7) + .05 * (np.abs(Z - .15) < .08) + .05 * (np.abs(Z - 2.9) < .08); V = np.c_[(R * np.cos(A)).ravel(), (R * np.sin(A)).ravel(), Z.ravel()]; F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(45) for j in range(n)] + [tuple(range(n - 1, -1, -1))]
    o = maille('poubelle', V, F, M_ME); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .05; o.location = p; o.rotation_euler = rot; bouche_ = np.array(o.matrix_basis @ Vector((0, 0, 3.0)))
    ME = [matiere(f'dech{i}', c, r_, Metallic=me) for i, (c, r_, me) in enumerate((((.60, .05, .04), .3, .5), ((.10, .25, .50), .3, .5), ((.80, .78, .70), .7, 0), ((.75, .55, .08), .5, 0), ((.25, .16, .08), .8, 0)))]
    for i in range(16):
        x, y = bouche_[0] - .2 + D2.normal() * .45, bouche_[1] - .1 + D2.normal() * .45; m = ME[i % 5]
        if i % 5 < 2: V = np.c_[np.r_[.16 * np.cos(a), .16 * np.cos(a)], np.r_[.16 * np.sin(a), .16 * np.sin(a)], np.r_[np.zeros(n), np.full(n, .5)]]; q_ = maille('canette', V, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)] + [tuple(range(n, 2 * n)), tuple(range(n - 1, -1, -1))], m); q_.location = (x, y, float(relief(x, y)) + .17); q_.rotation_euler = (1.57, 0, D2.random() * 6)
        else: bosse('papier', (.17 + .1 * D2.random(), .15, .12), m, None, (x, y, float(relief(x, y)) + .10), D2.random(3) * 6, extra=lambda V, i=i: V * (1 + .30 * bruit(V, 3.5, i) + .14 * bruit(V, 9, i))[:, None])
if PLAN in ('salut', 'chute', 'poche', 'notice', 'digne'): poubelle((5.4, 2.6, 1.0) if PLAN != 'digne' else (4.6, 2.9, 1.0), (0, -1.50, .22))
if PLAN in ('victime', 'reveil', 'releve', 'flemme', 'portef'):   # rubalise
    M_RU = matiere('ruban', (.92, .62, .02), .35); M_NO = matiere('noir', (.012, .011, .010), .5); ru = vide('ruban'); ru.location = (0, 2.55, 2.30); ru.rotation_euler = (0, .045, .03); nx = 160; xr = np.linspace(-13, 13, nx); zz = -.10 * np.cos(xr / 13 * 1.57) + .02 * np.sin(xr * 1.3); yy_ = .05 * np.sin(xr * .9); maille('bande', np.r_[np.c_[xr, yy_, zz - .21], np.c_[xr, yy_, zz + .21]], [(i, i + 1, nx + i + 1, nx + i) for i in range(nx - 1)], M_RU, ru)
    for i in range(-3, 4): x = i * 3.7 + .35; ecrit('SCÈNE DE CRIME', .335, (x, .05 * math.sin(x * .9) - .10, -.10 * math.cos(x / 13 * 1.57) + .02 * math.sin(x * 1.3) - .01), (math.pi / 2, 0, 0), ru, M_NO)
    for x in (-6.4, 6.9): planche('piquet', .13, .13, 3.0, (x, 2.6, 1.3), (0, .02, 0), None, M_BOIS)

# ============================================================ LUMIÈRE, CAMÉRA
ciel(); lampe((-4.2, -4.6, 7.5), (0, 0, 1.2), 4.0, 620, (1, .96, .88)); lampe((3.6, 4.0, 6.6), (0, 0, 1.4), 1.3, 1100, (1, .88, .66)); lampe((-4.0, 3.4, 5.2), (0, 0, 1.4), 1.6, 330, (.88, .95, 1.0))
camera(PC, (2.0, 26)); rq = np.random.default_rng(PC['s'])
for a_ in PC['dev']: devant(*a_, MFO[:4], rq, PC['f'])

# ============================================================ ACTEURS
AVANT = set(o.name for o in bpy.data.objects)
G_ = Gilbert() if 'A' in ACT else None; R_ = Renard() if 'R' in ACT else None
if 'Q' in ACT: Q_ = Quad(SP_G); GQ = tete_gilbert(None); QT = maille('queue_g', tuyau([(0, .5, .2), (0, 1, .1), (1, 1, .1), (1, 0, .1)], ([0, 1], [.1, .03])), f_tuyau(), M_QUEUE); teinte_queue(QT)
# accessoires
if PLAN == 'notice':   # la notice du kangourou
    NO = vide('notice', G_.r); M_PA = matiere('papier', (.86, .83, .74), .7); M_EN = matiere('encre', (.055, .045, .04), .7); M_RG = matiere('rouge', (.62, .06, .035), .6)
    for c in (-1, 1): p_ = planche('page', .60, .012, .84, (c * .295, .06, 0), (0, 0, c * .20), NO, M_PA)
    ecrit('KANGOUROU', .092, (.31, -.040, .28), (math.pi / 2, 0, .20), NO, M_RG); ecrit("mode d'emploi", .070, (.31, -.040, .17), (math.pi / 2, 0, .20), NO, M_EN); ecrit('POCHE', .115, (-.30, -.040, .29), (math.pi / 2, 0, -.20), NO, M_EN)
    for k in range(5): ecrit('— — — — — —', .052, (-.30, -.036, .16 - .085 * k), (math.pi / 2, 0, -.20), NO, M_EN)
    KG = vide('kang', NO); KG.location = (.31, -.044, -.15); KG.rotation_euler = (0, 0, .20)   # petit dessin de kangourou
    for (x, z), (a_, b_), ro in (((0, 0), (.085, .13), .25), ((-.055, .17), (.05, .038), .3), ((-.030, .10), (.032, .07), .2), ((.045, -.10), (.075, .030), .1), ((.15, -.10), (.11, .018), -.25), ((-.045, .235), (.012, .045), .1), ((-.015, .235), (.012, .045), -.2), ((-.075, .02), (.045, .016), .6)): bosse('dessin', (a_, .004, b_), M_EN, KG, (x, 0, z), (0, ro, 0))
if PLAN == 'portef':
    PF = vide('portef', G_.r); M_CU = mat_nu(m_mele('cuir', (.10, .040, .018), (.17, .070, .030)), .5); grain(M_CU, 40, .25); M_BI = matiere('billet', (.22, .40, .20), .7)
    planche('cuir', .56, .05, .36, (0, 0, 0), (.0, 0, 0), PF, M_CU); planche('cuir', .56, .04, .36, (0, .07, .02), (-.18, 0, 0), PF, M_CU)
    for k in range(3): planche('billet', .50, .006, .30, (.02 * k - .02, .035 + .008 * k, .12 + .03 * k), (0, .05 * (k - 1), 0), PF, M_BI)
GOUTTES = [bosse('goutte', (.020, .018, .030), M_BAVE, None, (0, 0, -5), extra=lambda V: V * np.c_[1 - .45 * V[:, 2], 1 - .45 * V[:, 2], np.ones(len(V))]) for _ in range(5)] if PLAN in ('sueur', 'chute') else []
FIL = maille('fil', tuyau([(0, 0, 0), (0, 0, -.1), (0, 0, -.2)], ([0, 1], [.01, .01]), 16, 8), f_tuyau(16, 8), M_BAVE) if PLAN in ('bave', 'respire', 'gratte') else None; GF = bosse('goutte', (.024,) * 3, M_BAVE, None, (0, 0, -5)) if FIL else None
if PLAN in ('victime', 'reveil', 'releve'): CRAIE = True
else: CRAIE = False
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
if ROUTE:   # silhouette à la craie autour du corps couché (fait partie du décor)
    from skimage.measure import find_contours
    from scipy.ndimage import gaussian_filter
    G_.pose(0, Q_DOS, (.75, -.25), long=1, pieds=((-.30, -.80, -.02), (.32, -.66, -.22)), tete=((0, -.10, 1.56), (-.05, 0, -.85))); bpy.context.view_layer.update(); Hq = np.zeros((420, 420))
    for o in ACTEURS:
        if o.type != 'MESH' or o.name.startswith(('vib', 'langue')): continue
        V = np.array([v.co for v in o.data.vertices]); M = np.array(o.matrix_world); W = V @ M[:3, :3].T + M[:3, 3]; W = W[(W[:, 2] > -1) & (W[:, 2] < 1.3)]; i = np.clip(((W[:, 0] + 4) / 8 * 420).astype(int), 0, 419); j = np.clip(((W[:, 1] + 4) / 8 * 420).astype(int), 0, 419); Hq[i, j] = 1
    Hq = gaussian_filter((gaussian_filter(Hq, 7) > .02).astype(float), 7); C = max(find_contours(Hq, .33), key=len) / 420 * 8 - 4; C = C[::4]; T_ = np.roll(C, -1, 0) - np.roll(C, 1, 0); N_ = np.c_[-T_[:, 1], T_[:, 0]] / np.linalg.norm(T_, axis=1, keepdims=True); m = len(C); la = .042 + .012 * np.sin(np.arange(m) * .9); M_CR = matiere('craie', (.80, .80, .76), .95); g_ = np.random.default_rng(2)
    trous = g_.random(m) < .06; maille('craie', np.r_[np.c_[C + N_ * la[:, None], np.full(m, .012)], np.c_[C - N_ * la[:, None], np.full(m, .012)]], [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m) if not trous[i]], M_CR)

# ============================================================ JEU
MB = (-.24, -.62, .88), (.24, -.62, .88); wv = lambda p, t=0: 2 * math.pi * t / p
COTE = dict(q=Q_COTE(.10), pos=(1.05, -.05), mains=((-.34, -.72, .86, 0, -.2, 1), (.02, -.78, .98, 0, -.2, 1)), pieds=((-.34, -.52, -.42), (.12, -.66, -.28)), pieds_rot=.4, long=1)
def tete_cote(rx=.06, rz=0, ry=-.10): return ((-.19, -.18, 1.58), (rx, ry, rz))
MORT = dict(langue=1, ouvre=.30, vitreux=1, clig=.42)
def goutte_tombe(o, t, t0, p, v, sol=.03):
    q_ = t - t0; o.location = tuple(V3(*p) + V3(*v) * q_ + V3(0, 0, -4.2) * q_ * q_) if 0 <= q_ < 1.0 else (0, 0, -5)
def bave(t, per=2.0):   # un filet qui s'allonge, une goutte qui tombe
    bpy.context.view_layer.update(); M = G_.G['T'].matrix_world; b = np.array(M @ Vector(G_.G['bout'])); k = (t % per) / per; L = .05 + .22 * lisse(0, .72, k); 
    if k < .74: z = b[2] - L; GF.location = (b[0], b[1], max(z, .06)); e = V3(b[0], b[1], max(z, .05))
    else: q_ = (k - .74) * per; z = b[2] - L - 4.5 * q_ * q_; GF.location = (b[0], b[1], z) if z > .04 else (0, 0, -5); e = V3(b[0], b[1], b[2] - L * (1 - lisse(.74, .84, k)) - .02)
    bouge(FIL, tuyau([b, (b + e) / 2 + V3(.003, 0, 0), e], ([0, .5, 1], [.013, .006, .009]), 16, 8, up=(0, 1, 0)))
def quatre(t, dep, cap, vit, tl=(0, -1.10, .80), rot=(0, 0, 0), **ex):   # Gilbert sur ses quatre pattes
    Q_.pose(t, dep, cap, vit, None); T = GQ['T']; w = Q_.w; T.scale = (.80,) * 3; T.location = Q_.monde(tl); M = Euler((0, 0, Q_.CAP + Q_.lac)).to_matrix() @ Euler(rot).to_matrix(); T.rotation_euler = M.to_euler(); expression(GQ, t, **ex)
    b = 0 if vit else .5 * math.sin(1.4 * t); P = [Q_.monde(p) for p in ((0, .92, .70), (.05 * math.sin(w), 1.30, .60), (.16 * math.sin(w - .7) + .15 * b, 1.75, .36), (.24 * math.sin(w - 1.4) + .35 * b, 2.25, .20), (.28 * math.sin(w - 2.1) + .55 * b, 2.72, .24))]; bouge(QT, tuyau(P, ([0, .1, .4, .75, 1], [.105, .092, .066, .040, .015])))
def pose(t):
    if PLAN == 'victime': G_.pose(t, Q_DOS, (.75, -.25), long=1, pieds=((-.30, -.80, -.02), (.32, -.66, -.22)), mains=((-.38, -.78, .78, 0, -.2, 1), (.30, -.72, .62, 0, -.2, 1)), tete=((0, -.10, 1.56), (-.05, 0, -.85)), souffle=0, expr=dict(MORT, clig=.50))
    elif PLAN == 'reveil':   # mort... puis un œil s'ouvre et surveille
        o_ = E(t, (.55, 0), (.75, 1)); lx = E(t, (1.0, 0), (1.15, -.42), (1.8, -.42), (1.98, .42), (2.7, .42), (2.86, 0)); d = E(t, (3.1, 0), (3.35, 1)); G_.pose(t, Q_DOS, (.75, -.25), long=1, pieds=((-.30, -.80, -.02), (.32, -.66, -.22)), mains=((-.38, -.78, .78, 0, -.2, 1), (.30, -.72, .62, 0, -.2, 1)), tete=((0, -.10, 1.56), (-.05, 0, -.95)), souffle=.8, expr=dict(langue=1 - .0 * d, ouvre=.30, vitreux=1 - o_, clig=.98 - .20 * d, gauche=(.98 - .93 * o_), lx=lx, oreille=t - .55, joie=.0 + .3 * d))
    elif PLAN == 'releve':   # il se redresse, s'époussette, fait comme si de rien n'était
        k = E(t, (.25, 0), (1.15, 1)); k2 = k + .06 * math.exp(-max(0, t - 1.1) * 5) * math.sin(max(0, t - 1.1) * 14) * (t > 1.1); q = Q_DOS.slerp(qz(-.12), min(1, k2)); po = (.75 * (1 - k), -.25 * (1 - k)); ep = E(t, (1.35, 0), (1.6, 1), (2.75, 1), (3.05, 0)); f = math.sin(2 * math.pi * 3.2 * t) * ep
        a0 = V3(-.38, -.78, .78) * (1 - k) + V3(*MB[0]) * k; a1 = V3(.30, -.72, .62) * (1 - k) + V3(*MB[1]) * k; a0 = a0 * (1 - ep) + V3(-.12 + .05 * f, -.58, 1.00 + .10 * f) * ep; a1 = a1 * (1 - ep) + V3(.30 - .05 * f, -.55, .72 - .10 * f) * ep
        lg = 1 - k; G_.pose(t, q, po, long=lg, pieds=(V3(-.30, -.80, -.02) * lg + V3(-.50, -.88, .15) * k, V3(.32, -.66, -.22) * lg + V3(.50, -.88, .15) * k), mains=(a0, a1), tete=((0, -.13, 1.60), (-.05 * (1 - k) + .22 * ep, 0, -.85 * (1 - k) - .30 * ep + .10 * E(t, (3.0, 0), (3.3, 1)))), expr=dict(langue=1 - E(t, (.35, 0), (.6, 1)), ouvre=.30 * (1 - k), clig=max(cli(t, 1.3, 3.0, 3.5), .5 * (1 - k)), lz=-.30 * ep, joie=.55 * E(t, (3.0, 0), (3.4, 1))))
    elif PLAN == 'flemme':   # il hausse les épaules, paumes vers le ciel (boucle 96)
        w = wv(4, t); h_ = E(t, (.9, 0), (1.25, 1), (2.5, 1), (3.0, 0)); m = [V3(*MB[i]) * (1 - h_) + V3(c * .72, -.62, 1.02) * h_ for i, c in enumerate((-1, 1))]; ds = [np.r_[m[i], V3(0, -.3, 1) * (1 - h_) + V3(-c * .5, -.5, -1) * h_] for i, c in enumerate((-1, 1))]
        G_.pose(t * 1.25, qz(.05), mains=ds, tete=((0, -.12, 1.60 - .035 * h_), (.03 - .05 * h_, .16 * h_ + .03 * math.sin(w), .10 * math.sin(w))), expr=dict(joie=.35, plisse=.05, clig=max(.24, cli(t, .8, 3.1)), lx=.10 * math.sin(w), lz=.12 * h_, ouvre=.14 * h_))
    elif PLAN == 'portef':   # il compte les billets, remarque la caméra, cache tout derrière son dos
        v = E(t, (1.55, 0), (1.72, 1)); c_ = E(t, (2.15, 0), (2.55, 1)); f = math.sin(wv(.5, t)) * (1 - v); p = V3(.0, -.80, 1.00) * (1 - c_) + V3(.62, .25, .62) * c_ + V3(0, -.12, .05) * math.sin(math.pi * c_); PF.location = p; PF.rotation_euler = (-.25, .10 * f, .9 * c_)
        G_.pose(t, qz(.06), mains=(np.r_[p * (1 - c_) + V3(*MB[0]) * c_ + V3(-.22 + .06 * f, -.05, .06 + .03 * f) * (1 - c_), 0, -.3, 1], np.r_[p + V3(.24, -.03, .0) * (1 - c_), 0, -.3, 1]), tete=((0, -.13, 1.60), (.24 * (1 - v) - .04 * v, .0 - .14 * E(t, (2.7, 0), (3.0, 1)), -.05 + .08 * v)), expr=dict(lz=-.32 * (1 - v), peur=E(t, (1.5, 0), (1.62, 1), (2.6, .8), (2.9, 0)), joie=.6 * (1 - v) + .95 * E(t, (2.7, 0), (3.0, 1)), ouvre=.16 * E(t, (2.7, 0), (3.0, 1)), oreille=t - 1.5, clig=cli(t, 1.5, 2.65, 3.2)))
    elif PLAN == 'respire': w = wv(2.5, t); G_.pose(t, **{**COTE}, tete=tete_cote(), souffle=1., amp=.050, expr=dict(MORT)); bave(t, 2.5)
    elif PLAN == 'gratte':   # mort, le nez le démange, il se gratte, se fige, un œil vers nous
        g_ = E(t, (1.9, 0), (2.45, 1), (3.5, 1), (3.9, 0)); f = math.sin(wv(.26, t)) * g_ * (2.35 < t < 3.55); c = COTE; m1 = V3(*c['mains'][1][:3]) * (1 - g_) + V3(.06 + .02 * f, -1.32, 1.43 + .055 * f) * g_; tr = .012 * math.sin(41 * t) * E(t, (1.2, 0), (1.5, 1), (2.2, 1), (2.4, 0)); o_ = E(t, (4.05, 0), (4.2, 1), (4.75, 1), (4.9, 0))
        G_.pose(t, c['q'], c['pos'], mains=(c['mains'][0], np.r_[m1, 0, 1 * g_ - .2 * (1 - g_), 1 - .7 * g_]), pieds=c['pieds'], long=1, tete=((-.19, -.18, 1.58), (.06 + tr, -.10, tr)), souffle=.5, expr=dict(MORT, langue=1, plisse=.8 * E(t, (1.2, 0), (1.5, 1), (3.4, 1), (3.7, 0)), lat=6 * tr, clig=.42 + .56 * E(t, (.1, 0), (.11, 1)), gauche=.98 - .92 * o_, vitreux=1 - o_, lx=.0)); bave(t, 5.0)
    elif PLAN == 'salut':   # il nous salue (boucle 96)
        w = wv(4, t); h_ = E(t, (.3, 0), (.7, 1), (2.7, 1), (3.2, 0)); f = math.sin(wv(.5, t)) * h_; G_.pose(t * 1.25, qz(.10 + .03 * math.sin(w)), mains=(np.r_[V3(*MB[0]) * (1 - h_) + V3(-.66 + .10 * f, -.48, 1.52) * h_, 0, 1.2 * h_ - .3, 1 - .9 * h_], MB[1]), tete=((0, -.12, 1.60), (.02, .12 * math.sin(w - .8), .08 * math.sin(w))), expr=dict(joie=.80, ouvre=0, clig=cli(t, .25, 2.2, 3.4)))
    elif PLAN == 'tete':   # il renifle l'air, de profil (boucle 60)
        w = wv(2.5, t); s_ = math.sin(6 * w); G_.pose(t, qz(.05), tete=((0, -.12, 1.60), (-.10 + .05 * math.sin(w) + .016 * s_, .02 * math.sin(2 * w), .55 + .12 * math.sin(w))), expr=dict(lat=.5 * math.sin(6 * w + 1), plisse=.12 + .10 * s_, joie=.3, lx=-.10 + .15 * math.sin(w), clig=cli(t, 1.4)))
    elif PLAN == 'queue': G_.pose(t, qz(-.25), tete=((0, -.12, 1.60), (.0, 0, .55)), expr=dict(joie=.3, lz=-.1))   # la queue ondule : 2 pi / (1.7 * 1.4784) = 2.5 s
    elif PLAN == 'poche':   # il cherche sa poche, tâte son ventre, ne trouve rien
        b_ = E(t, (.4, 0), (.75, 1), (2.9, 1), (3.2, 0)); h_ = E(t, (3.25, 0), (3.55, 1)); f = math.sin(wv(.42, t)); m = [V3(*MB[i]) * (1 - b_) + V3(c * .17 + .05 * f * c, -.66, .60 + .11 * f * c) * b_ for i, c in enumerate((-1, 1))]; m = [m[i] * (1 - h_) + V3(c * .70, -.62, 1.00) * h_ for i, c in enumerate((-1, 1))]
        G_.pose(t, qz(-.04), mains=[np.r_[m[i], V3(0, -.3, 1) * (1 - h_) + V3(-c * .5, -.5, -1) * h_] for i, c in enumerate((-1, 1))], tete=((0, -.14 - .05 * b_, 1.60 - .03 * b_), (.03 + .42 * b_ - .06 * h_, .16 * h_ + .10 * b_ * math.sin(2.2 * t), .08 * b_ * math.sin(1.7 * t))), expr=dict(lz=-.40 * b_, peur=.55 * h_, plisse=.35 * b_, joie=.3 * (1 - b_) * (1 - h_), clig=cli(t, .35, 1.9, 3.1, 4.1), ouvre=.10 * h_, oreille=t - 3.1))
    elif PLAN == 'notice':   # il lit la notice de travers (boucle 84)
        w = wv(3.5, t); pen = .40; NO.location = (.0, -1.06, .84 + .012 * math.sin(w)); NO.rotation_euler = (-.22, pen + .03 * math.sin(w), 0); a = V3(math.cos(pen), 0, -math.sin(pen)); c0 = V3(0, -.97, .84 + .012 * math.sin(w)); G_.pose(t * 2.5 / 3.5 * 1, qz(0), mains=(np.r_[c0 - a * .62 + V3(0, .06, .03), .4, -.2, 1], np.r_[c0 + a * .60 + V3(0, .06, .03), -.4, -.2, 1]), tete=((0, -.12, 1.66), (.20 + .02 * math.sin(2 * w), pen * .72, .05 * math.sin(w))), expr=dict(lz=-.30, lx=.24 * math.sin(3 * w), plisse=.45, lat=.4 * math.sin(3 * w), clig=cli(t, 2.4), ouvre=.05))
    elif PLAN == 'dents':   # il ouvre une gueule immense
        o_ = E(t, (.45, 0), (.80, 1.06), (.95, 1.0)); s_ = .014 * math.sin(58 * t) * o_; G_.pose(t, qz(.06), tete=((0, -.13 - .04 * o_, 1.60 + .02 * o_), (.02 - .15 * o_ + s_, .06 * math.sin(1.8 * t) * o_, .05 + s_)), expr=dict(ouvre=o_, peur=.35 * o_, plisse=.30 * o_, clig=cli(t, .40, 2.6), lx=.06, lat=.2 * math.sin(40 * t) * o_))
    elif PLAN == 'sueur':   # le sourire crispé, les yeux qui fuient
        lx = E(t, (.5, .30), (.62, -.34), (1.3, -.34), (1.42, .36), (2.2, .36), (2.35, 0)); a_ = E(t, (2.4, 0), (2.7, 1)); G_.pose(t, qz(.03), tete=((0, -.12, 1.60), (.03 + .008 * math.sin(30 * t), -.05 + .02 * math.sin(2 * t), .04)), expr=dict(peur=.75, lx=lx, joie=.15 + .5 * a_, ouvre=.05 + .10 * a_, clig=cli(t, .55, 1.36, 2.3, 3.0), lat=.35 * math.sin(26 * t), lz=.02))
        for i, (t0, p) in enumerate(((.35, (-.36, -.60, 1.86)), (1.05, (.38, -.58, 1.84)), (1.7, (-.30, -.66, 1.92)), (2.3, (.33, -.62, 1.90)), (2.9, (-.38, -.58, 1.84)))): q_ = max(0, t - t0); gl = min(.16, .22 * q_); goutte_tombe(GOUTTES[i], t, t0 + .7, V3(*p) - V3(0, 0, .16), (0, -.12, 0)); GOUTTES[i].location = tuple(V3(*p) - V3(0, .10 * gl, gl)) if 0 < q_ < .7 else GOUTTES[i].location
    elif PLAN == 'face':   # face-à-face avec le renard
        x_, y_, c_ = PC['ren']; o_ = E(t, (.75, 0), (1.05, 1), (2.6, 1), (3.0, .10)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.22, 2.66 + .02 * math.sin(1.7 * t)), rot=(.20, .22 * E(t, (1.8, 0), (2.3, 1)), .10), lz=-.10, clig=cli(t, 1.5, 3.2)); s_ = .012 * math.sin(55 * t) * o_
        quatre(t, (-.75, -.10), 72, 0, tl=(0, -1.10 + .10 * o_, .86 + .04 * o_), rot=(-.10 - .22 * o_ + s_, 0, -.12), ouvre=o_, clig=cli(t, .7, 2.7, 3.5))
    elif PLAN in ('renard', 'degout'):
        x_, y_, c_ = PC['ren']
        if PLAN == 'renard': k = E(t, (1.7, 0), (2.15, 1)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.18, 2.72 + .012 * math.sin(2.2 * t)), rot=(.06, .30 * k, .10), lx=.12, clig=cli(t, .9, 1.7, 3.0), oreille=t - 1.7)
        else: d = E(t, (.55, 0), (.85, 1)); r_ = E(t, (.9, 0), (1.25, 1)); s_ = E(t, (1.9, 0), (2.0, 1), (2.6, 1), (2.75, 0)) * math.sin(wv(.24, t)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.22 + .20 * r_, 2.60 + .16 * r_), rot=(.18 - .34 * r_, .06 * r_ + .06 * s_, .06 + .30 * r_ + .22 * s_), plisse=d, ouvre=.22 * r_ + .10 * abs(s_), abaisse=.85 * d, lx=.15, lz=-.12 + .1 * r_, clig=max(cli(t, .5), .35 * r_, abs(s_) * .8))
    elif PLAN == 'chute':   # les yeux se révulsent, il vacille, tombe raide
        v = E(t, (.35, 0), (.60, 1)); b_ = .06 * math.sin(6.5 * (t - .5)) * E(t, (.5, 0), (.9, 1), (1.2, 1), (1.3, 0)); T0 = 1.25; q_ = max(0, t - T0); a = min(1, (q_ / .62) ** 2.2) if q_ < .62 else 1 - .085 * abs(math.sin((q_ - .62) * 11)) * math.exp(-(q_ - .62) * 5.5); q = qz(.10 * a) @ Matrix.Rotation(-math.pi / 2 * a + b_, 3, 'Y').to_quaternion(); C = COTE; m = [V3(*MB[i]) * (1 - v) + V3(*C['mains'][i][:3]) * v for i in (0, 1)]; pi_ = [V3(c * .50, -.88, .15) * (1 - a) + V3(*C['pieds'][i]) * a for i, c in enumerate((-1, 1))]; l_ = E(t, (.95, 0), (1.2, 1)); loc, rot = tete_cote()
        G_.pose(t, q, (.10 + .95 * a, -.05 * a), mains=m, pieds=pi_, long=a, tete=(V3(0, -.12, 1.60) * (1 - a) + V3(*loc) * a, V3(-.14 * v, 0, 0) * (1 - a) + V3(*rot) * a), souffle=1 - v, expr=dict(langue=l_, ouvre=.30 * l_ + .10 * v * (1 - l_), vitreux=v, clig=max(.42 * l_, cli(t, .33)), peur=(1 - l_) * (.6 + .4 * v)))
        for g_ in GOUTTES: g_.location = (0, 0, -5)
    elif PLAN == 'bave': G_.pose(t * 1.25, **COTE, tete=tete_cote(), souffle=.6, expr=dict(MORT)); bave(t, 2.0)
    elif PLAN == 'odeur': G_.pose(t * 1.25, **COTE, tete=tete_cote(), souffle=.8, expr=dict(MORT))
    elif PLAN == 'renifle':   # le renard penche la tête, renifle, grimace, recule
        x_, y_, c_ = PC['ren']; k = E(t, (.3, 0), (1.3, 1), (3.3, 1), (3.75, 0)); s_ = math.sin(wv(.25, t)) * E(t, (1.3, 0), (1.5, 1), (2.7, 1), (2.8, 0)); d = E(t, (2.85, 0), (3.1, 1)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.20 - .30 * k + .10 * d * (1 - k), 2.70 - 1.02 * k + .02 * s_), rot=(.18 + .42 * k + .04 * s_ - .20 * d * (1 - k), .10 * d, .10 * d * math.sin(9 * t) * E(t, (3.4, 0), (3.6, 1), (4.4, 1), (4.6, 0))), plisse=.15 * k + .85 * d, abaisse=.8 * d, lz=-.2 * k, clig=max(cli(t, .3, 1.9), .3 * d), ouvre=.15 * d)
        G_.pose(t, COTE['q'], COTE['pos'], mains=COTE['mains'], pieds=COTE['pieds'], long=1, tete=tete_cote(), souffle=0, expr=dict(MORT))
    elif PLAN == 'part':   # il s'en va ; un œil le suit
        x_, y_, c_ = PC['ren']; R_.joue(t, (x_, y_), c_, PC['vit'], tl=(0, -1.26, 2.36), rot=(.22, 0, -.06 * math.sin(3 * t)), lz=-.05, clig=cli(t, 1.2)); o_ = E(t, (2.6, 0), (2.8, 1), (3.9, 1), (4.05, 0)); G_.pose(t, COTE['q'], COTE['pos'], mains=COTE['mains'], pieds=COTE['pieds'], long=1, tete=tete_cote(), souffle=.3, expr=dict(MORT, clig=.60, gauche=.98 - .92 * o_, vitreux=1 - o_, lx=.45 * o_))
    elif PLAN == 'rappel':   # un œil : la voie est libre ? non, on ne sait jamais
        o_ = E(t, (.8, 0), (.95, 1), (2.5, 1), (2.62, 0)); lx = E(t, (1.1, 0), (1.25, -.42), (1.75, -.42), (1.9, .42), (2.45, .42)); G_.pose(t, **COTE, tete=tete_cote(), souffle=.5, expr=dict(MORT, clig=.98, gauche=.98 - .94 * o_, vitreux=1 - o_, lx=lx, oreille=t - .8))
    elif PLAN == 'digne': w = wv(3.0, t); G_.pose(t * 2.5 / 3, qz(-.28), mains=((-.16, -.64, 1.0), (.16, -.66, .92)), tete=((0, -.12, 1.63), (-.13 + .015 * math.sin(w), .02 * math.sin(w), .10 + .10 * math.sin(w))), expr=dict(joie=.40, clig=max(.24, cli(t, 1.9)), lz=-.10, lx=.05 * math.sin(w)))
    elif PLAN in ('trot', 'loin'):
        re_ = E(t, (1.7, 0), (2.15, 1), (3.5, 1), (4.0, 0)) if PLAN == 'trot' else E(t, (2.3, 0), (2.7, 1), (3.9, 1), (4.3, 0)); w = 2 * math.pi * t / SP_G['cycle']
        quatre(t, PC['dep'], PC['cap'], 1.35 if PLAN == 'trot' else 1.25, tl=(.015 * math.sin(w), -1.10, .80 + .02 * math.sin(2 * w - .5)), rot=(.16 + .03 * math.sin(2 * w - .8), .05 * math.sin(w), -math.radians(PC['cap']) * .75 * re_ if PLAN == 'trot' else -1.25 * re_), clig=cli(t, 1.65, 2.9, 4.3))
    elif PLAN == 'marche': w = 2 * math.pi * t / SP_G['cycle']; quatre(t, PC['dep'], PC['cap'], 1.1, tl=(.015 * math.sin(w), -1.10, .74 + .02 * math.sin(2 * w - .5)), rot=(.24 + .03 * math.sin(2 * w - .8), .05 * math.sin(w), .06 * math.sin(w)), clig=cli(t, 1.1))
    elif PLAN == 'portrait': s_ = math.sin(wv(.42, t)); quatre(t, PC['dep'], PC['cap'], 0, tl=(0, -1.12, .84 + .01 * s_), rot=(.02 + .02 * s_ + .05 * math.sin(1.3 * t), .04 * math.sin(.9 * t), -.28 + .10 * math.sin(.8 * t)), clig=cli(t, 1.2, 3.4), lat=.35 * s_, plisse=.08 + .08 * s_)

rendu(pose, ACTEURS)
