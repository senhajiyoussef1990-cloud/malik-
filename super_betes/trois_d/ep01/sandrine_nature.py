# Sandrine, grenouille des bois (Rana sylvatica), au naturel : python sandrine_nature.py sortie/ plan mode images
# Monde de foret.py (1 unité = 20 cm) ; la grenouille est modelée dans ses unités (museau-cloaque 1,3) puis réduite par K : feuilles mortes à la vraie échelle
import foret
from foret import *
import studio
K = .29; LEG = 'LEGER' in os.environ; NU = 'NU' in os.environ   # NU : l'animal sur un sol presque vide, pour contrôler son corps
AB = [(0, .04, .34)]   # place de l'abri
AB3 = [(0, .04, .36), (-.14, -.26, .34), (.05, -.30, .30)]
def P_(cl, p, c, f, d, fl, s, sa, **k): return dict(cl=cl, p=p, c=c, f=f, d=d, fl=fl, s=s, sa=sa, co=k.pop('co', AB3 if k.get('abri') else AB), **k)
PLANS = dict(
 s_saut=P_('moyen', (-2.05, -2.40, .42), (.04, -.80, .20), 48, .014, (0, -.62, .22), 31, 'automne', co=[(0, .1 - .22 * i, .30) for i in range(10)]),
 s_large=P_('large', (-1.1, -2.7, .42), (.10, .2, .24), 58, .016, (0, -.12, .14), 32, 'automne', co=[(0, .0, .34)]),
 s_face=P_('gros', (-.42, -1.75, .28), (.0, -.08, .135), 118, .010, (-.02, -.17, .15), 33, 'automne'),
 s_masque=P_('gros', (-1.35, -.95, .27), (-.01, -.115, .152), 150, .009, (-.05, -.13, .16), 34, 'automne'),
 s_profil=P_('moyen', (-2.05, -.30, .30), (0, -.02, .145), 104, .013, (-.05, -.08, .14), 35, 'automne'),
 s_marche=P_('moyen', (-1.5, -2.1, .42), (.0, -.10, .13), 78, .014, (0, -.12, .13), 36, 'automne', co=[(0, .45 - .2 * i, .30) for i in range(7)]),
 s_ciel=P_('large', (0, -3., .5), (.3, 3., 5.2), 30, .004, (.3, 9., 12.), 37, 'automne', co=[(0, 0, .3)]),
 s_abri=P_('moyen', (-1.25, -1.95, .55), (.02, .0, .12), 84, .014, (-.02, -.14, .11), 38, 'automne', abri=1),
 s_gele_a=P_('moyen', (-1.05, -1.65, .46), (.01, -.02, .10), 100, .012, (-.03, -.15, .10), 39, 'automne', abri=1),
 s_gele_g=P_('moyen', (-1.05, -1.65, .46), (.01, -.02, .10), 100, .012, (-.03, -.15, .10), 39, 'hiver', abri=1),
 s_froid=P_('gros', (-1.75, -.35, .36), (.02, -.02, .09), 128, .011, (-.07, -.06, .10), 49, 'automne', abri=1),
 s_givre=P_('gros', (-.95, -1.30, .42), (-.02, -.13, .085), 160, .009, (-.04, -.15, .09), 40, 'hiver', abri=1),
 s_gface=P_('gros', (.25, -1.75, .27), (.0, -.05, .085), 118, .010, (0, -.19, .08), 41, 'hiver', abri=1),
 s_gdessus=P_('moyen', (-.55, -.95, 1.75), (0, -.02, .05), 84, .016, (0, -.05, .12), 42, 'hiver', abri=1),
 s_goeil=P_('gros', (-1.15, -.72, .34), (-.015, -.125, .092), 205, .0085, (-.05, -.13, .10), 43, 'hiver', abri=1),
 s_glarge=P_('large', (1.0, -2.35, .55), (.0, .20, .20), 50, .014, (0, -.12, .1), 44, 'hiver', abri=1),
 s_degel_g=P_('gros', (-1.55, -.85, .40), (.0, -.03, .095), 128, .011, (-.06, -.08, .10), 45, 'hiver', abri=1),
 s_degel_p=P_('gros', (-1.55, -.85, .40), (.0, -.03, .095), 128, .011, (-.06, -.08, .10), 45, 'printemps', abri=1),
 s_saute=P_('moyen', (-1.45, -3.0, .40), (.03, -.92, .20), 47, .014, (0, -.8, .2), 46, 'printemps', co=[(0, .1 - .22 * i, .30) for i in range(10)]),
 s_mare=P_('moyen', (-.95, -1.75, .60), (.17, .20, .04), 68, .015, (.05, .10, .10), 47, 'printemps', co=[(-.18, .05, .30)], mare=1),
 s_fin=P_('moyen', (1.45, -1.75, .34), (0, -.04, .15), 88, .013, (.03, -.12, .15), 53, 'printemps'))
FIXE = {'s_face': .20, 's_masque': .12, 's_profil': .30, 's_fin': .20, 's_froid': -.05, 's_gele_a': .0, 's_degel_p': -.05, 's_givre': .0, 's_mare': .10, 's_gele_g': None, 's_gface': None, 's_degel_g': None, 's_gdessus': None, 's_glarge': None, 's_goeil': None}
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; SA = PC['sa']; GEL = SA == 'hiver'; MARE = PC.get('mare'); Z_EAU = -.045
def relief(x, y):
    x_, y_ = np.asarray(x, float), np.asarray(y, float); B = W2(x_, y_); h = (.10 * bruit(B, .38, 3) + .020 * bruit(B, 1.6, 5)).reshape(x_.shape); plat = np.ones(x_.shape)
    for a, b, r in PC['co']: plat = np.minimum(plat, lisse(.8, 2.2, np.hypot(x_ - a, y_ - b) / r))
    h = h * plat + .05 * np.clip(y_ - 5, 0, 12)
    if MARE: m_ = np.hypot((x_ - 1.45) / 1.75, (y_ - .95) / 1.45) + .05 * bruit(B, 1.3, 2).reshape(x_.shape); h = h * lisse(.9, 1.3, m_) - .22 * lisse(1.07, .80, m_)
    return h
zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0])
# ================================================================ saisons : même forêt, même hasard ; seules les teintes, la lumière et le givre changent
SAI = dict(
 automne=dict(br=(.50, .40, .24), ciel=((.12, .10, .05), (.80, .80, .72), .80), sol=5.2, cs=(1, .74, .46), el=1.06, az=.72, clef=(170, (1, .94, .84)), contre=(330, (1, .78, .48)), voile=(1.6, 24),
   TS=[(.30, .125, .040), (.34, .185, .070), (.20, .092, .040), (.38, .235, .10), (.33, .085, .028), (.42, .245, .060), (.24, .13, .065)], TV=[(.16, .14, .030), (.24, .19, .040), (.10, .13, .030)], TA=[(.42, .25, .040), (.46, .15, .030), (.24, .20, .040)], TM=[(.055, .095, .020), (.10, .14, .032)]),
 hiver=dict(br=(.60, .66, .74), ciel=((.20, .23, .28), (.78, .86, .98), .95), sol=3.4, cs=(1, .84, .68), el=1.16, az=.80, clef=(150, (.86, .93, 1)), contre=(300, (.86, .93, 1)), voile=(1.2, 18),
   TS=[(.24, .135, .075), (.28, .18, .105), (.17, .100, .062), (.31, .225, .145), (.23, .105, .062), (.32, .235, .13), (.20, .13, .085)], TV=[(.150, .098, .062), (.19, .13, .085), (.115, .082, .055)], TA=[(.20, .125, .080), (.21, .115, .075), (.16, .11, .075)], TM=[(.075, .105, .055), (.12, .14, .080)]),
 printemps=dict(br=(.46, .55, .34), ciel=((.10, .13, .06), (.80, .92, .88), .90), sol=5.4, cs=(1, .92, .76), el=.92, az=.70, clef=(190, (1, .98, .92)), contre=(340, (1, .95, .78)), voile=(1.8, 26),
   TS=[(.20, .095, .036), (.25, .145, .060), (.14, .068, .032), (.29, .19, .085), (.20, .072, .028), (.31, .21, .075), (.17, .095, .050)], TV=[(.090, .165, .028), (.135, .215, .040), (.180, .250, .060)], TA=[(.150, .240, .040), (.200, .290, .060), (.110, .190, .036)], TM=[(.045, .105, .016), (.10, .175, .034)]))[SA]
if PLAN == 's_ciel': SAI['br'] = (.60, .66, .72)
if MARE: SAI.update(br=(.10, .145, .070), voile=(1.6, 16))
studio.BR = SAI['br']
def interpose(m, fac_nodes):   # glisse une couche (givre) sous la brume
    n = m.node_tree; L = n.links.new; out = n.nodes['Material Output']; s = out.inputs[0].links[0].from_node
    cible = s.inputs[1] if s.type == 'MIX_SHADER' and s.inputs[2].links and s.inputs[2].links[0].from_node.type == 'EMISSION' else out.inputs[0]
    src = cible.links[0].from_socket; mx_ = n.nodes.new('ShaderNodeMixShader'); f, sh = fac_nodes(n); L(f, mx_.inputs[0]); L(src, mx_.inputs[1]); L(sh, mx_.inputs[2]); L(mx_.outputs[0], cible); return m
def givre(m, force=1., ech=9., seuil=.42, repos_=False):   # givre blanc sur les faces tournées vers le ciel, en plaques et en grains
    def f(n):
        N, L = n.nodes.new, n.links.new; g = N('ShaderNodeNewGeometry'); sx = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], sx.inputs[0]); co_ = g.outputs['Position']
        if repos_: r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'; co_ = r.outputs['Vector']
        ab_ = N('ShaderNodeMath'); ab_.operation = 'ABSOLUTE'; L(sx.outputs['Z'], ab_.inputs[0]); up = ab_.outputs[0] if not repos_ else sx.outputs['Z']
        def no(e, d): t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = e; t.inputs['Detail'].default_value = d; t.inputs['Roughness'].default_value = .7; L(co_, t.inputs['Vector']); return t.outputs[0]
        def mr(s, a, b, c, d): p = N('ShaderNodeMapRange'); [setattr(p.inputs[i], 'default_value', v) for i, v in ((1, a), (2, b), (3, c), (4, d))]; L(s, p.inputs[0]); return p.outputs[0]
        def op(o, a, b): p = N('ShaderNodeMath'); p.operation = o; L(a, p.inputs[0]); L(b, p.inputs[1]) if hasattr(b, 'links') else setattr(p.inputs[1], 'default_value', b); return p.outputs[0]
        k = op('MULTIPLY', mr(no(ech, 6), seuil - .10, seuil + .16, 0, 1), mr(no(ech * 16, 3), .36, .56, .25, 1)); k = op('MULTIPLY', op('MULTIPLY', k, mr(up, .05, .75, .12, 1)), force)
        b = N('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = (.80, .86, .93, 1); b.inputs['Roughness'].default_value = .55; b.inputs['Specular IOR Level'].default_value = .6
        bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .004; L(no(ech * 22, 2), bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return k, b.outputs[0]
    return interpose(m, f)
def fin_(me, k=1):   # subdivise un maillage de feuille : contours et nervures lisses en très gros plan
    if LEG: return me
    o = bpy.data.objects.new('tmp', me); col.objects.link(o); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = k; s.boundary_smooth = 'PRESERVE_CORNERS'; bpy.context.view_layer.update(); r = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); r.polygons.foreach_set('use_smooth', [True] * len(r.polygons)); return r
rq = np.random.default_rng(PC['s']); rg = np.random.default_rng(900 + PC['s']); C0 = V3(*PC['c']); P0 = V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); MIN = (PC['cl'] == 'large')
dq = lambda x, y: (np.asarray(x) - C0[0]) * dc[0] + (np.asarray(y) - C0[1]) * dc[1]; lt = lambda x, y: (np.asarray(x) - C0[0]) * la[0] + (np.asarray(y) - C0[1]) * la[1]
D0 = float(-dq(P0[0], P0[1])); demi = 18 / PC['f']
def dco(x, y): return np.min([np.hypot(np.asarray(x, float) - a, np.asarray(y, float) - b) - r for a, b, r in PC['co']], 0)   # distance au bord de la place dégagée
def devantcam(x, y, m=.10): q = dq(x, y) + D0; return (dq(x, y) < .15) & (np.abs(lt(x, y)) < np.clip(q, 0, 99) * demi * .75 + m) & (dq(x, y) > -D0 - .5)   # rien de haut entre la caméra et elle
eau_ = lambda x, y: MARE and relief(x, y) < Z_EAU + .01
M_HU = realiste(matiere_attr('humus', .96, Specular_IOR_Level=.2), 2.2, 14, 30, .42, 1.2); brume(M_HU)
def cs(V): c = LI(V, (.030, .021, .013), (.100, .070, .043), .5 + .5 * bruit(V, 2.1, 1)); return mx(c, LI(V, SAI['TM'][0], SAI['TM'][1], .5 + .5 * bruit(V, 7, 3)), .75 * lisse(.25, .6, bruit(V, .8, 7)))
sol(relief, 62, 440 if not LEG else 90, cs, M_HU, 0., 2.6)
M_FS = m_vegetal('feuille_s', .60 if SA != 'printemps' else .50, .20); grain(M_FS, 46, .30); M_FS.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .18; M_F3 = m_vegetal('feuille_3', .60, .20); grain(M_F3, 150, .16); FS = [fin_(feuille(rq, ('chene', 'erable', 'hetre')[i % 3], SAI['TS'][i % 7], M_FS)) for i in range(21)]
n = 0 if NU else 6800 // (9 if LEG else 1); ds = 13 * rq.random(n) ** .95; an = 6.283 * rq.random(n); X, Y = ds * np.cos(an) * 1.2, ds * np.sin(an) * 1.1 + .6; LIT = []
for i, (x, y) in enumerate(zip(X, Y)):
    r = rq.random(8); q = dq(x, y)
    if q < -D0 - .3 or (r[7] < .35 and ds[i] > 7) or (np.hypot(x - P0[0], y - P0[1]) < .55 and P0[2] < .5): continue
    f = float(lisse(.10, .60, dco(x, y))); f = min(f, .06 if devantcam(x, y, .34) else 1); k = .38 + .34 * r[0]; g = .13 * f + (.012 if dco(x, y) < .02 else .03)
    if eau_(x, y): z = Z_EAU + .004 if r[6] < .06 else zs(x, y) + .01; f = 0; g = .02
    else: z = zs(x, y) + (.003 if dco(x, y) < .02 else .006) + .010 * r[1] + .050 * r[1] * f
    o = inst(FS[int(r[2] * 21)], (x, y, z), (g * 2.4 * (r[3] - .5) * 2, g * 2.4 * (r[4] - .5) * 2, 6.28 * r[5]), (k, k, k * (.08 + .34 * f + .25 * f * (r[0] > .8)))); ds[i] < 4.5 and LIT.append(o)
M_BR = realiste(matiere_attr('brindille', .85), 3, 20, 40, .4, .8); brume(M_BR)
def bois(P, r0, r1, nn=40, mm=10, mousse=0., rug=.12): V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2, r1]), nn, mm); C = np.repeat(bezier(P, nn), mm, 0); V = C + (V - C) * (1 + rug * bruit(V, 2.2 / max(r0, .03) ** .6, r0 * 77) * 1.7 + rug * .6 * bruit(V, 7 / max(r0, .03) ** .5, 3))[:, None]; c = LI(V, (.060, .043, .030), (.20, .155, .115), .5 + .6 * bruit(V, 6, 2)); up = lisse(-.1, .8, (V - C)[:, 2] / max(r0, 1e-3)); return peau('bois', V, np.array(f_tuyau(nn, mm)), mx(c, LI(V, SAI['TM'][0], SAI['TM'][1], .5 + .6 * bruit(V, 9, 5)), mousse * np.clip(up + .5 * bruit(V, 3, 8), 0, 1)), None, M_BR)
for i in range(90):
    x, y = rq.normal() * 3, .8 + rq.normal() * 3; r = rq.random(6); a = 6.28 * r[0]; l = .15 + .8 * r[1] ** 2; e = .006 + .016 * r[2]; ok = dco(x, y) > l * .9 and not devantcam(x, y, .5) and dq(x, y) > -D0 * .5 and not eau_(x, y)
    if ok: z = zs(x, y); bois([(x - l * math.cos(a), y - l * math.sin(a), z + .05), (x + .12 * (r[3] - .5), y + .12 * (r[4] - .5), z + .11), (x + l * math.cos(a), y + l * math.sin(a), z + .06)], e, e * .5, 24, 8, .3)
p = C0 + dc * (2.6 if not MARE else 4.6) - la * 1.5; bois([tuple(p - la * 3.4 + dc * .8 + V3(0, 0, .26 - C0[2])), tuple(p + V3(0, 0, .22 - C0[2])), tuple(p + la * 2.6 + dc * .5 + V3(0, 0, .06 - C0[2]))], .34, .20, 220, 80, .95, .15)   # tronc couché moussu
M_EC = realiste(matiere_attr('ecorce', .92, Specular_IOR_Level=.2), 3, 18, 40, .3, .8); brume(M_EC); TR = []
for k in range(3): V, F, c = tronc_ecorce(k); o = peau('fut', V, F, c, None, M_EC); o.location = (0, 120, -40); TR.append(o.data)
pos = [(5.2, -3.4, .80), (6.4, 2.7, .95), (8.8, -.6, .80), (10, 5.4, 1.1), (11, -7.6, 1.)] + [(12 + 30 * rq.random() ** .9, None, .5 + .8 * rq.random()) for _ in range(46)]
if PLAN == 's_ciel': pos = [(5.6, -3.6, .60), (7.2, 3.9, .70), (9.5, -6.2, .7), (11, 7., .8)] + [(q, (1 if i % 2 else -1) * (5 + .55 * q * rq.random()), .5 + .4 * rq.random()) for i, (q, _, _) in enumerate(pos[5:30])]
TRP = []
for q, w, r in pos: w = (rq.random() - .5) * (8 + 1.35 * q) if w is None else w; TRP.append((C0 + dc * q + la * w, r)); p = C0 + dc * q + la * w; inst(TR[rq.integers(3)], (p[0], p[1], zs(p[0], p[1])), (.03 * rq.normal(), .03 * rq.normal(), 6.28 * rq.random()), (r, r, 1.15 if PLAN != 's_ciel' else 2.6))
M_VG = m_vegetal('vg', .42, .46); FO = [fronde(M_VG, rq, SAI['TV'], 30, 1., .26) for _ in range(5)]; RA = [rameau(M_VG, rq, SAI['TA'], 15, 1., (.23, .075), (.11, .08, .05), .25, .95) for _ in range(6)]; FV = [feuille(rq, ('erable', 'hetre', 'chene')[i % 3], SAI['TA'][i % 3], M_VG, True) for i in range(9)]
for i in range(30 if not LEG else 8):
    q = 1.9 + 11 * rq.random(); w = (rq.random() - .5) * (4 + 1.3 * q); p = C0 + dc * q + la * w; s_ = 1.0 + 1.0 * rq.random(); st = rq.integers(1 << 30); not eau_(p[0], p[1]) and (dco(p[0], p[1]) > s_ * .75) and fougere(p[0], p[1], zs(p[0], p[1]), s_, FO, np.random.default_rng(st), 11)
for i in range(46 if not LEG else 0): q = 5 + 22 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (8 + 1.3 * q); st = rq.integers(1 << 30); buisson(p[0], p[1], zs(p[0], p[1]), 1.4 + .9 * rq.random(), 1.4 + 1.9 * rq.random(), RA, np.random.default_rng(st), 44, 1.2)
for i in range(1300 if not LEG and PLAN != 's_ciel' else 0): q = 7 + 26 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (10 + 1.3 * q); inst(FV[rq.integers(9)], (p[0], p[1], 4.2 + 9 * rq.random()), rq.random(3) * 6.28, .7 + .8 * rq.random())
def touffes(n, nt, r0, r1, pw, sg, L0, L1, te, ray, pl, nom, zz):   # herbes et mousse en touffes, jamais dans l'axe de la caméra
    dt = r0 + r1 * rq.random(nt) ** pw; at = 6.283 * rq.random(nt); k = rq.integers(nt, size=n); x = (dt * np.cos(at) * 1.2)[k] + rq.normal(size=n) * sg; y = (dt * np.sin(at))[k] + .3 + rq.normal(size=n) * sg; L = L0 + L1 * rq.random(n) ** 1.6; g = (dco(x, y) > .02 + L * .5) & ~devantcam(x, y, .08 + (.25 if L1 > .1 else 0)) & (np.hypot(x - P0[0], y - P0[1]) > .7); g &= ~(relief(x, y) < Z_EAU) if MARE else True
    herbes(x[g], y[g], relief(x[g], y[g]) + zz, L[g], te, M_VG, rq, ray, pl, nom)
touffes(30000 if not LEG else 1500, 260, .7, 9, .8, .075, .12, .42, SAI['TV'] + [(.26, .20, .085) if not GEL else (.28, .24, .17)], .0052, .75, 'brins', -.02)
touffes(60000 if not LEG else 900, 150, .5, 6, .8, .13, .030, .050, SAI['TM'], .0036, .6, 'mousse', .02)
# lumière
MARE and SAI.update(ciel=((.06, .08, .04), (.34, .42, .36), .85)); PLAN == 's_ciel' and SAI.update(ciel=((.40, .46, .54), (.62, .74, .92), 1.05))
ciel(*SAI['ciel']); so = bpy.data.lights.new('soleil', 'SUN'); so.energy = SAI['sol']; so.color = SAI['cs']; so.angle = .012 if not GEL else .05; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); sg = PC.get('sg', 1); D_ = (dc * math.cos(SAI['az']) + la * sg * math.sin(SAI['az'])) * math.sin(SAI['el']) + V3(0, 0, math.cos(SAI['el'])); ob.rotation_euler = Vector(tuple(D_)).to_track_quat('Z', 'Y').to_euler(); e1 = np.cross(D_, V3(0, 0, 1)); e1 /= np.linalg.norm(e1); e2 = np.cross(D_, e1); ce = V3(C0[0], C0[1], .15)
for i in range(0 if LEG or PLAN == 's_ciel' else 620):
    u, v = 17 * (rq.random(2) - .5) * 1.5; h_ = rq.random(6)
    if bruit(np.array([[u, v, 0.]]), .42, 6)[0] > .16 or (u * u + v * v < 1.5 ** 2 and h_[5] < .85): continue
    inst(FV[int(h_[0] * 9)], tuple(ce + D_ * (21 + 5 * h_[1]) + e1 * u + e2 * v), (h_[2] * 6.28, h_[3] * 6.28, h_[4] * 6.28), .9 + 1.3 * h_[1])
cl = ce + (P0 - ce) * .62 - la * sg * 2.4 + V3(0, 0, 2.6); lampe(tuple(cl), tuple(ce), 2.6, SAI['clef'][0] * .80, SAI['clef'][1]); lampe(tuple(ce + dc * 3.4 - la * sg * 2.6 + V3(0, 0, 3.4)), tuple(ce), 1.5, SAI['contre'][0] * .30, (.80, .92, 1.)); lampe(tuple(ce + dc * 3.6 + la * sg * 2.8 + V3(0, 0, 4.2)), tuple(ce), 1.2, SAI['contre'][0] * .60, SAI['contre'][1])
camera(PC, SAI['voile']); studio.co.data.clip_start = .02
for u, v, d_, n_, R_, t_ in PC.get('dev', ()): devant(u, v, d_, n_, R_, t_, FO[:2] + RA[:3], rq, PC['f'])
# ================================================================ la grenouille
M_GR = matiere_attr('peau_g', .40, Subsurface_Weight=.20, Subsurface_Radius=(.05, .028, .014), Subsurface_Scale=.10, Coat_Weight=.20 if not GEL else .10, Coat_Roughness=.24); realiste(M_GR, 6, 30, 125, .20, .27, rug=.40)
M_GL = matiere_attr('lisse_g', .36, Subsurface_Weight=.20, Subsurface_Radius=(.05, .03, .015), Subsurface_Scale=.08, Coat_Weight=.20, Coat_Roughness=.2); realiste(M_GL, 14, 60, 170, .16, .15, rug=.38)
for m_ in (M_GR, M_GL):
    for nd in m_.node_tree.nodes:
        if nd.type == 'BUMP': nd.inputs['Distance'].default_value = .0042
if GEL: givre(M_GR, .80, 8., .47, True); givre(M_GL, .55, 14., .50, True)
GF_ = A3(1, 1, 1) if not GEL else A3(.52, .66, .95)   # gelée : peau plus sombre et bleutée
BRUN, CLAIR, DORE, MASQ, CREME, FONCE = A3(.168, .076, .030) * GF_, A3(.315, .165, .070) * GF_, A3(.40, .245, .115), A3(.012, .008, .006), A3(.60, .52, .39), A3(.055, .028, .015)
L1, L2, L3, B1, B2 = .62, .62, .42, .33, .31
nrm = lambda v: np.asarray(v, float) / (np.linalg.norm(v) + 1e-9)
def os2(a, b, l1, l2, pole):   # articulation : coude ou genou
    a, b = V3(*a), V3(*b); u = b - a; d = np.linalg.norm(u); u = u / (d + 1e-9)
    if d > (l1 + l2) * .995: d = (l1 + l2) * .995; b = a + u * d
    if d < abs(l1 - l2) + .02: d = abs(l1 - l2) + .02
    x = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 * l1 - x * x)); p = V3(*pole); p = nrm(p - u * (p @ u)); return a + u * x + p * h, b
class Membres:   # une patte sculptée d'un bloc à chaque image : muscles fondus, plis nets aux articulations
    def __init__(s, parent, nom, pas): s.par, s.nom, s.pas, s.o = parent, nom, pas, None
    def pose(s, S, coul, k=.026):   # S : (a, b, abscisses, rayons, pôle)
        lo = np.min([np.minimum(a, b) - max(r) - .03 for a, b, u, r, _ in S], 0); hi = np.max([np.maximum(a, b) + max(r) + .03 for a, b, u, r, _ in S], 0); lo = np.floor(lo / s.pas) * s.pas; ax = [np.arange(l, h + s.pas, s.pas, np.float32) for l, h in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
        def d1(P, q): a, b, u_, r_, _ = q; ab = (b - a).astype(np.float32); w = P - a.astype(np.float32); u = np.clip((w @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(w - u[..., None] * ab, axis=-1) - np.interp(u, u_, r_), u
        d = None
        for q in S: e = d1(G, q)[0]; d = e if d is None else smin(d, e, k)
        v, t, _, _ = marching_cubes(d.astype(np.float32), 0, spacing=(s.pas,) * 3); V = v + lo; F = t[:, ::-1]
        R = [d1(V, q) for q in S]; W = np.exp(-np.stack([r[0] for r in R], 1) / .008); W /= W.sum(1, keepdims=True); U_ = np.stack([r[1] for r in R], 1); W2_ = np.exp(-np.stack([r[0] for r in R], 1) / .045); W2_ /= W2_.sum(1, keepdims=True); RP = 0
        for i, (a, b, u_, r_, po) in enumerate(S): e1 = nrm(b - a); e2 = nrm(np.asarray(po) - e1 * (np.asarray(po) @ e1)); e3 = np.cross(e1, e2); w = V - a; RP = RP + W2_[:, i:i + 1] * (np.stack([w @ e2, w @ e1, w @ e3], 1) + A3(0, sum(np.linalg.norm(q[1] - q[0]) for q in S[:i]), 0))
        RP = V.copy() if PLAN in FIXE and PLAN != 's_mare' else RP; N = normales(V, F); C = coul(V, U_, W, N, RP)
        if s.o is None: s.o = vide_maille(s.nom, s.par, M_GR)
        m = s.o.data; m.clear_geometry(); m.from_pydata(V.astype(np.float32), [], F) if 0 else remplit(m, V, F); at = m.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[np.clip(C, 0, 1), np.ones(len(V))].ravel().astype(np.float32)); ar = m.attributes.new('repos', 'FLOAT_VECTOR', 'POINT'); ar.data.foreach_set('vector', RP.ravel().astype(np.float32)); m.update()
def vide_maille(nom, parent, mat): m = bpy.data.meshes.new(nom); o = bpy.data.objects.new(nom, m); col.objects.link(o); o.parent = parent; m.materials.append(mat); return o
def remplit(m, V, F):
    n = len(F); m.vertices.add(len(V)); m.vertices.foreach_set('co', V.ravel().astype(np.float32)); m.loops.add(3 * n); m.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); m.polygons.add(n); m.polygons.foreach_set('loop_start', np.arange(0, 3 * n, 3, dtype=np.int32)); m.polygons.foreach_set('use_smooth', np.ones(n, bool)); m.update(calc_edges=True)
def soude(V, F, pas):   # points presque confondus réunis : sans cela, des triangles minuscules percent la peau quand elle respire
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E = E[np.linalg.norm(V[E[:, 0]] - V[E[:, 1]], axis=1) < .28 * pas]; n, g = connected_components(coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(len(V),) * 2), directed=False)
    W = np.stack([np.bincount(g, V[:, k], n) for k in range(3)], 1) / np.bincount(g, minlength=n)[:, None]; F = g[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]; de = np.bincount(F.ravel(), minlength=n)[:, None] * 2.
    for _ in range(8):   # les points glissent le long de la surface : triangles réguliers, forme inchangée
        N = adoucit(normales(W, F), F, 1); S = np.zeros_like(W)
        for i in range(3): np.add.at(S, F[:, i], W[F[:, (i + 1) % 3]] + W[F[:, (i + 2) % 3]])
        d = S / np.maximum(de, 1) - W; W = W + .5 * (d - N * (d * N).sum(1, keepdims=True))
    return W, F
def adoucit(N, F, k=3):   # directions de gonflement régulières
    for _ in range(k):
        S = N.copy()
        for i in range(3): np.add.at(S, F[:, i], N[F[:, (i + 1) % 3]] + N[F[:, (i + 2) % 3]])
        N = S / (np.linalg.norm(S, axis=1, keepdims=True) + 1e-12)
    return N
class Grenouille:
    """corps trapu, bosse du bassin, deux plis dorés le long du dos, masque noir net du museau à l'épaule, lèvre crème, cuisses rayées ; avant = -Y"""
    def __init__(s, male=False):
        s.r = vide('grenouille'); s.r.scale = (K,) * 3; s.r.rotation_mode = 'XYZ'; s.b = vide('buste', s.r); s.b.rotation_mode = 'QUATERNION'; s.male = male; f_ = .82 if male else 1.; pas = .0085 if PC['cl'] == 'gros' else .0110; pas = .02 if LEG else pas; s.pas = max(.011, pas)
        def f(P):
            x = np.abs(P[..., 0]); d = smin(ell(P, (0, .10, 0), (.285, .46, .195)), ell(P, (0, -.36, .010), (.242, .27, .145)), .12); d = smin(d, ell(P, (0, -.585, -.012), (.125, .135, .070)), .11); d = smin(d, ell(P, (0, .44, .035), (.14, .19, .115)), .12)
            for c in (-1, 1): d = smin(d, ell(P, (c * .150, -.415, .112), (.082, .092, .072)), .05); d = smin(d, ell(P, (c * .168, -.01, .136), (.018, .36, .036)), .022); d = smin(d, ell(P, (c * .215, -.13, -.02), (.085, .13, .10)), .06)
            d = d + .010 * np.exp(-(np.hypot((x - .235) * .5, P[..., 1] + .262, P[..., 2] * 0) / .050) ** 4) * (np.abs(P[..., 2] - .045) < .09)   # tympan en léger creux
            return d
        s.V0, F = soude(*sculpte(f, (-.45, -.85, -.35), (.45, .75, .35), pas), pas); V = s.V0; x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V); s.F = F; s.N = adoucit(normales(V, F), F); b = lambda e, g: bruit(V, e, g)
        fin = .5 + .5 * b(3.2, 2); c = mx(T1(BRUN, n), T1(CLAIR, n), .30 + .55 * fin); c = c * (1 + .16 * b(23, 4) + .10 * b(47, 1))[:, None]
        ta = lisse(.50, .64, b(6.5, 5) * .7 + .45 * b(13, 8)) * lisse(.03, .10, z) * lisse(.60, .3, y); c = mx(c, T1(FONCE, n), .55 * ta)   # taches sombres du dos
        bas = .012 + .035 * lisse(-.2, .4, y); ve = lisse(bas + .015, bas - .085, z + .030 * b(7, 3)); fl_ = mx(T1(CLAIR * 1.15, n), T1(CREME, n), lisse(.0, -.10, z)); c = mx(c, fl_, ve); c = mx(c, T1(FONCE * 1.5, n), .50 * lisse(.42, .60, b(10, 6) * .6 + .5 * b(19, 2)) * ve * lisse(-.16, -.02, z) * lisse(-.15, .02, y))   # flanc marbré
        px = .170 - .05 * lisse(-.18, -.36, y); pli = np.exp(-((x - px) / .017) ** 2) * lisse(.09, .125, z) * lisse(-.34, -.22, y) * lisse(.40, .26, y); c = mx(c, T1(DORE, n), .85 * pli); c = mx(c, T1(FONCE, n), .45 * np.exp(-((x - px - .034) / .014) ** 2) * lisse(.05, .10, z) * lisse(-.20, -.1, y) * lisse(.45, .3, y))
        # masque : trait fin du museau à l'œil, large bande derrière l'œil, qui s'effile au-dessus du bras
        g_ = .006 * b(21, 2) + .003 * b(44, 3); yo = -.425; ax_ = np.interp(y, [-.72, -.60, -.50, -.42, -.30, -.20, -.10, -.02], [.030, .043, .062, .070, .058, .040, .012, -.010]); de = np.interp(y, [-.72, -.60, -.50, -.42, -.34, -.24, -.12, -.02], [.008, .014, .024, .045, .058, .056, .036, .0]); ma = lisse(.006, -.004, np.abs(z - ax_) - de + g_) * lisse(.045, .085, x + .06 * (y > -.55)) * (y < 0)
        c = mx(c, T1(MASQ, n), ma); lz = ax_ - de; bl = np.interp(y, [-.72, -.6, -.42, -.24, -.12, -.03], [.020, .026, .032, .034, .026, .0]); lev = lisse(.004, -.004, np.abs(z - (lz - bl * .55)) - bl * .5 + .5 * g_) * (y < -.02) * lisse(.02, .06, x + .03); c = mx(c, T1((.70, .60, .43), n), .95 * lev)
        mz = lz - bl * 1.12; s.mz = mz; bo = np.exp(-((z - mz) / .0065) ** 2) * lisse(-.20, -.26, y); c = mx(c, T1(MASQ * 1.6, n), .92 * bo); mac = lisse(mz + .004, mz - .008, z) * lisse(-.17, -.24, y); c = mx(c, mx(T1((.42, .34, .25), n), T1(CREME, n), lisse(-.02, -.10, z)), mac); c = mx(c, T1(FONCE * 1.8, n), .55 * mac * lisse(.25, .5, b(15, 4)) * lisse(-.12, -.05, z))
        ty = np.hypot(y + .262, z - .045); an = lisse(.010, .003, np.abs(ty - .047)) * lisse(.17, .20, x); c = mx(c, T1((.075, .042, .024), n), .75 * an); V[:] -= s.N * (.010 * bo)[:, None]
        if male: c = c * mx(T1((.72, .66, .62), n), T1((1, 1, 1), n), lisse(.1, -.05, z))
        s.c = c; s.B = peau('corps', V, F, c, s.b, M_GR); s.go = lisse(-.035, -.10, z) * np.exp(-((y + .44) / .17) ** 2) * lisse(.24, .10, x); s.fl = lisse(.10, .24, x) * np.exp(-((y - .06) / .22) ** 2) * lisse(.16, .05, np.abs(z)); s.w = lisse(-.16, -.44, y)[:, None]; s.wn = lisse(-.62, -.69, y) * lisse(.012, .035, z)
        # yeux : iris doré en haut, brun en bas, pupille ovale couchée
        M_IR = matiere_attr('iris_g', .10, Coat_Weight=1., Coat_Roughness=.015); s.Y = []; W, Fs = [], []; ns, nr = (150, 90) if not LEG else (40, 24); r_ = .074
        for i in range(nr + 1):
            for j in range(ns): a, h = math.pi * i / nr, 6.2832 * j / ns; W.append((math.cos(a), math.sin(a) * math.cos(h), math.sin(a) * math.sin(h)))
        W = np.array(W); Fs = np.array([(i * ns + j, i * ns + (j + 1) % ns, (i + 1) * ns + (j + 1) % ns, (i + 1) * ns + j) for i in range(nr) for j in range(ns)]); u, v = W[:, 1], W[:, 2]; ro = np.arccos(np.clip(W[:, 0], -1, 1)); el = np.hypot(u / .50, (v - .02) / .33); aa = np.arctan2(v, u); m_ = len(W)
        fib = .5 + .5 * np.sin(aa * 41 + 5 * np.sin(aa * 7) + 9 * ro); ir = mx(T1((.110, .045, .014), m_), T1((.62, .36, .10), m_), np.clip(lisse(-.05, .45, v) * (.55 + .5 * fib) + .10 * fib, 0, 1)); ir = mx(ir, T1((.030, .014, .007), m_), .75 * lisse(.22, .05, np.abs(v + .03))); ir = mx(ir, T1((.78, .50, .17), m_), .85 * np.exp(-((el - 1.13) / .10) ** 2)); ir = mx(ir, T1((.002, .002, .002), m_), lisse(1.05, .98, el)); ir = mx(ir, T1((.012, .007, .005), m_), lisse(1.12, 1.26, ro))
        if GEL: ir = mx(ir, T1((.36, .42, .47), m_), .72 * lisse(1.5, .4, ro) + .2)   # cristallin gelé : œil voilé
        s.PA = []; tl = len
        for c_ in (-1, 1):
            e = vide('oeil', s.b); g = peau('globe', W * r_ * (np.array([c_, 1, 1])), Fs if c_ > 0 else Fs[:, ::-1], ir, e, M_IR); o_ = vide('orb', e); g.rotation_euler = (0, .16 * -c_, c_ * -.34)
            Vc, Fc = calotte(1., 64, 26, 1.50); q = T1(BRUN * 1.35, len(Vc)) * (1 + .20 * bruit(Vc, 9, 2) + .12 * bruit(Vc, 22, 2))[:, None]; p = peau('paup', Vc * .0800, Fc, q, e, M_GL); p.data.polygons.foreach_set('use_smooth', [True] * len(p.data.polygons)); p2 = peau('paup_b', Vc * .0785, Fc, T1((.30, .20, .13), len(Vc)) * (1 + .15 * bruit(Vc, 20, 2))[:, None], e, M_GL)
            for p_ in (p, p2): m2 = p_.modifiers.new('s', 'SOLIDIFY'); m2.thickness = .007; m2.offset = -.2
            s.Y.append((e, p, p2, c_))
        s.NA = [bosse('narine', (.008, .012, .007), matiere('pup', (.004, .003, .003), .3), s.b, (0, 0, 0)) for _ in (0, 1)]
        pj = .017 if LEG else .0100 if PC['cl'] == 'gros' else .0125; s.J = {(c_, a): Membres(s.r, f'patte{c_}{a}', pj) for c_ in (-1, 1) for a in (0, 1)}; s.T = Tuyaux(s.r, M_GL, 30, 14); s.W = None; s.f_ = f_
        s.SA = [bosse('sac', (.12, .13, .11), M_GL, s.b, (0, 0, 0)) for _ in (0, 1)] if male else []
        for o in s.SA: couleurs(o, T1((.40, .30, .22), len(o.data.vertices))); repos(o, np.array([v.co for v in o.data.vertices]))
    def tete_(s, P, w, te):   # la tête tourne et s'incline un peu sur le cou
        pv = V3(0, -.20, -.02); M = np.array((qz(te[1]) @ qx(te[0])).to_matrix()); return P * (1 - w) + ((P - pv) @ M.T + pv) * w, M
    def pose(s, t=0., C=(0, 0, .335), tang=.42, lac=0., roul=0., te=(.20, 0.), pieds=None, mains=None, gorge=0., clig=0., flanc=1., souf=1., sac=0., bec=0.):
        """repère de l'animal ; pieds[c] = (point, talon, doigts, écart) ; mains[c] = (poignet, doigts, écart) ; te[0] > 0 baisse le museau"""
        C = V3(*C); q = qz(lac) @ qx(-tang) @ qy(roul); s.b.rotation_quaternion = q; s.b.location = C; R = np.array(q.to_matrix()); H = lambda *p: C + R @ V3(*p)
        V = s.V0 + s.N * (.032 * gorge * s.go + .013 * math.sin(2 * math.pi * 1.15 * t) * s.fl * flanc)[:, None]; V, Mt = s.tete_(V, s.w, te); maj(s.B, V)
        for e, p, p2, c in s.Y:
            o = V3(c * (.168 - .010 * clig), -.425, .134 - .034 * clig); o, _ = s.tete_(o[None], 1., te); e.location = o[0]; e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Matrix(Mt).to_quaternion(); p.rotation_euler = (0, c * (-.92 + 1.12 * clig), 0); p2.rotation_euler = (0, c * (4.02 - .98 * clig), 0)
        for o, c in zip(s.NA, (-1, 1)): o.location = s.tete_(V3(c * .058, -.668, .030)[None], 1., te)[0][0]
        for o, c in zip(s.SA, (-1, 1)): k = max(.02, sac); o.scale = (.25 + .95 * k,) * 3; o.location = V3(c * (.17 + .10 * k), -.25, -.045)
        pieds = pieds or {c: PIED0(c) for c in (-1, 1)}; mains = mains or {c: MAIN0(c) for c in (-1, 1)}; L = []; WB = []
        for c in (-1, 1):
            f, tal, dg, ec = pieds[c][:4]; f = V3(*f); hi = H(c * .115, .40, -.005); an = f + nrm(tal) * L3; ge, an = os2(hi, an, L1, L2, R @ V3(c * .66, -1, .02) if len(pieds[c]) == 4 else pieds[c][4]); f2 = an + nrm(f - an) * L3 * .98; po = ge - (hi + an) / 2
            s.J[c, 0].pose([(hi, ge, [0, .18, .45, .8, 1], [.105, .138, .130, .082, .062], po), (ge, an, [0, .10, .34, .75, 1], [.060, .072, .088, .050, .040], po), (an, f2, [0, .2, .7, 1], [.040, .040, .034, .034], V3(0, 0, 1))], s.teinte_ar(c))
            dv = nrm(dg); lat = nrm(np.cross(dv, V3(0, 0, 1))) * c; hau = nrm(np.cross(lat * c, dv)); st = an * .30 + f2 * .70; TT = []
            for w, lg in ((-.55, .17), (-.27, .27), (0., .38), (.27, .52), (.56, .36)): w = w * ec; d = dv * math.cos(w) + lat * math.sin(w); pl = max(0, 1 - ec) * 0; e = f2 + d * lg; m1 = f2 + d * lg * .36 + hau * .020; m2 = f2 + d * lg * .70 + hau * .010; sol_ = -.02 < f2[2] < .10 and abs(dv[2]) < .3; e[2] = .012 if sol_ else e[2]; TT.append(np.array([st + d * .03, f2 + d * .02, m1, m2, e])); L.append((TT[-1], ([0, .25, .45, .55, .72, .80, .93, 1], [.020, .022, .0185, .0195, .015, .016, .0125, .011]), (1, .85)))
            WB.append((TT, hau))
            w_, dm, ec = mains[c][:3]; sh = H(c * .165, -.135, -.050); co_, w_ = os2(sh, w_, B1, B2, R @ V3(c * .75, .55, -.45) if len(mains[c]) == 3 else mains[c][3]); po = co_ - (sh + w_) / 2
            s.J[c, 1].pose([(sh, co_, [0, .15, .5, 1], [.078, .088, .072, .050], po), (co_, w_, [0, .28, .7, 1], [.050, .060, .042, .033], po)], s.teinte_av(c))
            dm = nrm(dm); lm = nrm(np.cross(dm, V3(0, 0, 1))) * c; hm = nrm(np.cross(lm * c, dm)); sol_ = -.02 < w_[2] < .12 and abs(dm[2]) < .3
            for w, lg in ((-.80, .15), (-.28, .19), (.22, .23), (.72, .17)): w = w * ec; d = dm * math.cos(w) + lm * math.sin(w); e = w_ + d * lg; e[2] = .012 if sol_ else e[2]; m1 = w_ + d * lg * .5 + hm * .016; L.append((np.array([w_ - d * .02, w_ + d * .025, m1, e]), ([0, .3, .5, .62, .78, .92, 1], [.022, .021, .0165, .0175, .0135, .0135, .011]), (1, .88)))
        s.T.pose(L, s.teinte_d); s.palmure(WB)
    def palmure(s, WB):   # peau fine entre les orteils
        n, m = 9, 6; P = []
        for TT, h in WB:
            for a, b in zip(TT, TT[1:]):
                A, B = bezier(a, 40), bezier(b, 40); la_ = np.linalg.norm(a[-1] - a[1]); lb = np.linalg.norm(b[-1] - b[1])
                for i in range(n):
                    for j in range(m): k = j / (m - 1); u = i / (n - 1); cr = 1 - .42 * math.sin(math.pi * k); qa = .22 + .52 * u * cr; P.append(A[int(qa * 39)] * (1 - k) + B[int((.22 + .52 * u * cr * (la_ / lb) ** .6) * 39)] * k - h * .004)
        P = np.array(P)
        if s.W is None: F = [(q * n * m + i * m + j, q * n * m + i * m + j + 1, q * n * m + (i + 1) * m + j + 1, q * n * m + (i + 1) * m + j) for q in range(8) for i in range(n - 1) for j in range(m - 1)]; s.W = peau('palmure', P, F, T1(BRUN * 1.1, len(P)), s.r, M_GL); s.W.modifiers.new('s', 'SOLIDIFY').thickness = .004
        else: maj(s.W, P)
    def base(s, V, RP, N): n = len(V); f = .82 if s.male else 1; return mx(mx(T1(BRUN, n), T1(CLAIR, n), .35 + .45 * (.5 + .5 * bruit(RP, 5, 1))), T1(CREME * .85, n), .75 * lisse(-.25, -.80, N[:, 2])) * f * (1 + .14 * bruit(RP, 27, 4))[:, None]
    def teinte_ar(s, c):
        def f(V, U_, W, N, RP): k = W.argmax(1); u = U_[np.arange(len(V)), k]; b = lisse(.30, .62, np.cos(u * np.array([19., 17., 21.])[k] + np.array([.6, 1.2, 0.])[k] + .5 * bruit(RP, 7, 3))) * lisse(-.15, .35, N[:, 2]) * lisse(0, .10, u); return mx(s.base(V, RP, N), T1(FONCE, len(V)), .72 * b)
        return f
    def teinte_av(s, c):
        def f(V, U_, W, N, RP): k = W.argmax(1); u = U_[np.arange(len(V)), k]; b = lisse(.45, .75, np.cos(u * 13 + 2.2 * k + .6 * bruit(RP, 7, 5))) * lisse(0, .5, N[:, 2]) * (k == 1); return mx(s.base(V, RP, N), T1(FONCE, len(V)), .45 * b)
        return f
    def teinte_d(s, V, u, k): n = len(V); return mx(T1(CLAIR * .95, n), T1(BRUN * .8, n), .5 + .4 * np.cos(u * 26)) * (1 + .12 * bruit(V, 30, 2))[:, None]
PIED0 = lambda c, d=(0, 0, 0): (V3(c * .50, .06, .030) + V3(*d), V3(-c * .16, .40, .055), V3(c * .30, -1, 0), 1.)
MAIN0 = lambda c, d=(0, 0, 0): (V3(c * .275, -.40, .045) + V3(*d), V3(-c * .28, -1, 0), 1.)
def soupir(t, f=2.1): return (.5 + .5 * math.sin(2 * math.pi * f * t)) * (.65 + .35 * math.sin(1.7 * t))   # la gorge bat
# ---- saut : ramassée, détente pieds au sol, vol, réception sur les mains
def saut(G, t, t1, Tp=.30, Tf=.80, dy=-.86, dz=.50, av=0., fin=.42, **k):
    C0_ = V3(0, 0, .335); t2, t3 = t1 + Tp, t1 + Tp + Tf; v = V3(0, dy, dz) * 2 / Tp; za = .36; g = 2 * (C0_[2] + dz - .03 - za + v[2] * Tf) / Tf ** 2; Dy = dy + v[1] * Tf; fin_y = Dy - .30; tas = E(t, (t1 - .40, 0), (t1 - .05, 1))
    if t <= t2: u = max(0, (t - t1) / Tp); C = C0_ + V3(0, .05 * tas, -.075 * tas) * (1 - u) + V3(0, dy, dz) * u * u; tang = .42 - .18 * tas * (1 - u) + .12 * lisse(0, .7, u)
    elif t <= t3: u = t - t2; C = C0_ + V3(0, dy, dz) + v * u - V3(0, 0, .5 * g * u * u); tang = .54 - .86 * lisse(0, 1, u / Tf)
    else: u = t - t3; w = lisse(0, .42, u); C = V3(0, Dy + (fin_y - Dy) * (1 - math.exp(-u * 7)), za + (.335 - za) * w - .13 * math.exp(-((u - .13) / .09) ** 2)); tang = -.32 + (fin + .32) * lisse(.02, .40, u)
    vol = max(0, min(1, (t - t2) / Tf)); R = np.array(qx(-tang).to_matrix()); P, M = {}, {}
    for c in (-1, 1):
        f0, ta0, do0, _ = PIED0(c); f1 = f0 + V3(0, fin_y, 0); hi = C + R @ V3(c * .115, .40, -.005)
        if t <= t2: u = max(0, (t - t1) / Tp); e = lisse(.1, 1, u); ta = nrm(ta0) * (1 - e) + nrm(hi - f0) * e; P[c] = (f0, ta, do0, 1., nrm(V3(c * .66, -1, .02)) * (1 - .3 * e) + V3(c * .5, 0, .2) * e)
        else:
            ar = R @ V3(c * .16, 1.52, -.20); pl = V3(c * .40, -.28, -.26); r = lisse(.42, .92, vol); f = hi + ar * (1 - r) + (R @ pl) * r; fd = nrm(ar) * (1 - r) + V3(c * .25, -.8, -.45) * r; b = lisse(t3 - .02, t3 + .12, t); f = f * (1 - b) + f1 * b
            if b >= 1: P[c] = (f1, ta0, do0, 1.)
            else: s0 = lisse(0, .16, t - t2); fd = do0 * (1 - s0) + nrm(fd) * s0; ta = nrm(hi - f) * (1 - r) + nrm(V3(-c * .16, .40, .12)) * r; fd = fd * (1 - b) + do0 * b; P[c] = (f, ta * (1 - b) + nrm(ta0) * b, fd, .35 + .65 * max(r, 1 - s0), nrm(V3(c * .66, -1, .02)) * (.7 + .3 * r) + V3(c * .5, 0, .2) * (1 - r))
        w0, d0, _ = MAIN0(c); w1 = w0 + V3(0, fin_y, 0); sh = C + R @ V3(c * .165, -.135, -.05); bk = sh + R @ V3(c * .07, .52, -.10); fw = sh + R @ V3(c * .06, -.44, -.12) + V3(0, 0, -.18); a = lisse(t1 + .35 * Tp, t1 + .95 * Tp, t); h = lisse(.45, .85, vol); w = w0 * (1 - a) + (bk * (1 - h) + fw * h) * a; b = lisse(t3 - .10, t3 + .02, t); w = w * (1 - b) + w1 * b; d = d0 * (1 - a) + (nrm(R @ V3(c * .05, 1, -.1)) * (1 - h) + V3(-c * .1, -1, -.35) * h) * a; d = d * (1 - b) + d0 * b; M[c] = (w, d, 1 - .6 * a * (1 - h))
    G.pose(t, C, tang, te=(.20 - .12 * E(t, (t1, 0), (t2, 1), (t3, 1), (t3 + .4, 0)) + k.get('tb', 0), 0), pieds=P, mains=M, gorge=soupir(t) * (t < t1 or t > t3 + .3), clig=E(t, (t1 + .02, 0), (t2, .35), (t2 + .15, .12), (t3 - .10, .12), (t3 + .02, 1), (t3 + .22, 1), (t3 + .36, 0))); return fin_y
def marche(G, t, v, z=.30, tang=.22, T=.92, te=(.10, 0.), dep=0., duty=.72, clig=0., amp=1., **k):   # marche en diagonale, pieds plantés ; v < 0 : à reculons
    y = dep - v * t; ph = t / T; P, M = {}, {}; pasl = v * T
    def pied(f0, dec, haut):   # posé pendant duty, puis lancé vers l'avant
        n = math.floor(ph + dec); u = ph + dec - n; yp = lambda m: dep - v * T * (m - dec + duty / 2)   # endroit de l'appui n
        if u < duty: return f0 + V3(0, yp(n), 0), 0.
        w = (u - duty) / (1 - duty); q = lisse(0, 1, w); return f0 + V3(0, yp(n) * (1 - q) + yp(n + 1) * q, haut * math.sin(math.pi * w)), math.sin(math.pi * w)
    for c in (-1, 1):
        f0, ta, do, _ = PIED0(c); f, w = pied(f0, .0 if c > 0 else .5, .07); P[c] = (f, ta + V3(0, 0, .10 * w), do, 1 - .3 * w); w0, d0, _ = MAIN0(c); m, w = pied(w0, .5 if c > 0 else .0, .09); M[c] = (m, d0 + V3(0, 0, -.25 * w), 1 - .35 * w)
    w = 2 * math.pi * ph; G.pose(t, (.022 * math.sin(w), y, z + .010 * math.sin(2 * w)), tang + .02 * math.sin(2 * w + 1), lac=.07 * math.sin(w), roul=.04 * math.sin(w + .5), te=(te[0], te[1] - .06 * math.sin(w)), pieds=P, mains=M, gorge=soupir(t), clig=clig, **k); return y
TAPIE = dict(C=(0, .02, .205), tang=.13, te=(.12, 0.))   # tapie au sol : pattes ramassées, menton près des feuilles
def tapie(G, t, k=1., te=0., **kw):   # k = 0 assise basse, 1 tapie
    P = {c: (V3(c * (.50 - .03 * k), .04, .028), V3(-c * .16, .40, .055), V3(c * .30, -1, 0), 1.) for c in (-1, 1)}; M = {c: (V3(c * (.275 - .045 * k), -.40 + .07 * k, .042), V3(-c * (.28 + .4 * k), -1, 0), 1.) for c in (-1, 1)}; G.pose(t, (0, .02 * k, .30 - .095 * k), .30 - .17 * k, te=(.17 - .05 * k + te, 0), pieds=P, mains=M, **kw)
class Prise:   # retient une pose au lieu de l'appliquer, pour fondre deux attitudes
    def pose(s, *a, **k): s.a = dict(zip(('t', 'C', 'tang'), a)); s.a.update(k)
def fond(G, A, B, k):
    m = lambda a, b: a if isinstance(a, bool) else {c: m(a[c], b[c]) for c in a} if isinstance(a, dict) else tuple(m(x, y) for x, y in zip(a, b)) if isinstance(a, tuple) else a * (1 - k) + b * k
    D = dict(lac=0., roul=0., te=(.20, 0.), gorge=0., clig=0., flanc=1.); a, b = {**D, **A.a}, {**D, **B.a}; G.pose(**{c: m(a[c], b[c]) if c not in ('t',) else a[c] for c in a if c in b})
AVANT = set(o.name for o in bpy.data.objects); G_ = Grenouille(); G2 = Grenouille(True) if MARE else None; OR = V3(0, 0, .022); G_.r.location = OR; MOI = [o for o in bpy.data.objects if o.name not in AVANT]
# ================================================================ l'abri : trois feuilles mortes posées sur elle, moulées sur son dos
FEU3 = []
def hauteur(objs, x, y):   # hauteur de son corps vue du dessus
    bpy.context.view_layer.update(); H = np.zeros((90, 90)) - 9; 
    for o in objs:
        if o.type != 'MESH' or not len(o.data.vertices): continue
        n = len(o.data.vertices); V = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', V); M = np.array(o.matrix_world); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; i = np.clip(((V[:, 0] + .45) / .01).astype(int), 0, 89); j = np.clip(((V[:, 1] + .45) / .01).astype(int), 0, 89); np.maximum.at(H, (i, j), V[:, 2])
    from scipy.ndimage import maximum_filter, gaussian_filter
    H = np.where(H < 0, .02, H); H = gaussian_filter(maximum_filter(H, 5), 2.8); from scipy.ndimage import map_coordinates; return map_coordinates(H, [(np.ravel(x) + .45) / .01, (np.ravel(y) + .45) / .01], order=3, mode='nearest')
if PC.get('abri'):
    tapie(G_, 0, 1.); r3 = np.random.default_rng(5)
    for i, (x, y, a, k, dz, ge, ro) in enumerate(((.10, .155, 2.45, .50, .014, 'erable', (.02, .05)), (-.105, .165, .85, .47, .027, 'chene', (.05, -.10)), (.045, .055, 1.75, .40, .040, 'hetre', (-.05, .12)))):
        V, F, nv = limbe_f(ge, r3); V = V * A3(k, k, k * .55); V = rotz(rotx(roty(V, ro[1]), ro[0]), a) + A3(x, y, 0); h = hauteur(MOI, V[:, 0], V[:, 1]); cen = np.hypot(V[:, 0] - x, V[:, 1] - y); z = h * .92 + .035 * np.exp(-(cen / .2) ** 2) + dz + .55 * V[:, 2]; z = np.maximum(z, h + .008 + .4 * dz); W = np.c_[V[:, 0], V[:, 1], z + 0]
        g = r3.random(4) * 6; q = V - A3(x, y, 0); c = np.array(SAI['TS'][(3, 0, 5)[i]])[None] * (1.05 + .30 * bruit(q, 9, g[0]) + .14 * bruit(q, 38, g[1]))[:, None]; c = mx(c, T1((.050, .030, .018), len(q)), .55 * lisse(.35, .8, bruit(q, 20, g[2]))); c = c * (1 + .42 * nv)[:, None]; me = fin_(maille_c('feuille3', W, F, np.clip(c, 0, 1), M_F3), 2); o = inst(me, (0, 0, 0), (0, 0, 0), 1.); o.modifiers.new('e', 'SOLIDIFY').thickness = .003; FEU3.append(o); LIT.append(o)
# ================================================================ givre : aiguilles de glace sur le bord des feuilles, sur elle, et neige fine
def aiguilles(P, N, L, ray, mat, nom='givre', parent=None):
    n = len(P); t = np.linspace(0, 1, 3)[None, :, None]; q = P[:, None] + N[:, None] * L[:, None, None] * t; h = bpy.data.hair_curves.new(nom); h.add_curves([3] * n); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(ray * np.array([1, .75, .12]), n).astype(np.float32)); h.materials.append(mat); o = bpy.data.objects.new(nom, h); col.objects.link(o); o.parent = parent; return o, h, q
if GEL:
    for m_, a, b, c in ((M_FS, .90, 7., .50), (M_F3, .90, 7., .50), (M_HU, .9, 5., .42), (M_BR, .9, 8., .45), (M_EC, .55, 3., .52), (M_VG, .85, 6., .42)): givre(m_, a, b, c)
    M_GI = matiere('aiguille', (.86, .92, .98), .25, Specular_IOR_Level=.8, Transmission_Weight=.35, IOR=1.31); M_NE = matiere('neige_', (.82, .87, .93), .6, Subsurface_Weight=.3, Subsurface_Scale=.02)
    if not LEG:
        bpy.context.view_layer.update(); PP, NN = [], []
        for o in LIT:   # surtout près de la caméra
            p = np.array(o.matrix_world.translation); d_ = np.linalg.norm(p[:2] - C0[:2]) if o not in FEU3 else 0
            if d_ > (1.5 if PC['cl'] != 'large' else 2.6): continue
            me = o.data; n = len(me.vertices); V = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); ne = np.empty(len(me.edges) * 2, np.int32); me.edges.foreach_get('vertices', ne); lp = np.empty(len(me.loops), np.int32); me.loops.foreach_get('edge_index', lp); b_ = np.bincount(lp, minlength=len(me.edges)) == 1; E_ = ne.reshape(-1, 2)[b_]; M = np.array(o.matrix_world); W = V @ M[:3, :3].T + M[:3, 3]; m = int(520 if o not in FEU3 else 2600); i = rg.integers(len(E_), size=m); u = rg.random((m, 1)); p = W[E_[i, 0]] * (1 - u) + W[E_[i, 1]] * u; ex = p - W.mean(0); ex /= np.linalg.norm(ex, axis=1, keepdims=True) + 1e-9; nn = ex * .8 + A3(0, 0, .75) + rg.normal(size=(m, 3)) * .45; PP.append(p); NN.append(nn)
            f_ = me.polygons; m2 = m // 2; i = rg.integers(n, size=m2); PP.append(W[i]); NN.append(A3(0, 0, 1) + rg.normal(size=(m2, 3)) * .55)
        PP, NN = np.concatenate(PP), np.concatenate(NN); NN /= np.linalg.norm(NN, axis=1, keepdims=True); am = .5 + .5 * bruit(PP, 5, 3); aiguilles(PP, NN, (.004 + .013 * rg.random(len(PP)) ** 1.5) * (.35 + am), .00055, M_GI)
        n = 50000; x, y = rg.normal(size=n) * 1.4, rg.normal(size=n) * 1.4; k = (dco(x, y) > .10) & (bruit(W2(x, y), 2.2, 4) > .1); x, y = x[k], y[k]; aiguilles(np.c_[x, y, relief(x, y) + .02], nrm_ := (lambda a: a / np.linalg.norm(a, axis=1, keepdims=True))(rg.normal(size=(len(x), 3)) * .5 + A3(0, 0, 1)), .015 + .03 * rg.random(len(x)), .0006, M_GI)
GSUR = []
def givre_sur(G, dens=1.):   # cristaux courts sur sa peau, dessus du corps et des pattes
    for o in [G.B] + [j.o for j in G.J.values()] + [y[1] for y in G.Y]:
        me = o.data; n = len(me.vertices); V, N = np.empty(n * 3, np.float32), np.empty(n * 3, np.float32); me.vertices.foreach_get('co', V); me.vertices.foreach_get('normal', N); V, N = V.reshape(-1, 3), N.reshape(-1, 3); M = np.array(o.matrix_world); W = V @ M[:3, :3].T + M[:3, 3]; Nw = N @ M[:3, :3].T; Nw /= np.linalg.norm(Nw, axis=1, keepdims=True) + 1e-9; Nw *= np.sign(((W - W.mean(0)) * Nw).sum()); pr = lisse(.15, .9, Nw[:, 2]) * (.35 + .65 * lisse(-.3, .5, bruit(W, 22, 2) + .5 * bruit(W, 60, 1))); m = int((9000 if o == G.B else 2600 if o.name.startswith('patte') else 500) * dens); i = rg.choice(n, size=m, p=pr / pr.sum()); q = W[i] + rg.normal(size=(m, 3)) * .0012; d = Nw[i] + rg.normal(size=(m, 3)) * .50; d /= np.linalg.norm(d, axis=1, keepdims=True); GSUR.append((*aiguilles(q, d, (.0008 + .0026 * rg.random(m) ** 2) * (1 if not o.name.startswith('paup') else .55), .00026, M_GI, 'givre_s')[1:], rg.random(m)))
def pousse(k):   # k de 0 à 1 : les cristaux grandissent, chacun à son heure
    for h, q, a in GSUR: u = np.clip((k * 1.5 - a) / .5, .0, 1)[:, None, None]; h.position_data.foreach_set('vector', (q[:, :1] + (q - q[:, :1]) * u).ravel().astype(np.float32)); h.update_tag()
# ================================================================ mare, mâle qui chante, oiseaux, feuilles qui tombent
EAU = None
if MARE:
    M_EA = matiere('eau', (.010, .011, .007), .035, Specular_IOR_Level=.75, IOR=1.33); grain(M_EA, 7, .10); n = 230; gx = np.linspace(-.6, 4.0, n); gy = np.linspace(-1.0, 3.0, 170); X, Y = np.meshgrid(gx, gy, indexing='ij'); EV = np.c_[X.ravel(), Y.ravel(), np.full(X.size, Z_EAU)]; EAU = maille_np('eau', EV, np.array([(i * 170 + j, (i + 1) * 170 + j, (i + 1) * 170 + j + 1, i * 170 + j + 1) for i in range(n - 1) for j in range(169)]), M_EA, None); MA = (.52, .52)
    def onde(t, F): d = np.hypot(EV[:, 0] - MA[0], EV[:, 1] - MA[1]); z = .0011 * np.sin(9 * EV[:, 0]) + .0009 * np.sin(13 * EV[:, 1] - 4 * EV[:, 0]); return EV + np.c_[0 * d, 0 * d, z + lisse(.40, .24, d) * sum(.0050 * np.sin(38 * (d - .42 * (t - a))) * np.exp(-((d - .42 * (t - a)) / .10) ** 2) * math.exp(-1.1 * (t - a)) * (t > a) for a in F)]
OIES = []
if PLAN == 's_ciel':
    M_OI = matiere('oie', (.020, .017, .015), .9)
    def rame(a, d, L, r, k):   # branche nue qui se ramifie
        b = [a + d * L * t + rg.normal(size=3) * .07 * L * t for t in (0, .35, .7, 1)]; tronc_(b, r, r * .35, M_EC, 26, 8, .1)
        if k: [rame(b[1 + j % 3], nrm_(d + rg.normal(size=3) * .55 + A3(0, 0, .12)), L * (.42 + .2 * rg.random()), r * .42, k - 1) for j in range(5)]
    nrm_ = lambda v: v / np.linalg.norm(v)
    for (p, r) in TRP[:9]:
        for h in np.arange(3.2, 24, 1.5): a = rg.random() * 6.28; h += rg.random(); d = A3(math.cos(a), .55 * math.sin(a), .55); rame(A3(p[0], p[1], h) + .6 * r * d * A3(1, 1, 0), nrm_(d), 1.6 + 2.2 * rg.random(), .10 * (1 - h / 36), 3 if h < 14 else 2)
    def aile_o(c): V = []; prof = [(0, .16, -.10), (.35, .15, -.12), (.75, .08, -.14), (1.15, -.06, -.17), (1.5, -.24, -.27)]; [V.extend([(c * x, -a, 0), (c * x, -b, 0)]) for x, a, b in prof]; return np.array(V, float), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(4)]
    for i in range(13):
        r = (i + 1) // 2; c = 1 if i % 2 else -1; e = vide('oie'); bosse('co', (.12, .42, .11), M_OI, e, (0, 0, 0)); bosse('cou', (.045, .30, .045), M_OI, e, (0, -.62, .02)); bosse('te', (.055, .10, .05), M_OI, e, (0, -.92, .03)); bosse('qu', (.09, .16, .03), M_OI, e, (0, .48, .0)); A = [peau('ai', *aile_o(k), T1((.03, .03, .03), 10), e, M_OI) for k in (-1, 1)]; [a.modifiers.new('s', 'SOLIDIFY').__setattr__('thickness', .02) for a in A]; OIES.append((e, A, V3(c * r * 1.5 + .08 * rg.normal(), r * .80 + .10 * rg.normal(), .1 * rg.normal()), 6.28 * ((i * .618) % 1)))
TOMB = []
if 0:   # feuilles qui tombent : trop coûteuses (toute l'image à recalculer)
    for i in range(5 if PLAN == 's_large' else 3): o = inst(FS[(4, 1, 7, 9, 3)[i]], (0, 0, 0), (0, 0, 0), .40 + .10 * rg.random()); o.data = o.data; TOMB.append((o, ((-.75, .9), (.65, .55), (1.1, 1.6), (-1.35, 1.9), (.1, 2.3))[i], (-.3, .5, 1.3, 2.0, 1.0)[i], rg.random(3) * 6.28))
def tombent(t):
    for o, (x, y), t0, g in TOMB:   # chute en feuille morte, puis immobile au sol
        zg = zs(x, y) + .075; h = 1.9 - .62 * (t - t0); w = 2.6 * (t - t0) + g[0]; k = lisse(zg, zg + .35, h); o.location = (x + .16 * math.sin(w) * k, y + .10 * math.sin(w * .8 + 1) * k, max(zg, h)); o.rotation_euler = (.65 * math.cos(w) * k + .12, .55 * math.cos(w * .8 + 1) * k, g[2] + .8 * min(t - t0, 3.))
if not GEL and not any(m.o for m in G_.J.values()): assise(0) if 'assise' in globals() else G_.pose(0.)   # les pattes naissent à la première pose : elles doivent exister avant la liste des acteurs
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT and o not in FEU3 and o.name.split('.')[0] not in ('givre',)]
# ================================================================ jeu
def assise(t, G=None, lace=0., clig=0., te=(0, 0), dz=0., **k): (G or G_).pose(t, (0, 0, .335), .42, te=(.20 + te[0], te[1]), gorge=soupir(t), clig=clig, **k)
def _s_saut(t): saut(G_, t, .80, dy=-.71)   # se pose entière dans le cadre
def _s_large(t): k = E(t, (1.5, 0), (1.75, 1)); G_.r.rotation_euler = (0, 0, .35); assise(t, clig=cli(t, .8, 2.6), te=(-.05 * k, .22 * k)); tombent(t)
def _s_face(t): assise(t, clig=cli(t, 1.0, 1.32, 2.9), te=(-.02 + .03 * math.sin(.8 * t), .10 * E(t, (1.9, 0), (2.1, 1), (3.0, 1), (3.3, 0))))
def _s_masque(t): assise(t, clig=E(t, (1.55, 0), (1.64, 1), (1.72, 1), (1.90, 0)) + E(t, (3.0, 0), (3.08, 1), (3.13, 1), (3.3, 0)), te=(.02 * math.sin(.9 * t), 0))
def _s_profil(t): k = E(t, (1.2, 0), (1.45, 1), (2.8, 1), (3.1, 0)); assise(t, clig=cli(t, .7, 2.3), te=(-.10 * k, 0), dz=0)
def _s_marche(t): marche(G_, t, .42, dep=.75, clig=cli(t, 1.2, 3.0)); tombent(t)
def _s_abri(t):   # elle recule en se dandinant sous les feuilles, puis se tasse
    T_ = 2.7; A, B = Prise(), Prise(); marche(A, min(t, T_), -.26, z=.235, tang=.15, T=.90, dep=-.70, te=(.10, 0), clig=max(cli(t, 1.4), cli(t, 3.6))); tapie(B, t, 1., gorge=.6 * soupir(t), clig=max(cli(t, 1.4), cli(t, 3.6))); fond(G_, A, B, lisse(T_ - .25, T_ + .35, t))
def _s_gele_a(t): k = 1.; f = E(t, (0, 1), (2.4, .2)); tapie(G_, t, k, te=-.12 * (1 - E(t, (.3, 0), (1.5, 1))), gorge=soupir(t, 1.5) * f, flanc=f, clig=E(t, (.5, 0), (.9, .55), (1.15, .42), (1.8, 1)))
def _s_froid(t): tapie(G_, t, 1., gorge=.7 * soupir(t, 1.6), flanc=1.3, clig=.30 + .70 * E(t, (1.1, 0), (1.3, 1), (1.45, 1), (1.75, 0)))   # le foie travaille : elle respire, paupières lourdes
def _gel(t): tapie(G_, 0, 1., flanc=0., clig=1.); GSUR or LEG or (bpy.context.view_layer.update(), givre_sur(G_))
def _s_givre(t): _gel(t); pousse(.06 + .94 * lisse(0, 3.8, t))
_s_gele_g = _s_gface = _s_gdessus = _s_goeil = _s_glarge = _s_degel_g = _gel
def _s_degel_p(t):   # le flanc bat, puis la gorge, puis les yeux s'ouvrent, elle redresse la tête
    f = E(t, (1.05, 0), (1.6, 1.8), (3.6, 1.3)); g = E(t, (4.1, 0), (4.8, 1)); o = 1 - E(t, (5.3, 0), (5.65, .7), (5.9, .5), (6.15, 1)); h = E(t, (6.0, 0), (6.7, 1)); tapie(G_, t, 1, flanc=f, gorge=max(g * soupir(t, 1.8), .42 * min(f, 1) * (1 - g) * max(0, math.sin(2 * math.pi * 1.15 * t)) ** 2), clig=max(o, cli(t, 6.55, 7.0)), te=-.12 * h)
def _s_saute(t): G_.r.rotation_euler = (0, 0, -.10); saut(G_, t, .45, Tp=.22, Tf=.62)
CH = (.35, .62, 1.55, 1.82)
def _s_mare(t):
    G_.r.location = (-.18, .04, .022); G_.r.rotation_euler = (0, 0, 1.15); assise(t, clig=cli(t, .9, 2.7), te=(0, .12 * E(t, (1.2, 0), (1.45, 1)))); sa = .25 + .75 * max(E(t, (a - .03, 0), (a + .06, 1), (a + .13, 1), (a + .24, 0)) for a in CH)
    G2.r.location = (MA[0], MA[1], Z_EAU + .003 * math.sin(2 * math.pi * t / 1.5)); G2.r.rotation_euler = (0, 0, -.95); P = {c: (V3(c * .62, .72 + .03 * math.sin(2.1 * t + c), -.16), V3(-c * .3, -.35, .05), V3(c * .45, .9, 0), 1.1) for c in (-1, 1)}; M = {c: (V3(c * .42, -.36, -.12), V3(c * .4, -1, 0), 1.1) for c in (-1, 1)}
    G2.pose(t, (0, 0, .085), .26, te=(.10, 0), pieds=P, mains=M, gorge=0, sac=sa, clig=cli(t, 2.2)); maj(EAU, onde(t, CH))
def _s_fin(t): k = E(t, (.9, 0), (1.1, 1), (2.3, 1), (2.6, .3)); G_.r.rotation_euler = (0, 0, .25); assise(t, clig=cli(t, 1.0, 2.5), te=(-.06 * k, .18 * k))
def _s_ciel(t):
    G_.r.location = (0, -60, -20)
    for e, A, d, g in OIES:
        w = 2 * math.pi * 1.9 * t + g; b = V3(3.6 - 1.55 * t, 8.6, 12.5); u = nrm(V3(-1, .25, 0)); v_ = V3(-u[1], u[0], 0); e.location = b - u * d[1] + v_ * d[0] + V3(0, 0, d[2] + .05 * math.sin(w)); e.rotation_euler = (0, 0, math.atan2(u[1], u[0]) + math.pi / 2)
        for a, c in zip(A, (-1, 1)): a.rotation_euler = (.10 * math.cos(w), -c * (.12 + .55 * math.sin(w)), 0)
# plans posés : l'animal est dans le décor, on ne recalcule que ce qui bouge (tête, gorge, flanc, ronds dans l'eau)
ZO = None
if PLAN in FIXE:
    lim = FIXE[PLAN]; q_ = lambda G: np.flatnonzero(G.V0[:, 1] < (lim if lim is not None else -.60))[::7]; ZO = maille('zone', np.zeros((900, 3)) + .01 * np.arange(900)[:, None], [], M_GR)
    def suit():   # sommets sans face : ne se voient pas, donnent seulement la zone à recalculer
        bpy.context.view_layer.update(); P = []
        for G in [G_] + ([G2] if G2 else []):
            n = len(G.V0); V = np.empty(n * 3, np.float32); G.B.data.vertices.foreach_get('co', V); M = np.array(G.b.matrix_world); I = q_(G) if G is G_ else np.arange(0, n, 9); W = V.reshape(-1, 3)[I] @ M[:3, :3].T + M[:3, 3]; W = np.concatenate([W + d for d in (A3(0, 0, .015), A3(0, 0, -.012), A3(.015, 0, 0), A3(-.015, 0, 0))]); P.append(W)
        if MARE: a = np.linspace(0, 6.28, 40); P.append(np.c_[MA[0] + .40 * np.cos(a), MA[1] + .40 * np.sin(a), np.full(40, Z_EAU)])
        P = np.concatenate(P); P = P[np.linspace(0, len(P) - 1, 900).astype(int)] if len(P) > 900 and not MARE else np.concatenate([P[np.linspace(0, len(P) - 41, 860).astype(int)], P[-40:]]) if MARE else np.resize(P, (900, 3)); ZO.data.vertices.foreach_set('co', P.ravel().astype(np.float32)); ZO.data.update()
def pose(t): globals()['_' + PLAN](t); ZO and suit()
if __name__ == '__main__':
    if ZO and MODE == 'animal' and PLAN != 's_mare':   # plan posé : une image sur deux est calculée ; l'autre est reconstruite d'après le mouvement, sauf pendant un battement de paupières ou un geste de la tête
        import cv2; from entre import milieu, toile
        n0, n1 = (int(x) for x in studio.LISTE.split('-')); R_ = []; po = Grenouille.pose
        def note(s, *a, clig=0., te=(.20, 0.), **k): R_.append((clig, *te))
        Grenouille.pose = note; [R_.append((1., 0., 0.)) if GEL else globals()['_' + PLAN](i / FPS) for i in range(n0, n1 + 2)]; Grenouille.pose = po; R_ = np.array(R_, float); vif = lambda i: abs(R_[i + 1 - n0:i + 2 - n0, 0] - R_[i - 1 - n0, 0]).max() > .012 or abs(R_[i - n0, 0] - R_[i - 1 - n0, 0]) > .012 or np.abs(R_[i + 1 - n0, 1:] - R_[i - 1 - n0, 1:]).max() > .05
        CALC = [i for i in range(n0, n1 + 1) if i % 2 == 0 or i in (n0, n1) or vif(i)]; studio.LISTE = ','.join(map(str, CALC)); print('IMAGE calculées', len(CALC), 'sur', n1 - n0 + 1, flush=True)
    if ZO:
        import inspect; src = inspect.getsource(studio.rendu).replace('W = np.concatenate([W, g])', 'W = W'); exec(src, studio.__dict__); studio.rendu(pose, [ZO], marge=.015)
        if MODE == 'animal' and PLAN != 's_mare':
            de = cv2.imread(f'{studio.OUT}/../decor/0040.png'); H_, W_ = de.shape[:2]
            for i in range(n0, n1 + 1):
                f = f'{studio.OUT}/{i:04d}'
                if i in CALC or os.path.exists(f + '.png'): continue
                (A, a), (B, b) = (toile(f'{studio.OUT}/{j:04d}', de) for j in (i - 1, i + 1)); x0, y0, x1, y1 = min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]); m, _ = milieu(A[y0:y1, x0:x1], B[y0:y1, x0:x1])
                open(f + '.txt', 'w').write(f'{x0 / W_} {x1 / W_} {1 - y1 / H_} {1 - y0 / H_}'); cv2.imwrite(f + '.tmp.png', m); os.replace(f + '.tmp.png', f + '.png')
    else: rendu(pose, ACTEURS)
