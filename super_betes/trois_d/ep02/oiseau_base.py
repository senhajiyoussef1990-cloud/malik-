# Gabarit d'oiseau réglable (repère : avant = -Y, 1 unité = longueur du corps / 1,6) ; chaque espèce surcharge les clés
from base1 import *
M_P = matiere_attr('plume', .62, Specular_IOR_Level=.22, Sheen_Weight=.15); LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1))
def pattes_z(c, g, n='z'): return dict(m_patte=realiste(matiere('patte_' + n, c, .5) if 0 else matiere_attr('patte_' + n, .5), 9, 40, 60, .2, .5) if 0 else matiere('patte_' + n, c, .5), m_griffe=matiere('ongle_' + n, g, .4))
def uni(c, bord=None, k0=.6):   # rémige unie, liseré clair possible
    def te(t, u): n = len(t); x = T1(c, n) * (1 + .25 * t)[:, None]; x = mx(x, T1(np.array(c) * .45, n), lisse(.12, .03, np.abs(u)) * .7); return x if bord is None else mx(x, T1(bord, n), np.maximum(lisse(k0, .92, np.abs(u)), lisse(.93, .985, t)))
    return te
BASE = dict(mat=M_P, f=lambda P: smin(smin(ell(P, (0, .02, 0), (.255, .56, .265)), ell(P, (0, -.36, .10), (.195, .32, .215)), .15), ell(P, (0, .46, .035), (.145, .38, .115)), .14), boite=((-.55, -1.0, -.55), (.55, 1.1, .65)), pas=.035, nc=5200, Lc=lambda P: .07 + .12 * lisse(-.62, .2, P[:, 1]), lc=.36, fond=(.06, .05, .04), leve=.04,
 cou=(0, -.58, .26), rt=.19, ft=lambda P: smin(smin(ell(P, (0, .02, 0), (.160, .210, .160)), ell(P, (0, -.15, -.015), (.090, .13, .078)), .08), ell(P, (0, .14, -.12), (.135, .17, .16)), .1), boite_t=((-.35, -.4, -.35), (.35, .5, .35)), nt=4600, Lt=lambda P: .034 + .05 * lisse(-.15, .2, P[:, 1]), fond_t=(.06, .05, .04), leve_t=.06,
 oeil=((.104, -.108, .034), .040), lacet=1.15,
 aile=dict(plie=((.20, -.36, .13), (.285, .04, .02), (.275, -.30, -.03), (.285, -.10, -.05)), ouvert=((.17, -.28, .15), (.52, -.10, .19), (.92, -.36, .19), (1.18, -.15, .17)), ev=(.10, 1.28), pente=.07, np=10, ns=9, Lp=lambda f: .60 + .26 * math.sin(math.pi * min(1, f * .85 + .12)), Ls=lambda f: .50 + .08 * f, Lc=.32),
 hanche=(.095, .10, -.19), tarse=.020, doigts=((-.42, .13), (0, .16), (.42, .13), (math.pi, .13)), gr=.55)
def espece(tc, tt, te_r, te_c, te_q, larg=.062, queue=(.60, .12, 9, .060), **k):   # queue : longueur, étagement, nombre, largeur
    A = dict(BASE['aile'], **k.pop('aile', {})); A.setdefault('rem', [(larg, 'ronde', .10, .02, te_r) for _ in range(19)]); A.setdefault('couv', [(larg * .95, 'ronde', 0, 0, te_c) for _ in range(20)]); L, e, n, l = queue; return dict(BASE, tc=tc, tt=tt, aile=A, queue=dict(p=k.pop('pq', (0, .56, .05)), defs=[(l, 'ronde', 0, 0, te_q) for _ in range(n)], ouv=k.pop('ouv', .10), L=lambda a: L - e * a ** 1.5), **k)
def au_sol(o, t, x, y, cap, incl, zs, h=.60, ecart=.10, pas=None, **k):   # oiseau debout ou marchant sur le sol
    A_ = V3(math.sin(cap), -math.cos(cap), 0); La = V3(-A_[1], A_[0], 0); P = []
    for i, c in enumerate((-1, 1)): a, lv = foulee_(pas + .5 * i) if pas is not None else (0, 0); p = V3(x, y, 0) + La * ecart * c + A_ * (.02 + a); P.append(((p[0], p[1], zs(p[0], p[1]) + .015 + lv), tuple(A_), (0, 0, 1)))
    o.pose(t, qz(cap) @ qx(-incl), (x, y, zs(x, y) + h), perchoir=P, **k)
def foulee_(ph, A=.16, H=.10): ph = ph % 1; return (A - 2 * A * ph / .6, 0.) if ph < .6 else (-A * math.cos(math.pi * (ph - .6) / .4), H * math.sin(math.pi * (ph - .6) / .4))
def paille(P, D, L, ray, teintes, mat, rq, courbe=.25, nom='paille'):   # brins secs : base, direction, longueur
    n = len(P); D = D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-9); u = np.linspace(0, 1, 6)[None, :, None]; J = rq.normal(size=(n, 3)) * .22; X = P[:, None] + (D[:, None] * u + J[:, None] * u * u - V3(0, 0, 1) * courbe * u ** 2) * L[:, None, None]; h = bpy.data.hair_curves.new(nom); h.add_curves([6] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', (ray * (.6 + .8 * rq.random((n, 1))) * np.array([.7, 1, 1, .95, .8, .35])[None]).ravel().astype(np.float32)); te = np.array(teintes); c = te[rq.integers(len(te), size=n)] * (.65 + .7 * rq.random((n, 1))); a = h.attributes.new('teinte', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[c, np.ones(n)].ravel().astype(np.float32)); h.materials.append(mat); o = bpy.data.objects.new(nom, h); col.objects.link(o); return o
def duo_yeux(nom, iris, bord, pup, cercle, paup): return dict(iris=m_iris('iris_' + nom, iris, bord, pup=pup, blanc=(.02, .016, .012)), cercle=matiere('cercle_' + nom, cercle, .55), paup=matiere('paup_' + nom, paup, .6))
