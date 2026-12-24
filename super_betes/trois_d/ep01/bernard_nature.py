# Bernard, rat-taupe nu (Heterocephalus glaber), au naturel dans son terrier : python bernard_nature.py sortie/ plan mode images
import os
from base1 import *
studio.BR = (.020, .011, .006)
LEG = 'LEGER' in os.environ
# dec : coupe (galerie ouverte côté caméra), front (fond de galerie que l'on creuse), tube (galerie entière, vue dans l'axe), chambre (nid de la colonie)
PLANS = dict(
 b_creuse=dict(cl='moyen', p=(-5.9, -.35, 1.0), c=(.0, -.93, .50), f=84, d=.050, fl=(-.15, -1.1, .45), s=11, dec='front'),
 b_creuseg=dict(cl='gros', p=(-3.9, -.75, .66), c=(.0, -1.12, .40), f=122, d=.034, fl=(-.06, -1.14, .38), s=12, dec='front'),
 b_face=dict(cl='gros', p=(-.75, -5.6, .72), c=(.0, -1.0, .44), f=122, d=.040, fl=(-.02, -1.16, .42), s=13, dec='tube'),
 b_profil=dict(cl='moyen', p=(-7.0, -2.4, 1.0), c=(.0, -.05, .50), f=84, d=.055, fl=(-.22, -.5, .45), s=14, dec='coupe'),
 b_dents=dict(cl='gros', p=(-2.1, -4.1, .62), c=(.0, -1.17, .355), f=160, d=.030, fl=(-.03, -1.25, .36), s=15, dec='coupe'),
 b_peau=dict(cl='gros', p=(-3.3, .30, 1.15), c=(-.18, -.36, .42), f=138, d=.034, fl=(-.27, -.36, .42), s=16, dec='coupe'),
 b_recule=dict(cl='moyen', p=(-5.8, 3.6, 1.15), c=(.0, .25, .46), f=72, d=.050, fl=(-.2, .4, .4), s=17, dec='coupe'),
 b_marche=dict(cl='large', p=(-4.0, -6.0, .95), c=(.05, -.2, .50), f=70, d=.050, fl=(-.1, -1.0, .4), s=18, dec='coupe'),
 b_file=dict(cl='large', p=(-.22, -5.7, .92), c=(.05, 0, .46), f=50, d=.040, fl=(.0, -1.6, .45), s=19, dec='tube'),
 b_tas=dict(cl='moyen', p=(-6.6, -3.8, 2.3), c=(.05, .10, .50), f=70, d=.050, fl=(-.4, -.4, .5), s=20, dec='chambre'),
 b_tasd=dict(cl='moyen', p=(-1.6, -1.6, 6.6), c=(.0, .10, .40), f=72, d=.055, fl=(-.1, 0, .7), s=20, dec='chambre'),
 b_tub=dict(cl='moyen', p=(-5.6, -4.4, 1.15), c=(.0, -.95, .55), f=84, d=.050, fl=(-.15, -1.1, .5), s=22, dec='coupe', tub=1),
 b_croise=dict(cl='moyen', p=(-6.6, -1.0, 1.35), c=(.0, -.1, .55), f=70, d=.050, fl=(-.2, -.3, .5), s=23, dec='coupe'),
 b_immo=dict(cl='moyen', p=(-5.4, -4.6, .80), c=(.0, -.25, .38), f=88, d=.050, fl=(-.2, -.8, .35), s=24, dec='coupe', nuit=.62),
 b_immog=dict(cl='gros', p=(-3.9, -3.9, .78), c=(-.02, -.86, .36), f=128, d=.036, fl=(-.18, -.95, .38), s=25, dec='coupe', nuit=.62),
 b_reveil=dict(cl='gros', p=(-3.3, -4.6, .70), c=(-.02, -.92, .38), f=132, d=.036, fl=(-.14, -1.0, .38), s=26, dec='coupe', nuit=.80),
 b_souffle=dict(cl='gros', p=(-3.7, .9, .95), c=(-.10, -.05, .36), f=104, d=.036, fl=(-.27, .0, .36), s=27, dec='coupe', nuit=.62),
 b_course=dict(cl='large', p=(-7.6, -2.6, 1.05), c=(.1, .0, .42), f=72, d=.055, fl=(-.2, -.2, .45), s=28, dec='coupe'),
 b_souris=dict(cl='moyen', p=(-4.6, -4.4, .95), c=(.0, -.12, .44), f=100, d=.045, fl=(-.12, -.62, .46), s=29, dec='coupe'))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; DEC = PC['dec']; NU_ = PC.get('nuit', 1.)
M_PN = matiere_attr('peau_n', .50, Subsurface_Weight=.42, Subsurface_Radius=(.14, .045, .025), Subsurface_Scale=.32, Coat_Weight=.12, Coat_Roughness=.38); realiste(M_PN, 7, 46, 120, .26, .30, 1, rug=.50); M_IV = matiere_attr('ivoire', .26, Coat_Weight=.6, Subsurface_Weight=.2, Subsurface_Radius=(.03, .02, .01))
RO1, RO2, RO3, RO4 = A3(.46, .270, .225), A3(.60, .415, .350), A3(.30, .130, .112), A3(.70, .30, .255); BASE = {}
# ---------------------------------------------------------------- corps
def sculpte_corps(pas):
    def f(P):
        d = ell(P, (0, .22, -.02), (.280, .60, .270)); d = smin(d, ell(P, (0, .62, -.04), (.255, .30, .245)), .12); d = smin(d, ell(P, (0, -.38, -.01), (.225, .34, .225)), .14); d = smin(d, ell(P, (0, -.80, .015), (.218, .265, .205)), .10)
        d = smin(d, ell(P, (0, -1.03, .005), (.150, .165, .125)), .09); d = smin(d, ell(P, (0, -1.165, .030), (.094, .050, .062)), .035)   # museau plat de cochon
        d = smin(d, ell(P, (0, -1.090, -.092), (.066, .075, .042)), .035)   # mâchoire du bas
        d = smin(d, ell(P, (0, -1.140, -.052), (.058, .062, .046)), .025)   # lèvres velues, refermées derrière les dents
        for c in (-1, 1): d = smin(d, ell(P, (c * .120, -.83, -.055), (.125, .18, .130)), .06); d = smin(d, ell(P, (c * .070, -1.120, -.035), (.050, .055, .046)), .030); d = smin(d, ell(P, (c * .19, .56, -.10), (.13, .20, .15)), .08); d = smin(d, ell(P, (c * .15, -.42, -.11), (.10, .13, .12)), .07); d = smin(d, ell(P, (c * .165, -.915, .108), (.036, .046, .034)), .035)
        return d
    V, F = sculpte(f, (-.45, -1.35, -.42), (.45, 1.05, .42), pas); N = normales(V, F); y, z = V[:, 1], V[:, 2]; x = np.abs(V[:, 0]); n = len(V); B = lambda s, g: bruit(V, s, g)
    # peau trop grande : grands plis en travers qui se rejoignent et s'arrêtent, plis obliques aux aisselles, ridules partout
    w = y + .115 * B(2.4, 1) + .055 * B(5.5, 3) + .022 * B(12, 6) + .14 * z; pl = 1 - np.abs(np.sin(w * 21)) ** .55 - .32; p2 = 1 - np.abs(np.sin(w * 53 + 2.4 * B(4.5, 7))) ** .65 - .32; ob = 1 - np.abs(np.sin((y * .75 + (x + z) * .8 + .06 * B(5, 9)) * 33)) ** .6 - .32
    co = np.exp(-((y + .56) / .15) ** 2); ai = np.exp(-((y + .30) / .14) ** 2 - ((z + .10) / .13) ** 2) + np.exp(-((y - .42) / .16) ** 2 - ((z + .10) / .13) ** 2); fl = lisse(.12, .22, x) * lisse(-.7, -.4, y); te = lisse(-.88, -.64, y)
    am = (.42 + .85 * co + .45 * fl + .45 * np.exp(-((y - .78) / .15) ** 2)) * np.clip(.72 + .62 * B(1.9, 5), .15, 1.4) * te; fr = np.exp(-((y + .985) / .035) ** 2) * lisse(-.04, .05, z)
    de = -(.021 * am * pl + .0085 * (.42 + am) * p2 * lisse(-1.10, -.93, y) + .013 * ai * ob * te + .006 * fr * (1 - np.abs(np.sin((y + .03 * B(6, 2)) * 95)))) + .006 * B(9, 2) * te
    from scipy.sparse import coo_matrix
    I = np.r_[F[:, 0], F[:, 1], F[:, 2], F[:, 1], F[:, 2], F[:, 0]]; J = np.r_[F[:, 1], F[:, 2], F[:, 0], F[:, 0], F[:, 1], F[:, 2]]; A = coo_matrix((np.ones(len(I)), (I, J)), shape=(n, n)).tocsr(); A.data[:] = 1; dg = np.asarray(A.sum(1)).ravel(); li = lambda X, k: X if k == 0 else li(.5 * X + .5 * (A @ X) / (dg if X.ndim == 1 else dg[:, None]), k - 1)   # lissage : ni éclat ni trou dans les plis
    N = li(N, 14); N /= np.linalg.norm(N, axis=1, keepdims=True); de = li(np.clip(1.45 * de, -.030, .026), 1); V = li(V + N * de[:, None], 1)
    c = mx(T1(RO1, n), T1(RO2, n), .5 + .45 * B(3, 2)); c = mx(c, T1(RO2 * 1.08, n), .65 * lisse(-.05, -.2, z)); c = mx(c, T1(RO3, n), np.clip(1.5 * pl * am + .9 * p2 * am + .5 * ai * ob, 0, .72)); c = mx(c, T1((.30, .185, .190), n), .42 * lisse(.05, .25, z) * lisse(-.2, .5, B(1.7, 9)))
    ve = np.exp(-((B(4.2, 13) + .35 * B(11, 5)) / .045) ** 2) * lisse(.05, -.12, z + .1 * B(3, 4)); c = mx(c, T1((.38, .16, .19), n), .30 * ve * te); c = mx(c, T1(RO4, n), .62 * lisse(-1.05, -1.17, y)); c = mx(c, T1(RO4, n), .30 * np.exp(-((y + .93) / .10) ** 2) * lisse(.0, -.1, z)); c = c * (1 - .15 * lisse(.35, .7, B(23, 4)))[:, None]
    for c_ in (-1, 1): r2 = ((V[:, 0] - c_ * .034) / 1.0) ** 2 + ((z - .034 + .25 * x) / .85) ** 2; k = np.exp(-r2 / .00020) * (y < -1.12); c = mx(c, T1((.05, .015, .015), n), k); V[:, 1] += .030 * k; k2 = np.exp(-((np.sqrt(r2) - .026) / .008) ** 2) * (y < -1.12); V[:, 1] -= .006 * k2
    re = np.sqrt(((y + .922) / 1.25) ** 2 + ((z - .110) * 1.25) ** 2); ey = (np.exp(-((re - .036) / .0055) ** 2) + .7 * np.exp(-((re - .054) / .0065) ** 2)) * (x > .1); V -= N * (.0040 * ey)[:, None]; c = mx(c, T1(RO3, n), .40 * ey); c = mx(c, T1((.30, .17, .16), n), .45 * np.exp(-(re / .030) ** 2) * (x > .1))
    ge = sum(np.exp(-((x - .017) ** 2 + (z - z_) ** 2) / .0011) for z_ in (-.030, -.100)) * lisse(-1.12, -1.17, y); c = mx(c, T1((.36, .105, .095), n), .75 * np.clip(ge, 0, 1))   # gencive
    bo = np.exp(-((z + .052 - .10 * x) / .009) ** 2) * lisse(-1.03, -1.10, y) * lisse(.120, .095, x); c = mx(c, T1((.22, .06, .055), n), .85 * bo); V -= N * (.016 * bo)[:, None]   # lèvres fermées derrière les dents
    return V, F, N, c
KY = np.linspace(-1.5, 1.5, 241); YH = -.70   # le crâne est rigide en avant de YH
class Rat(Tuyaux):
    """rat-taupe nu ; avant = -Y ; la colonne plie (lacet et tangage), les pieds restent où on les pose"""
    def __init__(s, k=1., g=0, teint=1.):
        fin = PLAN in ('b_dents', 'b_peau', 'b_immog', 'b_reveil', 'b_souffle', 'b_face', 'b_creuseg')
        if not BASE: BASE['c'] = sculpte_corps(.0150 if LEG else .0062 if fin else .0070)
        s.V0, F, s.N, c = BASE['c']; r = s.r = vide('rat'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; s.g = g; s.B = peau('corps', s.V0, F, c * (teint + .07 * math.sin(g * 2.3)) * (A3(1, 1 + .06 * math.sin(g * 4.1), 1 + .08 * math.sin(g * 3.3))), r, M_PN); s.t = vide('tete', r); s.t.rotation_mode = 'QUATERNION'; MO = matiere('oeil_rt', (.006, .005, .006), .08, Coat_Weight=1.); s.PA = []
        s.resp = np.exp(-((s.V0[:, 1] - .15) / .38) ** 2) * lisse(-.30, .05, s.V0[:, 2] + .15); s.gor = np.exp(-((s.V0[:, 1] + .55) / .16) ** 2) * lisse(.05, -.12, s.V0[:, 2])
        for c_ in (-1, 1):
            bosse('oeil', (.013, .019, .015), MO, s.t, (c_ * .1895, -.922, .110), (0, 0, c_ * .5)); a = np.linspace(0, 2 * math.pi, 21)
            w = tuyau([(c_ * (.1915 + .0050 * math.cos(z)), -.922 + .0205 * math.cos(z), .110 + .0135 * math.sin(z)) for z in a], ([0, 1], [.0060, .0060]), 40, 8); peau('paup', w, np.array(f_tuyau(40, 8)), T1(RO1 * .72 * A3(1.15, .85, .8), len(w)), s.t, M_PN);
            p = vide('ferme', s.t); p.location = (c_ * .190, -.922, .110); p.rotation_euler = (0, 0, c_ * .4); V, F2 = sculpte(lambda P: np.maximum(ell(P, (0, 0, 0), (.015, .023, .017)), -(np.sqrt((P[..., 2] + .004 - 6 * P[..., 1] ** 2) ** 2 + (P[..., 0] - c_ * .015) ** 2) - .0028)), (-.03, -.04, -.03), (.03, .04, .03), .0016); peau('pf', V, F2, mx(T1(RO1 * .95, len(V)), T1(RO3 * .4, len(V)), np.exp(-((V[:, 2] + .004 - 6 * V[:, 1] ** 2) / .003) ** 2)), p, M_PN); s.PA.append(p)
            w = tuyau([(c_ * (.204 - .10 * abs(math.sin(z)) * .1), -.665 + .020 * math.cos(z), .105 + .027 * math.sin(z)) for z in a], ([0, 1], [.0060, .0060]), 40, 8); peau('oreille', w, np.array(f_tuyau(40, 8)), T1(RO1, len(w)), s.t, M_PN); bosse('conduit', (.010, .017, .023), matiere('trou', (.05, .015, .014), .8), s.t, (c_ * .194, -.665, .105))
        s.D = []   # incisives : les deux du bas s'écartent et bougent indépendamment (vrai)
        for hb, c_ in ((1, -1), (1, 1), (-1, -1), (-1, 1)):
            e = vide('dent', s.t); e.location = (0, -1.10, -.030 if hb > 0 else -.078)
            P = [(c_ * .0165, .03, .004), (c_ * .0165, -.072, .010), (c_ * .0165, -.124, -.030), (c_ * .0160, -.137, -.088)] if hb > 0 else [(c_ * .0145, .05, .020), (c_ * .0155, -.045, -.018), (c_ * .0170, -.092, -.016), (c_ * .0185, -.118, .012), (c_ * .0195, -.128, .050)]
            w = tuyau(P, ([0, .72, .90, .97, 1], [.0160, .0152, .0118, .0070, .002] if hb > 0 else [.0142, .0136, .0104, .0060, .002]), 34, 16, (.85, 1), up=(1, 0, 0)); u = np.repeat(np.linspace(0, 1, 34), 16); q = mx(T1((.62, .42, .20), len(w)), T1((.84, .73, .52), len(w)), lisse(.1, .9, u)) * (1 + .10 * bruit(w, 45, hb + c_))[:, None]; peau('dent', w, np.array(f_tuyau(34, 16)), q, e, M_IV); s.D.append((e, hb, c_))
        q = np.random.default_rng(3 + g); n = 64; a = -.5 + q.random(n) * 4.15; b = -.86 - .29 * q.random(n) ** .7; ra = np.interp(b, [-1.18, -1.10, -1., -.8], [.070, .105, .148, .213]); p = np.c_[ra * np.cos(a), b, .01 + .88 * ra * np.sin(a)]; d = np.c_[np.cos(a), -.35 + .5 * q.random(n), np.sin(a) * .8] + q.normal(size=(n, 3)) * .18; d /= np.linalg.norm(d, axis=1, keepdims=True); L = (.05 + .20 * q.random(n) ** 1.8)[:, None, None]; u = np.linspace(0, 1, 6)[None, :, None]; X = p[:, None] + d[:, None] * L * u + np.array([0, .16, -.14]) * L * u ** 2; h = bpy.data.hair_curves.new('moust'); h.add_curves([6] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(.00080 * (1 - .85 * u.ravel()), n).astype(np.float32)); h.materials.append(M_VIB); o = bpy.data.objects.new('moust', h); col.objects.link(o); o.parent = s.t; s.V1 = s.V0
        # hanches et épaules ; pieds au repos
        s.H = [V3(-.13, -.42, -.10), V3(.13, -.42, -.10), V3(-.15, .56, -.10), V3(.15, .56, -.10)]; s.P0 = [V3(-.25, -.56, -.345), V3(.25, -.53, -.345), V3(-.30, .60, -.345), V3(.30, .57, -.345)]
        Tuyaux.__init__(s, r, M_PN, 34, 16)
    def colonne(s, dos):   # dos : [(y, lacet, tangage)] de la tête à la queue
        K = A3(*dos) if len(dos) else A3([-1, 0, 0]); K = K.reshape(-1, 3); g = np.exp(-(np.linspace(-1, 1, 25) / .5) ** 2); g /= g.sum(); la, ta = [np.convolve(np.r_[np.full(12, v[0]), v, np.full(12, v[-1])], g, 'valid') for v in (np.interp(KY, K[:, 0], K[:, 1]), np.interp(KY, K[:, 0], K[:, 2]))]
        i = np.searchsorted(KY, YH); la[:i], ta[:i] = la[i], ta[i]; s.la, s.ta = la, ta; D = np.c_[-np.sin(la) * np.cos(ta), np.cos(la) * np.cos(ta), np.sin(ta)]; C = np.cumsum(D, 0) * (KY[1] - KY[0]); j = np.searchsorted(KY, .15); s.C = C - C[j] + A3(0, .15, 0)
    def plie(s, V):
        y = V[:, 1]; C = np.stack([np.interp(y, KY, s.C[:, i]) for i in range(3)], 1); la, ta = np.interp(y, KY, s.la), np.interp(y, KY, s.ta); x, z = V[:, 0], V[:, 2]; cz = -z * np.sin(ta); return C + np.c_[x * np.cos(la) - cz * np.sin(la), x * np.sin(la) + cz * np.cos(la), z * np.cos(ta)]
    def pose(s, t, q=qz(0), pos=(0, 0, 0), dos=(), pieds=None, dents=0., dents_=(0., 0.), ecart=0., souffle=1.1, amp=1., yeux=1., onde=0., queue=0., phase=0., h2=.25):
        """pieds : positions dans le repère du corps ; dents : ouverture (0..1), dents_ : décalage des deux incisives du bas ; souffle : respirations par seconde"""
        s.r.rotation_quaternion = q; s.r.location = pos; s.colonne(dos); V = s.V0.copy(); w = 2 * math.pi * souffle * t + s.g + phase; b = (math.sin(w) + h2 * math.sin(2 * w)) * amp; V += s.N * (.0115 * b * s.resp + .004 * math.sin(w + .8) * amp * s.gor)[:, None]
        if onde: V += s.N * (.0065 * np.sin(2 * math.pi * onde + 7 * V[:, 1] + 3 * np.sign(V[:, 0])) * lisse(-.75, -.45, V[:, 1]))[:, None]   # la peau flotte sur le corps en marche
        m = np.exp(-((s.V0[:, 1] + 1.125) / .080) ** 2) * lisse(-.050, -.075, s.V0[:, 2]); V[:, 2] -= .055 * dents * m; maj(s.B, s.plie(V))
        i = np.searchsorted(KY, YH); R = (qz(s.la[i]) @ qx(s.ta[i])); s.t.rotation_quaternion = R; s.t.location = Vector(s.C[i]) - R @ Vector((0, KY[i], 0))
        for e, hb, c_ in s.D: e.rotation_euler = (-.12 * dents, 0, 0) if hb > 0 else (.40 * dents + .10 * dents_[0 if c_ < 0 else 1], 0, c_ * .16 * ecart)
        for p in s.PA: k = 1.06 * (1 - yeux) + .001; p.scale = (1, 1, 1) if yeux < .02 else (k, 1, max(.001, 1 - yeux)); p.hide_render = yeux > .98; [setattr(z_, 'hide_render', yeux > .98) for z_ in p.children]
        L = []; pieds = pieds or s.P0; H = s.plie(np.array(s.H)); la_ = np.interp([-.42, -.42, .56, .56], KY, s.la)
        for i in range(4):
            c = -1 if i % 2 == 0 else 1; av = i < 2; h, p = H[i], np.asarray(pieds[i], float); dl = math.cos(la_[i]), math.sin(la_[i]); lat = V3(c * dl[0], c * dl[1], 0); arr = V3(-dl[1], dl[0], 0); m = (h + p) / 2 + lat * .060 + arr * (.060 if av else -.085) + V3(0, 0, .020); an = p + V3(0, 0, .022) - arr * .012
            L.append(([tuple(h), tuple(m), tuple(an)], ([0, .2, .5, .82, .95, 1], [.098, .088, .056, .037, .031, .016]), (1, 1))); di = lat * .30 - arr; di /= np.linalg.norm(di); lt = V3(-di[1], di[0], 0); lp = .10 if av else .16; L.append(([tuple(p - di * .035 + V3(0, 0, .022)), tuple(p + di * lp * .4 + V3(0, 0, .017)), tuple(p + di * lp)], ([0, .06, .18, .45, 1], [.010, .024, .033, .040, .028]), (1.15, .60)))
            for j in range(5): w = (j - 2) * .30; d = di * math.cos(w) + lt * math.sin(w); b_ = p + di * lp * .75 + lt * (j - 2) * .015; lg = .092 - .014 * abs(j - 2); L.append(([tuple(b_), tuple(b_ + d * lg * .5 + V3(0, 0, .012)), tuple(b_ + d * lg + V3(0, 0, -.008))], ([0, .5, .82, .9, 1], [.0135, .0115, .0085, .0052, .0016]), (1, 1)))
        Q = s.plie(A3([0, .82, -.06], [0, 1.02, -.13], [0, 1.22, -.20], [0, 1.40, -.245])); Q[2] += A3(.05 * queue, 0, 0); Q[3] += A3(.16 * queue, 0, 0); Q[:, 2] = np.maximum(Q[:, 2], (-pos[2] / s.k + .035) if abs(q.x) + abs(q.y) < .02 else -9); L.append(([tuple(v) for v in Q], ([0, .15, .6, 1], [.090, .060, .040, .013]), (1, 1))); s.membres(L)
    def membres(s, L):
        def coul(V, u, k): n = len(V); on = (k < 28) & (k % 7 >= 2); return mx(mx(mx(T1(RO1, n), T1(RO2, n), .5 + .5 * bruit(V, 9, 2)), T1(RO3, n), .10 + .34 * lisse(.2, 1, np.cos(u * 95 + 2.5 * bruit(V, 8, 1))) * ~on), T1((.86, .74, .62), n), .8 * lisse(.80, .90, u) * on)
        V = np.concatenate([tuyau(P, r, s.n, s.m, e) for P, r, e in L]).reshape(len(L), s.n, s.m, 3); C = V.mean(2, keepdims=True); u = np.linspace(0, 1, s.n)[None, :, None, None]; a = np.linspace(0, 6.283, s.m, endpoint=False)[None, None, :, None]; k = np.arange(len(L))[:, None, None, None]; gros = ((k % 7 == 0) | (k == 28)); V = C + (V - C) * (1 - .085 * gros * (np.abs(np.sin(u * 30 + .9 * np.sin(a + k) + k)) ** .6 - .6) * lisse(0, .1, u)); V = V.reshape(-1, 3)
        if s.o is None: f = np.array(f_tuyau(s.n, s.m)); F = np.concatenate([f + i * s.n * s.m for i in range(len(L))]); u_ = np.tile(np.repeat(np.linspace(0, 1, s.n), s.m), len(L)); s.o = peau('membres', V, F, coul(V, u_, np.repeat(np.arange(len(L)), s.n * s.m)), s.par, s.mat)
        else: maj(s.o, V)
# ---------------------------------------------------------------- allure : trot rampant, appuis fixes au sol
PAS_L, PAS_T, APP = .30, .44, .62; VIT = PAS_L / (APP * PAS_T)   # longueur d'appui, durée du cycle, part d'appui
def allure(rat, d, ar=False, ecr=1.):   # d : distance parcourue (corps) ; pieds dans le repère du corps
    ph = d / (VIT * PAS_T); R = []
    for i in range(4):
        f = (ph + (0, .5, .55, .05)[i]) % 1; p = rat.P0[i].copy()
        if f < APP: p[1] += -PAS_L / 2 + PAS_L * f / APP
        else: u = (f - APP) / (1 - APP); e = u * u * (3 - 2 * u); p[1] += PAS_L / 2 - PAS_L * e; p[2] += .070 * math.sin(math.pi * u) * (1 if i < 2 else .8)
        R.append(p)
    return R, ph
def marche(rat, t, y0, x=0., cap=0., v=1., dos=(), z=.352, sens=1, **k):   # marche dans l'axe : sens -1 = à reculons
    d = sens * VIT * v * t + rat.g * .37; P, ph = allure(rat, d); s_ = math.sin(2 * math.pi * ph); D = [(-1., .10 * s_, .03 + .03 * math.sin(4 * math.pi * ph)), (-.45, .07 * s_, 0), (.1, -.02 * s_, 0), (.7, -.10 * s_, 0)]
    if len(dos): D = [(y, a + np.interp(y, [q[0] for q in dos], [q[1] for q in dos]), b + np.interp(y, [q[0] for q in dos], [q[2] for q in dos])) for y, a, b in D]
    m = sens * VIT * v * t * rat.k; rat.pose(t, qz(cap), (x + math.sin(cap) * m, y0 - math.cos(cap) * m, (z + .008 * math.sin(4 * math.pi * ph)) * rat.k), D, P, onde=ph, queue=.5 * s_, **k)
# ---------------------------------------------------------------- terrier : terre compacte, racines, mottes
rq = np.random.default_rng(PC['s']); M_TR = matiere_attr('terre', .95, Specular_IOR_Level=.12); realiste(M_TR, 3.2, 21, 58, .42, .95, rug=.92); GR = dict(coupe=1.10, front=1.02, tube=.80, chambre=1.9)[DEC]; TE1, TE2, TE3 = A3(.058, .031, .019), A3(.175, .098, .058), A3(.235, .150, .095)
def rel(W, k=1.): W = W + .22 * np.stack([bruit(W, 1.1, 11), bruit(W, 1.3, 12), bruit(W, 1.2, 13)], 1) + .05 * np.stack([bruit(W, 4.1, 14), bruit(W, 4.7, 15), bruit(W, 4.3, 16)], 1); return k * (.10 * bruit(W, 1.3, 2) + .07 * bruit(W, 3.6, 4) + .045 * np.abs(bruit(W, 8, 6)) + .022 * bruit(W, 19, 2) + .012 * np.abs(bruit(W, 41, 3)))
def c_terre(V): n = len(V); V = V + .25 * np.stack([bruit(V, .9, 21), bruit(V, 1.1, 22), bruit(V, 1., 23)], 1) + .06 * np.stack([bruit(V, 3.7, 24), bruit(V, 4.3, 25), bruit(V, 4., 26)], 1); c = mx(T1(TE1, n), T1(TE2, n), np.clip(.5 + .5 * bruit(V, 2.4, 3) + .25 * bruit(V, 9, 1), 0, 1)); c = mx(c, T1(TE3, n), .45 * lisse(.25, .8, bruit(V, 5.2, 8))); return c * (1 - .18 * lisse(.2, .7, bruit(V, 6, 8)))[:, None]
def cx(y): return (.12 if DEC != 'tube' else .10) * np.sin(.7 * y) + (.034 * np.clip(y - .5, 0, 12) ** 2 if DEC == 'tube' else 0)   # la galerie tourne au loin
f_ = .6 if LEG else 1; nT, nY = int(230 * f_), int(520 * f_); a0, a1 = dict(tube=(-1.6, 4.75), chambre=(-1.25, 1.75 if PLAN == 'b_tas' else .75)).get(DEC, (-1.25, 2.0)); g_ = np.linspace(-1, 1, nY); YY = np.sign(g_) * np.abs(g_) ** 1.35 * 9 + (1.2 if DEC == 'tube' else 0)
TH = np.linspace(a0, a1, nT); T_, Y_ = np.meshgrid(TH, YY, indexing='ij'); W = np.stack([np.cos(T_) * 1.35, Y_, np.sin(T_)], -1).reshape(-1, 3); rr = GR * (1 + rel(W)); y_ = Y_.ravel(); X_ = rr * 1.15 * np.cos(T_.ravel()); Z_ = .60 * GR + rr * .95 * np.sin(T_.ravel()); Z_ = np.maximum(Z_, -.02 + .05 * bruit(W, 2.2, 1) + .025 * bruit(W, 7, 3))
V = np.c_[X_ + cx(y_), y_, Z_]; F = np.array([(i * nY + j, i * nY + j + 1, (i + 1) * nY + j + 1, (i + 1) * nY + j) for i in range(nT - 1) for j in range(nY - 1)]); peau('galerie', V, F, c_terre(V), None, M_TR)
def h_sol(x, y): x, y = np.asarray(x, float), np.asarray(y, float); B = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1); u = np.abs(x - cx(y)); b = (.030 * bruit(B, 2.4, 3) + .012 * bruit(B, 7, 1)).reshape(x.shape); r = (.010 * bruit(B, 17, 5) + .007 * np.abs(bruit(B, 34, 2))).reshape(x.shape); bord = lisse(.55, 1.5, u); return b * (.35 + .65 * lisse(.3, .8, u)) + r - .010 + bord * (.10 + .10 * bruit(B, 1.6, 7).reshape(x.shape)) * (DEC != 'chambre')
sol(h_sol, 9, 130 if LEG else 330, c_terre, M_TR, 0., 1.9)
M_CL = matiere('motte', (.12, .067, .040), .95, Specular_IOR_Level=.12); n_ = M_CL.node_tree; ob_ = n_.nodes.new('ShaderNodeObjectInfo'); rp = n_.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (*TE1 * 1.1, 1); rp.color_ramp.elements[1].color = (*TE3 * 1.05, 1); n_.links.new(ob_.outputs['Random'], rp.inputs[0]); n_.links.new(rp.outputs[0], n_.nodes['Principled BSDF'].inputs['Base Color']); grain(M_CL, 9, .8)
def f_motte(g):   # motte de terre anguleuse
    V, F = sculpte(lambda P: ell(P, (0, 0, 0), (1, .85, .75)) + .20 * bruit(P.reshape(-1, 3), 1.7, g).reshape(P.shape[:-1]) + .10 * np.abs(bruit(P.reshape(-1, 3), 4.6, g)).reshape(P.shape[:-1]) + .04 * bruit(P.reshape(-1, 3), 12, g).reshape(P.shape[:-1]), (-1.5,) * 3, (1.5,) * 3, .13); m = maille('mo', V, F, M_CL); bpy.data.objects.remove(m, do_unlink=False) if 0 else col.objects.unlink(m); return m.data
MOT = [f_motte(g * 2.7) for g in range(7)]; D2 = [None]
def motte(x, y, z, k): return inst(MOT[rq.integers(7)], (x, y, z), tuple(rq.random(3) * 6.28), k)
for i in range(500 if LEG else 5200):
    y = (rq.random() - .5) * 13; u = rq.normal() * .75; k = .004 + .013 * rq.random() ** 2.5
    if abs(u) > .5: k += .050 * rq.random() ** 4 * lisse(.45, 1.0, abs(u))
    if i % 9 == 0: k = max(k, .012 + .055 * rq.random() ** 3 * lisse(.4, .9, abs(u)))
    x = cx(y) + u; motte(x, y, float(h_sol(x, y)) + k * .45, k)
M_RA = mat_nu(m_mele('racine', (.16, .105, .060), (.42, .31, .19)), .85); grain(M_RA, 30, .5)
def racine(y, a, l, g_, pend=.75):
    R = GR * 1.02; p0 = V3(R * 1.15 * math.cos(a) + float(cx(y)), y, .60 * GR + R * .95 * math.sin(a)); d = V3(-math.cos(a) * .35, rq.normal() * .5, -pend); P = [p0 - d * .12, p0 + d * l * .4 + rq.normal(size=3) * .05 * l * 2, p0 + d * l * .75 + rq.normal(size=3) * .08 * l * 2, p0 + d * l + V3(.05, 0, .05)]; tronc_([tuple(p) for p in P], g_, .0016, M_RA, 24, 6, .15); return P
for i in range(24 if LEG else 170):
    y = (rq.random() - .5) * 12; a = (.35 + 1.5 * rq.random()) if DEC != 'tube' else (.2 + 2.7 * rq.random()); l = (.10 + .42 * rq.random() ** 1.8) * (.55 if DEC == 'tube' else 1.); P = racine(y, a, l, .003 + .012 * rq.random() ** 3)
    for _ in range(3): s0 = P[1] + (P[2] - P[1]) * rq.random(); tronc_([tuple(s0), tuple(s0 + rq.normal(size=3) * .05 + [0, 0, -.04]), tuple(s0 + rq.normal(size=3) * .09 + [0, 0, -.09])], .0022, .0010, M_RA, 8, 4, .1)
if DEC in ('coupe', 'front'): tronc_([(1.3, 2.9, 1.15), (.85, 2.3, 1.02), (.35, 2.6, 1.18), (-1.2, 3.0, 1.75)], .050, .032, M_RA, 60, 12, .2); tronc_([(1.35, -3.2, .55), (1.02, -2.5, .72), (1.0, -1.6, .95), (1.25, -.8, 1.15)], .030, .018, M_RA, 60, 10, .2)
YF = -1.205   # fond de galerie attaqué par les dents
if DEC == 'front':
    def f_front(P):
        q = P.reshape(-1, 3); y = q[:, 1] - YF; cr = .24 * lisse(.10, .42, np.abs(q[:, 2] - .40)) + .05 * bruit(q, 3.1, 8); str_ = .012 * np.abs(np.sin(q[:, 0] * 62 + 1.5 * bruit(q, 4, 2))) * np.exp(-(q[:, 0] / .34) ** 2 - ((q[:, 2] - .42) / .34) ** 2)   # creux et sillons laissés par les incisives
        return (y - cr + str_ + .10 * bruit(q, 2.1, 3) * lisse(.15, .6, np.abs(q[:, 2] - .42)) + .035 * bruit(q, 6, 5) + .022 * np.abs(bruit(q, 13, 1)) + .008 * bruit(q, 31, 4) - .22 * lisse(.35, .0, q[:, 2]))
    def f_mur(P): q = P.reshape(-1, 3); return np.maximum(f_front(q), -(q[:, 0] + .24 - .14 * np.exp(-((q[:, 2] - .38) / .16) ** 2) + .30 * lisse(.30, .0, q[:, 2]) + .10 * bruit(q, 1.7, 4) + .045 * bruit(q, 5.3, 2) + .025 * np.abs(bruit(q, 12, 6)) + .010 * bruit(q, 29, 3) + .10 * (q[:, 1] - YF) * (q[:, 1] < YF))).reshape(P.shape[:-1])
    V, F = sculpte(f_mur, (-1.3, YF - 2.3, -.1), (1.3, YF + .60, 2.0), .035 if LEG else .0160); dd = np.exp(-(V[:, 0] / .30) ** 2 - ((V[:, 2] - .42) / .30) ** 2); peau('front', V, F, mx(c_terre(V), c_terre(V) * 1.25 + .012, dd), None, M_TR)
if PC.get('tub'):   # tubercule dont ils se nourrissent, entamé
    M_TB = matiere_attr('tubercule', .75, Subsurface_Weight=.15, Subsurface_Radius=(.05, .03, .015)); realiste(M_TB, 4, 24, 70, .35, .6, rug=.7); KC = A3(-.16, .60, -.04)
    def f_tub(P): q = P.reshape(-1, 3); r = np.linalg.norm(q - KC, axis=1); return np.maximum(ell(q, (.05, 0, 0), (.62, .52, .52)) - .055 * bruit(q, 2.6, 2) - .014 * bruit(q, 11, 5) - .006 * np.abs(bruit(q, 26, 3)), .40 - r + .014 * np.abs(np.sin(q[:, 0] * 58 + 3 * bruit(q, 5, 1))) + .02 * bruit(q, 7, 3)).reshape(P.shape[:-1])
    V, F = sculpte(f_tub, (-.85, -.75, -.75), (.95, .8, .75), .022 if LEG else .011); r = np.linalg.norm(V - KC, axis=1); ch = lisse(.475, .435, r + .02 * bruit(V, 12, 4)); c = mx(T1((.085, .045, .024), len(V)), T1((.245, .145, .082), len(V)), np.clip(.5 + .3 * bruit(V, 5, 1) + .3 * bruit(V, 19, 6), 0, 1)); peau('tubercule', V + A3(.04, -1.735, .46), F, mx(c, T1((.76, .62, .40), len(V)) * (1 + .12 * bruit(V, 21, 2))[:, None], ch), None, M_TB)
if DEC == 'chambre':   # litière du nid : pelures et radicelles
    M_LI = mat_nu(m_mele('litiere', (.20, .135, .075), (.50, .38, .24)), .85)
    for i in range(80 if LEG else 900):
        x, y = rq.normal() * 1.3, rq.normal() * 1.7; z = float(h_sol(x, y)) + .012 + .02 * rq.random(); a = 6.28 * rq.random(); l = .04 + .13 * rq.random(); d = V3(math.cos(a), math.sin(a), 0) * l; tronc_([(x, y, z), tuple(V3(x, y, z) + d + V3(rq.normal() * .02, rq.normal() * .02, .018)), tuple(V3(x, y, z) + 2 * d + V3(0, 0, -.004))], .0025 + .004 * rq.random() ** 2, .0015, M_LI, 8, 5, .2)
# lumière de tournage : une torche douce, un contre-jour qui dessine les plis
ciel((.004, .003, .002), (.034, .025, .018), 1.25 * NU_)
if DEC == 'tube': lampe((-.30, -4.7, .98) if PLAN == 'b_face' else (.10, -5.9, .70), (0, -1.0, .4) if PLAN == 'b_face' else (0, -1, .2), .35, 62 if PLAN == 'b_face' else 105, (1, .87, .72)); lampe((.40, -3.0, .95), (0, -1, .45), .22, 9, (1, .80, .60)); lampe((.15, 1.9, 1.0), (0, -.6, .55), .30, 26, (1, .70, .44)); lampe((.75, 5.0, .9), (.4, 2.4, .2), .4, 30, (1, .64, .38)); lampe((1.5, 8.2, .9), (1.0, 6, .3), .4, 26, (1, .58, .32))
elif DEC == 'chambre': lampe((-3.6, -2.8, 4.4), (0, 0, .3), 1.0, 250, (1, .86, .70)); lampe((-1.0, 3.8, 2.2), (0, 0, .5), .6, 120, (1, .70, .44)); lampe((-2.4, -5.2, 1.4), (0, -1, .5), 1.2, 30, (1, .88, .75))
elif DEC == 'front': lampe((-3.2, -1.6, 3.0), (0, -.7, .35), .8, 150, (1, .86, .70)); lampe((-3.0, -.35, .75), (0, -1.2, .35),   .4, 30, (1, .84, .66)); lampe((-1.0, 3.4, 1.50), (0, -.4, .5), .45, 80, (1, .70, .44)); lampe((-2.6, .6, 2.6), (1.0, .2, 1.1), .9, 60, (1, .78, .56))
elif PLAN == 'b_peau': lampe((-.9, -3.4, 2.1), (-.2, -.3, .4), .35, 120, (1, .87, .72)); lampe((-1.0, 3.0, 1.9), (-.2, 0, .5), .4, 46, (1, .72, .48)); lampe((-3.6, .6, .7), (0, -.3, .4), 1.2, 10, (1, .86, .72)); lampe((-2.6, .6, 2.6), (1.0, .2, 1.1), .9, 20, (1, .78, .56))
else: lampe((-3.2, -2.6, 3.1), (0, -.4, .35), .8, 175 * NU_, (1, .86, .70)); lampe((-2.6, .6, 2.6), (1.0, .2, 1.1), .9, 60 * NU_, (1, .78, .56)); lampe((-1.0, 3.6, 1.40), (0, 0, .5), .45, 78 * NU_, (1, .70, .44)); lampe((-2.4, -5.2, 1.0), (0, -1, .5), 1.2, 32 * NU_, (1, .88, .75)); lampe((.55, -.2, 1.75) if DEC == 'coupe' else (.5, .3, 1.7), (0, -.4, .4), .4, 16 * NU_, (1, .78, .55))
camera(PC, (3.0, 14))
CO = {'b_creuse': [(-1.12, -1.1, 3)], 'b_profil': [(1.12, -1.1, 3)], 'b_marche': [(-1.15, -1.1, 3)], 'b_recule': [(1.12, -1.12, 3)], 'b_tas': [(-1.1, -1.12, 3)], 'b_immo': [(1.1, -1.12, 3)], 'b_croise': [(-1.12, -1.1, 3)]}.get(PLAN, []); LX_ = 18 / PC['f'] * 2.6
for u, v, n in CO:   # premier plan flou : bord de terre
    c0 = sc.camera.matrix_world @ Vector((u * LX_, v * LX_ * 9 / 16, -2.6))
    for k in range(n * 3): o = inst(MOT[rq.integers(7)], c0 + Vector(rq.normal(size=3) * .10 * LX_), rq.random(3) * 6.28, .16 * LX_ * (.5 + rq.random())); o.visible_shadow = False
# ---------------------------------------------------------------- acteurs
AVANT = set(o.name for o in bpy.data.objects); NBR = dict(b_file=6, b_tas=11, b_tasd=11, b_croise=2, b_marche=2, b_course=3, b_souris=0).get(PLAN, 1); R_ = [Rat(1. if i == 0 else .86 + .035 * (i * 3 % 5), i, 1. if i == 0 else .95 + .035 * (i % 4)) for i in range(NBR)]; B_ = R_[0] if R_ else None; MI = []
if PLAN in ('b_creuse', 'b_creuseg', 'b_tub', 'b_recule'):   # miettes qui tombent
    q = np.random.default_rng(4); NM = dict(b_creuse=190, b_creuseg=170, b_tub=26, b_recule=120)[PLAN]; M_MT = matiere('miette', (.60, .47, .29), .8) if PLAN == 'b_tub' else None
    for i in range(NM):
        o = inst(MOT[q.integers(7)], (0, 0, -3), tuple(q.random(3) * 6.28), 1.); k = (.005 + .017 * q.random() ** 2.6) * (.55 if PLAN == 'b_tub' else 1); o.scale = (k,) * 3
        if M_MT: o.data = o.data.copy(); o.data.materials[0] = M_MT
        MI.append((o, k, q.random(8), q.normal(size=4)))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def miettes(t, src, duree, v=(0, .5, .1), et=.06, zs=0., avance=1.5):   # chaque miette part de la bouche, tombe, rebondit un peu, reste au sol
    for i, (o, k, a, b) in enumerate(MI):
        tb = -avance + (duree + avance) * i / len(MI); u = t - tb; p = A3(*src) + A3(b[0], b[1] * .5, b[2] * .7) * et; w = A3(v[0] + b[3] * .35, v[1] * (.4 + a[0]), v[2] * (a[1] * 2 - .4) * 2)
        if u < 0: o.location = (0, 0, -3); continue
        zf = zs + k * .5; disc = w[2] ** 2 + 2 * 9 * max(0, p[2] - zf); tf = (w[2] + math.sqrt(disc)) / 9
        if u < tf: P = p + w * u + A3(0, 0, -4.5 * u * u); r = u
        else: u2 = min(u - tf, .16); P = p + w * tf + w * A3(.5, .5, 0) * u2; P[2] = zf + 1.1 * u2 * max(0, 1 - u2 / .16) * .35; r = tf + u2
        o.location = tuple(P); o.rotation_euler = (a[3] * 6 + 9 * a[4] * r, a[5] * 6 + 8 * a[6] * r, a[7] * 6)
S_ = lambda f, t, p=0.: math.sin(2 * math.pi * f * t + p)
def pose(t): globals()['_' + PLAN](t)
def flaire(t, a=1.): return a * (.030 * S_(3.2, t) * (.5 + .5 * S_(.45, t)) + .06 * S_(.38, t, .6)), a * (.10 * S_(.31, t, 1.) + .04 * S_(.9, t))
def creuse(t):   # mord la terre : tête qui avance et relève, mâchoire qui racle ; pause courte pour repousser la terre
    f = 3.0; g = .5 + .5 * S_(f, t); w = .55 + .45 * S_(.42, t, 1.2); la = .13 * S_(.55, t) ; av = .030 * S_(f, t, -.6) * w; B_.pose(t, qz(.02), (.0, .055 - av * .8, .356), [(-1., la, -.07 + .11 * S_(f, t, .9) * w), (-.5, la * .6, -.03), (.0, 0, .02), (.7, -.05 * S_(.5, t), 0)], [B_.P0[0] + A3(.03, -.05 + .8 * av, .0), B_.P0[1] + A3(-.02, .06 + .8 * av, 0), B_.P0[2] + A3(0, .06 + .8 * av, 0), B_.P0[3] + A3(0, -.05 + .8 * av, 0)], dents=.25 + .75 * g * w, dents_=(.3 * S_(f, t, .5), -.3 * S_(f, t, .5)), ecart=.4 * g, souffle=1.8, queue=.3 * S_(.6, t)); return la
def _b_creuse(t): la = creuse(t); miettes(t, (.30 * la - .05, -1.20, .33), 4.6, (-.10, .45, .1), .045)
def _b_creuseg(t): la = creuse(t + .7); miettes(t, (.30 * la - .05, -1.21, .33), 4.6, (-.10, .40, .1), .04)
def _b_face(t): a, b = flaire(t); k = E(t, (1.0, 0), (1.35, 1), (2.6, 1), (3.1, 0)); B_.pose(t, qz(0), (.02, 0, .352), [(-1., b + .22 * k, a - .05 - .12 * k), (-.45, (b + .22 * k) * .5, 0), (.1, 0, 0), (.8, .25, 0)], dents=.12 + .10 * S_(1.7, t) * (1 - k), dents_=(.2 * S_(1.3, t), 0), yeux=1 - E(t, (.55, 0), (.62, 1), (.68, 1), (.76, 0)), souffle=1.3)
def _b_profil(t):   # il arrive, s'arrête, flaire
    d = E(t, (-.9, 0), (1.5, 1)); D = 1.15; P, ph = allure(B_, D * d - .02); m = D * (1 - d); a, b = flaire(t); k = lisse(1.2, 1.8, t); s_ = math.sin(2 * math.pi * ph) * (1 - k); up = E(t, (1.7, 0), (2.2, 1), (3.2, 1), (3.7, .3)); B_.pose(t, qz(.03), (0, .15 + m, .352), [(-1., b * k + .10 * s_, a * k - .20 * up), (-.45, .07 * s_, -.07 * up), (.1, -.02 * s_, 0), (.7, -.10 * s_, 0)], P, dents=.12 + .06 * S_(1.6, t), onde=ph if k < 1 else 0, souffle=1.3, queue=.4 * s_)
def _b_dents(t): w = S_(1.1, t); k = .5 + .5 * S_(1.6, t, -1.); o = E(t, (.3, .1), (.7, 1), (1.2, .1), (1.7, .9), (2.1, .15), (2.8, .15), (3.2, .8), (3.7, .1)); a, b = flaire(t, .28); B_.pose(t, qz(.0), (0, 0, .352), [(-1., b, a), (-.45, b * .5, 0), (.5, 0, 0)], dents=o, dents_=(.55 * w * (.3 + o), -.55 * w * (.3 + o)), ecart=.2 + .8 * o * k, souffle=1.3)
def _b_peau(t): B_.pose(t, qz(.0), (0, 0, .352), [(-1., .24 + .05 * S_(.5, t), 0), (-.45, .16 + .05 * S_(.5, t, -.4), 0), (.1, .02, 0), (.7, -.12 + .03 * S_(.5, t, -1.2), 0)], souffle=1.0, amp=1.5)
def _b_recule(t): marche(B_, t, -1.55, 0, .02, 1., sens=-1, souffle=1.8); miettes(t, (0, -.9 + VIT * t, .05), 4.2, (0, .25, .5), .10)
def _b_marche(t): marche(B_, t, 1.55, -.03, -.03, souffle=1.8); marche(R_[1], t, 4.35, .10, -.02, souffle=1.8)
def _b_file(t):
    for i, r in enumerate(R_): y = 1.35 + 2.15 * i - VIT * t * r.k * 1.0; yy = np.array([-1., -.45, .1, .7]) * r.k + y; x = float(cx(y)); a = (cx(yy + .05) - cx(yy - .05)) / .1; marche_axe(r, t, y, x + (.06 if i % 2 else -.05), a)
def marche_axe(r, t, y, x, a): d = VIT * t + r.g * .37; P, ph = allure(r, d); s_ = math.sin(2 * math.pi * ph); a = -a; ca = a[2]; D = [(-1., a[0] - ca + .10 * s_, .03), (-.45, a[1] - ca + .07 * s_, 0), (.1, -.02 * s_, 0), (.7, a[3] - ca - .10 * s_, 0)]; r.pose(t, qz(ca), (x, y, (.352 + .008 * math.sin(4 * math.pi * ph)) * r.k), D, P, onde=ph, souffle=1.8, queue=.5 * s_)
# le tas : (x, y, z, cap, roulis, courbure du dos, tangage avant, tangage arrière)
TAS = [(-.62, -.35, .315, .30, .06, .55, .02, 0), (.02, -.62, .30, 2.75, .0, -.60, 0, 0), (.55, .15, .30, -.25, .0, .50, 0, 0), (-.70, .95, .30, 2.2, .0, .70, 0, 0), (.15, 1.15, .30, 1.2, .0, -.5, 0, 0), (1.15, .75, .30, 3.0, 0, .5, 0, 0),
       (-.10, .12, .70, 1.05, .12, .55, .22, -.20), (.35, .80, .70, -.75, -.10, -.55, .20, -.22), (-.55, .50, .66, 2.95, .10, .60, .26, -.16), (.55, -.42, .64, .75, -.12, .55, .28, -.24), (.02, .55, 1.04, 2.1, .06, -.60, .30, -.28)]
def tas(t, L=TAS):
    for i, (r, (x, y, z, a, ro, cb, ta, tr)) in enumerate(zip(R_, L)):
        k = (i == 0) * (PLAN == 'b_tas') * E(t, (.8, 0), (1.3, 1), (2.6, 1), (3.3, 0)); fr = .5; P = [p + A3(0, 0, .055 if z < .4 else .04) + A3(p[0] * .22, 0, 0) for p in r.P0]; tic = (PLAN == 'b_tas') * .05 * math.exp(-((t - (1.1 + .37 * i) % 3.6) / .09) ** 2)
        r.pose(t, qz(a) @ qy(ro), (x, y, z), [(-1., cb + .16 * k * S_(.7, t) + tic, ta - .26 * k), (-.45, cb * .55, ta * .6), (.15, 0, 0), (.75, -cb * .8, tr)], P, souffle=fr, amp=1.35, yeux=k, queue=math.sin(i * 2.) + tic)
def _b_tas(t): tas(t)
def _b_tasd(t): tas(t)
def _b_tub(t): f = 3.2; g = .5 + .5 * S_(f, t); r = E(t, (1.6, 0), (1.9, 1), (2.3, 1), (2.6, 0)); w = 1 - r; B_.pose(t, qz(.03), (0, .06 + .05 * r, .356), [(-1., .10 * S_(.5, t) + .05 * r, -.03 + .06 * g * w - .16 * r), (-.45, .04 * S_(.5, t), -.02), (.1, 0, 0), (.7, .04, 0)], dents=.15 + .7 * g * w, dents_=(.25 * S_(f, t), -.25 * S_(f, t)), souffle=1.5, queue=.3); miettes(t, (0, -1.25, .36), 4.2, (0, .4, .2), .05)
def _b_croise(t):   # deux ouvriers se croisent : l'un passe par-dessus l'autre (vrai)
    y = -2.35 + .92 * t; A, C = R_; h = lambda v: .30 * np.exp(-(v / .62) ** 4); yb = y + .12; P, ph = allure(A, .92 * t)
    # A avance vers +y (cap pi) au-dessus de C, aplati au sol, qui va vers -y
    s_ = math.sin(2 * math.pi * ph); u = lambda v: float(h(yb + v)); H = [u(.9), u(.35), u(-.15), u(-.7)]; ta = lambda a, b, l: -math.atan2(a - b, l); D = [(-1., .06 * s_, ta(H[0], H[1], .55)), (-.45, .05 * s_, ta(H[0], H[2], 1.05)), (.1, 0, ta(H[1], H[3], 1.05)), (.7, -.08 * s_, ta(H[2], H[3], .55))]
    zc = (H[1] + H[2]) / 2; P = [p + A3(0, 0, u(-p[1]) * .85 - zc) for p in P]; A.pose(t, qz(math.pi - .04), (-.06, y, .352 + zc), D, P, onde=ph, souffle=1.8, queue=.4 * s_)
    marche(C, t, .55, .05, .0, .34, z=.325, souffle=1.6)
DOS_I = [(-1., .10, .055), (-.45, .06, .03), (.1, 0, 0), (.7, -.10, 0)]; P_I = lambda k=1.: [p + A3(p[0] * .30 * k, (-.03, .02, .06, .04)[i] * k, .048 * k) for i, p in enumerate(B_.P0)]
def _b_immo(t): B_.pose(t, qz(.05), (0, 0, .300), DOS_I, P_I(), souffle=.25, amp=1.7, yeux=0, queue=.8, phase=-math.pi / 2, h2=0)   # aller-retour de 0 à 48 : un souffle de 4 s
_b_immog = _b_immo
def _b_souffle(t): B_.pose(t, qz(.05), (0, 0, .300), DOS_I, P_I(), souffle=.25, amp=2.1, yeux=0, queue=.8, phase=-math.pi / 2, h2=0)
def _b_reveil(t):   # l'air revient : un grand souffle, les yeux s'ouvrent, la tête se relève
    y = E(t, (.55, 0), (.80, .55), (.95, .30), (1.15, 1), (2.2, 1), (2.28, 0), (2.38, 1)); k = E(t, (.7, 0), (1.7, 1)); a, b = flaire(t); B_.pose(t, qz(.05), (0, 0, .300 + .052 * k), [(-1., .10 * (1 - k) + b * k, .055 - .15 * k + a * k), (-.45, .06, .03 - .05 * k), (.1, 0, 0), (.7, -.10, 0)], P_I(1 - k), souffle=1.0, amp=1.9 - .7 * k, yeux=y, queue=.8, dents=.18 * k, phase=-math.pi / 2)
def _b_course(t):   # course dans la galerie, l'un derrière l'autre
    for i, r in enumerate(R_): marche(r, t, 2.75 + 2.75 * i + .3 * (i == 2), (-.04, .10, 0)[i], .0, 1.95, souffle=2.4)
# ---------------------------------------------------------------- la souris sauvage (Mus musculus) : la voix compare leurs durées de vie
if PLAN == 'b_souris':
    ETAT['cl'] = 'gros'; r0 = vide('souris'); r0.rotation_euler = (0, 0, .0); GRI, VEN, SOM = A3(.210, .135, .078), A3(.42, .33, .235), A3(.095, .062, .039); NM_ = .55 if LEG else 1.
    def f_sou(P):   # assise, ramassée ; avant = -Y
        d = smin(ell(P, (0, .20, .33), (.285, .37, .315)), ell(P, (0, -.16, .33), (.205, .30, .235)), .14); d = smin(d, ell(P, (0, -.42, .42), (.155, .19, .150)), .10); d = smin(d, ell(P, (0, -.58, .405), (.105, .155, .098)), .07); d = smin(d, ell(P, (0, -.72, .385), (.050, .070, .045)), .05)
        for c in (-1, 1): d = smin(d, ell(P, (c * .19, .20, .20), (.12, .22, .19)), .07); d = smin(d, ell(P, (c * .11, -.24, .21), (.07, .09, .13)), .06); d = smin(d, ell(P, (c * .055, -.64, .365), (.055, .08, .050)), .035)
        return d
    SV, SF = sculpte(f_sou, (-.5, -.95, -.05), (.5, .75, .8), .020)
    def t_sou(V): n = len(V); c = mx(T1(GRI, n), T1(SOM, n), .8 * lisse(.42, .62, V[:, 2] + .10 * bruit(V, 6, 1))); c = mx(c, T1(VEN, n), lisse(.24, .12, V[:, 2] + .03 * bruit(V, 9, 2) + .05 * (V[:, 1] < -.5) * 0)); c = mx(c, T1(VEN * .9, n), .75 * lisse(-.50, -.60, V[:, 1]) * lisse(.375, .335, V[:, 2])); return c
    PO = Piece('souris_p', SV, SF, t_sou, 150000, lambda R: .050 + .035 * lisse(-.55, -.1, R[:, 1]), lambda P: np.c_[P[:, 0] * .3, np.full(len(P), 1.), -.35 - .5 * lisse(-.1, .5, P[:, 1])], r0, chauve=lambda P: (P[:, 1] < -.765) | (np.min([np.linalg.norm(P - A3(c * .125, -.515, .460), axis=1) for c in (-1, 1)], 0) < .052), ray=.0021)
    SN = normales(SV, SF); M_OS_ = matiere('oeil_s', (.004, .003, .004), .05, Coat_Weight=1.); M_RS = matiere_attr('rose_s', .5, Subsurface_Weight=.4, Subsurface_Radius=(.05, .02, .015)); ROS = A3(.56, .33, .285); TS = vide('tete_s', r0)
    for c in (-1, 1):
        bosse('oeil_s', (.042, .046, .044), M_OS_, TS, (c * .124, -.515, .462)); w = tuyau([(c * (.137 - .016 * abs(math.cos(z))), -.515 + .043 * math.cos(z), .462 + .040 * math.sin(z)) for z in np.linspace(0, 6.283, 17)], ([0, 1], [.0055, .0055]), 34, 7); peau('bord', w, np.array(f_tuyau(34, 7)), T1(A3(.05, .032, .028), len(w)), TS, M_RS)
    n1, n2 = 34, 26; OR = []
    for c in (-1, 1):   # grandes oreilles rondes, fines
        u, v = np.meshgrid(np.linspace(0, 1, n1), np.linspace(-1, 1, n2), indexing='ij'); la = .135 * np.sin(np.pi * np.clip(.16 + .78 * u, 0, 1)) ** .62; X = np.stack([la * v, -.075 * (1 - v ** 2) * np.sin(np.pi * np.clip(u * .9 + .1, 0, 1)) * -1, .25 * u], -1).reshape(-1, 3); X = X + normales(X, np.array([(i * n2 + j, i * n2 + j + 1, (i + 1) * n2 + j) for i in range(n1 - 1) for j in range(n2 - 1)])) * (.004 * bruit(X, 22, 2))[:, None]; e = vide('or', TS); e.location = (c * .100, -.335, .515); e.rotation_euler = (.28, c * .50, c * .55); q_ = lisse(.55, 1., np.abs(v)).ravel(); co_ = mx(T1(A3(.42, .235, .195), len(X)), T1(A3(.20, .125, .095), len(X)), np.clip(.55 * q_ + .3 * u.ravel(), 0, 1)) * (1 + .15 * bruit(X, 30, 3))[:, None]; o = peau('oreille_s', X, np.array([(i * n2 + j, i * n2 + j + 1, (i + 1) * n2 + j + 1, (i + 1) * n2 + j) for i in range(n1 - 1) for j in range(n2 - 1)]), co_, e, M_RS); o.modifiers.new('e', 'SOLIDIFY').thickness = .010; OR.append(e)
    w, F = sculpte(lambda P: smin(ell(P, (0, 0, 0), (.036, .026, .026)), ell(P, (0, .02, -.022), (.012, .02, .022)), .012) + .010 * np.exp(-((np.abs(P[..., 0]) - .022) ** 2 + (P[..., 2] + .004) ** 2) / .00008) * (P[..., 1] < 0), (-.06, -.05, -.07), (.06, .06, .05), .004); peau('nez_s', w + A3(0, -.785, .392), F, T1(ROS * 1.05, len(w)), TS, M_RS)
    q = np.random.default_rng(5); n = 40; c = np.where(np.arange(n) % 2, 1, -1); p = np.c_[c * (.040 + .022 * q.random(n)), -.70 + .07 * q.random(n), .365 + .05 * q.random(n)]; d = np.c_[c * 1., -.25 + .7 * q.random(n), -.15 + .7 * q.random(n)]; d /= np.linalg.norm(d, axis=1, keepdims=True); L = (.16 + .30 * q.random(n))[:, None, None]; u = np.linspace(0, 1, 7)[None, :, None]; X = p[:, None] + d[:, None] * L * u + np.array([0, .22, -.20]) * L * u ** 2; h = bpy.data.hair_curves.new('moust_s'); h.add_curves([7] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(  .0011 * (1 - .88 * u.ravel()), n).astype(np.float32)); h.materials.append(M_VIB); MO_ = bpy.data.objects.new('moust_s', h); col.objects.link(MO_); MO_.parent = TS
    TU = Tuyaux(r0, M_RS, 40, 14)
    def patte(x, y, z, av, c):   # patte rose à doigts fins
        L = []; di = V3(c * .20, -1, 0); di /= np.linalg.norm(di); lt = V3(-di[1], di[0], 0); lp = .075 if av else .20; b0 = V3(x, y, z); L.append(([tuple(b0 - di * lp * .4 + V3(0, 0, .05 if av else .02)), tuple(b0 + di * lp * .3 + V3(0, 0, .018)), tuple(b0 + di * lp)], ([0, .4, 1], [.026, .024, .020]), (1.15, .7)))
        for j in range(4 if av else 5): w_ = (j - (1.5 if av else 2)) * .32; dd = di * math.cos(w_) + lt * math.sin(w_); b_ = b0 + di * lp * .85 + lt * (j - 2) * .010; L.append(([tuple(b_), tuple(b_ + dd * .04 + V3(0, 0, .010)), tuple(b_ + dd * .078 + V3(0, 0, -.008))], ([0, .5, .85, 1], [.0095, .0085, .0060, .0018]), (1, 1)))
        return L
    ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
def _b_souris(t):
    a = .05 * S_(.42, t, .5) * 1.0; b = .14 * E(t, (.7, 0), (.95, 1), (1.9, 1), (2.2, -.6), (3.4, -.6)); fl = .010 * S_(7.5, t) * (.45 + .55 * S_(.6, t)); piv = V3(0, -.24, .40); R = qz(b) @ qx(a - .06 * E(t, (1.9, 0), (2.2, 1), (3.0, 1), (3.3, 0))); k = lisse(-.12, -.44, SV[:, 1])[:, None]; M = np.array(R.to_matrix()); br = .009 * S_(2.4, t) * np.exp(-((SV[:, 1] - .15) / .25) ** 2); V = SV + SN * br[:, None]; V = V + ((V - piv) @ M.T + piv - V) * k; V[:, 2] += fl * lisse(-.55, -.75, SV[:, 1]); PO.pose(V)
    TS.matrix_local = Matrix.Translation(Vector(piv)) @ R.to_matrix().to_4x4() @ Matrix.Translation(-Vector(piv)) @ Matrix.Translation((0, 0, fl * .7))
    for c, e in zip((-1, 1), OR): e.rotation_euler = (.28 + .10 * S_(.5, t, c), c * (.50 + .10 * E(t, (1.2, 0), (1.3, 1), (1.6, 1), (1.75, 0))), c * (.55 + .12 * S_(.33, t, c)))
    L = [([(0, .50, .16), (.10, .74, .045), (.02 - .25, 1.02 + .02 * S_(.4, t), .035), (-.62, .98, .032), (-.86, .70, .030)], ([0, .1, .5, 1], [.052, .034, .022, .006]), (1, 1))]
    for c in (-1, 1): L += patte(c * .105, -.27, .012, 1, c); L += patte(c * .235, .02, .012, 0, c)
    TU.pose(L, lambda V, u, k_: mx(T1(ROS * .92, len(V)), T1(A3(.26, .17, .135), len(V)), np.where(k_ == 0, .55 + .30 * np.cos(u * 190), .12 * (.5 + .5 * bruit(V, 30, 1)))))
pose(0.); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]   # pattes et queues naissent à la première pose
rendu(pose, ACTEURS, ombre=.6, marge=.55 if PLAN == 'b_file' else .10)   # galerie de face : l'ombre vient vers nous, zone large
