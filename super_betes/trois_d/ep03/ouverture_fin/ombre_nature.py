# Ouverture de l'épisode 3 : sur un vieux mur au soleil couchant, l'ombre du champion soulève 240 kg puis lâche la barre. Le corps n'existe que par son ombre (1 unité = 10 cm)
import sys, studio
studio.BR = (.46, .40, .27)
from arthro import *
import bpy
P = dict; PLANS = dict(h_ombre=P(cl='large', p=(3., -44., 5.2), c=(-.2, 0, 11.3), f=37, d=.020, fl=(-.3, 0, 10.)))
PC = PLANS[PLAN]; ETAT['cl'] = 'large'; rq = np.random.default_rng(8); AZ, EL, LG = math.radians(33), math.radians(4.6), 47.
D = V3(math.sin(AZ) * math.cos(EL), math.cos(AZ) * math.cos(EL), -math.sin(EL)); PIED = (-1.2 - LG * math.sin(AZ), -LG * math.cos(AZ), 2.3)
# ---------------------------------------------------------------- mur : enduit à la chaux usé, pierres qui affleurent
def m_mur():
    m = matiere('mur', rug=.93, Specular_IOR_Level=.15); n = m.node_tree; nn, lk = n.nodes.new, n.links.new; b = n.nodes['Principled BSDF']; tc = nn('ShaderNodeTexCoord').outputs['Object']
    def bru(e, det=6., dis=0.): x = nn('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = e; x.inputs['Detail'].default_value = det; x.inputs['Distortion'].default_value = dis; lk(tc, x.inputs['Vector']); return x.outputs[0]
    def ram(s, a, c): r = nn('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = a; e[0].color, e[1].color = (*c[0], 1), (*c[1], 1); lk(s, r.inputs[0]); return r.outputs[0]
    def mel(f, a, c, mode='MIX'): x = nn('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; lk(f, x.inputs[0]) if not isinstance(f, float) else setattr(x.inputs[0], 'default_value', f); lk(a, x.inputs[6]); lk(c, x.inputs[7]); return x.outputs[2]
    def mat_(op, a, c): x = nn('ShaderNodeMath'); x.operation = op; [lk(v, x.inputs[i]) if not isinstance(v, (int, float)) else setattr(x.inputs[i], 'default_value', v) for i, v in enumerate((a, c))]; return x.outputs[0]
    chaux = mel(.8, ram(bru(.16, 8), (.35, .68), ((.56, .43, .28), (.76, .65, .47))), ram(bru(1.3, 9), (.30, .62), ((.70, .66, .60), (1, 1, 1))), 'MULTIPLY')
    dep = nn('ShaderNodeVectorMath'); dep.operation = 'MULTIPLY_ADD'; dn = nn('ShaderNodeTexNoise'); dn.inputs['Scale'].default_value = .5; lk(tc, dn.inputs['Vector']); lk(dn.outputs['Color'], dep.inputs[0]); dep.inputs[1].default_value = (1.1,) * 3; lk(tc, dep.inputs[2]); sq = nn('ShaderNodeVectorMath'); sq.operation = 'MULTIPLY'; sq.inputs[1].default_value = (.42, .42, .80); lk(dep.outputs[0], sq.inputs[0])
    v1 = nn('ShaderNodeTexVoronoi'); v1.inputs['Scale'].default_value = 1.; lk(sq.outputs[0], v1.inputs['Vector']); v2 = nn('ShaderNodeTexVoronoi'); v2.feature = 'DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value = 1.; lk(sq.outputs[0], v2.inputs['Vector'])
    sx = nn('ShaderNodeSeparateColor'); lk(v1.outputs['Color'], sx.inputs[0]); pierre = mel(.7, ram(sx.outputs[0], (0., 1.), ((.30, .24, .17), (.52, .43, .31))), ram(bru(2.6, 9), (.3, .7), ((.55, .52, .48), (1, 1, 1))), 'MULTIPLY'); joint = ram(v2.outputs[0], (.01, .06), ((.55, .50, .43), (1, 1, 1))); pierre = mel(1., pierre, joint, 'MULTIPLY')
    xyz = nn('ShaderNodeSeparateXYZ'); lk(tc, xyz.inputs[0]); hz = nn('ShaderNodeMapRange'); [setattr(hz.inputs[i], 'default_value', v) for i, v in ((1, 0.), (2, 9.), (3, .16), (4, 0.))]; lk(xyz.outputs['Z'], hz.inputs[0]); ax_ = mat_('ABSOLUTE', mat_('ADD', xyz.outputs['X'], .5), 0); hx = nn('ShaderNodeMapRange'); [setattr(hx.inputs[i], 'default_value', v) for i, v in ((1, 7.), (2, 17.), (3, -.13), (4, .03))]; lk(ax_, hx.inputs[0])
    us = ram(mat_('ADD', mat_('ADD', bru(.17, 10, .4), hx.outputs[0]), hz.outputs[0]), (.605, .625), ((0, 0, 0), (1, 1, 1))); c = mel(us, chaux, pierre); hu = nn('ShaderNodeMapRange'); [setattr(hu.inputs[i], 'default_value', v) for i, v in ((1, .3), (2, 6.), (3, .75), (4, 0.))]; lk(xyz.outputs['Z'], hu.inputs[0]); vt = nn('ShaderNodeRGB'); vt.outputs[0].default_value = (.13, .13, .055, 1); c = mel(mat_('MULTIPLY', hu.outputs[0], bru(.7, 8)), c, vt.outputs[0]); lk(c, b.inputs['Base Color'])
    he = mat_('ADD', mat_('MULTIPLY', bru(.55, 5), .55), mat_('MULTIPLY', bru(5., 10), .16)); hp = mat_('ADD', mat_('MULTIPLY', ram(v2.outputs[0], (.0, .16), ((0,) * 3, (1,) * 3)), .45), mat_('MULTIPLY', bru(3., 10), .3)); q = mat_('ADD', mat_('MULTIPLY', he, mat_('SUBTRACT', 1., us)), mat_('MULTIPLY', mat_('SUBTRACT', hp, .42), us)); bu = nn('ShaderNodeBump'); bu.inputs['Strength'].default_value = .75; bu.inputs['Distance'].default_value = .55; lk(q, bu.inputs['Height']); lk(bu.outputs[0], b.inputs['Normal']); return m
g = np.linspace(-1, 1, 160); X, Z = np.meshgrid(g * 60, (g + 1) * 24 - 1, indexing='ij'); V = np.c_[X.ravel(), .30 * bruit(np.c_[X.ravel(), 0 * X.ravel(), Z.ravel()], .17, 3) + .10 * bruit(np.c_[X.ravel(), 0 * X.ravel(), Z.ravel()], .6, 1), Z.ravel()]; maille('mur', V, [(i * 160 + j, (i + 1) * 160 + j, (i + 1) * 160 + j + 1, i * 160 + j + 1) for i in range(159) for j in range(159)], m_mur())
# ---------------------------------------------------------------- pré au pied du mur, lierre et buissons sur les côtés
fz = lambda x, y: .10 * np.sin(np.asarray(x) * .31 + 1) * np.cos(np.asarray(y) * .27); M_TE = matiere_attr('terre_h', .95, Specular_IOR_Level=.2); M_VG = m_vegetal('vg', .45, .38, False); TA = [(.055, .140, .020), (.090, .190, .032), (.150, .225, .050), (.24, .22, .10)]
sol(fz, 90, 120, lambda V: T1((.050, .062, .022), len(V)) * (.7 + .5 * bruit(V, .8, 1))[:, None], M_TE, 0.)
N1 = int(80000 * max(.3, DENS)); Y_ = -.3 - 40 * rq.random(N1); X = (rq.random(N1) - .5) * (52 - .8 * -Y_); L = (.42 + .50 * rq.random(N1) ** 1.5) * (1 + .35 * np.sin(X * .5) * np.cos(Y_ * .43)); L = np.where(Y_ > -1.6, L * (1.2 + .9 * rq.random(N1)), L); herbes(X, Y_, fz(X, Y_) - .03, L, TA[:3] + TA[:2] + [TA[3]], M_VG, rq, .024, .55)
MF = [matiere(f'fl{i}', c, .5, Subsurface_Weight=.3) for i, c in enumerate(((.85, .62, .03), (.80, .80, .78)))]
for i in range(90):
    x, y = (rq.random() - .5) * 40, -1.5 - 26 * rq.random(); H_ = .7 + .7 * rq.random(); herbes(np.array([x]), np.array([y]), np.array([0.]), np.array([H_ * 1.1]), TA[:2], M_VG, rq, .02, .04, 'tige'); bosse('coeur', (.055, .055, .035), MF[0], None, (x, y, H_ + .02))
    if i % 2: [bosse('petale', (.085, .024, .008), MF[1], None, (x + .10 * math.cos(a), y + .10 * math.sin(a), H_), (0, -.2, a)) for a in np.linspace(0, 2 * math.pi, 11, endpoint=False)]
MR = [rameau(M_VG, rq, TA[:3], 15, 1., (.26, .10)) for _ in range(5)]
for x, R_, H_ in ((-25, 5, 9), (24.5, 5, 7), (29, 6, 12)): buisson(x, -3.2, -.5, R_, H_, MR, rq, 170, 2.6)
for i in range(620):   # lierre qui descend le long du mur, en haut à droite
    x = 26 - 11 * rq.random() ** 1.7; z = 27 - (3 + 14 * lisse(15, 25, x)) * rq.random() ** 1.25; pose_r(MR[rq.integers(5)], (x, -.25 - .5 * rq.random(), z), V3(rq.normal() * .5, -.35, -.8), 1.2 + .8 * rq.random(), rq)
# ---------------------------------------------------------------- soleil bas ; un arbre hors champ laisse son ombre dans le coin
so = bpy.data.lights.new('soleil', 'SUN'); so.energy = 6.2; so.color = (1, .70, .38); so.angle = .011; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); ob.rotation_euler = Vector(D).to_track_quat('-Z', 'Y').to_euler(); ciel((.16, .17, .13), (.60, .74, 1.), .40)
for i in range(70): w = V3(-17 - 9 * rq.random(), 0, 21 + 7 * rq.random()) - D * (26 + 6 * rq.random()); o = pose_r(MR[rq.integers(5)], tuple(w), rq.normal(size=3), 2.4, rq); o.visible_camera = False
camera(PC, (24, 150))
# ---------------------------------------------------------------- le champion (invisible, seule son ombre compte) et sa barre
AVANT = set(o.name for o in bpy.data.objects); RA = vide('champion'); RA.location = PIED; RA.rotation_euler = (0, -math.atan(math.sin(AZ) * math.tan(EL)), -AZ); M_ = matiere('corps', (.2, .2, .2))
def seg(P, a, b, r0, r1, ren=0.):   # membre galbé : rayon r0 -> r1, renflé de ren vers le premier tiers
    a, b = V3(*a), V3(*b); u = b - a; h = np.clip(((P - a) @ u) / (u @ u), 0, 1); return np.linalg.norm(P - a - h[..., None] * u, axis=-1) - (r0 + (r1 - r0) * h + ren * np.sin(math.pi * np.clip(h, 0, 1) ** .75))
def ik(a, c, l1, l2, vers):   # articulation du milieu, pliée vers « vers »
    a, c = V3(*a), V3(*c); u = c - a; d = min(np.linalg.norm(u), (l1 + l2) * .9995); u /= np.linalg.norm(u); x = (l1 * l1 - l2 * l2 + d * d) / (2 * d); v = V3(*vers) - u * (V3(*vers) @ u); v /= np.linalg.norm(v); return a + u * x + v * math.sqrt(max(0, l1 * l1 - x * x))
def corps(zp, yp, inc, bz, by, ht, el, main):   # hauteur et recul du bassin, buste penché, barre, tête, coudes, demi-écart des mains
    a = V3(0, math.sin(inc), math.cos(inc)); B = V3(0, yp, zp); S = B + a * 5.5; n_ = S + a * .5; te = n_ + V3(0, math.sin(inc * .45 + ht), math.cos(inc * .45 + ht)) * 2.0
    def f(P):
        Q = P * V3(1, 1.35, 1); s = V3(1, 1.35, 1); e = lambda c, r: ell(P, c, r); d = seg(Q, (B + a * .3) * s, (B + a * 1.7) * s, 1.60, 1.70); k = lambda x, q=.45: smin(d, x, q)
        d = k(seg(Q, (B + a * 1.7) * s, (B + a * 3.9) * s, 1.70, 2.20), .6)
        for sg in (-1, 1): d = k(seg(Q, (B + a * 3.3 + V3(sg * .9, 0, 0)) * s, (S - a * .7 + V3(sg * 1.45, 0, 0)) * s, 1.15, 1.35), .6); d = k(seg(P, n_ + a * .55, S + V3(sg * 2.2, 0, 0), .55, .62), .5)
        d = k(seg(P, S, te, .92, .80), .35); d = smin(d, e(te + V3(0, .05, .1), (.88, 1.02, 1.10)), .15); d = np.minimum(d, np.minimum(e(te + V3(.92, 0, 0), (.16, .25, .30)), e(te + V3(-.92, 0, 0), (.16, .25, .30))))
        for sg in (-1, 1):
            h = B + V3(sg * .92, 0, 0); c = V3(sg * 1.75, 0, .75); g_ = ik(h, c, 4.55, 4.45, (sg * .55, 1, 0)); d = smin(d, seg(P, h, g_, 1.10, .70, .20), .35); d = smin(d, seg(P, h, h * .55 + g_ * .45, 1.16, 1.17), .1); d = smin(d, seg(P, g_, c, .70, .42, .30), .3); d = smin(d, seg(P, c + V3(0, -.4, -.35), c + V3(sg * .25, 1.7, -.42), .46, .40), .25)
            ep = S + V3(sg * 2.55, 0, .1); m = V3(sg * main, by, bz); co_ = ik(ep, m, 3.15, 3.15, (sg * el[0], el[1], el[2])); d = smin(d, e(ep + V3(sg * .1, 0, .05), (1.02, 1.0, 1.05)), .4); d = smin(d, seg(P, ep, co_, .82, .60, .22), .35); d = smin(d, seg(P, co_, m, .60, .40, .20), .25); d = np.minimum(d, e(m, (.55, .52, .50)))
        return d
    V, F = sculpte(f, (-6.6, -5., .0), (6.6, 6., 24.2), .17); return V, oriente(V, F)
o_c = [None]; BA = vide('barre', RA); YB = np.linspace(-6.55, 6.55, 9); tige = lambda fl: tuyau([(x, 0, fl * ((x / 6.55) ** 2)) for x in YB], ([0, 1], [.16, .16]), 60, 12, up=(0, 1, 0)); o_t = maille('tige', tige(0), f_tuyau(60, 12), M_, BA)
def cyl(x0, x1, r): a = np.linspace(0, 2 * math.pi, 64, endpoint=False); C = np.c_[0 * a, np.cos(a) * r, np.sin(a) * r]; V = np.concatenate([C + V3(x0, 0, 0), C + V3(x1, 0, 0)]); return maille('disque', V, [(i, (i + 1) % 64, 64 + (i + 1) % 64, 64 + i) for i in range(64)] + [tuple(range(64)), tuple(range(127, 63, -1))], M_, BA)
DI = []
for s in (-1, 1):
    y = 6.8; DI += [(s, cyl(s * 6.45, s * 11, .25)), (s, cyl(s * 6.45, s * 6.78, .36))]
    for e, r in [(.64, 2.25)] * 4 + [(.36, 1.6), (.30, .52)]: DI.append((s, cyl(s * y, s * (y + e + .01), r))); y += e
toile = maille('cadre', np.array([(-16, 0, -1.3), (15, 0, -1.3), (15, 0, 26), (-16, 0, 26.)]), [(0, 1, 2, 3)], M_)   # tout le cadre est recalculé à chaque image
def _h_ombre(t):
    tr = .05 * math.sin(41 * t) * lisse(2.75, 3.1, t) * (1 - lisse(4.0, 4.1, t)); bz = E(t, (0, 2.25), (.40, 2.25), (1.12, 8.6), (1.30, 9.2), (1.62, 14.9), (1.74, 14.2), (2.02, 14.75), (2.22, 14.2), (2.70, 22.05), (9, 22.05)) + tr; by = E(t, (0, 1.5), (.4, 1.5), (1.12, 1.15), (1.62, 1.35), (2.22, 1.3), (2.7, .1), (9, .1))
    zp = E(t, (0, 5.4), (.36, 5.2), (1.12, 9.35), (1.34, 9.6), (1.66, 8.3), (2.0, 9.45), (2.22, 8.75), (2.48, 9.6), (2.72, 9.25), (3.2, 9.6), (9, 9.6)) + .3 * tr; yp = E(t, (0, -2.1), (.4, -2.1), (1.12, -.1), (1.66, -.7), (2.0, 0), (9, 0)); inc = E(t, (0, .80), (.4, .82), (1.12, .10), (1.34, -.05), (1.66, .10), (2., 0), (9, 0)); ht = E(t, (0, -.3), (1.1, 0), (2.2, -.05), (2.8, .08), (9, .08)); k = E(t, (0, 0), (1.15, 0), (1.62, 1), (2.22, 1), (2.7, 0), (9, 0)); hm = E(t, (0, 3.2), (1.2, 3.2), (1.62, 3.15), (2.2, 3.15), (2.7, 3.7), (9, 3.7)); bb = bz; mz = bz
    if t > 4.08: u = t - 4.08; bb = bz - 49 * u * u; mz = bz - .25 - 1.2 * u; hm += 1.6 * u; k = 1.2 * u
    V, F = corps(zp, yp, inc, mz, by, ht, (1., .35 * k, -.9 * k - .05), hm); me = bpy.data.meshes.new('corps'); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(M_)
    if o_c[0] is None: o_c[0] = bpy.data.objects.new('corps', me); col.objects.link(o_c[0]); o_c[0].parent = RA
    else: v = o_c[0].data; o_c[0].data = me; bpy.data.meshes.remove(v)
    fl = -.30 * lisse(.35, .6, t) - .16 * math.sin(16 * (t - 2.7)) * math.exp(-3.5 * max(0, t - 2.7)) * (t > 2.7); fl *= 1 if t < 4.08 else math.exp(-14 * (t - 4.08)); BA.location = (0, by - (6 * (t - 4.08) if t > 4.08 else 0), bb); bouge(o_t, tige(fl))
    for s, o in DI: o.location = (0, 0, fl); o.rotation_euler = (0, s * -2 * fl / 6.55 * .5, 0)
_h_ombre(0.); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
for o in ACTEURS: o.visible_camera = o.visible_diffuse = o.visible_glossy = False
toile.visible_shadow = toile.visible_transmission = False
rendu(_h_ombre, ACTEURS, ombre=0.)
