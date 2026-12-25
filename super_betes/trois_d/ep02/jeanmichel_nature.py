# Jean-Michel le coucou et la rousserolle, dans la roselière : python jeanmichel_nature.py sortie/ plan mode images
from oiseau_base import *
from peaux import *
from nature import *
import studio, sys as _s
exec(open('plume_fine.py').read())
N_ = dict(mi='nid', m='jour'); B_ = dict(mi='bord', m='matin'); AR = ((0, -1.6, 1.4),)
PLANS = dict(
 c_nid=dict(N_, cl='moyen', p=(-1.6, -8.8, 3.55), c=(.06, 0, 2.32), f=104, d=.075, fl=(.1, -.2, 2.4), s=11, act='Ro', oe=4),
 c_oeufs=dict(N_, cl='gros', p=(-1.1, -3.4, 5.9), c=(0, -.02, 2.02), f=150, d=.05, fl=(0, -.05, 1.98), s=11, act='of', oe=4, ks=.8),
 c_couve=dict(N_, cl='gros', p=(-3.0, -7.4, 2.9), c=(-.04, 0, 2.34), f=132, d=.06, fl=(-.1, -.15, 2.4), s=11, act='R', oe=0),
 c_part=dict(N_, cl='moyen', p=(-.6, -9.4, 2.8), c=(-.42, 0, 2.42), f=84, d=.08, fl=(-.3, -.1, 2.4), s=11, act='R', oe=4),
 c_arrive=dict(N_, cl='moyen', p=(-.4, -11.5, 2.7), c=(.35, 0, 2.45), f=76, d=.08, fl=(.1, -.2, 2.5), s=11, act='F', oe=4, q0=.95, co=((2.2, .3, 1.5),)),
 c_pond=dict(N_, cl='moyen', p=(-1.8, -9.6, 3.1), c=(.12, 0, 2.38), f=94, d=.075, fl=(-.1, -.25, 2.5), s=11, act='Fo', oe=3),
 c_retour=dict(N_, cl='moyen', p=(-1.2, -9.0, 2.75), c=(-.22, 0, 2.42), f=94, d=.075, fl=(-.3, -.1, 2.5), s=11, act='R', oe=4),
 c_compte=dict(N_, cl='gros', p=(-1.9, -5.2, 4.9), c=(.05, .02, 2.14), f=128, d=.065, fl=(.05, -.1, 2.1), s=11, act='R', oe=4),
 c_poussin=dict(N_, cl='gros', p=(-.9, -2.5, 5.7), c=(.0, -.01, 2.0), f=165, d=.045, fl=(.02, -.06, 2.05), s=11, act='P', oe=3),
 c_pousse=dict(N_, cl='gros', p=(.9, -4.3, 4.5), c=(-.10, -.02, 2.10), f=138, d=.05, fl=(-.12, -.1, 2.12), s=11, act='Po', oe=2),
 c_chute=dict(N_, cl='gros', p=(-1.2, -8.2, 2.62), c=(-.18, 0, 2.02), f=128, d=.06, fl=(-.3, -.12, 2.1), s=11, act='Po', oe=0),
 c_seul=dict(N_, cl='gros', p=(-1.6, -4.2, 4.6), c=(0, -.02, 2.05), f=145, d=.05, fl=(0, -.1, 2.06), s=11, act='P', oe=0),
 c_apporte=dict(N_, cl='gros', p=(-1.0, -8.4, 2.9), c=(-.72, 0, 2.78), f=130, d=.06, fl=(-.8, -.1, 2.8), s=12, act='Rd', oe=0, q0=1.8),
 c_geant=dict(N_, cl='moyen', p=(-.6, -9.2, 2.85), c=(-.12, 0, 2.55), f=88, d=.075, fl=(0, -.2, 2.55), s=11, act='JRd', oe=0),
 c_tete=dict(N_, cl='moyen', p=(1.6, -9.0, 3.1), c=(-.02, 0, 2.66), f=92, d=.075, fl=(0, -.2, 2.7), s=11, act='JRd', oe=0, contre=-1),
 c_bec=dict(N_, cl='gros', p=(-4.6, -6.0, 3.15), c=(-.22, -.18, 2.74), f=150, d=.055, fl=(-.3, -.35, 2.8), s=11, act='J', oe=0),
 c_jette=dict(N_, cl='moyen', p=(-1.0, -8.0, 3.5), c=(.16, 0, 2.28), f=100, d=.075, fl=(.1, -.2, 2.35), s=11, act='Ro', oe=3),
 c_perche=dict(B_, cl='moyen', p=(-1.7, -9.4, 2.9), c=(.30, 0, 2.70), f=76, d=.07, fl=(0, -.2, 2.9), s=21, act='C'),
 c_portrait=dict(B_, cl='gros', p=(-4.4, -5.6, 3.2), c=(-.28, -.25, 3.12), f=160, d=.05, fl=(-.3, -.45, 3.1), s=22, act='C'),
 c_chante=dict(B_, cl='moyen', p=(.3, -10.2, 2.85), c=(.10, 0, 2.78), f=80, d=.07, fl=(-.1, -.1, 2.9), s=23, act='C', contre=-1),
 c_guette=dict(B_, cl='gros', p=(1.3, -7.6, 2.75), c=(.0, -.1, 2.94), f=128, d=.055, fl=(0, -.4, 3.0), s=24, act='F', m='jour'),
 c_dos=dict(B_, cl='moyen', p=(2.0, -6.4, 4.7), c=(.25, 3.0, 1.95), f=46, d=.05, fl=(.1, .1, 2.9), s=25, act='F', m='jour', q0=6.),
 c_vol=dict(B_, cl='large', p=(0, -14, 2.4), c=(0, 0, 2.9), f=48, d=.05, fl=(0, 0, 3.0), s=26, act='C', br=0),
 c_vole=dict(B_, cl='moyen', p=(0, -13, 2.6), c=(0, 0, 2.9), f=60, d=.06, fl=(0, 0, 3.0), s=27, act='Fo', br=0, m='jour', contre=-1),
 c_loin=dict(B_, cl='large', p=(1.2, -13.5, 2.6), c=(.1, 0, 2.95), f=50, d=.05, fl=(0, 0, 2.9), s=28, act='C', m='soir', q0=16.),
 c_afrique=dict(mi='afrique', m='soir', cl='moyen', p=(-1.6, -11.5, 2.35), c=(.25, 0, 2.80), f=70, d=.06, fl=(0, -.2, 2.9), s=42, act='C', az=.62, recul=4),
 c_afriqueg=dict(mi='afrique', m='soir', cl='gros', p=(-4.2, -6.2, 3.1), c=(-.20, -.2, 3.0), f=140, d=.05, fl=(-.25, -.45, 3.1), s=43, act='C', az=.8, recul=4))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ACT = PC['act']; NID = PC['mi'] == 'nid'; D = np.random.default_rng(11); rq = np.random.default_rng(PC['s'])
import etang
from etang import RT, ZB, oeuf, demoiselle, tige_v
TI = [(-.29, .31), (.31, .29), (.0, .425)]; oeufs_ = []
if PC['mi'] == 'afrique':
    import kalahari
    relief = kalahari.terrain(PC); M_B, RA_, RB_, dc_, la_ = kalahari.decor(PC, relief, rq); PB = [(-3.4, .7, 1.9), (-1.9, .28, 2.14), (-.7, .03, 2.22), (.5, 0, 2.28), (1.7, .14, 2.42), (3.0, .3, 2.80)]; b_ = lambda P, a, b, n=60, m=26, g=1: kalahari.bois_sec(P, a, b, n, m, M_B, g); b_(PB, .14, .050, 240 if not kalahari.LEG else 60, 40); b_([(-1.9, .28, 2.14), (-2.2, .6, 2.8), (-2.0, .9, 3.5)], .055, .012, 60, 14, 3); b_([(1.7, .14, 2.42), (2.0, .4, 2.9), (1.9, .7, 3.4)], .036, .008, 60, 12, 4)
    for k in range(26 if not kalahari.LEG else 8): q = bezier(PB, 200)[rq.integers(140, 200)] if k % 2 else bezier([(-1.9, .28, 2.14), (-2.2, .6, 2.8), (-2.0, .9, 3.5)], 60)[rq.integers(25, 60)]; pose_r(RB_[rq.integers(5)], tuple(q), (rq.normal(), rq.normal() * .6, .6 + .5 * rq.random()), .40 + .25 * rq.random(), rq)
    class _B:
        C = bezier(PB, 400)
        def rep(s, x): i = np.argmin(np.abs(s.C[:, 0] - x)); return s.C[i] + V3(0, 0, .092)
    BR_ = _B()
else:
    M_R, M_RS, dc_, la_ = etang.decor(PC, rq)
    if NID:
        for i, (x, y) in enumerate(TI): tige_v(x, y, M_RS if i != 1 else M_R, rq, sec=i != 1, pen=((-.02, .01), (.025, .0), (.0, .02))[i])
        if ACT[0] in 'RJ' and PLAN in ('c_apporte', 'c_geant', 'c_retour'): tige_v(-.93, -.06, M_R, rq, pen=(-.012, .01), r=.036)
        _av = set(o.name for o in bpy.data.objects); etang.nid(M_RS, rq, TI); NID_ = set(o.name for o in bpy.data.objects) - _av
        POS = [(-.075, .055, .5), (.085, .060, -.6), (.075, -.085, -2.3), (-.085, -.080, 2.4)]
        for i in range(PC['oe']): x, y, a = (POS if PLAN != 'c_poussin' else [(.095, .070, .5), (.110, -.075, -.9), (.0, .165, 1.7)])[i]; o = oeuf(1., 3 + 7 * i, i == 2 and PLAN not in ('c_pousse', 'c_poussin')); o.location = (x, y, ZB - .262 + .012 * (i == 2)); o.rotation_euler = (.16, .1 * (i - 1), a); oeufs_.append(o)
    elif PC.get('br', 1):   # vieille branche de saule couverte de lichen, rameaux feuillus
        from mante import Branche
        PB = [(-4.4, .8, 1.70), (-2.6, .35, 2.02), (-1.2, .06, 2.16), (.0, 0, 2.22), (1.3, .08, 2.32), (2.8, .4, 2.62), (4.4, .9, 3.2)]; BRA = Branche(PB, ([0, .5, 1], [.17, .115, .07]), 7, 420); M_VG = m_vegetal('vg_p', .42, .42, False); RM = [rameau(M_VG, rq, [(.12, .19, .050), (.17, .24, .070), (.22, .27, .10)], 22, 1., (.27, .032), (.24, .20, .10), .40, .72) for _ in range(5)]
        class _B:
            def rep(s, x): return BRA.rep(BRA.abs(x), 0.)[0]
        BR_ = _B(); PR = [[(-2.6, .35, 2.05), (-2.9, .5, 2.8), (-2.6, .8, 3.5), (-3.0, .9, 4.2)], [(2.6, .35, 2.6), (3.0, .2, 3.2), (3.5, .3, 3.7)], [(3.2, .5, 2.75), (3.5, .1, 2.6), (4.2, -.2, 2.3)]]; import kalahari
        M_BR = realiste(matiere_attr('ecorce_p', .85), 3, 24, 60, .3, .8)
        for i, P in enumerate(PR):
            kalahari.bois_sec(P, .045, .010, 50, 14, M_BR, i + 2); C = bezier(P, 60)
            for j in range(13): pose_r(RM[rq.integers(5)], tuple(C[rq.integers(14, 60)]), (rq.normal(), rq.normal() * .7, .1 + .5 * rq.random()), .60 + .35 * rq.random(), rq)
def degage(P0, C0, demi):   # retire les feuilles entières qui passent entre la caméra et les œufs
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    import bmesh; bpy.context.view_layer.update(); P0, C0 = np.array(P0, float), np.array(C0, float); ax = C0 - P0; L = np.linalg.norm(ax); ax /= L; nb = 0
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not len(o.data.vertices) or o.name in NID_ or o in oeufs_: continue
        n = len(o.data.vertices); v = np.empty(n * 3, 'f'); o.data.vertices.foreach_get('co', v); M = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        d = (v - P0) @ ax; r = np.linalg.norm(v - P0 - d[:, None] * ax, axis=1); mal = (d > .02) & (d < L) & (r < demi * d / L + .02)
        if not mal.any(): continue
        e = np.empty(len(o.data.edges) * 2, 'i'); o.data.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); _, c = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)), directed=False)
        ote = np.isin(c, np.unique(c[mal])); nb += len(np.unique(c[mal])); o.data = o.data.copy(); b = bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.verts[i] for i in np.where(ote)[0]], context='VERTS'); b.to_mesh(o.data); b.free()
    print('DEGAGE', nb, 'feuilles', flush=True)
if PLAN in ('c_oeufs', 'c_poussin'): degage(PC['p'], PC['c'], .42)
AVANT = set(o.name for o in bpy.data.objects); exec(open('oisillon.py').read()); exec(open('coucou_modele.py').read())
C_ = OiseauK(FEME if 'F' in ACT else COUC, 1., ((.62, .16, .05), (.62, .34, .05)), .20) if ('C' in ACT or 'F' in ACT) else None
R_ = OiseauK(ROUS, .46, ((.70, .34, .10), (.62, .38, .14)), .22) if 'R' in ACT else None
J_ = OiseauK(JEUN, .80, ((.86, .17, .018), (.88, .46, .06)), .50) if 'J' in ACT else None
P_ = Oisillon(1.0) if 'P' in ACT else None
OE = oeuf(1., 17, PLAN == 'c_jette') if 'o' in ACT and PLAN != 'c_oeufs' else None
DM, DA = demoiselle(1.) if 'd' in ACT else (None, None)
if 'f' in ACT:   # fourmi qui longe le bord
    FO_ = vide('fourmi'); MF_ = matiere('fourmi', (.020, .010, .007), .30); bosse('a', (.0075, .012, .0075), MF_, FO_, (0, .018, .010)); bosse('t', (.0042, .008, .005), MF_, FO_, (0, .002, .010)); bosse('h', (.0062, .0068, .0055), MF_, FO_, (0, -.013, .011)); FP = []
    for c in (-1, 1):
        for y in (-.004, .001, .006): e = vide('fp', FO_); e.location = (c * .003, y, .009); tube('p', [(0, 0, 0), (c * .012, y * 1.6, .007), (c * .021, y * 3.2, -.009)], .0011, MF_, e); FP.append(e)
        tube('an', [(c * .003, -.018, .013), (c * .009, -.026, .018), (c * .010, -.035, .012)], .0009, MF_, FO_)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
# ---------------------------------------------------------------- jeu
qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); bord = lambda a, r=RT: V3(r * math.cos(a), r * math.sin(a), ZB + .008)
def saut(t, *K):   # la tête d'un oiseau bouge par à-coups
    v = K[0][1]
    for b, y in K[1:]: e = E(t, (b, 0), (b + .09, 1)); v = y * e + v * (1 - e)
    return v
def pied(o, t, P, T, av, up, lac, inc, leg=.22, ec=.11, avance=0., roul=0., **k):   # posé : P point d'appui, T direction qui écarte les pattes
    P, T, up = (np.array(x, float) for x in (P, T, up)); q = qz(lac) @ qy(roul) @ qx(-inc); K = o.k; s_ = 1 if T @ np.array(q @ Vector((1, 0, 0))) > 0 else -1; hp = np.array(q @ Vector((0, o.sp['hanche'][1], o.sp['hanche'][2]))) * K; fo = V3(math.sin(lac), -math.cos(lac), 0); pos = P + up * leg * K - hp + fo * avance * K + V3(0, 0, .010 * K * math.sin(2.1 * t)); o.pose(t, q, pos, perchoir=[(P + T * ec * K * s_ * c, av, up) for c in (-1, 1)], **k); o.q, o.pos = q, pos; return q, pos
def branche(t, lac, inc, x=0., tr=0., le=0., pen=0., bec=0., **k):   # coucou perché sur la branche
    av = V3(.25 * math.sin(lac), -math.copysign(1, math.cos(lac)), 0); k.setdefault('queue', (.02, .04 + .02 * math.sin(1.9 * t), 0)); k.setdefault('clig', cli(t, 1.72, 3.1)); pied(C_, t, BR_.rep(x), (1, 0, .03), av, (0, 0, 1), lac, inc, tete=((0, .01, .01), (inc * .82 + le + .02 * math.sin(1.7 * t), .10 * tr + pen, tr)), bec=bec, **k)
def en_vol(o, t, pos, lac, tang=.10, roul=0., f=4.4, amp=.55, haut=.05, tete=0., **k): w = 2 * math.pi * f * t; b = math.sin(w); o.q, o.pos = qz(lac) @ qy(roul) @ qx(-tang), V3(*pos) + V3(0, 0, -.035 * b * o.k); o.tt = ((0, -.02, -.02), (tang * .7 + tete, 0, 0)); o.pose(t, o.q, o.pos, tete=o.tt, aile=1, batt=haut + amp * b, bout=.34 * math.sin(w - .95), queue=(k.pop('ev', .05), k.pop('qu', -.02), 0), **k)
def au_bec(o, M_, tete, l=(0, -.47, -.06), rot=(0, 0, 0)): p = o.point(o.q, o.pos, tete, l); M_.location = p; M_.rotation_mode = 'QUATERNION'; M_.rotation_quaternion = o.q @ Euler(tete[1]).to_quaternion() @ Euler(rot).to_quaternion(); return p
def bat(t, a=.5):
    for i, (w, c) in enumerate(DA): w.rotation_euler = (0, -c * (.75 + a * math.sin(2 * math.pi * 9 * t + i)), -c * .55)
def rouss(t, P, T, av, lac, inc, tr=0., le=0., pen=0., up=(0, 0, 1), base=None, **k): te = ((0, 0, 0), ((inc * .85 if base is None else base) + le, .10 * tr + pen, tr)); k.setdefault('queue', (.03, .05 + .06 * max(0, math.sin(5.3 * t)) ** 6, 0)); k.setdefault('clig', cli(t, 1.3, 2.9)); pied(R_, t, P, T, av, up, lac, inc, tete=te, **k); R_.tt = te
def tige(t, x, y, z, lac, inc, **k): o = V3(-math.sin(lac), math.cos(lac), 0); la = V3(math.cos(lac), math.sin(lac), 0); rouss(t, V3(x, y, z) + o * .034, (0, 0, 1), la, lac, inc, up=o, leg=-.06, ec=.17, **k)
def pose(t): globals()['_' + PLAN](t)
def _c_nid(t): rouss(t, bord(.10), (0, 1, 0), (-1, 0, 0), -1.30, .18, saut(t, (0, -.1), (.9, .25), (1.9, -.35), (2.7, .1)), saut(t, (0, .72), (1.9, .10), (2.7, .75)), .0); OE.location = (0, 0, -9)
def _c_oeufs(t):
    a = -2.5 + .30 * t; p = bord(a, .385); FO_.location = p + V3(0, 0, .030 + .006 * math.sin(9 * t)); FO_.rotation_euler = (0, 0, a + math.pi)
    for i, e in enumerate(FP): e.rotation_euler = (0, 0, .35 * math.sin(2 * math.pi * 5 * t + math.pi * (i % 2)))
def _c_couve(t): te = saut(t, (0, .3), (.8, -.25), (1.7, .15), (2.8, .5)); R_.r.rotation_mode = 'QUATERNION'; q = qz(-1.15) @ qx(-.10); R_.pose(t, q, V3(.02, 0, ZB + .085 + .004 * math.sin(2 * t)), tete=((0, .02, -.02), (.06 + saut(t, (0, 0), (1.7, .14), (2.8, -.05)), .08 * te, te)), queue=(.02, .30, 0), perchoir=[((c * .05, .05, ZB - .22), (0, -1, 0), (0, 0, 1)) for c in (-1, 1)], gonfle=.035, clig=cli(t, 1.2, 2.4))
def _c_part(t):   # elle regarde autour, se tasse et s'envole
    if t < 1.18: a = E(t, (.92, 0), (1.12, 1)); rouss(t, bord(math.pi), (0, 1, 0), (-1, 0, 0), -1.62, .30 - .22 * a, saut(t, (0, .4), (.5, -.3), (.85, 0)), 0., leg=.22 - .09 * a, avance=.10 * a)
    else: v = t - 1.18; en_vol(R_, v + .03, bord(math.pi) + V3(-.10 - 2.0 * v - 1.6 * v * v, -.25 * v, .16 + 1.35 * v - .5 * v * v), -1.62, .42 - .25 * min(1, v), f=11, amp=.85, haut=.15, ev=.12)
def _c_arrive(t):   # la femelle arrive, freine et se pose sur le nid
    P1 = V3(.40, -.05, ZB + .43); P0 = V3(5.4, .1, 3.5); u = min(1, t / 1.15)
    if t < 1.18: e = 1 - (1 - u) ** 1.6; fr = lisse(.55, .95, u); en_vol(C_, t, P0 + (P1 - P0) * V3(e, e, 1 - (1 - e) ** 1.3), -1.52, .05 + .62 * fr, f=4.2 + 2.6 * fr, amp=.42 + .35 * fr, haut=.10 + .12 * fr, ev=.05 + .35 * fr, qu=.15 * fr)
    else: k = E(t, (1.18, 1), (1.55, 0)); x, h = sautille(t, 2.55, 2.80, .30, -.27); femelle(t, .22 + .30 * k, saut(t, (0, 0), (1.7, .35), (2.3, -.10)), saut(t, (0, 0), (1.75, .35), (2.4, 0)), x=x, sa_=h, aile=k, batt=.5 * k, queue=(.05 + .30 * k, .05 + .1 * k, 0))
def femelle(t, inc, tr=0., le=0., leg=.20, x=.30, sa_=0., G=None, kg=0., **k):   # x : place des pattes sur le nid ; G : point visé par le bec
    te = ((0, .01, 0), (inc * .85 + le, .08 * tr, tr)); q = qz(-1.50) @ qx(-inc); hp = np.array(q @ Vector((0, .10, -.19))); P = V3(x, -.05, ZB + .012); pos = P + V3(0, 0, leg + .5 * sa_) - hp + V3(0, 0, .010 * math.sin(2.1 * t))
    if G is not None: pos = pos + (G - C_.point(q, pos, te, (0, -.42, -.075))) * kg
    C_.pose(t, q, pos, tete=te, perchoir=[(P + V3(0, c * .24 * (1 if abs(x) < .32 else .8), .5 * sa_), (-1, 0, 0), (0, 0, 1)) for c in (-1, 1)], **k); C_.q, C_.pos, C_.tt = q, pos, te
def sautille(t, a, b, x0, x1): e = E(t, (a, 0), (b, 1)); return x0 + (x1 - x0) * e, .16 * math.sin(math.pi * e)
def _c_pond(t):   # croupion au-dessus de la coupe, elle pond ; puis elle recule, prend un œuf et se redresse
    ta = E(t, (.2, 0), (.6, 1), (1.6, 1), (1.85, 0)); fr = .02 * math.sin(2 * math.pi * 6 * t) * ta; x, h = sautille(t, 1.95, 2.20, -.27, .30); pr = E(t, (2.45, 0), (2.75, 1), (2.98, 1), (3.35, 0)); be = E(t, (2.5, 0), (2.7, .95), (2.86, .95), (2.98, .62)); femelle(t, .16 - .04 * ta - .50 * pr, saut(t, (0, .3), (.8, -.2), (1.5, .25), (2.3, 0)) * (1 - pr), .70 * pr + .05, leg=.20 - .13 * ta, x=x, sa_=h, G=V3(-.05, -.04, ZB - .16), kg=pr, bec=be, gonfle=.03 * ta, queue=(.10 * ta, .06 - .10 * ta + fr, fr))
    if t >= 2.92: au_bec(C_, OE, C_.tt, (0, -.42, -.075), (.3, 0, 1.45))
    else: OE.location = (-.06, -.04, ZB - .235); OE.rotation_mode = 'QUATERNION'; OE.rotation_quaternion = qz(1.2)
def _c_retour(t):   # accrochée à une tige, elle saute sur le bord du nid
    if t < .95: tige(t, -.93, -.06, 2.42, 1.62, .95, tr=saut(t, (0, -.7), (.45, -.2)), le=.0)
    elif t < 1.20: u = (t - .95) / .25; P0, P1 = V3(-1.06, -.06, 2.56), bord(math.pi) + V3(.02, 0, .20); en_vol(R_, t, P0 + (P1 - P0) * u + V3(0, 0, .16 * math.sin(math.pi * u)), 1.60, .55 - .3 * u, f=9, amp=.75, haut=.25, ev=.15)
    else: rouss(t, bord(math.pi), (0, 1, 0), (1, 0, 0), 1.42, .16, saut(t, (0, -.1), (1.9, -.4), (2.6, .15)), saut(t, (0, .1), (1.45, .75), (1.9, .55), (2.6, .80), (3.4, .1)))
def _c_compte(t): rouss(t, bord(.55), (-math.sin(.55), math.cos(.55), 0), (-1, -.5, 0), -.98, .02, saut(t, (0, -.35), (.55, -.10), (1.1, .15), (1.65, .38), (2.5, -.2)), saut(t, (0, .72), (.55, .80), (1.1, .74), (1.65, .82), (2.5, .30)), saut(t, (0, .1), (.55, -.15), (1.1, .2), (1.65, -.1), (2.5, .35)))
def _c_poussin(t): k = E(t, (.8, 0), (1.3, 1), (3.0, 1), (3.5, .2)); w = math.sin(2 * math.pi * 1.9 * t); P_.pose(t, qz(.55 + .05 * w * k) @ qy(.10 + .06 * math.sin(2.3 * t)), (-.085, .0, ZB - .225), (.05 + 1.05 * k + .10 * w * k, .25 * math.sin(1.5 * t) * k, .12 * w * k), bec=k * (.7 + .3 * math.sin(2 * math.pi * 3.1 * t)), ailes=(.3 + .2 * w, .3 - .2 * w), pattes=(.3, .4), cou=.6 * k)
def montee(t, a, r1=.215, T_=3.0):   # à reculons, par à-coups, l'œuf au creux du dos
    p = 0.
    for i in range(6): p += E(t, (.35 + .45 * i, 0), (.55 + .45 * i, 1)) / 6
    h = .5 + .5 * math.sin(2 * math.pi * 4.4 * t); d = V3(math.cos(a), math.sin(a), 0); r = -.05 + (r1 + .05) * p; z = ZB - .245 + .33 * (max(0, r) / .30) ** 2.4 * 1.0 + .02 * p; lac = math.atan2(-d[0], d[1]); q = qz(lac) @ qx(.25 + .62 * p + .03 * h); P_.pose(t, q, d * r + V3(0, 0, z), (-.35 + .1 * math.sin(3 * t), .10 * math.sin(2.1 * t), 0), 0, (.95 + .05 * h, 1. - .08 * h), (.35 + .55 * (h > .5), .35 + .55 * (h <= .5)), 0); return p, q, d
def _c_pousse(t): montee(t, 2.55); p = np.array(P_.M @ Vector((0, .02, .118))); OE.location = p; OE.rotation_mode = 'QUATERNION'; OE.rotation_quaternion = qz(.9 + .2 * t) @ qx(.4 * t)
def _c_chute(t):   # vu de côté : l'œuf passe le bord et tombe
    montee(t + 2.0, math.pi - .12, .25); p = np.array(P_.M @ Vector((0, .02, .118))); tf = .95
    if t > tf: v = t - tf; p0 = np.array(P_.M @ Vector((0, .02, .118))); p = p0 + V3(-.10 - .42 * v - .35 * min(v, .3), -.02 * v, .02 + .28 * v - 5.2 * v * v); a = 1.5 * v + 5 * v * v
    else: a = 0
    k = E(t, (tf - .30, 0), (tf, 1)); p = p + V3(-.10, 0, .02) * k * (t <= tf); OE.location = p; OE.rotation_mode = 'QUATERNION'; OE.rotation_quaternion = qy(-a - .5 * k) @ qz(.6)
def _c_seul(t): k = E(t, (1.5, 1), (2.3, 0)); w = math.sin(2 * math.pi * 1.6 * t); P_.pose(t, qz(.45) @ qx(.10), (.02, .02, ZB - .235), (-.45 + .75 * k + .07 * w * k, .30 * math.sin(1.7 * t) * k, .1 * w * k), bec=.25 * k * (w > 0), ailes=(.35 + .3 * k, .35 + .25 * k), pattes=(.2, .2), cou=.3 * k)
def _c_apporte(t): tr = saut(t, (0, -.95), (.9, -.45), (1.7, -1.05), (2.6, -.2)); tige(t, -.93, -.06, 2.72, 1.52, 1.02, tr=tr, le=saut(t, (0, -.10), (1.7, .05), (2.6, .15)), bec=.22); au_bec(R_, DM, R_.tt, (.02, -.44, -.075), (.25, 0, 1.35)); bat(t, .12)
def jeune(t, lac, inc, le, bec, tr=0., fr=0., pos=(-.06, 0, .235)): J_.q = qz(lac) @ qx(-inc); J_.pos = V3(*pos) + V3(0, 0, ZB); J_.tt = ((0, -.01, .02), (le, .1 * tr, tr)); J_.pose(t, J_.q, J_.pos, tete=J_.tt, bec=bec, aile=.05 + .035 * fr, batt=-.25 + .05 * fr, perchoir=[((c * .08, .1, ZB - .15), (0, -1, 0), (0, 0, 1)) for c in (-1, 1)], gonfle=.02, queue=(.06, .10, 0)); return J_.point(J_.q, J_.pos, J_.tt, (0, -.30, -.035))
FA = lambda t: 1.0 + .16 * math.sin(2 * math.pi * 5.5 * t)
def becquee(t, G, k, l=(0, -.44, -.055)):   # le bec de la rousserolle rejoint le gosier
    return None
def _c_geant(t):   # la rousserolle, minuscule, nourrit le géant
    k = E(t, (1.05, 0), (1.30, 1), (1.70, 1), (1.95, 0)); fr = math.sin(2 * math.pi * 7 * t); G = jeune(t, -1.42, .66, -.26 + .04 * math.sin(3 * t), (FA(t) if t < 1.72 else FA(t) * E(t, (1.72, 1), (1.9, .1), (2.5, .1), (2.75, 1))), .10, fr); nourrit(t, G, k, (-.93, -.06, 2.98), 1.50, .55)
def nourrit(t, G, k, S_, lac, inc):
    inc_ = inc - .62 * k; te = ((0, -.02 * k, 0), (inc * .85 + .20 + .25 * k, 0, saut(t, (0, -.5), (.7, .0), (2.2, -.6)) * (1 - k))); q = qz(lac) @ qx(-inc_); o = V3(-math.sin(lac), math.cos(lac), 0); la = V3(math.cos(lac), math.sin(lac), 0); P = V3(*S_) + o * .036; hp = np.array(q @ Vector((0, .06, -.20))) * .46; pos = P + o * .06 - hp; tip = R_.point(q, pos, te, (0, -.42, -.05)); pos = pos + (G - tip) * k; R_.pose(t, q, pos, tete=te, bec=.25 + .25 * k, queue=(.05 + .1 * k, .05, 0), perchoir=[(P + V3(0, 0, c * .09), la, o) for c in (1, -1)], clig=cli(t, 2.4)); R_.q, R_.pos, R_.tt = q, pos, te; bat(t, .15)
    if t < 1.62: au_bec(R_, DM, te, (.02, -.44, -.075), (.25, 0, 1.35))
    for o_ in DM.children_recursive: o_.hide_render = t >= 1.62
def _c_tete(t):   # perchée sur le dos du jeune, elle se penche par-dessus sa tête
    k = E(t, (1.05, 0), (1.32, 1), (1.72, 1), (2.0, 0)); fr = math.sin(2 * math.pi * 7 * t); G = jeune(t, -1.30, .50, -.52 + .05 * math.sin(3 * t), (FA(t) if t < 1.72 else FA(t) * E(t, (1.72, 1), (1.9, .1), (2.6, .1), (2.85, 1))), 0., .6 * fr, (.04, 0, .20)); B = np.array(J_.M @ Vector((0, -.22, .345))); lac, inc = -1.35, .18; inc_ = inc - .45 * k; te = ((0, -.02 * k, 0), (inc * .85 + .30 + .55 * k, 0, saut(t, (0, .5), (.7, .0), (2.2, .6)) * (1 - k))); q = qz(lac) @ qx(-inc_); hp = np.array(q @ Vector((0, .06, -.20))) * .46; pos = B + V3(0, 0, .11) - hp; tip = R_.point(q, pos, te, (0, -.42, -.05)); pos = pos + (G - tip) * k; av = V3(math.sin(lac), -math.cos(lac), 0); la = V3(math.cos(lac), math.sin(lac), 0)
    R_.pose(t, q, pos, tete=te, bec=.25 + .25 * k, queue=(.05 + .1 * k, .05 + .1 * k, 0), perchoir=[(B + la * c * .055 - V3(0, 0, .012), av, (0, 0, 1)) for c in (-1, 1)], clig=cli(t, 2.4)); R_.q, R_.pos, R_.tt = q, pos, te; bat(t, .15)
    if t < 1.62: au_bec(R_, DM, te, (.02, -.44, -.075), (.25, 0, 1.35))
    for o_ in DM.children_recursive: o_.hide_render = t >= 1.62
def _c_bec(t): c = float(max(E(t, (a, 0), (a + .06, 1), (a + .30, .8), (a + .40, .0)) for a in np.arange(.1, 6, .52))); jeune(t, -.70, .52, .34 - .10 * c, .45 + 1.0 * c, .12 * math.sin(1.3 * t), math.sin(2 * math.pi * 7 * t) * c)
def _c_jette(t):   # elle repère le faux œuf, le prend et le jette par-dessus bord
    pr = E(t, (.95, 0), (1.25, 1), (1.42, 1), (1.75, 0)); to = E(t, (1.8, 0), (2.05, 1), (3.0, 1), (3.2, .3)); be = E(t, (1.0, 0), (1.2, 1.), (1.36, .85)) if t < 2.25 else E(t, (2.25, .85), (2.35, 1.), (2.6, 0)); rouss(t, bord(.10), (0, 1, 0), (-1, 0, 0), -1.30, .18 - .45 * pr, saut(t, (0, -.1), (.5, .15)) * (1 - max(pr, to)) + 1.45 * to, .40 + .42 * pr - .30 * to, 0., bec=be, avance=.10 * pr)
    if t < 1.34: OE.location = (.02, -.03, ZB - .225); OE.rotation_mode = 'QUATERNION'; OE.rotation_quaternion = qz(1.3)
    elif t < 2.28: au_bec(R_, OE, R_.tt, (0, -.46, -.07), (0, 0, 1.5)); globals()['LACHE'] = V3(*OE.location)
    else: v = t - 2.28; p = V3(*R_.point(R_.q, R_.pos, ((0, 0, 0), (.55 - .30 + .15, .145, 1.45)), (0, -.46, -.07))); OE.location = p + V3(.25 * v, -.25 * v, -5.5 * v * v); OE.rotation_mode = 'QUATERNION'; OE.rotation_quaternion = qx(4 * v) @ qz(.4)
def _c_perche(t): branche(t, -1.12, .34, queue=(.03, .20 + .03 * math.sin(1.9 * t) + .12 * E(t, (1.9, 0), (2.0, 1), (2.3, 0)), 0), tr=saut(t, (0, .15), (.9, .6), (2.0, -.1), (3.2, .4)), le=saut(t, (0, 0), (2.0, .12)))
def _c_portrait(t): branche(t, -.72, .50, tr=saut(t, (0, .30), (1.0, .02), (2.6, .35)), le=saut(t, (0, .05), (1.0, -.04)), pen=.20 * E(t, (1.7, 0), (1.8, 1), (2.6, 1), (2.7, 0)))
CHANTS = (.50, 1.72, 2.94)   # « cou-cou » : deux notes, 0,33 s d'écart
def _c_chante(t): a = max(E(t, (c - .10, 0), (c, 1), (c + .20, .5), (c + .33, 1), (c + .55, 1), (c + .75, 0)) for c in CHANTS); b = max(max(E(t, (c - .04, 0), (c + .03, .42), (c + .16, 0)), E(t, (c + .29, 0), (c + .36, .30), (c + .55, 0))) for c in CHANTS); branche(t, 1.42, .16 - .16 * a, tr=saut(t, (0, -.2), (.3, -.05), (2.6, -.25)), le=-.06 * a, bec=b, gonfle=.05 * a, aile=.05 + .035 * a, batt=-.55, queue=(.05 + .22 * a, .20 + .14 * a, 0))
def _c_guette(t): branche(t, .30, .48, tr=saut(t, (0, -.35), (.9, .10), (2.2, -.15), (3.4, .3)), le=saut(t, (0, .30), (.9, .42), (2.2, .34)), pen=saut(t, (0, 0), (1.5, .30), (2.2, 0)))
def _c_dos(t): branche(t, 2.72, .40, x=-.15, tr=saut(t, (0, .2), (.9, -.30), (2.0, .25)), le=saut(t, (0, .35), (.9, .25)))
def _c_vol(t): en_vol(C_, t, (5.6 - 4.7 * t, .3 * t, 2.95 + .10 * math.sin(2.1 * t)), -1.52, .06, f=4.0, amp=.42, haut=-.06)
def _c_vole(t): en_vol(C_, t, (-4.4 + 4.2 * t, .2 * t, 2.75 + .20 * t), 1.50, .10, f=4.4, amp=.50, haut=.0, bec=.62); au_bec(C_, OE, C_.tt, (0, -.42, -.075), (.3, 0, 1.45))
def _c_loin(t):
    if t < 1.10: a = E(t, (.80, 0), (1.05, 1)); branche(t, 2.65, .40 - .22 * a, tr=saut(t, (0, .5), (.55, 0)), leg=.22 - .08 * a)
    else: v = t - 1.10; en_vol(C_, v, (.05 + .8 * v + .4 * v * v, .4 + 4.6 * v, BR_.rep(0.)[2] + .45 + .95 * v - .10 * v * v), 2.88, .38 - .28 * min(1, v), f=4.6, amp=.62, haut=.05, ev=.10)
def _c_afrique(t): branche(t, -1.05, .44, queue=(.03, .20 + .03 * math.sin(1.9 * t), 0), tr=saut(t, (0, .5), (1.2, .0), (2.6, .65)), le=saut(t, (0, 0), (1.2, -.05)), clig=max(cli(t, 1.72), .45 * E(t, (2.8, 0), (3.1, 1), (5, 1))), gonfle=.03)
def _c_afriqueg(t): k = E(t, (.5, 0), (.75, 1), (2.9, 1), (3.1, 0)); w = math.sin(2 * math.pi * 3.2 * t) * k; branche(t, -.70, .48, tr=.55 * k + .05 * w + .2 * (1 - k), le=.45 * k + .08 * w, bec=.10 * k + .08 * max(0, w), pen=.2 * k, gonfle=.04 * k)
rendu(pose, ACTEURS, marge=.10)
