# Fonds de l'océan Arctique : vase et blocs erratiques, anémones, coraux mous, ophiures, laminaires, banquise vue de dessous, neige marine
from requin_n import *
LEG = 'LEGER' in os.environ; W2 = lambda x, y: np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1)
def relief(x, y): x_, y_ = np.asarray(x, float), np.asarray(y, float); P = W2(x_, y_); return (.42 * bruit3(P, .42, 3, 2) + .10 * bruit3(P, 1.9, 5, 3) + .016 * bruit3(P, 11., 7, 3)).reshape(x_.shape)
zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0])
def monde(bas, hor, haut):   # eau : l'horizon a exactement la couleur du voile
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; bg = N.nodes.get('Background') or N.nodes.new('ShaderNodeBackground'); tc = N.nodes.new('ShaderNodeTexCoord'); sx = N.nodes.new('ShaderNodeSeparateXYZ'); mr = N.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; r = N.nodes.new('ShaderNodeValToRGB'); E_ = r.color_ramp.elements; E_[0].position, E_[0].color = 0, (*bas, 1); E_[1].position, E_[1].color = 1, (*haut, 1); e = E_.new(.47); e.color = (*hor, 1); e = E_.new(.53); e.color = (*hor, 1); e = E_.new(.72); e.color = (*[a * .55 + b * .45 for a, b in zip(hor, haut)], 1)
    L = N.links.new; L(tc.outputs['Generated'], sx.inputs[0]); L(sx.outputs['Z'], mr.inputs[0]); L(mr.outputs[0], r.inputs[0]); L(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.; o = N.nodes.get('World Output') or N.nodes.new('ShaderNodeOutputWorld'); L(bg.outputs[0], o.inputs[0])
def bloc(g, n=110, m=150):   # bloc erratique : pans cassés, creux, croûte vivante
    W, FF = sphere_q(n, m); r = np.random.default_rng(g); K = r.normal(size=(13, 3)); K /= np.linalg.norm(K, axis=1, keepdims=True); h = .62 + .42 * r.random(13); d = np.min(np.where(W @ K.T > .05, h / np.maximum(W @ K.T, .05), 9), 1); R = np.minimum(d, 1.25); V = W * R[:, None]; V = V * (1 + .10 * bruit3(V, 2.1, g, 4) + .035 * bruit3(V, 9, g + 2, 4))[:, None]
    c = LI(V, (.060, .058, .055), (.175, .165, .150), .5 + .55 * bruit3(V, 2.4, g)); up = lisse(-.2, .7, V[:, 2]); c = mx(c, LI(V, (.13, .125, .110), (.20, .19, .165), .5 + .5 * bruit(V, 6, 1)), .75 * lisse(.35, .9, V[:, 2] + .25 * bruit3(V, 5, 4)))   # vase déposée dessus
    c = mx(c, T1((.255, .105, .105), len(V)), .70 * lisse(.22, .42, bruit3(V, 2.2, g + 5)) * (1 - .5 * up)); c = mx(c, T1((.34, .32, .27), len(V)), .65 * lisse(.42, .55, bruit3(V, 5.5, g + 8))); c = mx(c, T1((.26, .16, .055), len(V)), .55 * lisse(.45, .60, bruit3(V, 4.0, g + 11))); return V, FF, c
def laminaire(rq, mat):
    TA = [(.060, .048, .012), (.10, .078, .020), (.050, .062, .018)]; n, m = 60, 9; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); w = np.where(t < .16, .010, .085 * np.sin(np.pi * np.clip((t - .14) * 1.1 + .06, 0, 1)) ** .6); g = 6 * rq.random(); V = np.stack([w[:, None] * u, np.tile(t[:, None], (1, m)), .030 * np.sin(t[:, None] * 30 + g + u * 1.5) * np.abs(u) * (t[:, None] > .16) + .06 * np.sin(t[:, None] * 5 + g)], -1).reshape(-1, 3); return maille_c('lam', V, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], np.tile(np.array(TA[rq.integers(3)]), (len(V), 1)) * (1 + .3 * bruit(V, 6, g) - .35 * np.exp(-(np.tile(u, n) / .22) ** 2))[:, None], mat)
def anemone(p, k, coul, mat, rq, nb=130):
    V = tuyau([(p[0], p[1], p[2] - .04), (p[0], p[1], p[2] + .06 * k), (p[0], p[1], p[2] + .16 * k)], ([0, .4, 1], [.062 * k, .050 * k, .068 * k]), 24, 28); peau('pied', V, np.array(f_tuyau(24, 28)), T1(coul, len(V)) * (1 + .3 * bruit(V, 40, 1))[:, None], None, mat)
    a = 6.283 * rq.random(nb); s = np.linspace(0, 1, 8)[None]; el = .35 + 1.0 * rq.random(nb); l = k * (.10 + .07 * rq.random((nb, 1))); rr = .05 * k * rq.random((nb, 1)) ** .4 + l * np.cos(el)[:, None] * s; zz = p[2] + .155 * k + l * np.sin(el)[:, None] * s - .5 * l * s ** 2.4; q = np.stack([p[0] + rr * np.cos(a)[:, None] + .25 * l * s ** 2, p[1] + rr * np.sin(a)[:, None], zz], -1); h = bpy.data.hair_curves.new('tent'); h.add_curves([8] * nb); h.position_data.foreach_set('vector', q.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.0058 * k * (1 - .65 * np.linspace(0, 1, 8)), nb).astype(np.float32)); at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[np.tile(np.array(coul) * 1.3, (nb, 1)) * (.8 + .4 * rq.random((nb, 1))), np.ones(nb)].ravel().astype(np.float32)); h.materials.append(mat); col.objects.link(bpy.data.objects.new('tent', h))
def corail(p, H, coul, mat, rq):   # corail mou Gersemia : tronc et bouquets de polypes
    L = [tuyau([(0, 0, -.05), (.04 * H, 0, H * .5), (0, 0, H)], ([0, .5, 1], [.10 * H, .08 * H, .05 * H]), 14, 10)]; F = [np.array(f_tuyau(14, 10))]; k = 140; W, FF = sphere_q(7, 9)
    for j in range(24):
        a = 6.28 * rq.random(); z = H * (.35 + .62 * rq.random()); l = H * (.22 + .32 * rq.random()); e = V3(l * math.cos(a), l * math.sin(a), z + .5 * l); w = tuyau([(0, 0, z), (e[0] * .55, e[1] * .55, z + .15 * l), tuple(e)], ([0, 1], [.045 * H, .025 * H]), 9, 7); L.append(w); F.append(np.array(f_tuyau(9, 7)) + k); k += len(w)
        for _ in range(11): d = rq.normal(size=3); d /= np.linalg.norm(d); w = W * (.030 * H * (.7 + .6 * rq.random())) + e + d * .065 * H; L.append(w); F.append(FF + k); k += len(w)
    V = np.concatenate(L); F_ = np.concatenate(F); o = peau('corail', V, F_, T1(coul, len(V)) * (1 + .3 * bruit(V / H, 14, 2))[:, None], None, mat); o.location = tuple(p); return o
def ophiure(rq, coul, mat):
    L, F = [], []; k = 0; W, FF = sphere_q(8, 14); w = W * V3(.10, .10, .04); L.append(w); F.append(FF); k = len(w)
    for i in range(5): a = 6.283 * i / 5 + .2 * rq.normal(); c = rq.normal() * .9; P = [(.06 * math.cos(a), .06 * math.sin(a), 0), (.40 * math.cos(a + .2 * c), .40 * math.sin(a + .2 * c), .03), (.75 * math.cos(a + .6 * c), .75 * math.sin(a + .6 * c), .0), (1.0 * math.cos(a + 1.1 * c), 1.0 * math.sin(a + 1.1 * c), .03)]; w = tuyau(P, ([0, 1], [.034, .007]), 44, 7); L.append(w); F.append(np.array(f_tuyau(44, 7)) + k); k += len(w)
    V = np.concatenate(L); F_ = [tuple(f) for f in np.concatenate([f if f.shape[1] == 4 else f for f in F])]; return maille_c('ophiure', V, F_, T1(coul, len(V)) * (1 + .35 * np.sign(np.sin(np.hypot(V[:, 0], V[:, 1]) * 60)))[:, None], mat)
ALGUES = []
def ondule(t):   # les laminaires suivent une houle lente
    for i, (o, r) in enumerate(ALGUES): o.rotation_euler = (r[0] + .055 * math.sin(1.25 * t + .7 * o.location.x + .3 * i), r[1] + .045 * math.sin(1.05 * t + .6 * o.location.y + i), r[2])
def fond(PC, rq):   # C0 : zone du sujet ; blocs et vie répartis autour, le couloir du requin reste dégagé
    C0 = V3(*PC.get('g', PC['c'])); C0[2] = 0; P0 = V3(*PC['p']); dc = V3(*PC['c']) - P0; dc[2] = 0; dc /= np.linalg.norm(dc) + 1e-9; la = V3(dc[1], -dc[0], 0); q_ = .15 if LEG else 1
    M_S = realiste(matiere_attr('vase', .95, Specular_IOR_Level=.2), .9, 34, 120, .26, .9); brume(M_S)
    def cs(V): V = V + C0; c = LI(V, (.055, .053, .047), (.140, .133, .115), .5 + .55 * bruit3(V, .7, 1) + .2 * bruit(V, 7, 3)); c = mx(c, T1((.050, .050, .047), len(V)), .55 * lisse(.25, .6, bruit3(V, 1.5, 6))); return c * PC.get('sol_k', 1.)
    nc, nb, rc = (560, 80, 9.) if not LEG else (120, 30, 9.); gb = rc + (75 - rc) * (np.arange(1, nb + 1) / nb) ** 2.2; g = np.r_[-gb[::-1], np.linspace(-rc, rc, nc), gb]; X, Y = np.meshgrid(g, g, indexing='ij'); V = np.c_[X.ravel(), Y.ravel(), np.ravel(relief(X + C0[0], Y + C0[1]))]; ng = len(g); I = np.arange(ng * ng).reshape(ng, ng); o = peau('sol', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), cs(V), None, M_S); o.location = tuple(C0)
    M_MT = realiste(matiere_attr('gravier', .85), 4, 26, 60, .3, .8); brume(M_MT); CO = [(.080, .076, .068), (.165, .155, .138), (.045, .043, .040), (.235, .215, .185), (.145, .090, .075)]
    CO = [tuple(PC.get('sol_k', 1.) ** .8 * v for v in c) for c in CO]
    for n, d1, k0, k1 in ((3800, 9, .008, .030), (900, 13, .020, .13)): mottes(int(n * q_), tuple(C0[:2]), .05, d1, k0, k1, relief, CO, [.34, .24, .20, .12, .10], M_MT, rq, .8)
    M_B = realiste(matiere_attr('bloc', .9), 3, 20, 60, .35, 1.); brume(M_B); BL = []
    for i in range(6): V, FF, c = bloc(40 + i); o = peau('bloc', V, FF, c, None, M_B); o.location = (0, 0, -200); BL.append((o.data, V))
    R = []; tz = PC.get('dense', 34)
    for i in range(tz):
        q, w = -1.5 + 24 * rq.random() ** .9, (rq.random() - .5) * 26; p = C0 + dc * q + la * w; k = .16 + .60 * rq.random() ** 2.2 + .035 * max(q, 0) * rq.random(); vc = (p - P0) @ dc; vl = abs((p - P0) @ la)
        if (q < 1.5 and k > .34) or (vc < 5 and vl < 3.0): k = min(k, .24)
        if vc < 2.5 and vl < 2.2: continue
        R.append((p[0], p[1], k, rq.integers(6), 6.283 * rq.random()))
    for (q, w, k) in PC.get('gros_blocs', ((7.5, -5.5, 1.5), (9.5, 5.0, 1.9), (13., -1., 2.2), (16, 9, 3.), (17, -11, 3.2))): p = C0 + dc * q + la * w; R.append((p[0], p[1], k, rq.integers(6), 6.283 * rq.random()))
    M_CO = matiere_attr('corail', .55, Subsurface_Weight=.30, Subsurface_Radius=(.03, .015, .015)); brume(M_CO); TC = [(.44, .20, .15), (.46, .38, .29), (.40, .13, .16), (.50, .46, .38)]
    if PC.get('algues'): M_AL = m_vegetal('laminaire', .4, .35); LM = [laminaire(rq, M_AL) for _ in range(8)]
    for j, (x, y, k, b, a) in enumerate(R):
        e = (k * rq.uniform(1., 1.45), k, k * rq.uniform(.55, .85)); z = zs(x, y) + .22 * e[2]; inst(BL[b][0], (x, y, z), (0, 0, a), e); Vb = rotz(BL[b][1] * np.array(e), a) + V3(x, y, z); haut = Vb[Vb[:, 2] > z + .25 * e[2]]
        if k > .22 and len(haut) and not (LEG and j % 4):
            for _ in range(min(5, 1 + int(4 * k * rq.random() + 1.2 * rq.random()))):
                p = haut[rq.integers(len(haut))]; ty_ = rq.random()
                if ty_ < .55: corail(p, .10 + .16 * rq.random(), TC[rq.integers(4)], M_CO, rq)
                else: anemone(p, .55 + .6 * rq.random(), TC[rq.integers(4)], M_CO, rq, 110)
            if PC.get('algues') and rq.random() < .75 and ((x - C0[0]) * dc[0] + (y - C0[1]) * dc[1]) > 1.0:
                for _ in range(10): p = haut[rq.integers(len(haut))]; o = inst(LM[rq.integers(8)], tuple(p - V3(0, 0, .02)), (.95 + .40 * rq.normal(), .25 * rq.normal(), 6.28 * rq.random()), .9 + 1.3 * rq.random()); ALGUES.append((o, tuple(o.rotation_euler)))
    M_OP = matiere_attr('ophiure', .6); brume(M_OP); OP = [ophiure(rq, c, M_OP) for c in ((.30, .12, .07), (.34, .25, .17), (.22, .10, .09))]
    for i in range(46): a, d = 6.283 * rq.random(), 9 * rq.random() ** .7; x, y = C0[0] + d * math.cos(a), C0[1] + d * math.sin(a); inst(OP[i % 3], (x, y, zs(x, y) + .012), (0, 0, 6.28 * rq.random()), .07 + .10 * rq.random())
    for i in range(16): q, w = 9 * rq.random() - 2, (rq.random() - .5) * 12; p = C0 + dc * q + la * w; ((p - P0) @ dc > 3) and anemone((p[0], p[1], zs(p[0], p[1])), .7 + .8 * rq.random(), TC[rq.integers(4)], M_CO, rq, 130)
def glace(PC, H, rq):   # banquise vue de dessous : plaques bleutées, fissures lumineuses, crêtes de compression, stalactites de glace
    from scipy.spatial import cKDTree
    n = 620 if not LEG else 160; g = np.linspace(-1, 1, n); g = np.sign(g) * np.abs(g) ** 1.5 * 70; X, Y = np.meshgrid(g + PC['c'][0], g + PC['c'][1], indexing='ij'); P = W2(X, Y); r = np.random.default_rng(PC.get('sg', 5)); S_ = (r.random((420, 2)) - .5) * 150; Q = P[:, :2] + np.c_[1.1 * bruit(P, .5, 1), 1.1 * bruit(P, .5, 5)] + .16 * np.c_[bruit(P, 2.7, 2), bruit(P, 2.9, 7)]; d, i = cKDTree(S_).query(Q, k=2); e = d[:, 1] - d[:, 0]; pl = r.random(420)[i[:, 0]]
    cr = lisse(.30, .0, e); ou = r.random(420)[(i[:, 0] + i[:, 1]) % 420] > .62; bo = bruit3(P, .55, 3, 5); z = H - .55 * pl - .28 * bo - .11 * bruit3(P, 3.6, 8, 4) - np.where(ou, -.5 * cr, 1.15 * lisse(1.2, .1, e) * (.4 + .6 * np.abs(bruit3(P, 1.3, 9, 4)))); lum = .30 + .30 * pl + .34 * bo + .20 * bruit3(P, 2.2, 4, 5) - .30 * np.where(ou, 0, lisse(1.2, .1, e)) + np.where(ou, 2.6 * lisse(.22, .03, e), 0); c = mx(T1((.030, .115, .150), len(P)), T1((.30, .62, .66), len(P)), np.clip(lum, 0, 1)) * (1 + 1.1 * np.clip(lum - 1, 0, 2))[:, None]
    m = matiere_attr('glace', .5); nt = m.node_tree; b = nt.nodes['Principled BSDF']; at = [q for q in nt.nodes if q.type == 'ATTRIBUTE'][0]; nt.links.new(at.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = PC.get('glace_l', 1.0); grain(m, 5, .6); brume(m); F = np.array(grille(n, n)); o = peau('glace', np.c_[P[:, :2], z], F, np.clip(c, 0, 2), None, m); return o
def rais(PC, H, rq, nb=7, force=.05, coul=(.55, .92, 1.), lg=0.):   # rais de lumière sous les fissures : nappes très transparentes
    m = bpy.data.materials.new('rai'); m.use_nodes = True; n = m.node_tree; [n.nodes.remove(x) for x in list(n.nodes)]; N = n.nodes.new; L = n.links.new; at = N('ShaderNodeAttribute'); at.attribute_name = 'teinte'; em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*coul, 1); em.inputs[1].default_value = 1.; tr = N('ShaderNodeBsdfTransparent'); ad = N('ShaderNodeAddShader'); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = force; L(at.outputs['Fac'], mu.inputs[0]); L(mu.outputs[0], em.inputs[1]); L(tr.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); o_ = N('ShaderNodeOutputMaterial'); L(ad.outputs[0], o_.inputs[0]); P0 = V3(*PC['p']); C0 = V3(*PC['c']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0)
    for i in range(nb):
        q, w, l, h = PC.get('rq', 3.) + 7 * rq.random(), (i + .5) / nb * 18 - 9 + rq.normal(), .5 + 1.3 * rq.random(), 6 + lg + 4 * rq.random(); inc = .24 + .05 * rq.normal(); u = np.linspace(-1, 1, 41); t = np.linspace(0, 1, 30); T_, U_ = np.meshgrid(t, u, indexing='ij'); p = C0 + dc * q + la * w; X = p[None, None] + la * (U_ * l * (1 + 1.1 * T_) + inc * h * T_)[..., None]; X[..., 2] = H - h * T_; g = rq.random(3) * 6; f = np.exp(-(U_ / .52) ** 2) * (.55 + .45 * np.sin(U_ * 9 + g[0]) * np.sin(U_ * 21 + g[1])) * (1 - T_) ** 1.3 * lisse(0, .22, T_); f = f - f[:, :1]; f = np.clip(f, 0, 1); V = X.reshape(-1, 3); o = maille_np('rai', V, np.array(grille(30, 41)), m); couleurs(o, np.repeat(f.reshape(-1, 1), 3, 1)); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
class Neige:   # neige marine : flocons irréguliers ; dérive si le plan est calculé en entier
    def __init__(s, n, C, B, r0, r1, coul, rq, force=.35):
        s.C, s.B = V3(*C), V3(*B); s.P = rq.random((n, 3)) * s.B; s.v = V3(.035, .02, -.028) + .012 * rq.normal(size=(n, 3)); s.O = []; M = matiere('susp', coul, .8, Emission_Color=(*coul, 1), Emission_Strength=force); W, FF = sphere_q(7, 9); ME = [maille_c('fl', W * (1 + .5 * bruit(W, 2.5, i))[:, None] * V3(1, .8, .6), [tuple(f) for f in FF], T1(coul, len(W)), M) for i in range(6)]
        for i in range(n): o = inst(ME[i % 6], tuple(s.C - s.B / 2 + s.P[i]), rq.random(3) * 6, r0 + (r1 - r0) * rq.random() ** 3); o.visible_shadow = o.visible_diffuse = False; s.O.append(o)
    def pose(s, t):
        X = s.C - s.B / 2 + (s.P + s.v * t) % s.B
        for o, x in zip(s.O, X): o.location = tuple(x)
