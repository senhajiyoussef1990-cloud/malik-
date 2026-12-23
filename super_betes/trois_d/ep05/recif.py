# Récif corallien commun : coraux branchus, patates, éventails (tiré de rocky.py)
from arthro import *
def recif(PC, zs, rq, pres_=True):
    def branche(rq, P, D, r, prof_): 
        out = []; Q = P + D * r * (5.5 + 3 * rq.random()); out.append((P, Q, r))
        if prof_: 
            for _ in range(2 + (rq.random() < .45)): d = D + rq.normal(size=3) * .42 + V3(0, 0, .15); out += branche(rq, Q, d / np.linalg.norm(d), r * .84, prof_ - 1)
        return out
    def corail_b(rq, teinte, bout, r=.085, prof_=4):   # corail branchu (acropore)
        S = []
        for i in range(6): a = 6.28 * rq.random(); S += branche(rq, V3(.12 * math.cos(a), .12 * math.sin(a), -.1), (lambda d: d / np.linalg.norm(d))(V3(.55 * math.cos(a), .55 * math.sin(a), .9)), r, prof_)
        VV, FF_, CC = [], [], []; ft = np.array(f_tuyau(9, 9))
        for i, (p, q, r_) in enumerate(S): v = tuyau([tuple(p), tuple((p + q) / 2), tuple(q + (q - p) * .08)], ([0, .1, .9, 1], [r_ * 1.05, r_ * 1.08, r_ * .92, r_ * .6]), 9, 9); v = v + .10 * r_ * bruit(v, 9 / r_ * .09, i)[:, None]; VV.append(v); FF_.append(ft + i * 81); h_ = np.repeat(np.linspace(0, 1, 9), 9) * (r_ < r * .55); CC.append(mx(T1(teinte, 81), T1(bout, 81), h_))
        return maille_c('acropore', np.concatenate(VV), np.concatenate(FF_), np.concatenate(CC), M_CB)
    M_CB = matiere_attr('corail', .60, Subsurface_Weight=.4, Subsurface_Radius=(.10, .06, .05), Subsurface_Scale=.5); grain(M_CB, 34, .9); brume(M_CB); CB = [corail_b(rq, a, b) for a, b in (((.30, .13, .045), (.72, .48, .24)), ((.16, .060, .25), (.50, .30, .64)), ((.05, .15, .08), (.36, .55, .20)), ((.38, .10, .10), (.80, .42, .34)))]; dc = V3(*PC['c']) - V3(*PC['p']); dc[2] = 0; dc /= np.linalg.norm(dc); la = V3(dc[1], -dc[0], 0); C0 = V3(*PC['c'])
    M_RC = realiste(matiere_attr('roche_r', .85), 1.4, 7, 9, .5, 1.); brume(M_RC)
    for i in range(26):   # patates de corail et rochers encroûtés
        q = 6.5 + 17 * rq.random(); w = ((i % 9) / 8 - .5 + .07 * rq.normal()) * (8 + q * 1.0); p = C0 + dc * q + la * w; k = .7 + 1.5 * rq.random(); W, FF = sphere_q(70, 90); W = W * (1 + .28 * bruit(W, 1.7, i) + .10 * bruit(W, 5, i))[:, None] * k * A3(1.2, 1, .95) + V3(p[0], p[1], zs(p[0], p[1]) + .1 * k); n = len(W); c = mx(T1((.10, .075, .060), n), T1((.24, .17, .12), n), .5 + .5 * bruit(W, 2.2, 2)); c = mx(c, T1([(.34, .10, .16), (.42, .22, .06), (.20, .24, .10)][i % 3], n), .8 * lisse(.0, .4, bruit(W, 1.1, 30 + i))); peau('patate', W, FF, c, None, M_RC)
        for j in range(5): a = 6.28 * rq.random(); r_ = .75 * k * rq.random(); inst(CB[rq.integers(4)], (p[0] + r_ * math.cos(a), p[1] + r_ * math.sin(a), zs(p[0], p[1]) + .75 * k * (1.1 - (r_ / k) ** 2)), (.3 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), .55 + .6 * rq.random())
    for i in range(9): q = 3.6 + 3.5 * rq.random(); w = (-1) ** i * (2.2 + 2.6 * rq.random()); p = C0 + dc * q + la * w; inst(CB[i % 4], (p[0], p[1], zs(p[0], p[1])), (.1, .1, 6.28 * rq.random()), .45 + .5 * rq.random())
    M_EV = m_vegetal('eventail', .6, .3); FR = [fronde(M_EV, rq, [(.42, .12, .22), (.52, .22, .08), (.34, .12, .34)], 34, 1., .34, .10) for _ in range(3)]
    for i in range(16): q = 6 + 9 * rq.random(); p = C0 + dc * q + la * (rq.random() - .5) * (6 + q); inst(FR[i % 3], (p[0], p[1], zs(p[0], p[1]) + .1), (1.35 + .15 * rq.normal(), .2 * rq.normal(), 6.28 * rq.random()), 1.4 + 1.6 * rq.random())
    return CB, FR, dc, la, C0
