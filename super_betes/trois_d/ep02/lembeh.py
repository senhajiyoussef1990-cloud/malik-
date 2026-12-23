# Fond de sable volcanique d'Indonésie : rides, grains, débris, coquilles, plumes de mer, cérianthes, herbes ; eau bleue, projecteurs de plongée.  1 unité = 6 cm
from peaux import *
from nature import *
from foret import LEG, W2
import studio
def terrain(PC):
    TR = PC.get('tr')
    def relief(x, y):
        x_, y_ = np.asarray(x, float), np.asarray(y, float); B = W2(x_, y_); w = .9 * bruit(B, .55, 4); h = .10 * bruit(B, .30, 3) + .040 * bruit(B, 1.1, 5) + .012 * bruit(B, 4.2, 6); rd = np.sin(B[:, 1] * 6.2 + 1.1 * B[:, 0] + 3.2 * w); h = h + .034 * (rd + .28 * np.cos(2 * (B[:, 1] * 6.2 + 1.1 * B[:, 0] + 3.2 * w))) * lisse(-.55, .15, bruit(B, .35, 8)) + .5 * lisse(10, 40, B[:, 1]) * np.sin(B[:, 0] * .10 + 1)
        if TR: a, b, r = TR; d = np.hypot(B[:, 0] - a, B[:, 1] - b) / r; h = h * lisse(.9, 2.6, d) + r * (.42 * np.exp(-((d - 1.45) / .42) ** 2) * (1 + .20 * bruit(B, 2.4, 9)) + .10 * np.exp(-(d / 2.8) ** 2)) - r * 3.2 * lisse(1.05, .55, d)
        return h.reshape(x_.shape)
    return relief
def coquille(mat, rq):   # valve côtelée bombée
    n, m = 14, 22; t = np.repeat(np.linspace(.05, 1, n), m); a = np.tile(np.linspace(-1.15, 1.15, m), n); ri = np.cos(a * 12); r = t * (1 + .03 * ri * t); V = np.c_[r * np.sin(a) * .95, r * np.cos(a) - .4, .55 * np.sin(np.pi * np.minimum(1, t * .62 + .12)) * np.cos(a * .8) * 1.0 - .30 + .02 * ri * t]; c = np.array([(.62, .54, .45), (.42, .30, .23), (.70, .66, .60)][rq.integers(3)]) * (.75 + .25 * np.cos(t * 22))[:, None] * (.88 + .16 * ri)[:, None]; return maille_c('coq', V, grille(n, m), c, mat)
def decor(PC, relief, rq):
    studio.BR = PC.get('br', (.012, .085, .125)); C0, P0 = V3(*PC['c']), V3(*PC['p']); dc = C0 - P0; dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); zs = lambda x, y: float(np.ravel(relief(np.array([x]), np.array([y])))[0]); TR = PC.get('tr'); G0 = V3(*(PC.get('g') or (TR[0], TR[1], 0) if TR else (C0[0], 0, 0))); q_ = 1 if not LEG else .12
    libre = lambda x, y, k=1.: all(((x - a) / (r * k)) ** 2 + ((y - b) / (r * k)) ** 2 > 1 for a, b, r in PC.get('co', ())) and (not TR or math.hypot(x - TR[0], y - TR[1]) > TR[2] * 1.5)
    M_S = realiste(matiere_attr('sable_m', .92, Specular_IOR_Level=.25), 1.1, 60, 190, .17, 1.0); brume(M_S)
    def cs(V):
        V = V + V3(G0[0], G0[1], 0); g = np.random.default_rng(4).random(len(V)); c = LI(V, (.098, .083, .067), (.225, .195, .155), .5 + .40 * bruit(V, .8, 1) + .30 * bruit(V, 7, 3) + .35 * (g - .5)); c = mx(c, T1((.055, .048, .045), len(V)), .60 * lisse(.80, .95, g)); c = mx(c, T1((.40, .36, .30), len(V)), .5 * lisse(.12, .04, g)); c = mx(c, T1((.115, .110, .050), len(V)), .35 * lisse(.15, .55, bruit(V, .7, 12)))
        if TR: d = np.hypot(V[:, 0] - TR[0], V[:, 1] - TR[1]) / TR[2]; c = mx(c, T1((.25, .22, .18), len(V)), .5 * lisse(2.4, 1.4, d)); c = mx(c, T1((.006, .008, .010), len(V)), lisse(.86, .55, d))
        return c
    f_ = lambda x, y: relief(np.asarray(x) + G0[0], np.asarray(y) + G0[1]); nc, nb, rc = (500, 70, 5.6) if not LEG else (190, 34, 5.6); gb = rc + (70 - rc) * (np.arange(1, nb + 1) / nb) ** 2.4; g = np.r_[-gb[::-1], np.linspace(-rc, rc, nc), gb]; X, Y = np.meshgrid(g, g, indexing='ij'); V = np.c_[X.ravel(), Y.ravel(), np.ravel(f_(X, Y))]; ng = len(g); I = np.arange(ng * ng).reshape(ng, ng); o = peau('sol', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), cs(V), None, M_S); o.location = (G0[0], G0[1], 0)
    M_MT = realiste(matiere_attr('grain', .85), 4, 26, 60, .3, .8); brume(M_MT); CO = [(.15, .13, .11), (.36, .32, .27), (.075, .065, .060), (.52, .44, .36), (.30, .19, .14)]
    for n, d1, k0, k1 in ((5200, 6.5, .0045, .012), (900, 8, .010, .050)): mottes(int(n * q_), (G0[0], G0[1]), .05, d1, k0, k1, relief if not TR else (lambda x, y: np.where(np.hypot(np.asarray(x) - TR[0], np.asarray(y) - TR[1]) < TR[2] * 1.15, -5., relief(x, y))), CO, [.34, .22, .20, .14, .10], M_MT, rq, .9)
    # coquilles, brindilles, feuilles mortes, morceaux de corail
    M_CQ = matiere_attr('coquille', .45, Coat_Weight=.15); brume(M_CQ); CQ = [coquille(M_CQ, rq) for _ in range(5)]
    for i in range(int(46 * max(q_, .3))):
        a, d = 6.28 * rq.random(), .5 + 7 * rq.random() ** .8; x, y = G0[0] + d * math.cos(a), G0[1] + d * math.sin(a)
        if libre(x, y): k = .030 + .075 * rq.random() ** 2; inst(CQ[rq.integers(5)], (x, y, zs(x, y) + .20 * k), (rq.normal() * .5 + (math.pi if rq.random() < .4 else 0), rq.normal() * .5, 6.28 * rq.random()), k)
    M_FE = m_vegetal('feuille_m', .6, .15); FE = []
    for i in range(4): V, f = limbe(1., .22, .35, .25, 12); V[:, 2] += .10 * np.sin(V[:, 1] * 6 + i) + .05 * np.sin(V[:, 0] * 20); FE.append(maille_c('fm', V, f, np.array([(.17, .10, .05), (.24, .16, .08), (.12, .085, .055), (.20, .17, .09)][i]) * (1 + .3 * bruit(V, 5, i))[:, None], M_FE))
    for i in range(int(20 * max(q_, .3))):
        a, d = 6.28 * rq.random(), 1.2 + 7 * rq.random(); x, y = G0[0] + d * math.cos(a), G0[1] + d * math.sin(a)
        if libre(x, y, 1.2): inst(FE[i % 4], (x, y, zs(x, y) + .02), (rq.normal() * .2, rq.normal() * .3, 6.28 * rq.random()), .25 + .35 * rq.random())
    # herbes marines, plumes de mer, cérianthes
    M_Z = m_vegetal('zostere', .5, .35); nt = 60; w = (rq.random(nt) - .5) * 26; q = 1.6 + 16 * rq.random(nt); cx, cy = G0[0] + dc[0] * q + la[0] * w, G0[1] + dc[1] * q + la[1] * w; ok = np.array([libre(a, b, 1.35) for a, b in zip(cx, cy)]); n = int(6500 * max(q_, .25)); k = rq.integers(nt, size=n); k = k[ok[k]]; n = len(k); x, y = cx[k] + rq.normal(size=n) * .32, cy[k] + rq.normal(size=n) * .32; herbes(x, y, relief(x, y) - .02, (.25 + .55 * rq.random(nt))[k] * (.5 + .7 * rq.random(n)), [(.075, .125, .035), (.12, .165, .05), (.16, .13, .06), (.20, .17, .08)], M_Z, rq, .014, .55, 'zostere')
    M_PM = m_vegetal('plume_mer', .5, .30); PMR = [fronde(M_PM, rq, [(.42, .19, .09), (.50, .30, .16), (.34, .13, .15)], 26, 1., .17, .10) for _ in range(3)]
    for i in range(8):
        q, w = 1.4 + 9 * rq.random(), (rq.random() - .5) * 12; p = G0 + dc * q + la * w
        if libre(p[0], p[1], 1.3): inst(PMR[i % 3], (p[0], p[1], zs(p[0], p[1]) - .06), (.95 + .3 * rq.random(), rq.normal() * .15, rq.random() * 6.28), .35 + .35 * rq.random())
    M_CE = matiere_attr('cerianthe', .4, Subsurface_Weight=.3, Subsurface_Radius=(.03, .02, .02)); brume(M_CE); M_TU = realiste(matiere_attr('tube_c', .9), 5, 30, 80, .3, .8); brume(M_TU)
    for q, w, k in PC.get('ce', ((2.6, -2.9, 1.), (4.2, 3.4, .9), (6.5, -.8, .8))):   # cérianthe : tube et couronne de longs tentacules
        p = G0 + dc * q + la * w; z = zs(p[0], p[1]); V = tuyau([(p[0], p[1], z - .2), (p[0], p[1], z + .12 * k), (p[0] + .02, p[1], z + .34 * k)], ([0, 1], [.095 * k, .085 * k]), 30, 24); V = V * (1 + .004 * bruit(V, 14, 2))[:, None]; peau('tube_c', V, np.array(f_tuyau(30, 24)), LI(V, (.13, .10, .08), (.24, .20, .16), .5 + .5 * bruit(V, 8, 1)), None, M_TU)
        for nb, L, r, te in ((150, .95, .0105, (.46, .36, .30)), (70, .24, .009, (.22, .10, .16))):
            a = 6.283 * (np.arange(nb) + rq.random(nb)) / nb; el = (.55 + .5 * rq.random(nb)) if L > .5 else 1.25 + .2 * rq.random(nb); s = np.linspace(0, 1, 9)[None]; l = L * k * (.7 + .4 * rq.random((nb, 1))); rr = .06 * k + l * np.cos(el)[:, None] * s + .03 * np.sin(5 * s + a[:, None]); zz = z + .33 * k + l * np.sin(el)[:, None] * s - .50 * l * s ** 2.2 * (L > .5); q3 = np.stack([p[0] + rr * np.cos(a)[:, None] + .16 * l * s ** 2, p[1] + rr * np.sin(a)[:, None], zz], -1); h = bpy.data.hair_curves.new('tent'); h.add_curves([9] * nb); h.position_data.foreach_set('vector', q3.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(r * k * (1 - .75 * np.linspace(0, 1, 9)), nb).astype(np.float32)); at = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', np.c_[np.tile(te, (nb, 1)) * (.8 + .4 * rq.random((nb, 1))), np.ones(nb)].ravel().astype(np.float32)); h.materials.append(M_CE); col.objects.link(bpy.data.objects.new('tent', h))
    M_RC = realiste(matiere_attr('roche_m', .9), 3, 18, 50, .4, 1.); brume(M_RC)
    for q, w, k in PC.get('ro', ((9, -7, 1.3), (12, 6, 1.7), (15, -2, 1.5), (18, 11, 2.2), (20, -12, 2.4))): W, FF = sphere_q(70, 90); p = G0 + dc * q + la * w; V = W * (1 + .30 * bruit(W, 1.6, int(q)) + .14 * bruit(W, 4.2, 3) + .06 * bruit(W, 11, 5) + .025 * bruit(W, 26, 7))[:, None] * V3(1.3, 1, .75) * k; c = LI(V, (.085, .070, .060), (.24, .19, .15), .5 + .6 * bruit(V, 1.8, 2)); c = mx(c, T1((.20, .055, .060), len(V)), .6 * lisse(.25, .55, bruit(V, 1.3, 6))); c = mx(c, T1((.10, .125, .040), len(V)), .6 * lisse(.2, .5, bruit(V, 2.2, 9))); o = peau('roche', V, FF, c, None, M_RC); o.location = (p[0], p[1], zs(p[0], p[1]) + .12 * k)
    neige(int(330 * max(q_, .4)), (9, 9, 4.5), (C0[0] - 4.5, C0[1] - 6, .1), .0025, .0055, (.42, .52, .50), rq)
    j = PC.get('jour', 1.); ciel(tuple(np.array(studio.BR) * 1.02 * j), tuple(np.array((.045, .33, .44)) * j), .95); soleil_eau(1.5 * j, (.62, .95, 1.), (.35, -.38, 0), 1.5, .5, 2.2); sg = PC.get('contre', 1); ce = C0
    lampe(tuple(ce + (P0 - ce) * .50 - la * sg * 3.0 + V3(0, 0, 2.6)), tuple(ce), 1.3, PC.get('clef', 560), (1, .94, .84)); lampe(tuple(ce + (P0 - ce) * .45 + la * sg * 3.4 + V3(0, 0, .8)), tuple(ce), 1.6, PC.get('fill', 130), (.95, .97, 1)); lampe(tuple(ce + dc * 3.4 + la * sg * 2.4 + V3(0, 0, 3.6)), tuple(ce), 1.2, 300, (.45, .88, 1)); camera(PC, PC.get('voile', (1.6, 13))); return dc, la, zs
