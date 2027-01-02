# Didier, castor du Canada, version documentaire : python didier_nature.py sortie/ plan mode images   (1 unité = 40 cm)
import sys, re as re_
from arthro import *
VUE = sys.argv[2]; P_, PRISE = re_.match(r'(.*?)(\d*)$', VUE).groups(); PRISE = int(PRISE or 0)   # d_gros2 = deuxième prise : même scène, autre angle, autre moment
SOUS, CHAMBRE = P_ in ('d_sous', 'd_entree'), P_ == 'd_chambre'
studio.BR = (.075, .135, .095) if SOUS else (.05, .035, .022) if CHAMBRE else (.52, .44, .34) if P_ == 'd_final' else (.42, .50, .46) if P_ in ('d_lac', 'd_sat') else (.50, .56, .47)
from castor import *
PLAN = P_
PLANS = dict(
 d_ronge=dict(cl='moyen', p=(-7.6, -4.6, 1.35), c=(0, -.22, .80), f=80, d=.07, fl=(-.2, -.5, 1.1), sc='rive', tronc=1),
 d_gros=dict(cl='gros', p=(-5.0, -4.4, 1.40), c=(0, -.52, 1.10), f=122, d=.05, fl=(-.15, -.6, 1.2), sc='rive', tronc=1),
 d_dents=dict(cl='gros', p=(-2.1, -5.4, 1.02), c=(.0, -.52, .99), f=172, d=.045, fl=(-.03, -.72, 1.05), sc='rive'),
 d_queue=dict(cl='gros', p=(2.6, 5.6, 1.75), c=(.06, 1.12, .18), f=104, d=.06, fl=(.05, 1.3, .06), sc='rive'),
 d_traine=dict(cl='moyen', p=(-8.6, -5.2, 1.35), c=(0, .35, .50), f=56, d=.08, fl=(0, -.3, .6), sc='rive'),
 d_arbre=dict(cl='large', p=(-19.5, -7.5, 2.0), c=(0, -1.9, 3.3), f=46, d=.10, fl=(0, 0, .8), sc='rive', tronc=2),
 d_nage=dict(cl='moyen', p=(-6.6, -6.0, .85), c=(.05, -.10, .10), f=78, d=.08, fl=(-.2, -.6, .3), sc='lac'),
 d_hutte=dict(cl='large', p=(-3.0, -17, 2.3), c=(0, 0, 1.35), f=48, d=.10, fl=(0, 2, .2), sc='lac'),
 d_plonge=dict(cl='moyen', p=(-7.4, -4.6, 1.15), c=(0, -.15, .12), f=72, d=.08, fl=(-.1, -.3, .2), sc='lac'),
 d_ecoute=dict(cl='moyen', p=(-3.3, -7.6, 1.35), c=(-.38, 0, .86), f=92, d=.075, fl=(-.05, -.4, 1.15), sc='barrage'),
 d_barrage=dict(cl='large', p=(-8.5, -15.5, 1.9), c=(.2, 0, -.55), f=46, d=.10, fl=(0, -.5, .3), sc='barrage'),
 d_pose=dict(cl='moyen', p=(-6.6, -4.2, 2.35), c=(.05, -.42, .42), f=74, d=.08, fl=(0, -.6, .6), sc='barrage'),
 d_fuite=dict(cl='moyen', p=(-1.8, -7.4, -.55), c=(.05, -1.7, -1.22), f=86, d=.07, fl=(.05, -1.8, -1.2), sc='barrage'),
 d_bouchee=dict(cl='moyen', p=(-1.8, -7.4, -.55), c=(.05, -1.7, -1.22), f=86, d=.07, fl=(.05, -1.8, -1.2), sc='barrage'),
 d_final=dict(cl='moyen', p=(4.6, -7.2, 1.25), c=(.42, 0, .84), f=88, d=.075, fl=(.05, -.4, 1.1), sc='barrage'),
 d_lac=dict(cl='large', p=(-20, -60, 31), c=(0, -3.5, 0), f=41, d=.02, fl=(0, 0, 0), sc='aerien'),
 d_sat=dict(cl='large', p=(0, -260, 900), c=(0, 0, 0), f=50, d=.02, fl=(0, 0, 0), sc='satellite'),
 d_sous=dict(cl='moyen', p=(-7.4, -3.6, 1.0), c=(0, -.2, 1.30), f=52, d=.05, fl=(0, -.3, 1.4), sc='sous'),
 d_entree=dict(cl='moyen', p=(-3.6, 5.6, 1.5), c=(.2, -3.2, 1.25), f=42, d=.05, fl=(0, -1.5, 1.2), sc='sous'),
 d_chambre=dict(cl='moyen', p=(-1.55, -2.45, 1.02), c=(.14, 0, .72), f=31, d=.035, fl=(0, -.4, 1.0), sc='chambre'),
 d_canards=dict(cl='moyen', p=(-6.4, -7.0, 1.1), c=(0, .1, .28), f=72, d=.08, fl=(0, -.2, .3), sc='lac'),
 d_grenouille=dict(cl='gros', p=(-3.9, -6.2, 1.0), c=(.05, 0, .38), f=112, d=.055, fl=(-.05, -.45, .5), sc='lac'))
AUTRES = dict(   # prises supplémentaires : aucune image ni aucun cadrage repris ; t0 = moment de l'action
 d_dents2=dict(p=(2.5, -5.2, 1.30), c=(.02, -.52, .98), f=150, t0=1.3), d_queue2=dict(p=(-3.6, 5.0, 2.1), c=(.0, .85, .35), f=78, t0=0.), d_ecoute2=dict(p=(1.2, -8.2, 1.15), c=(-.05, 0, .62), f=78), d_ecoute3=dict(p=(5.6, -5.4, 1.6), c=(.25, 0, .84), f=84), d_ecoute4=dict(p=(-5.2, -5.6, 1.25), c=(-.05, -.25, 1.02), f=128),
 d_barrage2=dict(p=(9.5, -13.5, 2.9), c=(-.4, 0, -.5), f=44, t0=.5), d_barrage3=dict(p=(-3.5, -12.5, .2), c=(-.7, 0, -.1), f=56, t0=1.9), d_traine2=dict(p=(5.6, -6.6, 1.0), c=(0, .2, .45), f=66, t0=1.2), d_traine3=dict(p=(-3.4, -9.2, 1.9), c=(.05, .0, .42), f=62, t0=.2),
 d_lac2=dict(p=(34, -52, 24), c=(0, -2.0, 0), f=44, t0=5.), d_lac3=dict(p=(-46, -38, 20), c=(2, 0, 0), f=40, t0=10.), d_lac4=dict(p=(10, -62, 25), c=(0, 0, 0), f=46, t0=14.), d_lac5=dict(p=(26, -60, 44), c=(0, 2, 0), f=38, t0=18.),
 d_pose2=dict(p=(5.4, -5.4, 1.9), c=(.05, -.45, .45), f=80, t0=1.7), d_pose3=dict(p=(-3.0, -7.6, 1.7), c=(.0, -.35, .48), f=92, t0=3.1), d_pose4=dict(p=(2.0, -8.0, 2.6), c=(.0, -.45, .40), f=84, t0=4.0), d_nage2=dict(p=(5.8, -6.8, 1.3), c=(.15, -.45, .08), f=72, t0=.7), d_canards2=dict(p=(-.6, -9.2, 1.3), c=(.22, -.1, .26), f=84, t0=1.1),
 d_fuite2=dict(p=(3.6, -6.8, .1), c=(.05, -1.7, -1.15), f=78, t0=1.3), d_fuite3=dict(p=(.3, -6.0, -1.0), c=(.0, -1.7, -1.35), f=96, t0=2.6), d_gros2=dict(p=(4.6, -4.8, 1.25), c=(.05, -.50, 1.08), f=116, t0=.9), d_gros3=dict(p=(-2.4, -6.6, 1.15), c=(.0, -.50, 1.05), f=128, t0=2.0), d_ronge2=dict(p=(7.0, -5.6, 1.1), c=(0, -.25, .78), f=74, t0=.4),
 d_final2=dict(p=(-3.4, -8.2, 1.0), c=(-.25, 0, .80), f=78, t0=.6), d_plonge2=dict(p=(5.8, -6.4, 1.7), c=(.05, -.25, .08), f=68, t0=.45), d_chambre2=dict(p=(1.7, -2.5, .95), c=(-.10, 0, .74), f=33, t0=1.4), d_sat2=dict(p=(190, -170, 880), c=(60, 40, 0), f=62), d_hutte2=dict(p=(5.5, -16, 3.4), c=(.2, 0, 1.2), f=46, t0=4.2))
AU = AUTRES.get(VUE, {}); T0 = AU.get('t0', 0.)
if PRISE: PLANS[PLAN] = dict(PLANS[PLAN], **{k: v for k, v in AU.items() if k in 'pcf'})
PC = PLANS[PLAN]; SC = PC['sc']; ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9); LEG = 'LEGER' in os.environ; SOIR = PLAN == 'd_final'
C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); LC = float(np.linalg.norm((C0 - P0)[:2])); ZE = dict(rive=-.35, barrage=-.16, sous=6., chambre=-9, aerien=0., satellite=0.).get(SC, 0.)
br2 = lambda x, y, e, g: bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), e, g).reshape(np.shape(x))
def maille_v(nom, V, F, c, mats, im=None):   # maillage rapide avec couleur par sommet ; F : liste de tableaux de faces
    m = bpy.data.meshes.new(nom); F = [np.asarray(f) for f in F]; li = np.concatenate([f.ravel() for f in F]); nb = np.concatenate([np.full(len(f), f.shape[1]) for f in F]); m.vertices.add(len(V)); m.vertices.foreach_set('co', np.asarray(V, np.float32).ravel()); m.loops.add(len(li)); m.loops.foreach_set('vertex_index', li.astype(np.int32)); m.polygons.add(len(nb)); m.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(nb)[:-1]].astype(np.int32)); m.polygons.foreach_set('use_smooth', np.ones(len(nb), bool)); [m.materials.append(x) for x in mats]
    if im is not None: m.polygons.foreach_set('material_index', np.asarray(im, np.int32))
    m.update(); a = m.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(len(V))].ravel().astype(np.float32)); return m
def donnees(m):
    n = len(m.vertices); V = np.empty(n * 3, np.float32); m.vertices.foreach_get('co', V); c = np.empty(n * 4, np.float32); m.color_attributes['teinte'].data.foreach_get('color', c); f = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', f); return V.reshape(-1, 3), f.reshape(-1, 4), c.reshape(-1, 4)[:, :3]
def base_y(d, tour):   # repère dont l'axe Y suit d
    d = np.asarray(d, float) / np.linalg.norm(d); a = np.cross(d, V3(0, 0, 1) if abs(d[2]) < .95 else V3(1, 0, 0)); a /= np.linalg.norm(a); b = np.cross(a, d); c, s = math.cos(tour), math.sin(tour); return np.stack([a * c + b * s, d, b * c - a * s], 1)
# ---------------------------------------------------------------- matières et végétation
M_SO = realiste(matiere_attr('humus', .95), 3, 16, 26, .4, 1.); brume(M_SO); M_BO = realiste(matiere_attr('bois', .75), 3, 22, 60, .30, .40); M_EC = mat_nu(m_mele('ecorce', (.060, .046, .034), (.17, .135, .105)), .95); grain(M_EC, 7, .9); brume(M_EC); M_EC2 = realiste(matiere_attr('tremble', .8), 2.5, 14, 30, .3, .9); brume(M_EC2); M_BT = matiere_attr('baton', .72, Specular_IOR_Level=.3); grain(M_BT, 150, .35); brume(M_BT)
M_VG = m_vegetal('vg', .45, .4); TA = [(.075, .150, .030), (.120, .205, .045), (.20, .24, .055)]; TS = [(.022, .060, .030), (.035, .085, .040), (.050, .100, .045)]; RA = [rameau(M_VG, rq, TA, 15, 1., (.13, .060), (.14, .12, .09), .15, 1.05) for _ in range(4)]; RS = [rameau(M_VG, rq, TS, 34 if SC in ('aerien', 'satellite') else 56, 1., (.115, .0095), (.09, .06, .04), .30, .75) for _ in range(4)]
def arbre_m(genre, g):   # arbre entier fondu dans un seul maillage (hauteur 1), réutilisé partout
    r = np.random.default_rng(g); V, F, C, IM = [], [], [], []; k = 0
    def ajoute(v, f, c, i): nonlocal k; V.append(v); F.append(np.asarray(f) + k); C.append(c); IM.append(np.full(len(f), i)); k += len(v)
    H = 10.; cx = .15 * r.normal()
    if genre == 'sapin':
        t = tuyau([(0, 0, -.6), (cx * .5, 0, H * .5), (cx, 0, H)], ([0, 1], [.19, .02]), 24, 9); ajoute(t, f_tuyau(24, 9), T1((.11, .085, .065), len(t)) * (1 + .4 * bruit(t, 3, 1))[:, None], 0); ne = 24; D_ = [donnees(m) for m in RS]
        for i in range(ne):
            f = i / (ne - 1); h = H * (.08 + .90 * f); R = 1.9 * (1 - f) ** .85 + .13
            for j in range(max(4, int(10 * (1 - .5 * f)))): a = 6.283 * r.random(); v, q, c = D_[r.integers(4)]; M = base_y((math.cos(a), math.sin(a), .12 - .34 * (1 - f)), .5 * r.normal()); l = R * (.75 + .45 * r.random()); ajoute(v @ M.T * l + V3(cx * f, 0, h + .12 * r.normal()), q, c * (.75 + .5 * r.random()), 1)
    else:   # tremble : fût clair, couronne légère
        t = tuyau([(0, 0, -.6), (cx, .1, H * .5), (cx * .4, 0, H * .96)], ([0, 1], [.17, .03]), 40, 12); c = mx(T1((.36, .37, .28), len(t)), T1((.52, .51, .42), len(t)), .5 + .5 * bruit(t, 3, 2)); c = mx(c, T1((.06, .05, .04), len(t)), .85 * lisse(.42, .62, bruit(t * A3(1, 1, 2.4), 2.6, 8))); ajoute(t, f_tuyau(40, 12), c, 0); D_ = [donnees(m) for m in RA]
        for i in range(17):
            f = .42 + .55 * (i + r.random()) / 17; a = 2.4 * i + .5 * r.normal(); R = 1.75 * (1.12 - f) ** .6 * (.8 + .4 * r.random()); o = V3(cx, 0, H * f); e = o + V3(math.cos(a) * R, math.sin(a) * R, .55 * R); ajoute(tuyau([tuple(o), tuple((o + e) / 2 + V3(0, 0, -.1)), tuple(e)], ([0, 1], [.05, .012]), 8, 5), f_tuyau(8, 5), T1((.30, .29, .22), 40), 0)
            for _ in range(15): p = o + (e - o) * (.35 + .75 * r.random()) + r.normal(size=3) * .24; v, q, c = D_[r.integers(4)]; M = base_y((e - o) / R + r.normal(size=3) * .6 + V3(0, 0, .2), r.normal()); ajoute(v @ M.T * (.55 + .4 * r.random()), q, c * (.8 + .4 * r.random()), 1); V[-1] += p
    return maille_v(genre, np.concatenate(V) / H, [np.concatenate(F)], np.concatenate(C), [M_EC2, M_VG], np.concatenate(IM))
def foret(n, sites, H=(12, 26), part=.68):   # sites : fonction -> (x, y)
    A_, B_ = [arbre_m('sapin', g) for g in (range(3) if not LEG else range(1))], [arbre_m('tremble', 20 + g) for g in (range(3) if not LEG else range(1))]; k = e = 0
    while k < n and e < 40 * n:
        e += 1; x, y = sites(); z = zs(x, y); q = (V3(x, y, 0) - P0) @ dc; w = abs((V3(x, y, 0) - P0) @ la)
        if z < ZE + .30 or (q < LC + 5 and w < q * 18 / PC['f'] + 3 and q > 0): continue
        s = rq.random() < part; h = (H[0] + (H[1] - H[0]) * rq.random()) * (1 if s else .80); inst((A_ if s else B_)[rq.integers(len(A_))], (x, y, z - .05), (.03 * rq.normal(), .03 * rq.normal(), 6.28 * rq.random()), (h * .92, h * .92, h)); k += 1
def baton_m(g, genre):   # bâton rongé par un castor : longueur 1 selon Y, bouts taillés en biseau, bois clair
    r = np.random.default_rng(g); n, m = 26, 9; r0 = .5; P = [(0, -.5, 0), (.035 * r.normal(), -.15, .03 * r.normal()), (.035 * r.normal(), .2, .03 * r.normal()), (0, .5, 0)]; u = np.repeat(np.linspace(0, 1, n), m)
    b = bezier(P, n); a = np.tile(np.linspace(0, 6.283, m, endpoint=False), n); b = np.repeat(b, m, 0); taille = np.clip(np.minimum(u / .035, (1 - u) / (.03 + .05 * r.random())), .10, 1); ra = (1 - .38 * u) * taille * (1 + .09 * np.sin(a * 2 + 9 * u + g) + .07 * np.sin(u * 40 + g)); V = np.c_[np.cos(a) * ra, 0 * a, np.sin(a) * ra]
    c0, c1 = dict(gris=((.115, .095, .072), (.30, .26, .20)), brun=((.075, .055, .040), (.19, .14, .10)), pele=((.36, .26, .15), (.60, .47, .30)), mouille=((.040, .030, .022), (.10, .075, .052)))[genre]; W = np.c_[np.cos(a) * .3, u * 5, np.sin(a) * .3]; c = mil(W, A3(*c0), A3(*c1), .5 + .6 * bruit(W * A3(1, .5, 1), 3.2, g) + .35 * bruit(W * A3(3, 1, 3), 8, g));  c = mx(c, T1((.62, .48, .30), len(a)), lisse(.85, .55, taille)); return b, V, np.array(f_tuyau(n, m)), c
BATS = {k: [baton_m(i + 40 * j, k) for i in range(5)] for j, k in enumerate(('gris', 'brun', 'pele', 'mouille'))}
def baton(L, r, genre, g=None): b, V, f, c = BATS[genre][(g if g is not None else rq.integers(5)) % 5]; X = b * A3(L, L, L) + V * r; X = np.r_[X]; return X, f, c
class Tas:   # beaucoup de bâtons dans un seul maillage
    def __init__(s): s.V, s.F, s.C, s.k = [], [], [], 0
    def met(s, p, d, L, r, genre): X, f, c = baton(L, r, genre); s.V.append(X @ base_y(d, 6.28 * rq.random()).T + p); s.F.append(f + s.k); s.C.append(c * (.75 + .5 * rq.random())); s.k += len(X)
    def fin(s, nom='batons', parent=None):
        if not s.V: return
        o = bpy.data.objects.new(nom, maille_v(nom, np.concatenate(s.V), [np.concatenate(s.F)], np.concatenate(s.C), [M_BT])); col.objects.link(o); o.parent = parent; return o
genre_ = lambda pm=.12: ('gris', 'brun', 'pele', 'mouille')[rq.choice(4, p=[.42, .46 - pm / 2, .12 - pm / 2, pm])]
def hutte(x, y, R, H, n, z0=None):   # hutte : dôme de boue hérissé de branches
    z0 = ZE if z0 is None else z0; W, F = sphere_q(60, 90); W = W[:, [0, 1, 2]]; V = W * A3(R, R, H) * (1 + .10 * bruit(W, 2.6, 3) + .05 * bruit(W, 7, 1))[:, None]; V[:, :2] *= (1.10 - .30 * np.clip(W[:, 2], 0, 1))[:, None]; V[:, 2] = np.maximum(V[:, 2], -.5); peau('boue', V + V3(x, y, z0 - .05), F, mil(V, A3(.045, .033, .022), A3(.11, .082, .055), .5 + .5 * bruit(V, 2, 1)), None, M_SO); T_ = Tas()
    for i in range(n):
        a = 6.283 * rq.random(); e = math.asin(rq.random() ** .8 * .98); d = V3(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)); p = d * A3(R, R, H) * (1.0 + .06 * rq.random()) * A3(1.10 - .30 * d[2], 1.10 - .30 * d[2], 1); bas = -np.array([d[0] * math.sin(e), d[1] * math.sin(e), -math.cos(e)]); tr = np.cross(d, bas); w = 1.1 * rq.normal(); tg = bas * math.cos(w) + tr * math.sin(w) + d * .10 * rq.normal(); T_.met(p + V3(x, y, z0), tg, R * (.22 + .42 * rq.random()), .026 + .050 * rq.random() ** 2, genre_(.0 if e > .25 else .5 * .2))
    T_.fin()
def poly(p, q): return lambda: (p + (q - p) * rq.random())
# ---------------------------------------------------------------- terrains
CB_ = lambda x: .30 * np.sin(.30 * x + .6) + .12 * np.sin(.9 * x)   # le barrage ondule
if SC == 'rive':
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; b = br2(x, y, .3, 2); d1 = 2.6 if PLAN != 'd_arbre' else 5.5; return .05 * br2(x, y, 1.3, 5) - 1.3 * lisse(d1, d1 + 2.6, q + .8 * b) + 2.9 * lisse(25, 34, q + 2.5 * b)
elif SC == 'lac':
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); q = (x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]; b = br2(x, y, .3, 2); d1 = 48 if PLAN == 'd_hutte' else 26; return .05 * br2(x, y, 1.3, 5) - 1.6 + 3.4 * lisse(d1, d1 + 10, q + 2.5 * b)
elif SC == 'barrage':
    def relief(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); v = y - CB_(x); b = br2(x, y, .5, 2); d = np.where(v > 0, -1.7 * lisse(.35, 3.2, v), -2.35 * lisse(.30, 3.1, -v)); lac = 2.8 * lisse(26, 36, np.hypot(x * .8, y - 2) + 2 * b) * (v > 0); riv = lisse(5.5, 10, np.abs(x + 1.2 * np.sin(.35 * y)) + .8 * b) * lisse(2., 5., -v) * 1.9; k = lisse(13, 19, np.abs(x) + b); d = d + lac + riv + .02 * np.clip(-v - 6, 0, 60); return d * (1 - k) + k * (.7 + .3 * b) + (.055 * br2(x, y, 1.9, 5) + .030 * br2(x, y, 5.1, 3)) * (1 - .5 * k)
elif SC == 'aerien':
    RL = lambda a: 25 + 4.5 * np.sin(2 * a + .6) + 3 * np.sin(3 * a + 2) + 1.4 * np.sin(7 * a)
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); a = np.arctan2(y - 2, x * .8); r = np.hypot(x * .8, y - 2); b = br2(x, y, .12, 2); riv = np.exp(-((x + 6 * np.sin(.06 * y)) / 3.4) ** 2) * lisse(-20, -26, y); yb = -23.5 - .012 * x * x + .5 * np.sin(.5 * x); d2 = np.maximum(np.abs(x) - 12.5, np.maximum(yb - y, y - 2)); h = -1.6 + 2.6 * lisse(-1.5, 2.5, np.minimum(r - RL(a), d2 + (y < yb + 1.) * 0) + .8 * b * lisse(.5, 4, y - yb)); aval = (y < yb) * lisse(16, 12, np.abs(x)); h = h * (1 - aval) + aval * (.35 - 2.6 * lisse(0, 3.0, yb - y)); return np.minimum(h, 1.2 - 4.6 * riv) + .10 * br2(x, y, .8, 5) + 8 * lisse(60, 170, r) * (.6 + .5 * br2(x, y, .02, 1)) + .4 * b
elif SC == 'satellite':
    CS_ = lambda x: 38 * np.sin(.0125 * x + .4) + 16 * np.sin(.031 * x + 1) + 5 * np.sin(.083 * x)
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); v = y - CS_(x); b = br2(x, y, .018, 2) + .6 * br2(x, y, .05, 4) + .3 * br2(x, y, .13, 7); lac = lisse(60, 210, v + 70 * b) + lisse(210, 300, np.abs(x) + 50 * b); return np.where(v > 0, -1.5 + 3.4 * np.clip(lac, 0, 1.2) + 1.3 * lisse(.25, .8, b) * lisse(20, 60, v), .5 + 1.1 * b - 2.6 * np.exp(-((x - 40 + 40 * np.sin(.02 * y)) / 7) ** 2))
elif SC == 'sous':
    def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); return .16 * br2(x, y, .5, 2) + .05 * br2(x, y, 1.9, 5) + 1.2 * lisse(-3.5, -9, y) + .8 * lisse(9, 22, np.hypot(x, y))
else: relief = lambda x, y: .04 * br2(np.asarray(x, float), np.asarray(y, float), 1.6, 5) - 1.6 * lisse(.95, 1.35, (np.asarray(x, float) * .24 - np.asarray(y, float) * .97) + .15 * br2(np.asarray(x, float), np.asarray(y, float), 1.1, 2)) * 0
zs = lambda x, y: float(relief(x, y)); TS_ = ((.040, .028, .016), (.105, .075, .042)); EXT, NS_, PU = dict(satellite=(620, 620, 1.), aerien=(230, 420, 1.35)).get(SC, (85, 420 if SC == 'barrage' else 260, 1.9))
def t_sol(V):
    c = mil(V, A3(*TS_[0]), A3(*TS_[1]), .5 + .5 * bruit(V, 2 if SC != 'satellite' else .03, 1))
    if SC in ('aerien', 'satellite'): h = V[:, 2]; c = mx(c, mil(V, A3(.055, .085, .026), A3(.12, .14, .050), .5 + .6 * bruit(V, .5 if SC == 'aerien' else .06, 3)), lisse(.02, .35, h))
    if SC == 'satellite': v = V[:, 1] - CS_(V[:, 0]); c = mx(c, mil(V, A3(.20, .19, .09), A3(.10, .13, .045), .5 + .7 * bruit(V, .045, 5)), (v < 0) * .8); c = mx(c, T1((.42, .35, .25), len(V)), 0 * np.exp(-(v / 1.3) ** 2))
    if SC == 'barrage': c = mx(c, T1((.030, .022, .015), len(V)), .7 * lisse(ZE + .16, ZE - .05, V[:, 2]) * (V[:, 1] > CB_(V[:, 0])) + .7 * lisse(-1.6, -2.05, V[:, 2]))
    if SC in ('rive', 'lac'): c = mx(c, mil(V, A3(.055, .080, .022), A3(.12, .14, .045), .5 + .5 * bruit(V, .6, 4)), lisse(ZE + .05, ZE + .35, V[:, 2]) * lisse(12, 18, (V[:, :2] - C0[:2]) @ dc[:2]))
    if SC == 'barrage': c = mx(c, mil(V, A3(.055, .080, .022), A3(.12, .14, .045), .5 + .5 * bruit(V, .6, 4)), lisse(.12, .5, V[:, 2]))
    if SC == 'sous': c = mil(V, A3(.060, .058, .036), A3(.135, .125, .080), .5 + .5 * bruit(V, 1.4, 1))
    return c
SOL_ = sol(relief, EXT, NS_, t_sol, M_SO, 6. if SC not in ('satellite', 'chambre', 'sous') else 0., PU) if SC != 'chambre' else None
# ---------------------------------------------------------------- eau
M_EA = matiere('eau', (.020, .030, .021) if not SOIR else (.030, .030, .024), .03, IOR=1.33, Specular_IOR_Level=.62); grain(M_EA, 2.4, .08); SC in ('aerien', 'satellite') or brume(M_EA)
class Eau:   # surface du lac : rides, vagues lentes et perturbations ajoutées par les acteurs
    def __init__(s, z, n=330, ext=80, p=2.1, garde=None, y0=0., x0=0.):
        g = np.linspace(-1, 1, n); g = np.sign(g) * np.abs(g) ** p * ext; s.X, s.Y = np.meshgrid(g + x0, g + y0, indexing='ij'); W_ = np.c_[s.X.ravel(), s.Y.ravel(), 0 * s.X.ravel()]; s.Z = z + (.010 * bruit(W_ * A3(1, 1.7, 1), .9, 1) + .005 * bruit(W_, 2.8, 4)).reshape(s.X.shape); I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
        if garde is not None: ok = garde(s.X, s.Y).ravel(); F = F[ok[F].all(1)]
        s.o = maille_np('eau', np.c_[W_[:, :2], s.Z.ravel()], F, M_EA)
    def pose(s, t, h=0., a=1.): X, Y = s.X, s.Y; r = np.exp(-(np.hypot(X, Y) / 26) ** 2); Z = s.Z + a * r * (.0040 * np.sin(2.2 * X + 1.4 * Y + 1.7 * t) + .0028 * np.sin(-3.1 * X + 2.3 * Y + 2.3 * t) + .0018 * np.sin(5.3 * X + 4.1 * Y - 3.1 * t)) + h; bouge(s.o, np.c_[X.ravel(), Y.ravel(), Z.ravel()])
    def sillage(s, x, y, cap, k=1.): c, s_ = math.cos(cap), math.sin(cap); X, Y = (s.X - x) * c + (s.Y - y) * s_, -(s.X - x) * s_ + (s.Y - y) * c; der = np.clip(Y + .95, 0, 30); d = np.abs(X) - (.22 + .32 * der ** .9); return k * (.024 * np.sin(9 * d + 1) * np.exp(-(d / (.28 + .10 * der)) ** 2) * lisse(0, .4, der) * np.exp(-der / 8) + .010 * np.exp(-((Y + 1.42) / .14) ** 2 - (X / .30) ** 2))
    def ronds(s, x, y, t0, t, k=1., v=.85): u = t - t0; r = np.hypot(s.X - x, s.Y - y); return 0. if u <= 0 else k * lisse(.0, .35, r) * .028 * np.sin(11 * (r - v * u)) * np.exp(-((r - v * u) / (.22 + .22 * u)) ** 2) * math.exp(-.55 * u)
class Repere:   # force la zone recalculée à couvrir (u0, u1, v0, v1) de l'image, -1..1
    def __init__(s, u0=-1.02, u1=1.02, v0=-1.02, v1=1.02): w = 18 / PC['f'] * 5; s.o = maille('repere', np.array([tuple(bpy.context.scene.camera.matrix_world @ Vector((u * w, v * w * 9 / 16, -5))) for u in (u0, u1) for v in (v0, v1)]), [(0, 1, 3, 2)], M_SO); s.o.visible_camera = s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = s.o.visible_transmission = False
EA = None
if SC in ('rive', 'lac'): EA = Eau(ZE, n=460 if SC == 'lac' else 200, y0=0. if SC == 'lac' else 1.)
if SC == 'aerien': EA = Eau(0., n=560, ext=36, p=1., garde=lambda x, y: (y > -23.5 - .012 * x * x + .5 * np.sin(.5 * x)) | (np.abs(x) > 17)); Eau(-1.15, n=60, ext=26, p=1., y0=-49.6)
if SC == 'satellite': M_EA.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.012, .022, .022, 1); EA = Eau(0., n=60, ext=620, p=1.)
if SC == 'barrage': EA = Eau(ZE, n=330, garde=lambda x, y: y > CB_(x) - .02); MARE_ = Eau(-2.05, n=420, ext=30, p=1.9, garde=lambda x, y: y < CB_(x) - .9, y0=-3.3, x0=.1)
# ---------------------------------------------------------------- décors
def tremble(x, y, H, R, coupe=None, bout=None, inc=0., mat=None):   # tronc de peuplier faux-tremble, entaille en sablier
    n, m = 420 if coupe else 110, 72 if coupe else 26; z = np.r_[np.linspace(-.3, 2.2, 300), np.linspace(2.22, H, n - 300)] if coupe else np.linspace(-.3, H, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); Z, A_ = np.meshgrid(z, a, indexing='ij'); W = np.c_[(np.cos(A_) * R).ravel(), (np.sin(A_) * R).ravel(), Z.ravel()]; r = R * (1 - .55 * Z / H) * (1 + .5 * np.exp(-np.clip(Z, 0, 9) / .16)) + (.010 * bruit(W * A3(1, 1, .35), 9, 1)).reshape(Z.shape); c = mx(T1((.36, .36, .26), W.shape[0]), T1((.52, .50, .40), W.shape[0]), .5 + .5 * bruit(W, 3, 2)); c = mx(c, T1((.050, .045, .038), W.shape[0]), .85 * lisse(.42, .62, bruit(W * A3(1, 1, 3.2), 3.4, 8))); c = mx(c, T1((.09, .075, .055), W.shape[0]), .7 * lisse(.5, .0, W[:, 2]))
    if coupe:
        face = .5 + .5 * np.cos(A_ - np.pi / 2); e = np.exp(-np.abs((Z - coupe) / .235) ** 1.7) * (.42 + .58 * face); r0 = r.copy(); cr = .017 * np.abs(np.sin(Z * 46 + 3 * np.cos(A_ * 5) + 2 * bruit(W, 4, 3).reshape(Z.shape))) ; r = np.where(e > .10, np.minimum(r, R * (1.08 - .92 * e) + cr), r); k = lisse(.004, .016, (r0 - r).ravel()); bo = mx(T1((.62, .45, .25), len(W)), T1((.76, .60, .38), len(W)), .5 + .5 * bruit(W, 6, 4)) * (1 - 14 * np.clip(.010 - cr.ravel(), 0, .02))[:, None]; c = mx(c, bo, k)
    if bout: r = np.where(Z > bout, r * np.clip(1 - (Z - bout) / .28, .02, 1) ** .7, r); c = mx(c, T1((.60, .45, .27), len(W)), lisse(bout - .01, bout + .02, W[:, 2]))
    V = np.c_[(x + r * np.cos(A_) + inc * Z).ravel(), (y + r * np.sin(A_)).ravel(), (Z + zs(x, y)).ravel()]; return V, anneaux(n, m), c, (n, m)
def pose_tremble(*a, **k): V, F, c, _ = tremble(*a, **k); return peau('tremble', V, F, c, None, M_BO if k.get('coupe') or k.get('bout') else M_EC2)
def cote(q0, q1, larg): return lambda: tuple((C0 + dc * (q0 + (q1 - q0) * rq.random() ** 1.3) + la * (rq.random() - .5) * larg)[:2])
def berge_herbes(n, ok, L=(.14, .34), teintes=((.070, .120, .028), (.11, .16, .04), (.23, .19, .09)), et=3.2, ray=.0065):
    x, y = rq.normal(size=n) * et, rq.normal(size=n) * et + .3; g = ok(x, y) & (relief(x, y) > ZE + .06); x, y = x[g], y[g]; herbes(x, y, relief(x, y), L[0] + L[1] * rq.random(len(x)), list(teintes), M_VG, rq, ray, .7)
def joncs(n, q0, q1, larg, z, L=(.7, .8), ray=.011):
    q = q0 + (q1 - q0) * rq.random(n); w = (rq.random(n) - .5) * larg; g = bruit(np.c_[w, q, 0 * w], .5, 7) > .05; P = C0[None] + dc[None] * q[:, None] + la[None] * w[:, None]; P = P[g]; herbes(P[:, 0], P[:, 1], np.full(len(P), z), L[0] + L[1] * rq.random(len(P)), [(.09, .15, .035), (.17, .20, .06), (.30, .25, .12)], M_VG, rq, ray, .25, 'joncs')
def rive_loin(q0, q1, larg, n=9000):
    n = n // (8 if LEG else 1); q = q0 + (q1 - q0) * rq.random(n); w = (rq.random(n) - .5) * larg; P = C0[None] + dc[None] * q[:, None] + la[None] * w[:, None]; z = relief(P[:, 0], P[:, 1]); g = z > ZE - .05; herbes(P[g, 0], P[g, 1], z[g], .5 + .7 * rq.random(g.sum()), [(.075, .125, .030), (.13, .17, .045), (.24, .21, .09)], M_VG, rq, .022, .35, 'rive_loin')
def morceaux(n, x0, y0, r0, r1, vide_=lambda x, y: False):   # copeaux de bois frais
    M_CP = mat_nu(m_mele('copeau', (.50, .35, .19), (.70, .54, .34)), .8)
    for i in range(n):
        a = 6.283 * rq.random(); d = r0 + (r1 - r0) * rq.random() ** 1.5; x, y = x0 + d * math.cos(a), y0 + d * math.sin(a)
        if not vide_(x, y): bosse('copeau', (.055 + .03 * rq.random(), .022 + .012 * rq.random(), .006), M_CP, None, (x, y, zs(x, y) + .012 + .02 * rq.random()), (.5 * rq.normal(), .4 * rq.normal(), 6.28 * rq.random()))
    return M_CP
if SC == 'rive':
    rive_loin(25, 44, 60); foret(16 if LEG else 90, cote(27, 58, 62)); p = C0 + dc * 19 + la * (-6.5 if PLAN != 'd_arbre' else 7); hutte(p[0], p[1], 3.9, 2.5, 1200 if not LEG else 60); TR = PC.get('tronc', 0); loin = lambda x, y: (np.hypot(x, y) > .95) & ((np.hypot(x, y + 1.1) > .6) | (TR == 0)) & (bruit(np.c_[x, y, 0 * x], .7, 4) > -.15)
    if PLAN == 'd_traine': ok = lambda x, y: (np.abs(x - .1) > .75 + .3 * bruit(np.c_[x, y, 0 * x], 1.1, 2)) & (bruit(np.c_[x, y, 0 * x], .7, 4) > -.25)
    elif PLAN == 'd_queue': ok = lambda x, y: (np.hypot(x, y - .7) > 1.25) & (np.abs(x - .1 * y) + .25 * y < 9) & (bruit(np.c_[x, y, 0 * x], .7, 4) > -.05) & ((y < 1.6) | (np.abs(x - .4 * y) > 1.2))
    else: ok = loin
    berge_herbes(5200 if not LEG else 700, ok, et=3.2 if PLAN != 'd_arbre' else 6.5, L=(.14, .34) if PLAN != 'd_arbre' else (.2, .55)); joncs(900, 4, 5.2, 11, ZE - .15) if PLAN != 'd_arbre' else joncs(900, 6.5, 8, 24, ZE - .15)
    if TR == 1: pose_tremble(0, -1.07, 15, .27, coupe=1.03)
    if PLAN not in ('d_queue', 'd_arbre') and VUE not in ('d_traine2', 'd_ronge2'): pose_tremble(1.7, -3.1, .62, .17, bout=.42)
    if PLAN == 'd_arbre': [pose_tremble(x, y, .75, .16, bout=.45) for x, y in ((-2.4, 3.0), (1.6, 2.6), (2.0, -4.5))]
    CP = morceaux(170, 0, -1.1, .30, .85, lambda x, y: math.hypot(x, y - .1) < .55 and TR == 1) if TR else morceaux(70, .1, -.75, .1, .6) if PLAN == 'd_dents' else None; M_FM = m_vegetal('fm', .7, .12); FM_ = [feuille_morte(rq, [(.30, .20, .06), (.20, .12, .05), (.34, .26, .08)][i % 3], M_FM) for i in range(6)]
    for i in range(160 if PLAN != 'd_arbre' else 300): x, y = rq.normal() * (2.4 if PLAN != 'd_arbre' else 5), rq.normal() * (2.4 if PLAN != 'd_arbre' else 5); (math.hypot(x, y) > .8 and abs(x) + 9 * (PLAN != 'd_traine') > .7) and inst(FM_[rq.integers(6)], (x, y, zs(x, y) + .02), (.15 * rq.normal(), .15 * rq.normal(), 6.28 * rq.random()), .10 + .07 * rq.random())
    for i in range(9): w = (-1) ** i * (1.0 + 2.6 * rq.random()); p = C0 + dc * (2.4 + .8 * rq.random()) + la * w; k = .10 + .16 * rq.random(); rocher(p[0], p[1], zs(p[0], p[1]) + k * .3, k, M_EC, i)
    if PLAN == 'd_queue': [rocher(x, y, zs(x, y) + .04, k, M_EC, i) for i, (x, y, k) in enumerate(((-1.5, 1.2, .16), (-1.2, 2.2, .07), (1.35, .3, .11)))]
if SC == 'lac':
    rive_loin(*((46, 74, 120) if PLAN == 'd_hutte' else (24, 46, 70))); foret(16 if LEG else (170 if PLAN == 'd_hutte' else 110), cote(*((60, 100, 130) if PLAN == 'd_hutte' else (37, 72, 78)))); p = C0 + (dc * 19 + la * -.6 if PLAN == 'd_hutte' else dc * 20 + la * (-6.2 if PLAN != 'd_plonge' else 6.0)); hutte(p[0], p[1], 4.6, 2.9, 1700 if not LEG else 80); PH_ = p
    if PLAN == 'd_hutte': PH_ = V3(p[0], p[1], 0)
    joncs(1500, *((47, 54, 90) if PLAN == 'd_hutte' else (24, 29, 46)), ZE - .15, (.9, 1.0), .02)
    if PLAN in ('d_canards', 'd_grenouille'): joncs(260, 2.2, 4.4, 9, ZE - .15, (.7, .9), .013)
if SC == 'barrage':
    foret(20 if LEG else 170, lambda: ((rq.random() - .5) * 110, -30 + 105 * rq.random()), (13, 27)); hutte(-9 if PLAN != 'd_final' else 7.5, 19, 4.6, 2.9, 1300 if not LEG else 60); T_ = Tas(); n = 260 if LEG else 2600
    def normale(x, y): e = .06; return V3(-(zs(x + e, y) - zs(x - e, y)) / (2 * e), -(zs(x, y + e) - zs(x, y - e)) / (2 * e), 1.)
    for i in range(n):
        x = 15 * (2 * rq.random() - 1); x = x * abs(x / 15) ** .35; u = rq.random(); v = -3.1 * u ** .85 + .25 if rq.random() < .86 else .2 + .7 * rq.random(); y = v + float(CB_(x)); N_ = normale(x, y); N_ /= np.linalg.norm(N_); L = .5 + 1.5 * rq.random() ** 1.5; r = .018 + .050 * rq.random() ** 1.7; gen = genre_(.10)
        w = .55 * rq.normal() if rq.random() < .62 else 1.45 + .35 * rq.normal(); pe = np.cross(V3(1, 0, 0), N_); pe /= np.linalg.norm(pe); d = pe * math.cos(w) + V3(1, 0, 0) * math.sin(w); d = d - N_ * (d @ N_) + N_ * (.02 + .16 * abs(rq.normal())); haut = r * (.4 + 1.6 * rq.random()) + .05 * rq.random()
        if abs(v) < .55: d = d - N_ * (d @ N_) * .8; L *= .7; haut = r * .4
        if math.hypot(x, v + .15) < .62 or (PLAN == 'd_pose' and -1.5 < x < .75 and -1.55 < v < -.2): continue
        T_.met(V3(x, y, zs(x, y)) + N_ * haut, d, L, r, gen)
    T_.fin()
    for i in range(46): x = (rq.random() - .5) * 13; v = -2.2 - 1.6 * rq.random(); k = .10 + .22 * rq.random() ** 2; rocher(x, v + float(CB_(x)), zs(x, v + float(CB_(x))) + k * .3, k, M_EC, i)
    n = 5200; x = (rq.random(n) - .5) * 26; v = -2.9 * rq.random(n) ** 1.4 + .45; y = v + CB_(x); g = (bruit(np.c_[x, y, 0 * x], .9, 6) > .42) & (np.hypot(x, v) > 1.3) & (relief(x, y) > -1.95); x, y = x[g], y[g]; herbes(x, y, relief(x, y), .22 + .5 * rq.random(len(x)), [(.070, .125, .028), (.12, .17, .04), (.22, .20, .08)], M_VG, rq, .0075, .6)
    n = 7000; x = (rq.random(n) - .5) * 44; y = -3.5 - 22 * rq.random(n); g = relief(x, y) > -1.75; x, y = x[g], y[g]; herbes(x, y, relief(x, y), .3 + .7 * rq.random(len(x)), [(.070, .125, .028), (.12, .17, .04), (.22, .20, .08)], M_VG, rq, .010, .6, 'pre')
    joncs(1300, 22 + LC * 0, 32, 60, ZE - .15, (.9, 1.0), .02)
if SC == 'aerien':
    foret(60 if LEG else 1500, lambda: (lambda a, r: (r * math.cos(a) / .8, 2 + r * math.sin(a)))(6.283 * rq.random(), 27 + 130 * rq.random() ** 1.15), (7, 17), .72); hutte(1.5, 6, 4.6, 2.9, 1700); T_ = Tas()
    for i in range(3600):   # le barrage ferme le lac, au premier plan
        x = (rq.random() - .5) * 29; y = -23.7 - .012 * x * x + .5 * math.sin(.5 * x) + .75 * rq.normal(); T_.met(V3(x, y, .22 + .30 * math.exp(-((y + 23.5 + .012 * x * x) / .8) ** 2) + .1 * rq.random()), V3(.5 * rq.normal(), rq.normal(), .15 * rq.normal()), .8 + 1.4 * rq.random(), .03 + .05 * rq.random(), genre_(.05))
    for i in range(1700): x = (rq.random() - .5) * 27; y = -24.0 - 2.7 * rq.random() - .012 * x * x + .5 * math.sin(.5 * x); T_.met(V3(x, y, zs(x, y) + .12 + .15 * rq.random()), V3(.6 * rq.normal(), 1, .5 + .2 * rq.normal()), .8 + 1.4 * rq.random(), .03 + .05 * rq.random(), genre_(.10))
    T_.fin(); n = 14000; a = 6.283 * rq.random(n); r = RL(a) + rq.normal(size=n) * 1.3; x, y = r * np.cos(a) / .8, 2 + r * np.sin(a); z = relief(x, y); g = (z > -.35) & (z < .9); herbes(x[g], y[g], z[g], .8 + .9 * rq.random(g.sum()), [(.09, .15, .035), (.17, .20, .06), (.28, .25, .10)], M_VG, rq, .035, .3, 'rives')
    n = 60000; x = (rq.random(n) - .5) * 100; y = -48 + 90 * rq.random(n); z = relief(x, y); g = (z > .3) & (bruit(np.c_[x, y, 0 * x], .35, 6) > -.15); herbes(x[g], y[g], z[g], .35 + .7 * rq.random(g.sum()), [(.070, .115, .028), (.12, .16, .04), (.20, .20, .08)], M_VG, rq, .030, .4, 'pres')
    for i in range(34): a = 6.283 * rq.random(); r = float(RL(a)) - 1.5 - 6 * rq.random(); x, y = r * math.cos(a) / .8, 2 + r * math.sin(a); H = 4 + 6 * rq.random(); tronc_([(x, y, -1.5), (x + .2 * rq.normal(), y, H * .5), (x + .5 * rq.normal(), y, H)], .16, .04, M_GR if 'M_GR' in globals() else (M_GR := mat_nu(m_mele('bois_gris', (.25, .22, .18), (.46, .42, .35)), .85)), 14, 7, .1)
if SC == 'satellite':
    A_ = [arbre_m('sapin', g) for g in range(2)]; B_ = arbre_m('tremble', 21); n = 400 if LEG else 30000; k = 0
    X_, Y_ = (rq.random(n * 5) - .5) * 900, (rq.random(n * 5) - .5) * 640; Z_ = relief(X_, Y_); de = bruit(np.c_[X_, Y_, 0 * X_], .035, 9); ok = np.where((Z_ > .55) & (de > -.25) & (np.abs(Y_ - CS_(X_)) > 4))[0][:n]
    for i in ok: h = 3 + 4.4 * rq.random(); inst(A_[rq.integers(2)] if rq.random() < .72 else B_, (X_[i], Y_[i], Z_[i]), (0, 0, 6.28 * rq.random()), (h * 1.25, h * 1.25, h))
    xs = np.linspace(-330, 330, 1600); u = np.linspace(-1, 1, 9); ya = CS_(xs) - .2; tx = np.gradient(ya, xs); nn = np.hypot(1, tx); X = xs[:, None] - (tx / nn)[:, None] * u * 1.7; Y = ya[:, None] + (1 / nn)[:, None] * u * 1.7; Z = .75 * (1 - np.abs(u) ** 2.2)[None] + .12 * br2(X, Y, .6, 3) - .15; V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; peau('digue', V, np.array([(i * 9 + j, (i + 1) * 9 + j, (i + 1) * 9 + j + 1, i * 9 + j + 1) for i in range(1599) for j in range(8)]), mil(V, A3(.10, .075, .050), A3(.30, .24, .17), .5 + .6 * bruit(V, 1.1, 2)), None, M_SO); T_ = Tas()
    for i in range(200 if LEG else 19000): x = 650 * (rq.random() - .5); v = 1.5 * rq.normal() * .75 - .3; p = V3(x, float(CS_(x)) + v, .72 * max(.1, 1 - (v / 2) ** 2) + .15 * rq.random()); w = 1.1 * rq.normal(); T_.met(p, V3(math.sin(w), math.cos(w), .1 * rq.normal()), 1.0 + 1.8 * rq.random(), .07 + .07 * rq.random(), ('gris', 'pele', 'brun')[rq.choice(3, p=[.5, .25, .25])])
    T_.fin(); n = 900000 if not LEG else 2000; x, y = (rq.random(n) - .5) * 720, (rq.random(n) - .5) * 440; z = relief(x, y); g = (z > .12) & (np.abs(y - CS_(x)) > 2.6); herbes(x[g], y[g], z[g], .8 + 1.4 * rq.random(g.sum()), [(.085, .115, .032), (.15, .16, .055), (.22, .20, .09), (.06, .095, .028)], M_VG, rq, .075, .9, 'pres')
    for x, y in ((-120, 45), (60, 52), (170, 30)): hutte(x, y, 3.4, 2.4, 160)
if SC == 'sous':
    hutte(.3, -9.0, 4.75, 6.4, 0, z0=0.); T_ = Tas(); O_E = V3(.25, -4.62, 1.55)   # paroi noyée de la hutte et son entrée
    for i in range(300 if LEG else 1900):
        a = -math.pi / 2 + math.pi + (rq.random() - .5) * 3.0; h = 6.2 * rq.random(); R = 5.25 * math.sqrt(max(.05, 1 - (h / 6.6) ** 2)); p = V3(.3 + R * math.cos(a), -9.0 + R * math.sin(a), h); d = p - O_E; d[1] = 0; q = np.linalg.norm(d)
        if q < .86: continue
        rad = d / q; tour = np.cross(rad, V3(0, 1, 0)); w = rq.normal() * .35; dd = (tour * math.cos(w) + rad * math.sin(w)) if q < 1.6 else V3(rq.normal() * .8, .4 * rq.normal(), .7 + .3 * rq.normal()); T_.met(p + V3(0, .10 * rq.random(), 0), dd + V3(0, .12 * rq.normal(), 0), .7 + 1.5 * rq.random(), .03 + .05 * rq.random(), ('mouille', 'brun', 'gris', 'pele')[rq.choice(4, p=[.42, .30, .20, .08])])
    for i in range(130): x, y = (rq.random() - .5) * 13, -4 + 10 * rq.random(); T_.met(V3(x, y, zs(x, y) + .05), V3(rq.normal(), rq.normal(), .06 * rq.normal()), .6 + 1.4 * rq.random(), .02 + .04 * rq.random(), ('mouille', 'brun', 'gris', 'pele')[rq.choice(4, p=[.5, .3, .1, .1])])
    T_.fin(); M_NO = matiere('trou', (.004, .005, .004), 1.); W, F = sphere_q(40, 60); maille('tunnel', W * A3(1.0, .42, .94) + V3(O_E[0], -4.28, O_E[2]), F[:, ::-1], M_NO); M_AQ = m_vegetal('aq', .5, .3); PA_ = [ceratophylle(M_AQ, rq, [(.045, .10, .030), (.07, .14, .04)]) for _ in range(3)]
    for i in range(150 if not LEG else 20):
        x, y = (rq.random() - .5) * 20, -5 + 17 * rq.random()
        if abs(x) < 1.7 or math.hypot(x - P0[0], y - P0[1]) < 1.6 or (((V3(x, y, 0) - P0) @ dc) < LC + .8 and abs((V3(x, y, 0) - P0) @ la) < 2.2): continue
        pose_r(PA_[rq.integers(3)], (x, y, zs(x, y)), (.15 * rq.normal(), .15 * rq.normal(), 1), 1.0 + 1.5 * rq.random(), rq)
    for i in range(14): x, y = (rq.random() - .5) * 14, 6 * rq.random() - 2; k = .10 + .2 * rq.random(); abs(x) > 1.2 and rocher(x, y, zs(x, y) + k * .3, k, M_EC, i)
if SC == 'chambre':   # chambre de la hutte : voûte de boue et de branches, litière de copeaux, eau de l'entrée
    W, F = sphere_q(110, 170); R = 3.3; V = W * A3(R * 1.25, R * 1.10, 2.35) * (1 + .05 * bruit(W, 3, 1) + .03 * bruit(W, 9, 4))[:, None]; peau('voute', V + V3(.2, .1, .0), F[:, ::-1], mil(V, A3(.055, .038, .025), A3(.13, .092, .060), .5 + .5 * bruit(V, 3, 1)), None, M_SO); T_ = Tas()
    for i in range(520): d = rq.normal(size=3); d[2] = abs(d[2]) * .9 + .12; d /= np.linalg.norm(d); p = d * A3(R * 1.25, R * 1.10, 2.35) * .985 + V3(.2, .1, 0); tg = np.cross(d, rq.normal(size=3)); (np.linalg.norm(p - P0) > .9) and T_.met(p, tg / np.linalg.norm(tg), .5 + 1.3 * rq.random(), .022 + .05 * rq.random(), ('gris', 'brun', 'pele')[rq.integers(3)])
    T_.fin(); g = np.linspace(-3.6, 3.6, 260); X, Y = np.meshgrid(g, g, indexing='ij'); Q_ = np.hypot(X - 1.75, (Y + 1.55) * 1.0); Z = .03 * br2(X, Y, 1.7, 3) - .9 * lisse(1.05, .72, Q_ + .10 * br2(X, Y, 1.5, 7)); I = np.arange(260 * 260).reshape(260, 260); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; peau('plancher', V, F, mil(V, A3(.06, .042, .028), A3(.12, .085, .055), .5 + .5 * bruit(V, 3, 1)), None, M_SO); EA = Eau(-.16, n=160, ext=4, p=1.)
    n = 9000; x, y = rq.normal(size=n) * 1.5, rq.normal(size=n) * 1.4 + .2; ok = np.hypot(x - 1.75, y + 1.55) > 1.12; x, y = x[ok], y[ok]; herbes(x, y, .02 + .03 * rq.random(len(x)), .10 + .16 * rq.random(len(x)), [(.52, .38, .21), (.68, .53, .33), (.38, .27, .15)], matiere_attr('litiere', .8), rq, .009, 3.2, 'litiere'); zs = lambda x, y: .02
# ---------------------------------------------------------------- lumière
def soleil(force, coul, haut, az, ang=.012): so = bpy.data.lights.new('sol', 'SUN'); so.energy = force; so.color = coul; so.angle = ang; o = bpy.data.objects.new('sol', so); col.objects.link(o); d = -(dc * math.cos(az) + la * math.sin(az)) * math.cos(haut) - V3(0, 0, math.sin(haut)); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return o
if SC == 'sous': ciel((.030, .060, .042), (.22, .42, .30), .9); soleil_eau(2.4, (.80, 1., .80), (.35, .20, 0), 1.3, .35, 2.6); lampe((-5, -1, 7), (0, -.5, 1.2), 3, 420, (.80, 1, .85)); lampe((4, 3, 6), (0, -1, 1.2), 2, 260, (.75, 1, .85)); neige(420, (13, 13, 5), (-6.5, -5, .1), .003, .011, (.42, .48, .36), rq)
elif SC == 'chambre': ciel((.020, .015, .010), (.05, .04, .03), .8); lampe((.5, 1.0, 2.1), (.0, -.2, .5), .45, 120, (1, .92, .78)); lampe((2.4, -1.7, .9), (.2, -.2, .8), .8, 60, (.62, .86, .95)) if PRISE != 2 else lampe((.2, -2.6, 1.5), (0, -.2, .85), 1.1, 115, (1, .85, .68)); lampe((-1.0, -2.35, 1.55), (0, -.3, .95), .7, 75, (1, .86, .70)); neige(120, (4, 4 if PRISE != 2 else 1.6, 2), (-2, -2 if PRISE != 2 else .4, .2), .002, .004, (.7, .6, .45), rq)
elif SC == 'satellite': ciel((.30, .36, .40), (.80, .90, 1.), .7); soleil(3.6, (1, .95, .86), .75, 2.2)
elif SC == 'aerien': ciel((.50, .58, .56), (.66, .82, .98), 1.25); soleil(4.6, (1, .90, .72), .62, .9, .02)
elif SOIR: ciel((.70, .50, .34), (.62, .68, .80), 1.05); soleil(4.0, (1, .66, .36), .30, .55, .03); lampe((3.2, -5.5, 5), tuple(C0), 2.6, 760, (1, .88, .74))
else: ciel((.40, .46, .40), (.74, .87, 1.), 1.10); soleil(4.2, (1, .86, .64), .62, .75, .02); lampe(tuple(C0 - dc * 5 - la * 3.6 + V3(0, 0, 4.6)), tuple(C0), 2.6, 420 if PLAN != 'd_arbre' else 900, (1, .95, .87))
VO = dict(satellite=(4000, 9000), aerien=(40, 480), sous=(1.5, 17), chambre=(50, 90)).get(SC, (16, 230)); camera(PC, VO)
AV_ = dict(d_ronge=[(1.15, 1.08, 4)], d_gros=[(1.18, 1.1, 3)], d_nage=[(-1.15, 1.08, 4)], d_traine=[(1.16, 1.05, 4)], d_plonge=[(1.15, 1.1, 4)], d_final=[(1.15, 1.05, 4)], d_canards=[(-1.15, 1.08, 4)], d_pose=[(1.18, 1.08, 3)]).get(PLAN); AV_ and cadre(RA, rq, PC['f'], AV_, .55)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); FORME = dict(d_traine='marche', d_arbre='marche', d_barrage='marche', d_nage='nage', d_hutte='nage', d_plonge='nage', d_lac='nage', d_sous='nage', d_entree='nage').get(PLAN, 'assis')
D_ = Castor(FORME, dict(nage=.9 if not SOUS else .75).get(FORME, .25 if PLAN in ('d_pose', 'd_barrage') else 0.)) if PLAN not in ('d_fuite', 'd_bouchee', 'd_sat', 'd_canards', 'd_grenouille') else None
def branche(parent, P, r0, r1, n=6, ech=.42, nu=False, f0=.40):   # branche coupée, avec ses feuilles ; P : points
    o = vide('branche', parent); pts = bezier(P, 40); V = tuyau(P, ([0, .02, 1], [r0 * .5, r0, r1]), 60, 9); u = np.repeat(np.linspace(0, 1, 60), 9); W = V * 3; c = mil(W, A3(.16, .15, .10), A3(.34, .33, .24), .5 + .5 * bruit(W, 3, 2)); c = mx(c, T1((.62, .48, .30), len(V)), lisse(.05, .02, u) if not nu else np.ones(len(V)) * .85); m = maille_np('bois_b', V, np.array(f_tuyau(60, 9)), M_BT, o); couleurs(m, c)
    for i in range(n): f = f0 + (1 - f0) * i / max(1, n - 1); k = min(39, int(39 * f)); d = pts[min(39, k + 1)] - pts[max(0, k - 1)]; d /= np.linalg.norm(d); setattr(pose_r(RA[i % 4], tuple(pts[k]), d + rq.normal(size=3) * .42 + V3(0, 0, .18), ech * (.8 + .5 * rq.random()), rq), 'parent', o)
    return o
sa = lambda t, a, b, d=.25: E(t, (a, 0), (a + d, 1), (b, 1), (b + d, 0))
F_ = {}
if PLAN in ('d_ronge', 'd_gros'): F_['cop'] = [(bosse('copeau_v', (.050 + .03 * rq.random(), .020 + .012 * rq.random(), .006), CP, None, (0, 0, -9)), rq.random(6)) for _ in range(9)]
if PLAN == 'd_dents': F_['bat'] = branche(None, [(-.95, 0, 0), (-.3, .03, .02), (.3, .0, -.01), (.95, .04, .03)], .044, .032, 4, .34, f0=.72); F_['cop'] = [(bosse('copeau_v', (.020 + .014 * rq.random(), .010, .004), CP, None, (0, 0, -9)), rq.random(6)) for _ in range(7)]
if PLAN == 'd_traine': F_['br'] = branche(D_.T, [(.16, -.36, -.150), (-.14, -.30, -.165), (-.42, .25, -.33), (-.62, 1.4, -.52), (-.60, 2.9, -.56), (-.45, 4.0, -.50)], .050, .020, 13, .66)
if PLAN == 'd_nage': F_['br'] = branche(D_.T, [(-.80, -.30, -.12), (-.1, -.37, -.150), (.6, -.24, -.13), (1.35, .06, -.09)], .032, .018, 7, .44)
if PLAN == 'd_barrage': F_['br'] = branche(D_.T, [(-.95, -.30, -.17), (-.1, -.36, -.165), (.7, -.28, -.16), (1.3, -.1, -.14)], .040, .022, 5, .42)
if PLAN == 'd_arbre':
    V, F, c, _ = tremble(0, -1.07, 13, .24, coupe=1.03); g = V[:, 2] > zs(0, -1.07) + 1.03; z0 = zs(0, -1.07) + 1.03; k_ = g[F].all(1); b_ = ~g[F].any(1) | (~k_)
    peau('souche', np.where(g[:, None], np.c_[V[:, 0] * .15, -1.07 + (V[:, 1] + 1.07) * .15, np.full(len(V), z0 + .05)], V), F, c, None, M_BO); pv = F_['arbre'] = vide('pivot'); pv.location = (0, -1.07, z0); pv.rotation_mode = 'QUATERNION'; peau('fut', np.where(g[:, None], V, V3(0, -1.07, z0)) - V3(0, -1.07, z0), F, c, pv, M_BO); r = np.random.default_rng(4); D__ = [donnees(m) for m in RA]; VV, FF, CC = [], [], []; k = 0
    for i in range(30):
        h = 4.0 + 8.6 * (i + r.random()) / 30; a = 2.4 * i; R = 2.3 * (1.12 - h / 13) ** .6 * (.8 + .4 * r.random()); o = V3(0, 0, h - 1.03); e = o + V3(math.cos(a) * R, math.sin(a) * R, .6 * R); v = tuyau([tuple(o), tuple((o + e) / 2 - V3(0, 0, .12)), tuple(e)], ([0, 1], [.050, .012]), 10, 6); VV.append(v); FF.append(np.array(f_tuyau(10, 6)) + k); CC.append(T1((.34, .33, .25), len(v))); k += len(v)
        for _ in range(20): p = o + (e - o) * (.25 + .85 * r.random()) + r.normal(size=3) * .28; v, q, cc = D__[r.integers(4)]; M = base_y((e - o) / R + r.normal(size=3) * .6 + V3(0, 0, .2), r.normal()); VV.append(v @ M.T * (.55 + .4 * r.random()) + p); FF.append(q + k); CC.append(cc * (.8 + .4 * r.random())); k += len(v)
    o = bpy.data.objects.new('couronne', maille_v('couronne', np.concatenate(VV), [np.concatenate(FF)], np.concatenate(CC), [M_VG])); col.objects.link(o); o.parent = pv
if PLAN in ('d_pose',): F_['bat'] = branche(None, [(-1.0, 0, 0), (-.3, .05, .02), (.4, .0, .01), (1.1, .06, .0)], .050, .034, 0, nu=True); F_['boue'] = [peau('motte', *(lambda W, F: (W * A3(.33, .27, .13) * (.8 + .5 * (i % 3) / 2) * (1 + .20 * bruit(W, 1.5, i) + .075 * bruit(W, 4, i))[:, None], F))(*sphere_q(40, 60)), T1((.058, .038, .022), 2400) * (1 + .3 * bruit(sphere_q(40, 60)[0], 3, i))[:, None], None, realiste(matiere_attr(f'motte{i}', .45, Specular_IOR_Level=.35, Coat_Weight=.16, Coat_Roughness=.35), 3, 16, 190, .4, .7)) for i in range(11)]
if PLAN == 'd_final': F_['bat'] = branche(None, [(0, -.35, 0), (.02, .1, .02), (0, .6, .0), (.06, 1.2, .04)], .022, .010, 5, .34)
if PLAN in ('d_fuite', 'd_bouchee') or SC == 'barrage' and PLAN in ('d_barrage',):
    M_FI = matiere('filet', (.86, .95, .94), .04, Transmission_Weight=1., IOR=1.33, Specular_IOR_Level=.7); M_FI = matiere_attr('filet', .06, IOR=1.33, Specular_IOR_Level=.6); nt = M_FI.node_tree; at = next(n for n in nt.nodes if n.type in ('ATTRIBUTE', 'VERTEX_COLOR')); iv = nt.nodes.new('ShaderNodeMapRange'); iv.inputs['To Min'].default_value, iv.inputs['To Max'].default_value = 1.25, .15; nt.links.new(at.outputs['Color'], iv.inputs['Value']); nt.links.new(iv.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Transmission Weight']); M_EM = matiere('ecume', (.86, .94, .95), .18, Transmission_Weight=.62, IOR=1.33); CH = []
    for i, (x0, w) in enumerate(((-.52, .055), (-.20, .10), (.10, .13), (.34, .075), (.62, .05))):
        P = []; x = x0
        for v in np.linspace(-.95 + .1 * rq.random(), -2.75, 9): x += .055 * rq.normal(); y = v + float(CB_(x)); P.append((x, y - .02, zs(x, y) + .085 + .045 * rq.random()))
        P.append((x, P[-1][1] - .10, -2.03)); CH.append((np.array(P), w))
if PLAN == 'd_fuite':
    F_['fil'] = [peau('filet', tuyau(P, ([0, .1, .8, 1], [w * .6, w, w, w * 1.2]), 260, 40, (1, .30)), f_tuyau(260, 40), T1((1, 1, 1), 260 * 40), None, M_FI) for P, w in CH]; n = 500; hc = bpy.data.hair_curves.new('ecume'); hc.add_curves([4] * n); hc.points.foreach_set('radius', np.tile([.0006, .0030, .0030, .0006], n).astype(np.float32)); hc.materials.append(M_EM); F_['ec'] = (hc, rq.random((n, 4)), rq.integers(5, size=n)); col.objects.link(bpy.data.objects.new('ecume', hc)); F_['go'] = [(bosse('goutte', (.010 + .010 * rq.random(),) * 3, M_FI, None, (0, 0, -9)), rq.random(5), CH[rq.integers(5)][0][-1]) for _ in range(46)]
if PLAN == 'd_bouchee':   # la fuite est bouchée : boue fraîche et branches neuves
    T_ = Tas(); M_BF = realiste(matiere_attr('boue_f', .38, Specular_IOR_Level=.35, Coat_Weight=.16, Coat_Roughness=.35), 4, 16, 190, .45, .8)
    for i in range(34): x = .05 + .42 * rq.normal(); v = -.95 - 1.55 * rq.random(); y = v + float(CB_(x)); W, F = sphere_q(36, 54); k = .13 + .15 * rq.random(); peau('motte', W * A3(k * 1.3, k, k * .75) * (1 + .22 * bruit(W, 1.6, i) + .085 * bruit(W, 4, i))[:, None] + V3(x, y, zs(x, y) + .03), F, mil(W, A3(.045, .030, .018), A3(.090, .062, .038), .5 + .5 * bruit(W, 3, i)), None, M_BF)
    for i in range(46): x = .05 + .50 * rq.normal(); v = -.85 - 1.7 * rq.random(); y = v + float(CB_(x)); T_.met(V3(x, y - .10, zs(x, y) + .20), V3(.55 * rq.normal() + .5 * (-1) ** i, .75, .62), .6 + .9 * rq.random(), .022 + .034 * rq.random(), ('pele', 'brun', 'gris')[rq.integers(3)])
    T_.fin()
if PLAN in ('d_sous', 'd_entree'): MB_ = m_gelee('bulle', (.80, .95, .88), (.70, .95, .82), .05, .85, 1.9, .20); F_['bul'] = [(bosse('bulle', (.010 + .022 * rq.random() ** 2,) * 3, MB_, None, (0, 0, -9)), rq.random(4)) for _ in range(38)]
if PLAN == 'd_canards':
    from oiseau_base import *
    PLAN = P_
    VE, GR_, BR__, BL_ = A3(.010, .095, .045), A3(.42, .41, .39), A3(.13, .055, .028), A3(.75, .74, .70); FB, FC = A3(.20, .125, .062), A3(.36, .25, .14)
    def tcm(P, t=0, u=0, W=0): c = LI(P, GR_ * .85, GR_ * 1.15, .5 + .5 * bruit(P, 14, 2)); c = mx(c, T1(BR__, len(P)), lisse(-.22, -.34, P[:, 1])); return mx(c, T1((.02, .02, .022), len(P)), lisse(.46, .56, P[:, 1]))
    def ttm(P, t=0, u=0, W=0): c = LI(P, VE, VE * 2.0, .5 + .5 * bruit(P, 6, 1)); return mx(c, T1(BL_, len(P)), np.exp(-((P[:, 2] + .16) / .022) ** 4))
    def tcf(P, t, u, W): return mx(LI(P, FB * .40, FB * .75, .5 + .5 * bruit(P, 9, 2)), T1(FC, len(P)), np.maximum(lisse(.78, .95, t), lisse(.55, .9, np.abs(u)) * lisse(.4, .7, t)))
    def ttf(P, t=0, u=0, W=0): c = LI(P, FC * .8, FC * 1.1, .5 + .5 * bruit(P, 9, 1)); return mx(c, T1(FB * .4, len(P)), np.maximum(lisse(.07, .10, P[:, 2]), .9 * np.exp(-((P[:, 2] - .035) / .016) ** 2)))
    COR = dict(f=lambda P: smin(smin(ell(P, (0, .05, -.02), (.29, .62, .235)), ell(P, (0, -.38, .02), (.22, .28, .20)), .16), ell(P, (0, .58, .07), (.13, .24, .09)), .13), boite=((-.6, -1., -.5), (.6, 1.2, .6)), cou=(0, -.50, .47), ft=lambda P: smin(smin(ell(P, (0, .01, .02), (.118, .160, .128)), ell(P, (0, .02, -.16), (.088, .092, .17)), .07), ell(P, (0, .05, -.33), (.125, .13, .15)), .08), boite_t=((-.3, -.4, -.55), (.3, .4, .3)), oeil=((.088, -.055, .045), .026), queue=(.26, .06, 9, .05), pq=(0, .72, .09))
    be = lambda c: dict(p=(0, -.130, -.005), L=.205, l=.056, h=.040, crochet=-.10, fuse=.26, coul=c, mat=matiere('bec_c' + str(c[0][0]), c[0], .35, Coat_Weight=.4))
    G1 = espece(tcm, ttm, uni(GR_ * .55, GR_), uni(GR_ * .8, GR_ * 1.2), uni((.6, .6, .58)), bec=be(((.62, .56, .10), (.58, .50, .10))), **COR, **duo_yeux('cm', (.05, .03, .02), (.02, .014, .01), .7, (.02, .04, .03), (.012, .05, .03)), **pattes_z((.75, .28, .05), (.1, .08, .06), 'cm')); G2 = espece(tcf, ttf, uni(FB * .5, FC * 1.2, .55), uni(FB * .6, FC * 1.2, .5), uni(FC * 1.2), bec=be(((.50, .26, .08), (.42, .20, .06))), **COR, **duo_yeux('cf', (.05, .03, .02), (.02, .014, .01), .7, (.20, .14, .08), (.20, .14, .08)), **pattes_z((.75, .28, .05), (.1, .08, .06), 'cf')); m_ = G1['mat'].node_tree; tl_, mx_ = m_.nodes.new('ShaderNodeBsdfTranslucent'), m_.nodes.new('ShaderNodeMixShader'); so_ = m_.nodes['Material Output'].inputs[0]; mx_.inputs[0].default_value = .45; pr_ = so_.links[0].from_socket; m_.links.new([n for n in m_.nodes if n.type == 'ATTRIBUTE'][0].outputs['Color'], tl_.inputs[0]); m_.links.new(pr_, mx_.inputs[1]); m_.links.new(tl_.outputs[0], mx_.inputs[2]); m_.links.new(mx_.outputs[0], so_)   # la lumière traverse les plumes : pas de liseré noir à contre-jour
    G1.update(leve=.010, leve_t=.004); G2.update(leve=.010, leve_t=.004); G1['aile']['ras'] = G2['aile']['ras'] = .058; F_['ca'] = [Oiseau(G1), Oiseau(G2)]
    for o_, tc_, tt_ in zip(F_['ca'], (tcm, tcf), (ttm, ttf)): n_ = len(o_.Vc); couleurs(o_.C.obj, tc_(o_.Vc, np.full(n_, .5), np.zeros(n_), o_.Vc) * .75); n_ = len(o_.Vt); couleurs(o_.H.obj, tt_(o_.Vt, np.full(n_, .5), np.zeros(n_), o_.Vt) * .75)   # duvet de la couleur des plumes
if PLAN == 'd_grenouille': from grenouille import *; F_['gr'] = Grenouille(); F_['gr'].pose(0)
if PLAN in ('d_nage', 'd_plonge', 'd_hutte', 'd_canards'): Repere()
if PLAN == 'd_grenouille': Repere(-1.02, 1.02, -1.02, .35)
if PLAN == 'd_fuite': Repere(-.62, .72, -1.02, .55)
if PLAN == 'd_entree': Repere(-1.02, .45, -1.02, .3)
if PLAN == 'd_sous': Repere(-1.02, 1.02, -1.02, .3)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
if PLAN == 'd_grenouille':   # tronc échoué où elle est posée
    BU_ = tronc_([(-6, 1.6, -.22), (-1.6, .30, .02), (1.6, .10, .04), (6, .9, -.30)], .24, .20, M_EC2 if 0 else M_EC, 90, 26, .10); n = 9000; x = (rq.random(n) - .5) * 5; y = .20 + .16 * rq.normal(size=n); herbes(x, y, np.full(n, .17), .03 + .06 * rq.random(n), [(.06, .13, .025), (.10, .18, .035)], M_VG, rq, .007, .6, 'mousse')
if PLAN in ('d_bouchee', 'd_sat'): ACTEURS = [bosse('point', (.001,) * 3, M_SO, None, (.05, -1.7, -1.3))]
def copeaux(t, src, dt=.42, f=1.):   # éclats qui sautent de la morsure
    for i, (o, h) in enumerate(F_['cop']):
        u = (t + h[0] * dt * 3) % (dt * 3) * f; v = V3((h[1] - .5) * 1.0 - .35, .5 * (h[2] - .3), .5 + .8 * h[3]); p = V3(*src) + v * u - V3(0, 0, 4.9 / .4 * .5) * u * u; b = zs(p[0], p[1]) + .015; o.location = tuple(p) if p[2] > b else (p[0], p[1], b); o.rotation_euler = (9 * h[4] * min(u, .5), 7 * h[5] * min(u, .5), 6 * h[1])
def bulles(t, src, n0=0):
    for i, (o, h) in enumerate(F_['bul']): T_ = 1.6 + h[1]; u = (t + 4 * h[0]) % T_; s_ = src(t - u); o.location = (s_[0] + .10 * (h[2] - .5) + .04 * math.sin(9 * u + 6 * h[3]), s_[1] + .10 * (h[3] - .5) + .08 * u, s_[2] + .62 * u ** .92)
PLAN = P_
if PRISE:
    cli0 = cli; cli = lambda t, *a: max(cli0(t, *a), cli0(t, *[T0 + .8 + .37 * PRISE + 2.15 * k for k in range(4)]))   # il cligne aussi plus tard
def pose(t):
    t = t + T0
    if EA is not None and MODE != 'decor' or PLAN == 'd_sat': pass
    g = .5 + .5 * math.sin(2 * math.pi * 3.1 * t)
    if PLAN in ('d_ronge', 'd_gros'):
        p = E(t, (0, 1), (1.75, 1), (2.0, 0), (2.7, 0), (2.95, 1)); k = p * math.sin(2 * math.pi * 3.1 * t); D_.assis(t, pos=(0, -.12 * p - .04 * (1 - p), 0), k=k, av=p * (.75 + .25 * math.sin(2 * math.pi * .55 * t)), tete=(.10 * p - .04 * (1 - p), .34 * p * (1 if PLAN == 'd_ronge' else .8), .06 * p + .42 * (1 - p)), clig=cli(t, .9, 2.35), machoire=.10 + .14 * p * (.5 + .5 * math.sin(2 * math.pi * 3.1 * t + 1)), oreilles=(.2 * (1 - p), -.2 * (1 - p))); copeaux(t, (-.10, -.93, .96), f=1. if p > .2 else 1.); return
    if PLAN == 'd_dents':
        s_ = math.sin(2 * math.pi * 2.6 * t); gl = .16 * math.sin(2 * math.pi * .33 * t); z = .915; D_.assis(t, k=.4 * s_, tete=(-.10 + .03 * math.sin(.9 * t), .06 * math.sin(1.1 * t), .10 + .05 * math.sin(.7 * t)), machoire=.50 + .10 * s_, clig=cli(t, 1.2, 2.9), mains={c: ((c * .27 + gl * .3, -.60, .815 + .012 * s_), (-c * .12, -1, .42)) for c in (-1, 1)}, doigts=dict(creux=.075, l=.125)); F_['bat'].location = (gl, -.750 - .004 * s_, z - .025 + .008 * s_); F_['bat'].rotation_euler = (1.7 * t, .04 + .02 * s_, .03 * math.sin(1.3 * t)); copeaux(t, (gl * .2, -.76, .97), .5); return
    if PLAN == 'd_queue': q = .62 * sa(t, .55, .80, .22) + .50 * sa(t, 1.75, 1.95, .20) if not PRISE else .55 * sa(t, 1.0, 1.25, .22) + .62 * sa(t, 2.3, 2.5, .20); D_.assis(t, queue=q + .03 * math.sin(2 * t), tete=(0, 0, .3 * math.sin(.8 * t)), av=.3); return
    if PLAN == 'd_traine': v = .62; D_.marche(t, (0, 1.55 - v * t, 0) if 0 else (0, 1.35 - v * t, zs(0, 1.35 - v * t)), pas=v * t / (.34 / .62), tete=(.10, .03 * math.sin(4 * t), .04 * math.sin(2 * t)), sol_=zs, clig=cli(t, 1.3)); return
    if PLAN == 'd_arbre':
        u = max(0, t - 1.05); a = min(1.47, .012 * E(t, (.5, 0), (1.05, 1)) + .20 * u ** 2 + .16 * u ** 4); re = max(0, t - 2.62); a -= .05 * math.exp(-3 * re) * abs(math.sin(7 * re)) if re > 0 else 0; F_['arbre'].rotation_quaternion = Matrix.Rotation(a, 3, V3(1, .10, 0) / 1.005).to_quaternion()
        c = E(t, (.95, 0), (1.55, 2.75)); d = max(0, t - 1.15); y = .42 + .10 * E(t, (.9, 0), (1.2, 1)) + 1.55 * d ** 1.25; D_.marche(t, (-.20 - .55 * d, y, zs(-.2, y)), cap=c, pas=3.1 * d + .25 * E(t, (.95, 0), (1.5, 1)) * 2, tang=-.30 * E(t, (.7, 1), (1.05, 0)), tete=(.18 * E(t, (.7, 1), (1.0, 0)) + .02 * math.sin(19 * t), 0, 0), sol_=zs, ampl=1.25, h=.52 + .10 * E(t, (.7, 1), (1.05, 0))); return
    if PLAN == 'd_nage': y = .55 - .55 * t; z = .010 * math.sin(2.4 * t); D_.nage(t, (0, y, z - .13), tang=-.10, tete=(.08 + .02 * math.sin(1.1 * t), 0, .02 * math.sin(.8 * t)), clig=cli(t, 1.4)); EA.pose(t, EA.sillage(0, y, 0)); return
    if PLAN == 'd_hutte': cap = 2.55; v = .62; q = V3(math.sin(cap), -math.cos(cap), 0); p = V3(-3.6, -4.6, 0) + q * v * t; D_.nage(t, (p[0], p[1], -.13), cap=cap, tang=-.10, tete=(.08, 0, 0)); EA.pose(t, EA.sillage(p[0], p[1], cap, 1.5)); return
    if PLAN == 'd_plonge':
        k = E(t, (.75, 0), (1.35, 1)); u = max(0, t - .75); y = .75 - .62 * t - .30 * k; a = E(t, (.75, 0), (1.15, .75), (1.6, 1.05)); z = -.13 + .10 * sa(t, .75, .95, .2) - 1.15 * max(0, u - .32) ** 1.3; D_.nage(t, (0, y, z), tang=-.10 + 1.0 * a, arc=.75 * sa(t, .8, 1.25, .4), tete=(.08 + .32 * k, 0, 0), ensemble=True, batt=.45 * k, ph=1.1 * t); EA.pose(t, EA.sillage(0, y, 0, 1 - E(t, (.9, 0), (1.5, 1))) + EA.ronds(0, -.65, .85, t, 1.) + EA.ronds(0, -.35, 1.45, t, 1.25) + EA.ronds(.05, -.4, 1.85, t, .8)); return
    if PLAN == 'd_ecoute': r1, r2 = (sa(t, .3, 1.0, .3), sa(t, 1.55, 3., .3)) if not PRISE else (sa(t, *[(1.5, 2.6), (.5, 1.5), (1.0, 2.4)][PRISE - 2], .3), sa(t, *[(.3, 1.1), (2.1, 3.3), (.1, .7)][PRISE - 2], .3)); D_.assis(t, pos=(0, 0, .02), cap=-.10, av=-.5, tete=(-.13 + .03 * r1, .10 * r1 - .14 * r2, .42 * r1 - .38 * r2), clig=cli(t, .35, 1.95), regard_=(0, 0), oreilles=(.35 * r1 - .2 * r2, .3 * r1 - .35 * r2), mains={c: ((c * .125, -.50, .70 + .006 * math.sin(3 * t)), (-c * .22, -.55, -.80)) for c in (-1, 1)}, machoire=.05, doigts=dict(creux=.03, l=.10, ec_=.18)); return
    if PLAN == 'd_barrage':
        v = .55; x = -2.6 + v * t; y = float(CB_(x)) + .02; D_.marche(t, (x, y, zs(x, y) + .03), cap=math.pi / 2 + math.atan(.3 * .3 * math.cos(.3 * x + .6)), pas=v * t / (.34 / .62), sol_=lambda a, b: zs(a, b) + .03, tete=(.05, 0, .03 * math.sin(2 * t))); return
    if PLAN == 'd_pose':   # il pose la branche, puis tasse la boue avec les mains et le museau
        d = E(t, (.2, 0), (1.05, 1)); ta = E(t, (1.25, 0), (1.5, 1)); w = math.sin(2 * math.pi * 1.55 * t); w1, w2 = ta * max(0, w), ta * max(0, -w); z0 = zs(0, -.95); b = V3(0, -.88 - .14 * d, .80 + (z0 + .13 - .80) * d); pe = .20 + .20 * d + .04 * (w1 - w2); R_ = np.array(qx(pe).to_matrix()); O_ = V3(0, .18, .03); mo = lambda p: tuple(R_.T @ (V3(*p) - O_)); D_.assis(t, pos=tuple(O_), penche=pe, av=.8, queue=-1.9 - 1.1 * d, tete=(-.06 + .26 * d + .08 * ta * math.sin(2 * math.pi * .775 * t), .05 * w * ta, 0), clig=cli(t, .9, 2.7), machoire=.12, mains={c: (mo((c * (.30 - .10 * ta), -.70 - .16 * d, .84 + (zs(c * .2, -.86) + .13 - .84) * d + .20 * (w1 if c < 0 else w2))), (-c * .10, -1, -.15 - .3 * ta)) for c in (-1, 1)}, doigts=dict(creux=.055, l=.125)); F_['bat'].location = tuple(b); F_['bat'].rotation_euler = (0, .06 * (1 - d), .42 + .15 * d)
        for i, o in enumerate(F_['boue']): x = -.75 + .14 * i; y = -.80 - .26 * (i % 3) + .1 * (i % 2); o.location = (x, y, zs(x, y) + .05); e = 1 - .30 * E(t, (1.3 + .25 * i, 0), (1.6 + .25 * i, 1)); o.scale = (1.0 + .5 * (1 - e), 1.0 + .5 * (1 - e), e)
        return
    if PLAN == 'd_final': m = math.sin(2 * math.pi * 2.3 * t) * sa(t, .1, 1.9, .2) if t < 2.4 else math.sin(2 * math.pi * 2.3 * t) * sa(t, 2.6, 6, .2); D_.assis(t, pos=(0, 0, .02), cap=.10, tete=(-.02 + .02 * m, .04 * math.sin(.9 * t), .10 * math.sin(.6 * t)), machoire=.10 + .09 * m, clig=cli(t, 1.0, 2.25, 2.55), mains={c: ((c * .13, -.60, .86 + .006 * m), (-c * .28, -1, .38)) for c in (-1, 1)}, doigts=dict(creux=.07, l=.12), oreilles=(.15 * math.sin(.7 * t), .1 * math.sin(.9 * t))); F_['bat'].location = tuple(V3(.02, -.80, .945) + V3(0, .02 * m, 0)); F_['bat'].rotation_euler = (-.55 + .04 * m, .05, math.pi - .55); return
    if PLAN == 'd_lac': cap = 1.35; v = 1.1; p = V3(-13 + v * t, -9 - .10 * v * t, 0); D_.nage(t, (p[0], p[1], -.04), cap=cap, tang=-.05); EA.pose(t, EA.sillage(p[0], p[1], cap, 3.2), 1.); return
    if PLAN in ('d_sous', 'd_entree'):
        ph = .95 * t
        if PLAN == 'd_sous': y = 1.55 - 1.05 * t; pos = (0, y, 1.42 + .08 * math.sin(1.3 * t)); D_.nage(t, pos, tang=.06 + .06 * math.sin(1.3 * t + 1), ph=ph, ensemble=True, batt=.42, tete=(-.06, 0, .05 * math.sin(t)), roul=.05 * math.sin(1.1 * t))
        else: y = .9 - 1.8 * t; pos = (.25 + .30 * math.exp(-t), y, 1.48 + .10 * math.exp(-t)); D_.nage(t, pos, cap=-.10 * math.exp(-1.2 * t), tang=.03, ph=1.05 * t, ensemble=True, batt=.42, tete=(-.04, 0, 0))
        h = lambda u: (pos[0] - .02, (1.55 - 1.05 * u if PLAN == 'd_sous' else .9 - 1.8 * u) - 1.30, pos[2] + .12); bulles(t, h); return
    if PLAN == 'd_chambre':   # toilette au sec : les deux mains frottent les joues
        w = math.sin(2 * math.pi * 1.7 * t); a = .5 + .5 * w; D_.assis(t, cap=-.12, av=-.2, tete=(.12 + .05 * w, .10 * math.sin(1.2 * t), .14 * math.sin(.8 * t)), machoire=.05, clig=max(cli(t, 1.1), sa(t, 2.0, 2.7, .15)), mains={c: ((c * (.17 + .02 * a), -.62 + .05 * a, .86 + .13 * a), (-c * .35, -.35 + .5 * a, .85)) for c in (-1, 1)}, doigts=dict(creux=.03, l=.10)); EA.pose(t, 0., 2.); return
    if PLAN == 'd_canards':
        H_ = 0.
        for i, o in enumerate(F_['ca']): v = .34; y = (.95, -.35)[i] - v * t; x = (-.25, .75)[i]; o.pose(t + i, qz(.05 * math.sin(.7 * t + i)) @ qx(.03 * math.sin(2 * t + i)), (x, y, .10 + .010 * math.sin(2.2 * t + i)), tete=((0, .02 * math.sin(2 * math.pi * .9 * t + i), 0), (.02, 0, (.25, -.2)[i] * math.sin(.9 * t + 2 * i))), clig=cli(t, 1.1 + .7 * i)); H_ = H_ + EA.sillage(x, y + .75, 0, .55)
        EA.pose(t, H_); return
    if PLAN == 'd_grenouille': go = .5 + .5 * math.sin(2 * math.pi * 2.3 * t) * (.6 + .4 * math.sin(1.7 * t)); F_['gr'].pose(t, qz(.32), pos=(0, .12, .235), gorge=go, clig=max(E(t, (1.10, 0), (1.18, 1), (1.24, 1), (1.36, 0)), 0)); EA.pose(t); return
    if PLAN == 'd_fuite':
        for i, (o, (P, w)) in enumerate(zip(F_['fil'], CH)): V = tuyau(P, ([0, .1, .8, 1], [w * .6, w, w, w * 1.2]), 260, 40, (1, .30)); s_ = np.repeat(np.linspace(0, 1, 260), 40); W = np.c_[V[:, 0] * 2.0, s_ * 9 - 5.2 * t, V[:, 2] * 0 + i]; V[:, 1] -= .022 * bruit(W, 1.5, i); V[:, 2] += .020 * bruit(W, 2.2, 3 + i); V[:, 0] += .014 * bruit(W, 1.1, 5); q = np.tile(np.linspace(0, 6.283, 40, endpoint=False), 260); W2 = np.c_[np.cos(q) * w * 34, s_ * 7 - 4.4 * t + .4 * i, 0 * q + i]; e_ = np.clip(.42 + .75 * bruit(W2, 1., 7) + .35 * bruit(W2 * A3(2.6, 1.6, 1), 1., 8) + .35 * lisse(.80, 1, s_), 0, 1); V[:, 1] -= .010 * e_; maj(o, V); couleurs(o, T1((.80, .88, .88), len(V)) * (.35 + .65 * e_)[:, None])
        hc, h, k = F_['ec']; X = np.empty((len(k), 4, 3))
        for j in range(5): g_ = k == j; P, w = CH[j]; C = bezier(P, 300); u = (h[g_, 0] + (.55 + .35 * h[g_, 1]) * t) % .93; d = V3(1, 0, 0); X[g_] = np.stack([C[np.clip(((u + dl) * 299).astype(int), 0, 299)] for dl in (0, .024, .048, .072)], 1) + (d * ((h[g_, 2] - .5) * 2. * w)[:, None])[:, None] + (V3(0, -1., .45) * (.010 + .05 * h[g_, 3] ** 2)[:, None])[:, None]
        hc.position_data.foreach_set('vector', X.ravel().astype(np.float32)); hc.update_tag(); H_ = 0.
        for o, r_, e in F_['go']: u = (t * 1.0 + r_[0] * .5) % .5; v = V3((r_[1] - .5) * 1.0, -.7 * r_[2], .9 + 1.0 * r_[3]); p = e + v * u - V3(0, 0, 6.1) * u * u; o.location = tuple(p) if p[2] > -2.04 else (0, 0, -9)
        for j, (P, w) in enumerate(CH): r = np.hypot(MARE_.X - P[-1][0], MARE_.Y - P[-1][1]); H_ = H_ + (.10 + w) * .16 * np.sin(17 * r - 13 * t + j) * np.exp(-r / .55) / (1 + 2 * r)
        MARE_.pose(t, H_, 1.5); return
AV2 = set(o.name for o in bpy.data.objects); pose(0. if MODE == 'animal' else 40 / 24)
if PLAN not in ('d_bouchee', 'd_sat'): NEUF = [o for o in bpy.data.objects if o.name not in AV2]; ACTEURS += NEUF; print('acteurs créés à la pose :', sorted(set(o.name.split('.')[0] for o in NEUF)), len(NEUF), flush=True)   # queue, pieds, mains naissent à la première pose
rendu(pose, ACTEURS, ombre=.45, marge=.07)
