# La grenouille des bois de l'épisode 1 (classe reprise telle quelle de sandrine.py), pour les autres décors
from base1 import *
GEL = False
M_GR = matiere_attr('peau_g', .40, Subsurface_Weight=.22, Subsurface_Radius=(.05, .03, .015), Subsurface_Scale=.4, Coat_Weight=.28 if not GEL else .1, Coat_Roughness=.28); realiste(M_GR, 6, 34, 95, .30, .45, rug=.42)
BRUN, CLAIR, MASQ, VENT = A3(.165, .092, .042), A3(.285, .180, .092), A3(.020, .013, .009), A3(.50, .45, .34)
class Grenouille:
    """corps trapu à museau pointu, deux plis le long du dos, masque noir de l'oeil à l'épaule, lèvre blanche, cuisses rayées ; avant = -Y"""
    def __init__(s):
        r = s.r = vide('grenouille'); r.rotation_mode = 'QUATERNION'; s.b = vide('buste', r); s.b.rotation_mode = 'QUATERNION'
        def f(P):
            d = smin(ell(P, (0, .10, 0), (.285, .47, .20)), ell(P, (0, -.36, .015), (.245, .27, .150)), .12); d = smin(d, ell(P, (0, -.60, -.010), (.115, .125, .072)), .11); d = smin(d, ell(P, (0, .46, .02), (.13, .18, .10)), .12)
            for c in (-1, 1): d = smin(d, ell(P, (c * .150, -.415, .115), (.085, .095, .075)), .05); d = smin(d, ell(P, (c * .175, .02, .125), (.026, .42, .046)), .022)
            return d - .008 * np.exp(-((np.hypot((np.abs(P[..., 0]) - .235) * .6, P[..., 1] + .255, P[..., 2] * 0) ) / .05) ** 2)
        s.V0, F = sculpte(f, (-.45, -.85, -.35), (.45, .75, .35), .014); V = s.V0; x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; n = len(V); s.N = normales(V, F)
        c = mx(T1(BRUN, n), T1(CLAIR, n), .5 + .5 * bruit(V, 3.2, 2)); c = mx(c, T1(CLAIR * 1.25, n), .75 * np.exp(-((x - .175) / .026) ** 2) * lisse(.02, .10, z) * lisse(-.36, -.24, y)); ta = lisse(.45, .72, bruit(V, 7.5, 5)) * lisse(.02, .1, z); c = mx(c, T1(MASQ * 2, n), .75 * ta)
        c = mx(c, T1(VENT, n), lisse(-.015, -.085, z + .05 * bruit(V, 6, 3))); lig = .075 + .20 * (y + .45) * (y > -.45); ma = lisse(.05, .035, np.abs(z - (.060 - .02 * lisse(-.25, 0, y)))) * lisse(-.02, -.10, y) * lisse(-.72, -.64, y) * lisse(.03, .075, x); ma = np.maximum(ma, lisse(.085, .065, np.hypot(y + .24, z - .050)) * lisse(.15, .2, x)); c = mx(c, T1(MASQ, n), ma); lev = lisse(.018, .010, np.abs(z + .012 - .01 * np.sin(y * 4))) * lisse(-.10, -.18, y); c = mx(c, T1((.66, .60, .46), n), lev); bo = lisse(.007, .003, np.abs(z + .036)) * lisse(-.20, -.26, y); c = mx(c, T1(MASQ, n), .85 * bo); V[:] -= s.N * (.012 * bo)[:, None]
        ty = np.hypot(y + .245, z - .045); c = mx(c, T1(BRUN * .35, n), .8 * lisse(.050, .042, ty) * lisse(.028, .036, ty) * lisse(.18, .21, x)); s.c = c; s.B = peau('corps', V, F, c if not GEL else mx(c, T1((.62, .68, .74), n), np.clip(.45 * lisse(-.1, .5, s.N[:, 2]) + .55 * lisse(.1, .6, bruit(V, 14, 3)) * lisse(-.2, .4, s.N[:, 2]), 0, .85)), s.b, M_GR); s.go = lisse(-.02, -.10, z) * np.exp(-((y + .40) / .20) ** 2) * lisse(.24, .10, x); s.fl = lisse(.12, .24, x) * np.exp(-((y - .12) / .22) ** 2)
        MI = matiere('iris_g', (.30, .165, .045), .10, Coat_Weight=1., Coat_Roughness=.02); MP = matiere('pup', (.002, .002, .002), .05, Coat_Weight=1.); s.Y = []; ML = realiste(matiere_attr('paup_g', .42, Coat_Weight=.3), 14, 60, 120, .35, .45)
        for c_ in (-1, 1):
            e = vide('oeil', s.b); e.location = (c_ * .172, -.425, .138); bosse('globe', (.074,) * 3, MI, e, (0, 0, 0)); bosse('pupille', (.030, .040, .026), MP, e, (c_ * .048, -.016, .004), (0, 0, c_ * -.30)); Vc, Fc = calotte(.0785, 26, 12, 1.42); p = peau('paup', Vc, Fc, T1(BRUN * 1.25, len(Vc)) * (1 + .2 * bruit(Vc, 30, 2))[:, None], e, ML); s.Y.append((e, p, c_))
        for c_ in (-1, 1): bosse('narine', (.007, .010, .006), MP, s.b, (c_ * .052, -.690, .022))
        s.T = Tuyaux(r, M_GR, 30, 14)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), ext=0., gorge=0., clig=0., assise=.42, bras=0.):   # ext : pattes arrière détendues (saut) ; bras : pattes avant rabattues
        s.r.rotation_quaternion = q; s.r.location = pos; a = assise * (1 - ext); s.b.rotation_quaternion = qx(-a) if ext < 1 else qx(0); ce = V3(0, 0, .335 + .05 * ext); s.b.location = ce
        V = s.V0 + s.N * (.030 * gorge * s.go + .008 * math.sin(2 * math.pi * .9 * t) * s.fl * (not GEL))[:, None]; maj(s.B, V)
        for e, p, c in s.Y: e.location = (c * (.172 - .012 * clig), -.425, .138 - .040 * clig); p.rotation_euler = (.22, c * (-1.05 + 1.35 * clig), 0)
        ca, sa = math.cos(a), math.sin(a); H = lambda x, y, z: V3(x, y * ca + z * sa, -y * sa + z * ca) + ce; L = []
        for c in (-1, 1):
            hi = H(c * .09, .42, .0); G0 = [hi, (c * .34, .20, .27), (c * .50, -.10, .25), (c * .47, .16, .16), (c * .37, .50, .075), (c * .46, .28, .035), (c * .53, .02, .025)]; G1 = [hi, hi + V3(c * .10, .26, -.04), hi + V3(c * .13, .50, -.10), hi + V3(c * .12, .78, -.16), hi + V3(c * .11, 1.02, -.21), hi + V3(c * .11, 1.18, -.25), hi + V3(c * .12, 1.33, -.29)]; G = melange(G0, G1, ext)
            L.append((G[:3], ([0, .10, .32, .65, 1], [.08, .125, .132, .100, .062]), (.80, 1))); L.append((G[2:5], ([0, .12, .4, .8, 1], [.062, .070, .082, .046, .040]), (1, 1))); L.append((G[4:7], ([0, .3, .8, 1], [.042, .038, .036, .026]), (1, .8)))
            an = V3(*G[6]); dv = V3(*G[6]) - V3(*G[5]); dv /= np.linalg.norm(dv); la = V3(-dv[1], dv[0], 0); la /= np.linalg.norm(la) + 1e-9
            for i, (w, lg) in enumerate(((-.62, .15), (-.30, .23), (0., .33), (.26, .43), (.55, .30))): w_ = w * -c * (1 - .75 * ext); d = dv * math.cos(w_) + la * math.sin(w_); st = V3(*G[5]) * .35 + an * .65; e1 = an + d * lg * .5 + V3(0, 0, .012 * (1 - ext)); e2 = an + d * lg; e2[2] = e2[2] if ext > .02 else .012; L.append(([st, e1, e2], ([0, .3, .92, 1], [.020, .015, .010, .012]), (1, .85)))
            ep = H(c * .125, -.13, -.045); A0 = [ep, (c * .355, -.13, .20), (c * .285, -.36, .05)]; A1 = [ep, ep + V3(c * .08, .16, -.05), ep + V3(c * .07, .36, -.07)]; A = melange(A0, A1, bras); L.append(([A[0], tuple((np.array(A[0]) + A[1]) / 2 + V3(c * .02, .02, 0)), A[1]], ([0, .12, .45, 1], [.060, .088, .066, .042]), (1, 1))); L.append(([A[1], tuple((np.array(A[1]) + A[2]) / 2 + V3(c * .015, 0, 0)), A[2]], ([0, .35, 1], [.044, .046, .027]), (1, 1)))
            po = V3(*A[2]); dm = V3(c * .12, -1, 0) if bras < .5 else V3(0, 1, -.2); dm /= np.linalg.norm(dm); lm = V3(-dm[1], dm[0], 0)
            for w, lg in ((-.75, .13), (-.22, .16), (.25, .19), (.80, .14)): d = dm * math.cos(w * c) + lm * math.sin(w * c); e = po + d * lg; e[2] = e[2] if bras > .02 else .012; L.append(([po - dm * .02, po + d * lg * .5 + V3(0, 0, .010), e], ([0, .3, .9, 1], [.020, .014, .010, .013]), (1, .85)))
        s.T.pose(L, s.teintes)
    def teintes(s, V, u, k):
        n = len(V); j = k % 14; c = mx(T1(BRUN * 1.05, n), T1(CLAIR, n), .5 + .5 * bruit(V, 5, 1)); ba = lisse(.35, .75, np.cos(u * 15 + 1)) * np.isin(j, (0, 1)) + lisse(.4, .8, np.cos(u * 11)) * np.isin(j, (2, 8, 9)) * .8; c = mx(c, T1(MASQ * 2.2, n), .75 * ba); c = mx(c, T1(BRUN * .8, n), .5 * (~np.isin(j, (0, 1, 2, 8, 9)))); return mx(c, T1((.62, .68, .74), n), .45 * lisse(0, .8, bruit(V, 16, 2))) if GEL else c
