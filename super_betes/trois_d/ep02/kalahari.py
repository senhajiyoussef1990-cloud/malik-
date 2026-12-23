# Kalahari réaliste : sable rouge ridé par le vent, herbes blondes, arbustes, acacias dans la brume de chaleur, terriers.
# kalahari.decor(PC, relief, rq) ; PC : m = moment, co = zones dégagées [(x, y, rayon)], tr = terriers [(x, y, rayon)]   1 unité = 15 cm
from peaux import *
from foret import W2, LEG
MO = dict(matin=dict(br=(.66, .60, .52), ciel=((.74, .66, .54), (.20, .42, .80), .80), sol=5.6, cs=(1, .82, .60), el=1.02, az=1.95, voile=(8, 130)),
          jour=dict(br=(.68, .66, .62), ciel=((.74, .72, .66), (.16, .38, .82), .85), sol=5.8, cs=(1, .92, .80), el=.80, az=2.1, voile=(10, 150)),
          soir=dict(br=(.70, .40, .20), ciel=((.88, .52, .26), (.36, .42, .62), .62), sol=5.0, cs=(1, .58, .28), el=1.27, az=.62, voile=(6, 85)))
def terrain(PC):
    TR = PC.get('tr', ())
    def relief(x, y):
        x_, y_ = np.asarray(x, float), np.asarray(y, float); B = W2(x_, y_); w = 1.3 * bruit(B, .5, 4) + .5 * bruit(B, 1.7, 2); h = .16 * bruit(B, .22, 3) + .030 * bruit(B, 1.2, 5); rd = np.sin(B[:, 0] * 11 + B[:, 1] * 5 + 5 * w); h = h + .011 * rd * lisse(-.35, .25, bruit(B, .45, 8)) + .35 * lisse(9, 40, B[:, 1]) * np.sin(B[:, 0] * .10 + 1)
        for a, b, r in TR:   # terrier : bourrelet de sable rejeté vers l'avant, trou incliné
            d = np.hypot(B[:, 0] - a, B[:, 1] - b) / r; h = h * lisse(.6, 2.4, d) + r * (.34 * np.exp(-((d - 1.35) / .42) ** 2) * (1 + .5 * np.clip((b - B[:, 1]) / r, -1, 1.2)) + .10 * np.exp(-(d / 2.4) ** 2)) - r * 2.6 * lisse(1.0, .45, d)
        return h.reshape(x_.shape)
    return relief
def bois_sec(P, r0, r1, nn=60, mm=26, mat=None, g=1):   # bois mort : fibres grises, fentes, restes d'écorce
    V = tuyau(P, ([0, .5, 1], [r0, (r0 + r1) / 2 * 1.04, r1]), nn, mm); C = np.repeat(bezier(P, nn), mm, 0); lo = np.repeat(np.r_[0, np.cumsum(np.linalg.norm(np.diff(bezier(P, nn), axis=0), axis=1))], mm); a = np.tile(np.linspace(0, 2 * np.pi, mm, endpoint=False), nn); Q = np.c_[np.cos(a) * 1.0, np.sin(a) * 1.0, lo * .55 + g * 9]; fi = bruit(np.c_[Q[:, :2] * 4.2, Q[:, 2] * .9], 1.6, g); no = bruit(np.c_[Q[:, :2], Q[:, 2] * 2.2], 1.3, g + 3)
    fe = lisse(.16, .0, np.abs(bruit(np.c_[Q[:, :2] * 3.0, Q[:, 2] * .55], 1.4, g + 6))); V = C + (V - C) * (1 + .10 * no + .09 * fi - .16 * fe)[:, None]; c = LI(V, (.150, .120, .095), (.42, .375, .315), .5 + .55 * fi + .3 * no); c = mx(c, T1((.035, .024, .018), len(V)), .85 * fe); c = mx(c, LI(V, (.085, .050, .030), (.19, .125, .080), .5 + .6 * fi), .9 * lisse(.12, .30, bruit(Q, 1.1, g + 9))); return peau('bois_sec', V, np.array(f_tuyau(nn, mm)), c, None, mat)
def scarabee(mat, parent=None, k=1.):   # gros coléoptère noir du désert : tête, thorax, élytres striés, six pattes
    e = vide('scarabee', parent); st = lambda W: W * (1 + .030 * np.sin(np.arctan2(W[:, 0], W[:, 2]) * 22) * (W[:, 2] > 0) * lisse(-.9, -.3, W[:, 1]))[:, None]; bosse('ely', (.062 * k, .088 * k, .050 * k), mat, e, (0, .035 * k, .050 * k), extra=st); bosse('tho', (.050 * k, .036 * k, .040 * k), mat, e, (0, -.062 * k, .046 * k)); bosse('tes', (.026 * k, .024 * k, .022 * k), mat, e, (0, -.102 * k, .036 * k)); A = []
    for c in (-1, 1):
        for y, d in ((-.055, -.5), (.0, .1), (.055, .6)): p = vide('ph', e); p.location = (c * .04 * k, y * k, .038 * k); tube('sp', [V3(0, 0, 0), V3(c * .055, d * .05, .028) * k, V3(c * .088, d * .10, -.030) * k], .0052 * k, mat, p); A.append(p)
        tube('an', [V3(c * .012, -.118, .040) * k, V3(c * .030, -.150, .052) * k, V3(c * .048, -.158, .046) * k], .0028 * k, mat, e)
    return e, A
def decor(PC, relief, rq):
    m = MO[PC['m']]; studio.BR = m['br']; C0 = V3(*PC['c']); P0 = V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0]); G0 = V3(*PC.get('g', (C0[0], C0[1], 0))); dq = lambda x, y: (np.asarray(x) - G0[0]) * dc[0] + (np.asarray(y) - G0[1]) * dc[1]; prox = float(np.hypot(*(G0 - P0)[:2]))
    libre = lambda x, y, k=1.: all(((x - a) / (r * k)) ** 2 + ((y - b) / (r * .8 * k)) ** 2 > 1 for a, b, r in PC.get('co', ()))
    # sable
    M_S = realiste(matiere_attr('sable', .95, Specular_IOR_Level=.2), 1.6, 55, 170, .20, .85); brume(M_S); R3 = PC.get('tr', ())
    def cs(V):
        c = LI(V, (.300, .125, .052), (.560, .285, .135), .5 + .45 * bruit(V, .9, 1) + .22 * bruit(V, 6, 3)); c = c * (1 + .10 * np.sin(V[:, 0] * 11 + V[:, 1] * 5))[:, None]
        for a, b, r in R3: d = np.hypot(V[:, 0] - a, V[:, 1] - b) / r; c = mx(c, LI(V, (.40, .185, .080), (.62, .33, .16), .5 + .5 * bruit(V, 4, 5)), .8 * lisse(2.3, 1.3, d)); c = mx(c, T1((.012, .006, .003), len(V)), lisse(.82, .50, d))
        return c
    dec = V3(G0[0], G0[1], 0) if not R3 else V3(R3[0][0], R3[0][1], 0); f_ = lambda x, y: relief(np.asarray(x) + dec[0], np.asarray(y) + dec[1]); n0 = len(bpy.data.objects); o = sol(f_, 110, 520 if not LEG else 110, lambda V: cs(V + dec), M_S, 0., 2.5); o.location = tuple(dec)
    M_MT = realiste(matiere_attr('motte', .92), 3, 26, 60, .3, .9); brume(M_MT); mottes(2600 if not LEG else 200, (G0[0], G0[1]), .3, 10, .008, .055, relief, [(.42, .20, .090), (.52, .27, .13), (.30, .15, .075), (.50, .33, .20)], [.42, .34, .18, .06], M_MT, rq, .85)
    # brindilles, gousses et feuilles sèches
    M_B = realiste(matiere_attr('bois_sec', .88, Specular_IOR_Level=.2), 3, 24, 60, .3, .8); brume(M_B); M_BC = matiere('paille_s', (.40, .29, .18), .85); brume(M_BC)
    for i in range(120 if not LEG else 12):
        d, a = .4 + 8 * rq.random() ** .8, 6.28 * rq.random(); x, y = G0[0] + d * math.cos(a), G0[1] + d * math.sin(a); l, a, r = .08 + .42 * rq.random() ** 2.4, 6.28 * rq.random(), .004 + .010 * rq.random() ** 2
        if libre(x, y, .8) and all(math.hypot(x - p, y - q) > 1.9 * r_ for p, q, r_ in R3): z = zs(x, y); bois_sec([(x - l * math.cos(a), y - l * math.sin(a), zs(x - l * math.cos(a), y - l * math.sin(a)) + r), (x + .03 * l * rq.normal(), y + .03 * l * rq.normal(), z + r), (x + l * math.cos(a), y + l * math.sin(a), zs(x + l * math.cos(a), y + l * math.sin(a)) + r)], r, r * .6, 12, 7, M_BC, i % 9)
    M_VG = m_vegetal('vg', .5, .40); M_H = m_vegetal('herbe_s', .55, .35); HE = [(.58, .42, .20), (.72, .56, .30), (.46, .31, .14), (.62, .50, .30), (.40, .36, .16)]
    def touffes(nt, nb, d0, d1, H0, H1, ray, pres):   # touffes d'herbe blonde : base serrée, brins arqués, épis
        n = nt * nb // (14 if LEG else 1); q = d0 + d1 * rq.random(nt) ** (.75 if pres else 1.1); w = (rq.random(nt) - .5) * (9 + 1.35 * (q + prox)); X, Y = G0[0] + dc[0] * q + la[0] * w, G0[1] + dc[1] * q + la[1] * w; ok = np.array([libre(a, b) and all(math.hypot(a - p, b - q_) > 2.6 * r_ for p, q_, r_ in R3) for a, b in zip(X, Y)]); k = rq.integers(nt, size=n); k = k[ok[k]]; n = len(k); e = (.05 + .07 * rq.random(nt))[k]; x, y = X[k] + rq.normal(size=n) * e, Y[k] + rq.normal(size=n) * e; L = (H0 + (H1 - H0) * rq.random(nt))[k] * (.45 + .65 * rq.random(n)) * np.where(dq(x, y) < -1.0, .42, 1); herbes(x, y, relief(x, y) - .03, L, HE, M_H, rq, ray, .85, 'herbe_s')
    touffes(150, 260, -2.5, 13, .55, 1.6, .0062, True); touffes(620, 90, 9, 45, 1.0, 2.4, .013, False)
    n = 9000 if not LEG else 500; d, a = 9 * rq.random(n) ** .7, 6.283 * rq.random(n); x, y = G0[0] + d * np.cos(a), G0[1] + d * np.sin(a); g = bruit(W2(x, y), .8, 6) > .05; g &= np.array([libre(p, q, .9) and all(math.hypot(p - u, q - v) > 2.0 * r_ for u, v, r_ in R3) for p, q in zip(x, y)]); herbes(x[g], y[g], relief(x[g], y[g]) - .01, .05 + .20 * rq.random(g.sum()) ** 2, HE, M_H, rq, .0048, 1.4, 'paille')
    # arbustes gris-vert, acacias au loin
    TA = [(.155, .165, .085), (.21, .215, .115), (.13, .15, .060), (.30, .27, .13)]; RA = [rameau(M_VG, rq, TA, 34, 1., (.085, .024), (.20, .16, .13), .10, 1.0) for _ in range(6)]; RB = [rameau(M_VG, rq, [(.13, .165, .050), (.18, .205, .070), (.24, .24, .095)], 40, 1., (.11, .030), (.19, .15, .11), .16, 1.05) for _ in range(5)]
    for i in range(30 if not LEG else 5): q = 6 + 34 * rq.random() ** 1.2; p = G0 + dc * q + la * (rq.random() - .5) * (8 + 1.3 * (q + prox)); buisson(p[0], p[1], zs(p[0], p[1]), 1.1 + 1.3 * rq.random(), 1.0 + 1.6 * rq.random(), RA, rq, 74, .95, M_B)
    M_EL = realiste(matiere_attr('ecorce_a', .9), 3, 18, 40, .3, .8); brume(M_EL); M_E2 = mat_nu(m_mele('ec_l', (.075, .050, .035), (.17, .125, .090)), .9); brume(M_E2)
    for q, w, H, R in ((21, -8, 11, 6.5), (27, 9, 13, 7.5), (39, -2, 14, 8), (48, -20, 14, 8.5), (52, 19, 15, 9), (70, 6, 15, 9), (74, -30, 15, 9), (82, 34, 16, 10)):
        if LEG and q > 40: continue
        p = G0 + dc * (q + PC.get('recul', 0)) + la * (w + PC.get('dw', 0)); arbre(p[0], p[1], zs(p[0], p[1]), H, R, RB, M_E2, rq, 620 if not LEG else 60, .34, .34, 0, 9, 1.9)
    # lumière
    ciel(*m['ciel']); [setattr(n.color_ramp.elements[1], 'position', .30) for n in sc.world.node_tree.nodes if n.type == 'VALTORGB']; so = bpy.data.lights.new('soleil', 'SUN'); so.energy = m['sol']; so.color = m['cs']; so.angle = .010; ob = bpy.data.objects.new('soleil', so); col.objects.link(ob); sg = PC.get('contre', 1); az = PC.get('az', m['az']); D = (dc * math.cos(az) + la * sg * math.sin(az)) * math.sin(m['el']) + V3(0, 0, math.cos(m['el'])); ob.rotation_euler = Vector(tuple(D)).to_track_quat('Z', 'Y').to_euler()
    ce = C0; cl = ce + (P0 - ce) * .60 - la * sg * 3.6 + V3(0, 0, 2.6); lampe(tuple(cl), tuple(ce), 4.5, PC.get('clef', 260), (1, .95, .88)); lampe(tuple(ce + dc * 4.2 + la * sg * 3.4 + V3(0, 0, 4.0)), tuple(ce), 1.4, PC.get('liseré', 260), m['cs'])
    camera(PC, m['voile']); return M_B, RA, RB, dc, la
