# Thierry, jardinier satiné, version documentaire : python thierry_nature.py sortie/ plan mode images   (1 unité = 12 cm)
import sys
from oiseau_base import *
from peaux import *
from nature import *
import studio
exec(open('plume_fine.py').read())
studio.BR = (.25, .33, .19); LEG = 'LEGER' in os.environ
PLANS = dict(
 t_danse=dict(cl='moyen', p=(-6.2, -9.6, 1.55), c=(.35, .35, 1.22), f=62, d=.07, fl=(-.2, -.7, 1.0)),
 t_pose=dict(cl='moyen', p=(5.2, -10.0, 1.9), c=(-.25, .55, 1.25), f=56, d=.07, fl=(-.5, -.6, 1.0)),
 t_gros=dict(cl='gros', p=(-4.6, -5.6, 1.45), c=(-.10, -1.02, 1.08), f=108, d=.055, fl=(-.2, -1.1, 1.1)),
 t_branche=dict(cl='moyen', p=(-1.4, -9.2, 3.55), c=(.10, 0, 3.52), f=76, d=.07, fl=(0, -.2, 3.5), sc='branche'),
 t_flaque=dict(cl='moyen', p=(-5.4, -7.8, 1.45), c=(.05, -.62, .52), f=62, d=.07, fl=(0, -.6, .6), sc='flaque'),
 t_construit=dict(cl='moyen', p=(-5.2, -8.6, 1.6), c=(-1.25, .75, 1.10), f=62, d=.07, fl=(-1.5, .5, 1.0)),
 t_allee=dict(cl='moyen', p=(.75, -8.8, 1.05), c=(.02, 1.4, 1.22), f=58, d=.07, fl=(0, .9, 1.0)),
 t_tresor=dict(cl='gros', p=(-2.6, -6.4, 1.75), c=(.05, -1.35, .34), f=66, d=.055, fl=(0, -1.5, .15)),
 t_objets=dict(cl='gros', p=(3.0, -6.0, 1.35), c=(.05, -1.45, .28), f=78, d=.055, fl=(.1, -1.6, .12)),
 t_fruit=dict(cl='gros', p=(4.5, -5.4, 1.75), c=(.08, -.95, 1.12), f=94, d=.055, fl=(.1, -1.05, 1.15)),
 t_peint=dict(cl='moyen', p=(3.6, -7.4, 1.5), c=(-.28, .85, 1.12), f=68, d=.07, fl=(-.2, .6, 1.1)),
 t_vole=dict(cl='moyen', p=(-4.2, -9.8, 1.35), c=(-.35, -.35, .92), f=54, d=.07, fl=(-.4, -1.0, .8), sc='voisin'),
 t_demolit=dict(cl='moyen', p=(5.6, -8.8, 1.6), c=(1.35, .55, 1.05), f=60, d=.07, fl=(1.6, .5, 1.0), sc='voisin'),
 t_femelle=dict(cl='moyen', p=(-1.9, -7.8, 1.35), c=(.02, .75, 1.10), f=74, d=.07, fl=(0, .5, 1.1), f_=1),
 t_duo=dict(cl='moyen', p=(6.6, -8.8, 1.75), c=(-.18, .30, 1.12), f=58, d=.07, fl=(-.1, -.2, 1.0), f_=1),
 t_part=dict(cl='large', p=(-6.8, -10.6, 1.7), c=(.45, .5, 1.45), f=50, d=.05, fl=(0, 0, 1.0), f_=1),
 t_seul=dict(cl='large', p=(4.6, -13.4, 3.4), c=(-.1, .7, 1.35), f=50, d=.05, fl=(0, 0, 1.0)))
PC = PLANS[PLAN]; SC = PC.get('sc', 'cour'); ETAT['cl'] = PC['cl']; rq = np.random.default_rng(9 if SC == 'cour' else 23)
C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); LC = float(np.linalg.norm((C0 - P0)[:2]))
mil = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1)); br2 = lambda x, y, e, g: bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), e, g).reshape(np.shape(x))
def libre(x, y, m=1.2): q = (V3(x, y, 0) - P0) @ dc; w = abs((V3(x, y, 0) - P0) @ la); return not (math.hypot(x - P0[0], y - P0[1]) < m + 1.2 or (-1 < q < LC + 2.0 and w < q * 18 / PC['f'] + m))
class Fils:   # brins recalculables : X (n, k, 3)
    def __init__(s, X, r, c, mat, nom='brins'):
        X = np.asarray(X, float); n, k = X.shape[:2]; s.n, s.k = n, k; h = s.h = bpy.data.hair_curves.new(nom); h.add_curves([k] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); u = np.linspace(0, 1, k); h.points.foreach_set('radius', (np.broadcast_to(np.asarray(r, float).reshape(-1, 1), (n, 1)) * (1 - .5 * u ** 2)[None]).ravel().astype(np.float32)); a = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[np.broadcast_to(c, (n, 3)), np.ones(n)].ravel().astype(np.float32)); h.materials.append(mat); s.o = bpy.data.objects.new(nom, h); col.objects.link(s.o)
    def pose(s, X): s.h.position_data.foreach_set('vector', np.asarray(X).ravel().astype(np.float32)); s.h.update_tag()
class Repere:
    def __init__(s, u0=-1.02, u1=1.02, v0=-1.02, v1=1.02): w = 18 / PC['f'] * 5; s.o = maille('repere', np.array([tuple(bpy.context.scene.camera.matrix_world @ Vector((u * w, v * w * 9 / 16, -5))) for u in (u0, u1) for v in (v0, v1)]), [(0, 1, 3, 2)], M_SO); s.o.visible_camera = s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = s.o.visible_transmission = False
# ---------------------------------------------------------------- sol de forêt
M_SO = realiste(matiere_attr('humus', .95), 3, 14, 22, .4, 1.); brume(M_SO); FLA = SC == 'flaque'; ZF = -.10
def relief(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x, y); z = .35 * br2(x, y, .30, 2) * lisse(3.5, 9, r) + .05 * br2(x, y, 1.8, 5) * lisse(2, 5, r) + .018 * br2(x, y, 4, 5)
    if FLA: q = np.hypot((x - .15) / 1.9, (y + 1.75) / 1.15) + .22 * br2(x, y, .9, 3); z = z - .34 * lisse(1.12, .70, q)
    return z
zs = lambda x, y: float(relief(x, y)); sol(relief, 70, 300, lambda V: mx(mil(V, A3(.034, .023, .014), A3(.100, .066, .040), .5 + .5 * bruit(V, 2, 1)), T1((.022, .016, .010), len(V)), lisse(ZF + .05, ZF - .02, V[:, 2]) if FLA else 0 * V[:, 2]), M_SO, 6., 1.9)
M_FM = m_vegetal('fm', .7, .12); FM_ = [feuille_morte(rq, [(.165, .085, .038), (.22, .13, .06), (.115, .060, .032), (.26, .17, .085), (.30, .20, .09)][i % 5], M_FM) for i in range(10)]
def feuilles(n, r0, r1, ok=lambda x, y: True, k=(.16, .24)):
    for i in range(n // (6 if LEG else 1)):
        r = r0 + (r1 - r0) * rq.random() ** .75; a = 6.283 * rq.random(); x, y = r * math.cos(a), r * math.sin(a) + .3
        if ok(x, y): inst(FM_[rq.integers(10)], (x, y, zs(x, y) + .02 + .05 * rq.random()), (.22 * rq.normal(), .22 * rq.normal(), 6.28 * rq.random()), k[0] + k[1] * rq.random())
# ---------------------------------------------------------------- tonnelle, tapis de brindilles, trésor bleu
M_BT = matiere_attr('brindille', .75, Specular_IOR_Level=.25); TB = np.array([(.145, .092, .052), (.225, .150, .085), (.085, .055, .034), (.31, .225, .135), (.18, .135, .095)]); YA = 2.25; TON = SC in ('cour', 'voisin')
def mur(c, n=4300, ab=None):   # brindilles plantées, courbées vers l'intérieur
    n = n // (4 if LEG else 1); e = c * (.60 + .40 * rq.random(n) ** .9); l = (rq.random(n) - .5) * 2.7; H = (1.55 + 1.05 * rq.random(n) ** 1.3) * (1 - .12 * np.abs(l)); u = np.linspace(0, 1, 8); pe = rq.normal(size=n) * .24; ci = -c * (.06 + .44 * rq.random(n)); to = rq.normal(size=(n, 1)) * .05; X = e[:, None] + ci[:, None] * u ** 2.2 + rq.normal(size=(n, 1)) * .09 * u + to * np.sin(4 * u); Y = YA + l[:, None] + pe[:, None] * u + .05 * np.sin(5 * u + pe[:, None] * 9); Z = H[:, None] * u - .06
    P = np.stack([X, Y, Z], -1); k = TB[rq.integers(5, size=n)] * (.65 + .7 * rq.random((n, 1))); r = .0088 * (.55 + 1.0 * rq.random(n))
    if ab is not None: g = ~ab(P[:, 3]); P, k, r = P[g], k[g], r[g]
    return Fils(P, r, k, M_BT, 'mur')
if TON:
    AB = (lambda P: (P[:, 0] > .5) & (np.hypot(P[:, 1] - 1.0, (P[:, 2] - .75) * .8) < .42 + .15 * rq.random(len(P)))) if PLAN == 't_demolit' else None; mur(-1); mur(1, ab=AB)
    def tapis(n, x0, y0, sx, sy, L, r, z=.02): n = n // (5 if LEG else 1); a = rq.random(n) * 6.283; q = np.sqrt(rq.random(n)); x, y = x0 + q * np.cos(a) * sx, y0 + q * np.sin(a) * sy; D = np.c_[rq.normal(size=n), rq.normal(size=n), .05 * rq.normal(size=n)]; paille(np.c_[x, y, relief(x, y) + z + .05 * rq.random(n)], D, L[0] + L[1] * rq.random(n), r, [(.40, .30, .155), (.50, .39, .21), (.21, .145, .08), (.31, .22, .12)], M_BT, rq, .03, 'tapis')
    tapis(9500, 0, -.75, 2.5, 2.0, (.22, .55), .0062); tapis(1500, 0, YA, .62, 1.5, (.2, .5), .0062); tapis(1300, 0, 1.0, 3.4, 3.4, (.3, .7), .0080, .03)
    feuilles(1700, 2.6, 12); feuilles(60, .6, 2.6, k=(.12, .12)); BM = matiere('baie', (.016, .038, .26), .30, Coat_Weight=.35); M_CAP = matiere('capsule', (.012, .070, .52), .34, Coat_Weight=.25); M_PA = matiere('paille_b', (.030, .16, .66), .32, Transmission_Weight=.15); M_FL = matiere('fleur_b', (.080, .095, .60), .5, Subsurface_Weight=.4, Subsurface_Radius=(.03, .04, .10)); M_CF = matiere('coeur_f', (.75, .55, .10), .5); M_SB = matiere('stylo', (.010, .045, .40), .22, Coat_Weight=.6); M_SC = matiere('stylo_c', (.55, .62, .66), .25, Transmission_Weight=.4)
    def plume_b(L=.62): return Lames('plume_b', M_P, [(.056 * L / .6, 'ronde', .14, .03, lambda t, u: mx(LI(t[:, None], (.012, .040, .30), (.035, .15, .62), .4 + .5 * u), T1((.35, .36, .38), len(t)), .8 * lisse(.14, .04, t)) * (1 - .6 * (np.abs(u) < .1))[:, None])])
    def capsule(p=None, rot=(0, 0, 0)): th = np.linspace(0, 2 * np.pi, 126, endpoint=False); pr = [(0., .075), (.100, .075), (.116, .068), (.124, .0), (.115, .0), (.108, .060), (0., .066)]; V = np.array([(r_ * (1 + .020 * np.sin(a * 21) * (r_ > .110)) * np.cos(a), r_ * (1 + .020 * np.sin(a * 21) * (r_ > .110)) * np.sin(a), z) for r_, z in pr for a in th]); o = maille('capsule', V, [(i_ * 126 + j, i_ * 126 + (j + 1) % 126, (i_ + 1) * 126 + (j + 1) % 126, (i_ + 1) * 126 + j) for i_ in range(6) for j in range(126)], M_CAP); o.location = p or (0, 0, 0); o.rotation_euler = rot; return o
    def stylo(p, cap): e = vide('stylo'); tube('corps_s', [(0, -.55, 0), (0, .45, 0)], .034, M_SC, e); tube('encre', [(0, -.50, 0), (0, .30, 0)], .018, M_SB, e); tube('bouchon', [(0, .30, 0), (0, .68, 0)], .042, M_SB, e); tube('clip', [(0, .66, .045), (0, .36, .052)], .012, M_SB, e); tube('pointe', [(0, -.55, 0), (0, -.66, 0)], .014, M_SB, e); e.location = p; e.rotation_euler = (0, 0, cap); return e
    XY = lambda sx, sy, y0=-1.45: (sx * rq.normal() * .75, y0 + sy * rq.normal() * .6); evite = {'t_tresor': (0, -1.45, .24), 't_objets': (0, -1.60, .50), 't_vole': (-.15, -1.5, .3)}.get(PLAN, (9, 9, 0))
    def pos(sx=.95, sy=.75, tot=30):
        for _ in range(tot):
            x, y = XY(sx, sy)
            if math.hypot(x - evite[0], y - evite[1]) > evite[2] and y < .5: return x, y
        return x, y
    def fleur(p, k=1.): b = 6.28 * rq.random(); [bosse('petale', (.075 * k, .040 * k, .010), M_FL, None, (p[0] + .068 * k * math.cos(b + j * 1.2566), p[1] + .068 * k * math.sin(b + j * 1.2566), p[2]), (.15 * rq.normal(), -.38, b + j * 1.2566)) for j in range(5)]; bosse('coeur', (.020 * k,) * 3, M_CF, None, (p[0], p[1], p[2] + .012))
    nb = 1.45 if SC == 'voisin' else 1.
    for i in range(int(15 * nb)): x, y = pos(); a = 6.28 * rq.random(); plume_b().pose([(V3(x, y, zs(x, y) + .085), V3(math.cos(a), math.sin(a), .04), V3(.2 * rq.normal(), .2 * rq.normal(), 1), .45 + .35 * rq.random())])
    for i in range(int(44 * nb)): x, y = pos(); k = .050 + .022 * rq.random(); bosse('baie', (k, k, k * .95), BM, None, (x, y, zs(x, y) + k + .045))
    for i in range(int(16 * nb)): x, y = pos(); fleur((x, y, zs(x, y) + .09), 1 + .5 * rq.random())
    for i in range(int(6 * nb)): x, y = pos(); capsule((x, y, zs(x, y) + (.06 if i % 2 else .13)), (.2 * rq.normal() + (0 if i % 2 else math.pi), .2 * rq.normal(), 0))
    for i in range(3): x, y = pos(); a = 6.28 * rq.random(); L = .5 + .35 * rq.random(); z = zs(x, y) + .10; tube('paille_b', [(x, y, z), (x + L * .5 * math.cos(a), y + L * .5 * math.sin(a), z + .01), (x + L * math.cos(a), y + L * math.sin(a), z + .02)], .024, M_PA, None)
    ST = stylo((-.95, -1.95, zs(-.95, -1.95) + .10), .7) if PLAN != 't_objets' else None
else: feuilles(3400, .3, 12, (lambda x, y: math.hypot((x - .15) / 1.9, (y + 1.75) / 1.15) > 1.02) if FLA else lambda x, y: True)
# ---------------------------------------------------------------- forêt humide : fougères, troncs, sous-bois, voûte
M_VG = m_vegetal('vg', .40, .38); TA = [(.030, .080, .017), (.052, .120, .025), (.090, .160, .036), (.15, .20, .05)]; FO = [fronde(M_VG, rq, TA, 30, 1., .27) for _ in range(4)]; RA = [rameau(M_VG, rq, TA, 14, 1., (.26, .09), (.11, .08, .05), .25, .95) for _ in range(5)]; M_EL = mat_nu(m_mele('tronc_m', (.050, .046, .028), (.20, .180, .125)), .95); grain(M_EL, 4, .9); brume(M_EL)
for i in range(150 if not LEG else 40): a = 6.283 * rq.random(); r = 4.6 + 12 * rq.random(); x, y = r * math.cos(a), r * math.sin(a) + .8; libre(x, y, 3.0) and fougere(x, y, zs(x, y) - .05, 1.1 + 1.3 * rq.random(), FO, rq, 11)
for i in range(74): a = 6.283 * rq.random(); r = 7.5 + 30 * rq.random(); x, y = r * math.cos(a), r * math.sin(a) + .8; r_ = .22 + .75 * rq.random() ** 1.6; libre(x, y, 2.2) and tronc_([(x, y, -.6), (x + .15 * rq.normal(), y, 6), (x + .9 * rq.normal(), y, 22)], r_ * 1.35, r_, M_EL, 60, 24, .16)
for i in range(420 if not LEG else 110): a = 6.283 * rq.random(); r = 9 + 28 * rq.random(); x, y = r * math.cos(a), r * math.sin(a) + .8; libre(x, y, 3.4) and buisson(x, y, .4 + (11 if r > 15 else 2.2) * rq.random() ** 1.3, 1.9, 1.7, RA, rq, 20, 1.9)
for i in range(130 if not LEG else 30): a = 6.283 * rq.random(); r = 26 + 16 * rq.random(); buisson(r * math.cos(a), r * math.sin(a), 18 * rq.random(), 5, 5, RA, rq, 22, 4.2)
if FLA:
    M_EA = matiere('eau', (.022, .022, .014), .015, IOR=1.33, Specular_IOR_Level=.75); g = np.linspace(-1, 1, 200); X, Y = np.meshgrid(g * 3.0 + .15, g * 2.2 - 1.75, indexing='ij'); W_ = np.c_[X.ravel(), Y.ravel(), np.full(X.size, ZF)]; I = np.arange(40000).reshape(200, 200); EAU = peau('eau', W_, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), T1((.022, .022, .014), len(W_)), None, M_EA)
    for i in range(16): a = 6.283 * i / 16 + .2 * rq.normal(); k = .06 + .13 * rq.random() ** 2; x, y = .15 + 1.95 * math.cos(a) * (1 + .1 * rq.random()), -1.75 + 1.2 * math.sin(a) * (1 + .1 * rq.random()); (math.hypot(x, y + .6) > .7) and rocher(x, y, zs(x, y) + .02, k, M_EL, i)
if SC == 'branche':
    M_BR = realiste(matiere_attr('branche', .92, Specular_IOR_Level=.2), 4, 26, 60, .45, .9); PB = [(-6.5, 1.4, 2.3), (-2.6, .3, 2.72), (0, 0, 2.86), (2.6, .15, 3.02), (6.2, 1.2, 3.9)]; n, m = 700, 60; V = tuyau(PB, ([0, 1], [.24, .13]), n, m); C = np.repeat(bezier(PB, n), m, 0); W = V * A3(.5, 1.6, 1.6); V = C + (V - C) * (1 + .10 * bruit(W, 2.2, 3) - .08 * lisse(.16, .02, np.abs(bruit(V * A3(.22, 1, 1), 5, 8))))[:, None]; c = mil(V, A3(.055, .042, .032), A3(.20, .155, .115), .5 + .7 * bruit(W, 4, 1)); c = mx(c, mil(V, A3(.22, .24, .17), A3(.36, .38, .28), .5 + .6 * bruit(V, 11, 4)), .75 * lisse(.2, .45, bruit(V, 1.4, 11))); peau('branche', V, np.array(f_tuyau(n, m)), c, None, M_BR); CB = bezier(PB, 400)
    for x, s_ in ((-4.6, 1), (4.4, 1), (5.6, -1)): i = int(np.argmin(np.abs(CB[:, 0] - x))); b = CB[i]; tronc_([tuple(b), tuple(b + V3(.3, .3, .7 * s_)), tuple(b + V3(.9, .5, 1.7 * s_))], .07, .02, M_EL, 16, 8, .12); [pose_r(RA[j % 5], tuple(b + V3(.9, .5, 1.7 * s_) * (.4 + .12 * j)), rq.normal(size=3) + V3(.4, 0, .3 * s_), 1.5, rq) for j in range(6)]
# ---------------------------------------------------------------- lumière : soleil tamisé par la voûte
def soleil(force, coul, haut, az, ang=.012):
    so = bpy.data.lights.new('sol', 'SUN'); so.energy = force; so.color = coul; so.angle = ang; o = bpy.data.objects.new('sol', so); col.objects.link(o); d = -(dc * math.cos(az) + la * math.sin(az)) * math.cos(haut) - V3(0, 0, math.sin(haut)); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return d
SOIR = PLAN == 't_seul'; HS, AZ = (.55, .75) if SOIR else (.80, {'t_gros': 2.3, 't_fruit': 2.2, 't_objets': 1.2, 't_femelle': 2.1, 't_allee': 2.5, 't_vole': 1.9}.get(PLAN, 1.15)); ciel((.060, .078, .040), (.80, .95, .86), 1.25); ds = soleil(11., (1, .74, .46) if SOIR else (1, .90, .72), HS, AZ, .02)
for i in range(70 if not LEG else 20):   # voûte : ombres de feuillage sur la clairière, trouée au centre
    p = C0 - ds * (11 + 4 * rq.random()) + la * 5.5 * rq.normal() + dc * 5.5 * rq.normal(); q = p - C0; e = np.linalg.norm(q - ds * (q @ ds)); (e > 2.7 and p[2] > 5) and buisson(p[0], p[1], p[2], 1.0, .5, RA, rq, 7, 1.5)
lampe(tuple(C0 - dc * 4.6 - la * 3.8 + V3(0, 0, 5)), tuple(C0), 2.6, 330, (1, .95, .86)); lampe(tuple(C0 + dc * 5 + la * 3.6 + V3(0, 0, 5)), tuple(C0), 1.8, 420, (1, .92, .74)); lampe(tuple(C0 - dc * 3 + la * 5 + V3(0, 0, 3)), tuple(C0), 2.0, 150, (.70, .84, 1)); camera(PC, (6, 46))
if not LEG: cadre(RA, rq, PC['f'], dict(t_danse=[(-1.16, -1.15, 3)], t_pose=[(-1.18, 1.14, 3)], t_flaque=[(1.18, 1.16, 3)], t_allee=[(1.16, -1.16, 3)], t_part=[(-1.14, -1.12, 4)], t_seul=[(1.14, -1.12, 4), (-1.16, 1.10, 3)], t_branche=[(1.14, 1.12, 4)], t_duo=[(1.18, -1.16, 3)], t_vole=[(-1.18, 1.14, 3)]).get(PLAN, []), .30)
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); exec(open('jardinier.py').read()); FX = {}; T_ = jardinier('m') if PLAN != 't_femelle' else None; F_ = jardinier('f') if PC.get('f_') else None
if PLAN in ('t_danse', 't_duo', 't_vole'): FX['pl'] = plume_b()
if PLAN == 't_tresor': FX['cap'] = capsule()
if PLAN == 't_objets': FX['st'] = stylo((0, 0, 0), 0)
if PLAN == 't_fruit': FX['ba'] = [bosse('fruit', (.062, .062, .060), matiere('fruit', (.055, .018, .11), .25, Coat_Weight=.5, Subsurface_Weight=.2), None, (0, 0, 0)), bosse('jus', (.02, .02, .02), matiere('jus', (.09, .02, .10), .2, Coat_Weight=.5), None, (0, 0, 0))]
if PLAN in ('t_construit', 't_demolit', 't_peint'): FX['b'] = Fils(np.zeros((1, 8, 3)), .012 if PLAN != 't_peint' else .026, A3(.24, .16, .09) if PLAN != 't_peint' else A3(.10, .062, .040), M_BT, 'brin_bec')
if PLAN == 't_demolit': NJ = 11; FX['j'] = Fils(np.zeros((NJ, 8, 3)), .010, TB[rq.integers(5, size=NJ)], M_BT, 'jetes'); HJ = rq.random((NJ, 6))
if FLA: Repere(-.62, .72, -1.02, .1)
if PLAN == 't_part': Repere(-1.02, 1.02, -.75, 1.02)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT] + ([EAU] if FLA else [])
# ---------------------------------------------------------------- poses
def bec_(o, av=.20, ho=0): M = o.r.matrix_basis @ o.T.matrix_basis; return np.array(M @ Vector((0, -.225 - av, -.035 + ho))), np.array(M.to_3x3())
def mat_o(o): o.r.matrix_basis; bpy.context.view_layer.update(); return o
def tient_brin(X0, l, L, courbe=.05, k=8): u = np.linspace(-.35, .65, k)[:, None]; return X0 + l * u * L + V3(0, 0, -courbe * L) * u * u
sac = lambda t, *T: sum(E(t, (a, 0), (a + .09, v)) for a, v in T)   # coups de tête secs, comme un vrai oiseau
def marche(o, t, A, B, t0, v, **k):   # marche de A vers B à v unités/s ; pas calés sur la distance
    A, B = V3(*A, 0), V3(*B, 0); L = np.linalg.norm(B - A); d = min(L, max(0, t - t0) * v); p = A + (B - A) * d / L; cap = math.atan2((B - A)[0], -(B - A)[1]); m = 0 < d < L; ph = d / .533; k.setdefault('incl', .30); t_ = k.pop('tete', ((0, 0, 0), (.28, 0, 0))); b = .035 * math.sin(4 * math.pi * ph) if m else 0
    return dict(x=p[0], y=p[1], cap=cap, pas=ph if m else None, tete=((0, t_[0][1] + b, t_[0][2]), t_[1]), h=.70 + .012 * abs(math.sin(2 * math.pi * ph)) * m, **k)
def oiseau(o, t, x, y, cap, incl, pas=None, h=.70, z0=None, **k): au_sol(o, t, x, y, cap, incl, zs if z0 is None else (lambda a, b: z0), h=h, pas=pas, **k); bpy.context.view_layer.update()
def penche(k, rx=.0, ry=0, rz=0, **q): return dict(incl=.32 - .72 * k, h=.70 - .24 * k, tete=((0, -.10 * k, -.15 * k), (.28 + .40 * k + rx, ry, rz)), queue=(.02, .05 + .10 * k, 0), **q)
def kz(zt, x, y, cap, av=.0, z0=None):   # penché juste assez pour que la pointe du bec arrive à la hauteur zt
    a, b = 0., 1.4
    for _ in range(11): k = (a + b) / 2; oiseau(T_, 0, x, y, cap, z0=z0, **penche(k)); a, b = (k, b) if bec_(T_, av)[0][2] > zt else (a, k)
    return a
def pose(t):
    cg = cli(t, .9, 2.3)
    if PLAN == 't_danse':   # il répète : bonds, ailes qui claquent, plume bleue au bec
        b = [E(t, (a, 0), (a + .08, 1), (a + .30, 1), (a + .42, 0)) for a in (.25, .95, 1.65, 2.3)]; B = max(b); fr = math.sin(2 * math.pi * 11 * t) * B; x = -.75 + .30 * E(t, (.95, 0), (1.12, 1)) - .22 * E(t, (1.65, 0), (1.82, 1)); sa = .16 * sum(max(0, math.sin(math.pi * np.clip((t - a) / .18, 0, 1))) for a in (.95, 1.65)); oiseau(T_, t, x, -.65, 1.20, .30 + .14 * B, h=.68 + sa, tete=((0, -.05 * B, -.03 * B), (.30 - .20 * B, 0, .10 * math.sin(3 * t))), aile=.62 * B, batt=.62 * B + .28 * fr, gonfle=.07 * B, queue=(.05 + .30 * B, .05 + .35 * B, 0), bec=.12, clig=cg)
        if sa > .01: T_.pose  # les pattes suivent le bond (perchoir relevé ci-dessous)
    elif PLAN == 't_pose': oiseau(T_, t, **dict(marche(T_, t, (-2.6, -.75), (-.35, -.75), 0, 2.0, clig=cg, queue=(.02, .04, 0), tete=((0, 0, 0), (.28, .10 * sac(t, (1.75, 1)), sac(t, (1.4, .5), (1.85, -.75), (2.3, .5)))))))
    elif PLAN == 't_gros': r = sac(t, (.5, .30), (1.15, -.50), (1.9, .35)); oiseau(T_, t, -.05, -.45, .55, .34, tete=((0, 0, .01), (.28 + .08 * sac(t, (.8, 1), (1.5, -1)), .22 * r, r)), clig=cg, gonfle=.012 * math.sin(3 * t))
    elif PLAN == 't_branche':
        k = E(t, (.9, 0), (1.05, 1), (1.45, 1), (1.6, 0)); s_ = .05 * math.sin(2 * math.pi * 9 * t) * k; i = int(np.argmin(np.abs(CB[:, 0]))); b = CB[i] + V3(0, 0, .185); r = sac(t, (.35, .45), (.75, -.45), (1.9, -.55), (2.2, .4)); cap = -1.25; A_ = V3(math.sin(cap), -math.cos(cap), 0); La = V3(-A_[1], A_[0], 0); P = [(tuple(b + La * .07 * c * 0 + A_ * (.10 * c + .03)), tuple(-La), (0, 0, 1)) for c in (-1, 1)]; T_.pose(t, qz(cap) @ qx(-.50 - .05 * k), tuple(b + V3(0, 0, .60 + .015 * math.sin(2.1 * t))), tete=((0, 0, 0), (.44, .1 * r + s_, r)), aile=.10 * k, batt=.12 * k + s_, gonfle=.10 * k + .01, queue=(.02 + .15 * k, .02 + .06 * math.sin(6 * t) * k, s_), clig=cg, perchoir=P)
    elif PLAN == 't_flaque':   # il se penche, trempe le bec, secoue la tête
        k = E(t, (.25, 0), (.75, 1), (1.45, 1), (1.85, .15)); s_ = E(t, (1.9, 0), (2.0, 1), (2.4, 1), (2.55, 0)) * math.sin(2 * math.pi * 8 * t); d = .04 * math.sin(2 * math.pi * 3 * t) * E(t, (.7, 0), (.8, 1), (1.35, 1), (1.45, 0)); q = penche(k * KZ + d, ry=.55 * s_, rz=.25 * s_ + .25 * (1 - k) * math.sin(1.5 * t)); q['gonfle'] = .06 * E(t, (1.9, 0), (2.0, 1), (2.5, 0)); oiseau(T_, t, -.05, -.30, .10, clig=cg, z0=0., **q); p, _ = bec_(T_); X, Y = W_[:, 0], W_[:, 1]; V = W_.copy(); r = np.hypot(X - p[0], Y - p[1]); a = max(0, t - .72); f = max(0, 1 - max(0, t - 1.5) / 1.6) if t > .72 else 0; V[:, 2] += .0065 * f * np.sin(17 * r - 15 * a) * np.exp(-r * 1.1) * (r < 1.7 * a + .05) * lisse(0, .25, r) + .0012 * bruit(V * 1. + V3(.5 * t, 0, 0), 2.2, 3); bouge(EAU, V)
    elif PLAN == 't_construit':   # une brindille au bec, il la plante dans le mur
        k = E(t, (.85, 0), (1.25, 1)); se = .06 * math.sin(2 * math.pi * 6 * t) * E(t, (1.2, 0), (1.3, 1), (2.0, 1), (2.1, 0)); l_ = E(t, (2.15, 0), (2.35, 1)); m = marche(T_, t, (-3.2, .35), (-1.95, .85), 0, 1.75); q = penche(.42 * k - .5 * l_ * .5, rx=.1 + se); q.pop('h'); oiseau(T_, t, **dict(m, **dict(q, tete=((0, -.05 * k - .4 * se, 0), (q['tete'][1][0], .5 * se, .10 * math.sin(4 * t) * (1 - k) - .45 * l_)))), clig=cg, bec=.10 + .15 * l_); p, R = bec_(T_, .17); fix = V3(-1.02, 1.02, .52); l = V3(.75, .15, .62) if k > .5 else R @ V3(1, .1, .05)
        l0 = R @ V3(1, .1, .05); l1 = V3(.55, .20, .80); l = l0 * (1 - k) + l1 * k; l /= np.linalg.norm(l); FX['b'].pose((tient_brin(p * (1 - l_) + FX.get('fix', p) * l_, l, 1.35))[None])
        if t < 2.15: FX['fix'] = p.copy()
    elif PLAN == 't_allee': r = sac(t, (1.75, .55), (2.2, -.9)); oiseau(T_, t, **dict(marche(T_, t, (0, 3.6), (0, .55), 0, 1.75, clig=cg, tete=((0, 0, 0), (.28, .15 * r, r)))))
    elif PLAN == 't_tresor':   # il apporte une capsule, la pose, la pousse du bec
        k = E(t, (.15, 0), (.75, 1), (1.05, 1), (1.30, .55), (1.55, 1), (1.75, 1), (2.2, .1)); q = penche(k * KZ, rz=.20 * sac(t, (2.0, 1), (2.35, -2))); oiseau(T_, t, -1.05, -1.10, 1.25, clig=cg, bec=.20 + .35 * E(t, (.85, 0), (.95, 1), (1.3, 0)), **q); p, R = bec_(T_, .22); o = FX['cap']; z1 = zs(.05, -1.45) + .075
        if t < .90: FX['lache'] = (p.copy(), Matrix(R.tolist()).to_euler()); o.location = tuple(p + V3(0, -.05, -.05)); o.rotation_euler = (.5, .1, 0)
        else: f = E(t, (.90, 0), (1.0, 1)); a = FX.get('lache', (p, 0))[0] + V3(0, -.05, -.05); b = V3(a[0], a[1], z1); b = b + V3(.02, -.10, 0) * E(t, (1.5, 0), (1.62, 1)); o.location = tuple(a * (1 - f) + b * f); o.rotation_euler = (.5 * (1 - f) + .05, .1 * (1 - f) + .06, .5 * E(t, (1.5, 0), (1.62, 1)))
    elif PLAN == 't_objets':   # le stylo : il l'attrape, le tourne, le remet droit
        k = E(t, (.10, 0), (.55, 1), (.75, 1), (1.0, .72), (1.35, .72), (1.65, 1), (1.85, 1), (2.3, .15)); tr = E(t, (.95, 0), (1.45, 1)); q = penche(k * KZ, ry=.30 * tr * (1 - E(t, (1.9, 0), (2.2, 1))), rz=.10 - .22 * tr); oiseau(T_, t, 1.05, -1.25, -1.25, clig=cg, bec=.12 + .30 * E(t, (.35, 0), (.5, 1), (.62, 0)) + .3 * E(t, (1.75, 0), (1.85, 1), (2.2, 0)), **q); p, R = bec_(T_, .19); o = FX['st']; z1 = zs(.0, -1.6) + .095
        if t < .65: o.location = (BT[0], BT[1], z1); o.rotation_euler = (0, 0, .30)
        elif t < 1.72: FX['s1'] = p.copy(); o.location = (p[0], p[1], max(z1, p[2] - .02)); o.rotation_euler = (.12 * tr, 0, .30 + .75 * tr)
        else: s1 = FX.get('s1', p); o.location = (s1[0], s1[1], z1); o.rotation_euler = (0, 0, 1.05)
    elif PLAN == 't_fruit':   # il écrase une baie dans son bec
        m = .5 + .5 * math.sin(2 * math.pi * 3.2 * t); r = sac(t, (.7, -.25), (1.5, .30)); oiseau(T_, t, .05, -.40, .25, .34, tete=((0, 0, .02 * m), (.24 - .07 * m, .10 * r, r)), bec=.42 + .24 * m, clig=cg, gonfle=.01); p, R = bec_(T_, .222); a, b = FX['ba']; e = 1 - .22 * E(t, (0, 0), (2.4, 1)) - .10 * (1 - m); a.location = tuple(p + R @ V3(0, 0, -.008 + .008 * m)); a.scale = tuple(np.array((.080, .080, .078)) * V3(1.06 + .15 * (1 - m), 1, e)); a.rotation_euler = (1.2 * t, .3 * math.sin(5 * t), 0); b.location = tuple(p + R @ V3(.010, .035, -.050)); j = .5 + .5 * m; b.scale = (.026 * j, .05, .022 * j)
    elif PLAN == 't_peint':   # pinceau d'écorce au bec, il frotte les brindilles de haut en bas
        w = math.sin(2 * math.pi * 1.35 * t); v = .5 + .5 * math.sin(2 * math.pi * .42 * t + .5); oiseau(T_, t, -.05, .72, -.92, .40 + .10 * w * .6 + .12 * v, tete=((0, -.05, .02 * w), (.20 - .26 * w, .12 * w, .12 + .05 * math.sin(3 * t))), bec=.16, clig=cg); p, R = bec_(T_, .20); l = R @ V3(.30, -1., -.12); FX['b'].pose((p + l / np.linalg.norm(l) * np.linspace(-.10, .24, 8)[:, None] + V3(0, 0, -.03) * np.linspace(0, 1, 8)[:, None] ** 2)[None])
    elif PLAN == 't_vole':   # chez le voisin : il attrape une plume bleue et file
        if t < 1.25: k = E(t, (.10, 0), (.50, 1), (.75, 1), (1.05, 0)); q = penche(k * KZ, rz=-.5 * sac(t, (1.10, 1))); oiseau(T_, t, -1.05, -.90, 1.0, clig=cg, bec=.15 + .4 * E(t, (.3, 0), (.45, 1), (.6, 0)), **q)
        else: oiseau(T_, t, **marche(T_, t, (-1.05, -.90), (-5.4, -1.6), 1.42, 3.4, incl=.22, clig=0, bec=.12)) if t > 1.55 else oiseau(T_, t, -1.05, -.90, 1.0 - 2.41 * E(t, (1.25, 0), (1.55, 1)), .30, clig=0, bec=.12)
        p, R = bec_(T_, .15)
        if t < .62: FX['pl'].pose([(BT - V3(.30, 0, 0) * 1. + V3(0, 0, -.02), V3(1, -.12, .02), V3(0, 0, 1), .62)])
        else: l = R @ V3(1, .22, -.10); FX['pl'].pose([(p - l * .26, l, R @ V3(0, -.4, 1), .62)])
    elif PLAN == 't_demolit':   # il arrache les brindilles du mur et les jette derrière lui
        T0 = .85; n = int(t // T0); u = (t % T0) / T0; k = E(u, (0, 0), (.22, 1), (.40, 1), (.62, 0)); ti = .10 * math.sin(2 * math.pi * 9 * t) * E(u, (.2, 0), (.26, 1), (.36, 1), (.42, 0)); j = E(u, (.42, 0), (.66, 1), (.9, 1), (1., 0)); oiseau(T_, t, 1.95, .42, -math.pi / 2 - .45, .34 - .18 * k + .10 * j, h=.70 - .02 * k, tete=((0, -.12 * k + .10 * j + .4 * ti, .02 * j), (.34 - .10 * j, ti, .15 * k + .85 * j)), bec=.14 + .3 * E(u, (.72, 0), (.80, 1), (1, 0)), clig=cg); p, R = bec_(T_, .18); l0 = V3(-.45, .25, .85); l1 = R @ V3(1, 0, .1); s_ = E(u, (.40, 0), (.62, 1)); l = l0 * (1 - s_) + l1 * s_; l /= np.linalg.norm(l); vis = u < .76; FX['b'].pose((tient_brin(p, l, 1.25) if vis else tient_brin(V3(0, 0, -5), l, 1.))[None]); X = []
        for i in range(NJ):   # brindilles tombées : lâchées une à une, ou déjà au sol
            h = HJ[i]; tl = (i // 2 + .76) * T0 if i < 6 else -9; a = max(0, t - tl); s0 = V3(2.35 + .25 * h[0], -.25 + .3 * h[1], 1.12); ve = V3(.9 + .9 * h[2], -.9 * h[3], .9); q = s0 + ve * a - V3(0, 0, 4.2) * a * a if i < 6 else V3(1.5 + 1.5 * h[0], -.6 + 1.6 * h[1], .06); an = 6.28 * h[4] + (3.5 * a if q[2] > .08 else 0); z = max(.07, q[2]); q[2] = z
            if i < 6 and z <= .07: tb = (ve[2] + math.sqrt(ve[2] ** 2 + 16.8 * (s0[2] - .07))) / 8.4; q = s0 + ve * tb; q[2] = .07; an = 6.28 * h[4] + 3.5 * tb
            l = V3(math.cos(an), math.sin(an), .4 * math.sin(5 * a) if z > .1 else .02); X.append(tient_brin(q if (i >= 6 or t >= tl) else V3(0, 0, -5), l, .8 + .5 * h[5]))
        FX['j'].pose(X)
    elif PLAN == 't_femelle': r = sac(t, (.35, .55), (.95, -.95), (1.5, .75), (2.1, -.35)); oiseau(F_, t, .0, .70, -.18, .42 + .03 * math.sin(2 * t), tete=((0, 0, .02), (.36 + .12 * sac(t, (.7, 1), (1.3, -1)), .22 * r, r)), clig=cg)
    elif PLAN == 't_duo':   # elle regarde depuis l'allée, il danse
        b = [E(t, (a, 0), (a + .08, 1), (a + .34, 1), (a + .46, 0)) for a in (.15, .85, 1.55, 2.2)]; B = max(b); fr = math.sin(2 * math.pi * 11 * t) * B; w = .22 * math.sin(2 * math.pi * .7 * t); oiseau(T_, t, -.85 + w * .6, -1.05, 2.05 + .3 * w, .28 + .14 * B, h=.68 + .03 * B, tete=((0, -.05 * B, -.04 * B), (.30 - .18 * B, .25 * w, .10)), aile=.62 * B, batt=.62 * B + .28 * fr, gonfle=.08 * B, queue=(.05 + .35 * B, .05 + .40 * B, 0), bec=.12, clig=cg); r = sac(t, (.5, .4), (1.2, -.5), (1.95, .35)); oiseau(F_, t + .4, .08, .95, -.25, .44, tete=((0, 0, .02), (.36, .2 * r, -.25 + r)), clig=cli(t, 1.3, 2.5))
    elif PLAN == 't_part':   # elle s'en va ; il reste là
        r = sac(t, (1.05, -.30), (1.45, -.45), (2.1, .5)); oiseau(T_, t, -1.75, -.75, 1.05 + .5 * E(t, (1.1, 0), (1.3, 1)), .32 + .05 * E(t, (1.0, 0), (1.2, 1)), tete=((0, 0, .02), (.28 - .10 * E(t, (1.0, 0), (1.3, 1)), 0, -r)), bec=.0, clig=cg); td = .62; v = t - td
        if v < 0: k = E(t, (.42, 0), (.60, 1)); oiseau(F_, t, .15, .45, .75, .34 + .10 * k, h=.70 - .16 * k, tete=((0, 0, 0), (.30, 0, -.4 + .4 * E(t, (.2, 0), (.35, 1)))), aile=.25 * k, batt=.5 * k)
        else: f = 2 * math.pi * 8.5 * v; s_ = 3.4 * v + 1.2 * v * v; cap = .75 + .35 * min(1, v); d = V3(math.sin(cap), -math.cos(cap), 0); z = .54 + 1.9 * v + .4 * v * v; p = V3(.15, .45, 0) + d * s_; o_ = E(v, (0, .25), (.10, 1)); F_.pose(t, qz(cap) @ qx(-.45 + .15 * min(1, v)), (p[0], p[1], z + .05 * math.sin(f + 2)), aile=o_, batt=.22 + .72 * math.cos(f), bout=.60 * math.sin(f), tete=((0, 0, 0), (.30, 0, 0)), queue=(.35, .02, 0), perchoir=None); bpy.context.view_layer.update()
    elif PLAN == 't_seul': r = sac(t, (.6, .6), (1.3, -.9), (2.0, .5)); oiseau(T_, t, -.55, -.60, .55, .34, tete=((0, 0, 0), (.28 + .15 * E(t, (1.4, 0), (1.7, 1)), .1 * r, r)), clig=cg)
    if 'pl' in FX and PLAN != 't_vole': p, R = bec_(T_, .15); l = R @ V3(1, .25, -.12); l /= np.linalg.norm(l); FX['pl'].pose([(p - l * .24, l, R @ V3(0, -.5, 1), .58)])
KZ = {'t_flaque': lambda: kz(ZF - .02, -.05, -.30, .10, -.02, 0.), 't_tresor': lambda: kz(.17, -1.05, -1.10, 1.25), 't_objets': lambda: kz(.11, 1.05, -1.25, -1.25), 't_vole': lambda: kz(.12, -1.05, -.90, 1.0)}.get(PLAN, lambda: 1.)(); BT = bec_(T_, .15)[0] if T_ else None; print('KZ', round(KZ, 3), [round(float(z), 2) for z in bec_(T_, 0)[0]] if T_ else '')
AV2 = set(o.name for o in bpy.data.objects); pose(0. if MODE == 'animal' else 40 / 24); ACTEURS += [o for o in bpy.data.objects if o.name not in AV2]
rendu(pose, ACTEURS, ombre=.45, marge=.07)
