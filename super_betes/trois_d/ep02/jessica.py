# Jessica la mante orchidée (Hymenopus coronatus) et l'abeille : python jessica.py sortie/ plan mode images
from oiseaux import *
from nature import *
from vraipeau import *
import studio
studio.BR = (.20, .31, .17)
PLANS = dict(
 pose=dict(cl='moyen', p=(-1.5, -9.0, 2.75), c=(.10, 0, 2.42), f=86, d=.05, fl=(0, -.3, 2.6), s=3),
 gros=dict(cl='gros', p=(-2.6, -6.2, 3.35), c=(-.50, -.50, 2.98), f=135, d=.045, fl=(-.55, -.6, 3.0), s=4),
 abeille=dict(cl='moyen', p=(.4, -9.0, 2.9), c=(-.45, 0, 2.60), f=84, d=.05, fl=(-.2, -.4, 2.7), s=5),
 frappe=dict(cl='moyen', p=(-1.0, -8.2, 2.9), c=(-.55, 0, 2.72), f=98, d=.05, fl=(-.4, -.4, 2.8), s=6))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; D = np.random.default_rng(31); A3 = lambda *c: np.array(c, float); mx = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]
BLA, ROS, MAG, VER = A3(.84, .70, .71), A3(.80, .32, .43), A3(.62, .12, .27), A3(.17, .24, .05)
M_CIR = matiere_attr('cire', .36, Subsurface_Weight=.45, Subsurface_Radius=(.09, .045, .045), Subsurface_Scale=.6, Coat_Weight=.08, Coat_Roughness=.35); realiste(M_CIR, 9, 48, 130, .16, .30, rug=.44); M_AIL = realiste(matiere_attr('aile_m', .46, Subsurface_Weight=.2, Subsurface_Radius=(.05, .03, .03), Coat_Weight=.06), 8, 60, 75, .20, .40)
def peau(nom, V, F, c, parent=None, mat=None): o = maille_np(nom, np.asarray(V, float), np.array(F) if not isinstance(F, np.ndarray) else F, mat or M_CIR, parent); couleurs(o, c); return repos(o, V)
def rosit(P, k=1., s=0): return mx(np.tile(BLA, (len(P), 1)), np.tile(ROS, (len(P), 1)), np.clip(k * (.62 + .5 * bruit(P, 2.6, s)), 0, 1))
FT = f_tuyau(40, 14); fz = np.array
def seg(nom, r, coul, parent=None, mat=None): V = tuyau([(0, 0, 0), (0, 0, .5), (0, 0, 1)], r, 40, 14); u = np.repeat(np.linspace(0, 1, 40), 14); a = np.tile(np.linspace(0, 1, 14), 40); o = peau(nom, V, fz(FT), coul(u, a), parent, mat); return o
class Mante:
    def __init__(s):
        r = s.r = vide('mante'); r.rotation_mode = 'QUATERNION'
        # abdomen large et aplati, relevé, avec cinq bandes roses ; thorax court ; avant = -Y
        def f_ab(P): y = P[..., 1]; k = 1 + .05 * np.cos(y * 28); return np.maximum(ell(P, (0, .50, .0), (.31, .58, .15)) * k, -y - .02)
        s.Va, F = sculpte(f_ab, (-.5, -.15, -.35), (.5, 1.25, .35), .024); c = rosit(s.Va, .7); b = lisse(.3, .95, np.cos(s.Va[:, 1] * 28)); c = mx(c, np.tile(MAG * 1.1, (len(c), 1)), b * lisse(.05, .25, s.Va[:, 1]) * .55); c = mx(c, np.tile(ROS, (len(c), 1)), lisse(.18, .30, np.abs(s.Va[:, 0])) * .5); s.AB = vide('abdomen', r); s.ab = peau('abdomen', s.Va, F, c, s.AB)
        def f_th(P): return smin(ell(P, (0, -.10, .02), (.095, .20, .080)), smin(ell(P, (0, -.38, .06), (.115, .20, .055)), ell(P, (0, -.55, .07), (.060, .10, .048)), .05), .07)
        V, F = sculpte(f_th, (-.3, -.75, -.2), (.3, .25, .3), .016); c = rosit(V, .55, 2); c = mx(c, np.tile(VER, (len(V), 1)), lisse(.030, .012, np.abs(V[:, 1] + .245)) * lisse(.03, .06, V[:, 2])); peau('thorax', V, F, c, r)
        # ailes : quatre lames repliées à plat sur l'abdomen
        s.W = []
        for c_, z, L in ((1, .148, 1.06), (-1, .162, 1.08)):
            n, m = 26, 13; V = []
            for i in range(n):
                t = i / (n - 1); w = .27 * (math.sin(math.pi * min(1, t * .62 + .16)) ** .8) * (1 - max(0, t - .86) ** 1.5 * 9)
                for j in range(m): u = j / (m - 1) * 2 - 1; x = c_ * (.045 + .02 * t) + w * u; V.append((x, -.06 + L * t, z + .03 - .55 * x * x - .10 * t * t + .004 * math.sin(u * 14)))
            V = fz(V); F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(-1, 1, m), n); c = rosit(V, .35, 5); c = mx(c, np.tile(ROS, (len(V), 1)), lisse(.6, 1, np.abs(u)) * .35 + .25 * lisse(.6, 1, t)); c = mx(c, np.tile(A3(.42, .24, .10), (len(V), 1)), lisse(.80, .90, t) * lisse(.7, .3, np.abs(u - .2)) * .35); s.W.append(peau('aile', V, F, c, s.AB, M_AIL))
        # tête triangulaire : yeux coniques écartés, ocelles, petite corne, longues antennes
        T = s.T = vide('tete_m', r)
        def f_t(P): Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1); d = ell(P, (0, 0, .015), (.125, .070, .085)); d = smin(d, ell(P, (0, -.015, -.115), (.050, .045, .10)), .07); d = smin(d, ell(Q, (.115, -.005, .070), (.065, .060, .075)), .05); return smin(d, ell(P, (0, -.045, .125), (.020, .020, .055)), .035)
        V, F = sculpte(f_t, (-.3, -.2, -.3), (.3, .2, .3), .010); c = rosit(V, .55, 7); c = mx(c, np.tile(MAG, (len(V), 1)), lisse(-.13, -.19, V[:, 2]) * .5); peau('tete', V, F, c, T); n = 0
        ME = matiere_attr('oeil_m', .12, Coat_Weight=.8, Coat_Roughness=.05, Subsurface_Weight=.3, Subsurface_Radius=(.03, .02, .02))
        for c_ in (-1, 1):
            def f_o(P): return smin(ell(P, (0, 0, 0), (.066, .078, .095)), ell(P, (.022, 0, .078), (.030, .034, .055)), .04)
            V, F = sculpte(f_o, (-.15, -.15, -.18), (.15, .15, .22), .0085); a = np.arctan2(V[:, 2], V[:, 0]); st = lisse(.2, .9, np.cos(V[:, 1] * 95)); c = mx(np.tile(A3(.66, .50, .52), (len(V), 1)), np.tile(A3(.40, .22, .27), (len(V), 1)), st * .55); q = np.linalg.norm((V - A3(-.012, -.075, .012)) * A3(1, .6, .75), axis=1); c = mx(c, np.tile(A3(.02, .01, .012), (len(V), 1)), lisse(.022, .013, q)); e = vide('oe', T); e.location = (c_ * .160, -.012, .065); e.rotation_euler = (0, c_ * .42, 0); e.scale = (c_, 1, 1); peau('oeil', V, F, c, e, ME)
            for k_ in (0,): bosse('ocelle', (.012, .010, .012), matiere('oc', (.25, .08, .05), .1), T, (c_ * .026, -.062, .092))
            tube('antenne', [(c_ * .035, -.055, .055), (c_ * .09, -.18, .26), (c_ * .24, -.22, .50), (c_ * .36, -.12, .66)], .0050, matiere('ant', (.62, .40, .38), .5), T)
        bosse('bouche', (.026, .018, .022), matiere('bo', tuple(MAG), .5), T, (0, -.045, -.205)); s.AV, s.PA = [], []
        cr = lambda u, a: rosit(np.c_[u, a, u * 0], .8, 3)
        for c_ in (-1, 1):   # pattes ravisseuses : coxa, fémur large et dentelé, tibia en crochet
            cf = lambda u, a: mx(rosit(np.c_[u * 2, a, u * 0], .6, 9), np.tile(MAG, (len(u), 1)), lisse(.7, 1., np.cos(u * 34)) * lisse(.45, .1, np.abs(a - .5)) * .25)
            ep = [maille('epine', *cone(), matiere('ep', (.55, .16, .20), .4), None) for _ in range(18)]; s.AV.append((seg('coxa', ([0, .5, 1], [.045, .050, .036]), cr, r), seg('femur', ([0, .3, .7, 1], [.040, .074, .058, .030]), cf, r), seg('tibia', ([0, .4, .85, 1], [.032, .040, .022, .006]), cf, r), seg('tarse', ([0, 1], [.010, .006]), cr, r), ep, c_))
            for k_ in (0, 1):   # pattes marcheuses : lobes en forme de pétale sous le fémur
                s.PA.append((seg('fem', ([0, .5, 1], [.028, .026, .022]), cr, r), seg('tib', ([0, .5, 1], [.020, .016, .012]), cr, r), seg('tar', ([0, 1], [.012, .009]), cr, r), s.petale(r), c_, k_))
    def petale(s, parent):
        n, m = 20, 15; V = []
        for i in range(n):
            t = i / (n - 1); h = .30 * math.sin(math.pi * min(1, t * .80 + .10)) ** 1.1 * (1 - .75 * max(0, t - .85) / .15)
            for j in range(m): v = j / (m - 1); V.append((t, -h * v, .055 * math.sin(math.pi * v * .9) * math.sin(math.pi * t) + .012 * math.sin(t * 9 + v * 4)))
        V = fz(V); F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; v = np.tile(np.linspace(0, 1, m), n); t = np.repeat(np.linspace(0, 1, n), m); c = mx(np.tile(BLA, (len(V), 1)), np.tile(ROS, (len(V), 1)), np.clip(.22 + .75 * v + .25 * lisse(.4, 1, np.cos(t * 60)) * (1 - v), 0, 1)); c = mx(c, np.tile(MAG, (len(V), 1)), lisse(.86, 1, v) * .45); o = peau('petale', V, F, c, parent); o.modifiers.new('e', 'SOLIDIFY').thickness = .012; s.Vp = V; return o
    def pose(s, t, q, pos, prises, tete=(0, 0, 0), ab=0, bras=0., bat=0):   # prises : 4 points (monde) des pattes ; bras 0 repliés .. 1 détendus vers l'avant
        r = s.r; r.rotation_quaternion = q; r.location = pos; M = (Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4()); I = M.inverted(); s.AB.rotation_euler = (ab, 0, 0); s.AB.location = (0, .02, .02); s.T.location = (0, -.66, .10); s.T.rotation_euler = tete
        for cx, fe, ti, ta, ep, c in s.AV:
            a = V3(c * .055, -.50, .04); b = a + V3(c * (.12 - .08 * bras), .02 - .40 * bras, -.36 + .36 * bras); d = b + (V3(c * .02, -.30, .33) * (1 - bras) + V3(-c * .02, -.50, .10) * bras); e = d + (V3(-c * .04, .08, -.36) * (1 - bras) + V3(-c * .06, -.33, -.13 + .05 * bat) * bras); g = e + V3(-c * .05, -.10, -.10 - .02 * bras); P_ = [(a, b), (b, d), (d, e), (e, g)]
            for o, (x, y), rr, cu in zip((cx, fe, ti, ta), P_, (([0, .5, 1], [.045, .050, .036]), ([0, .3, .7, 1], [.036, .078, .060, .030]), ([0, .4, .85, 1], [.032, .038, .022, .005]), ([0, 1], [.010, .005])), (.02, .03, .035, 0)): bouge(o, tuyau([x, (x + y) / 2 + V3(0, -cu, .0), y], rr, 40, 14))
            u = d - b; w = e - d; n1 = -np.cross(u, V3(1, 0, 0)); n1 = n1 / np.linalg.norm(n1); n1 = n1 * np.sign(np.dot(n1, w) + 1e-9); n2 = -u / np.linalg.norm(u)
            for j, o in enumerate(ep):
                if j < 10: f = .25 + .07 * j; p = b + u * f + n1 * (.060 - .02 * f) + V3(c * (-1) ** j * .018, 0, 0); v = n1 * 1. + u * .3 / np.linalg.norm(u)
                else: f = .15 + .095 * (j - 10); p = d + w * f + n2 * .022; v = n2 + w * .8 / np.linalg.norm(w)
                o.matrix_basis = M @ (Matrix.Translation(Vector(p)) @ Vector(v).to_track_quat('Z', 'Y').to_matrix().to_4x4()); o.scale = (.007, .007, .040 if j % 2 else .028)
        for (fe, ti, ta, pe, c, k), pr in zip(s.PA, prises):
            h = V3(c * .075, (-.16, .06)[k], -.01); p = np.array(I @ Vector(pr)); g = (h + p) / 2 + V3(c * (.26, .30)[k], (-.10, .24)[k], (.24, .26)[k]); bouge(fe, tuyau([h, (h + g) / 2, g], ([0, .5, 1], [.030, .026, .020]), 40, 14)); bouge(ti, tuyau([g, (g + p) / 2 + V3(c * .03, 0, .02), p], ([0, .5, 1], [.020, .016, .012]), 40, 14)); d_ = p - g; d_ = d_ / np.linalg.norm(d_); fw = V3(c * .4, (-1, 1)[k], 0); bouge(ta, tuyau([p, p + fw * .06 + V3(0, 0, -.01), p + fw * .13 - V3(0, 0, .02)], ([0, 1], [.012, .007]), 40, 14))
            x = g - h; L = np.linalg.norm(x); x /= L; y = V3(0, 0, 1) - x * x[2]; y /= np.linalg.norm(y); z = np.cross(x, y); bouge(pe, h + x * (.10 + .86 * s.Vp[:, :1]) * L + y * s.Vp[:, 1:2] + z * s.Vp[:, 2:] * c)
def cone(n=8): V = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 6.283, n, endpoint=False)] + [(0, .15, 1)]; return np.array(V), [(i, (i + 1) % n, n) for i in range(n)]
# ---------------------------------------------------------------- abeille : corps velu rayé, ailes transparentes
class Abeille:
    def __init__(s, k=.42):
        r = s.r = vide('abeille'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; BO, NO = A3(.62, .34, .09), A3(.045, .028, .018); M_A = matiere_attr('abd', .30, Coat_Weight=.4); V, F = sculpte(lambda P: smin(ell(P, (0, .42, -.05), (.21, .40, .19)), ell(P, (0, .78, -.09), (.09, .16, .08)), .1), (-.4, -.1, -.4), (.4, 1.1, .3), .024); b = lisse(-.1, .4, np.sin(V[:, 1] * 26)); peau('abd', V, F, mx(np.tile(BO, (len(V), 1)), np.tile(NO, (len(V), 1)), b), r, M_A); Piece('poil_abd', V, F, lambda P: mx(np.tile(BO * 1.2, (len(P), 1)), np.tile(NO, (len(P), 1)), lisse(-.1, .4, np.sin(P[:, 1] * 26))), 2600, .06, (0, 1, 0), r, ray=.0040)
        V, F = sculpte(lambda P: ell(P, (0, -.14, .02), (.22, .23, .21)), (-.35, -.5, -.3), (.35, .2, .35), .024); Piece('thorax', V, F, lambda P: np.tile(A3(.60, .40, .17), (len(P), 1)), 9000, .11, (0, .3, .1), r, ray=.0045); V, F = sculpte(lambda P: smin(ell(P, (0, -.46, -.04), (.17, .105, .16)), ell(P, (0, -.50, -.17), (.075, .06, .09)), .05), (-.3, -.7, -.35), (.3, -.25, .25), .018); peau('tete', V, F, np.tile(NO, (len(V), 1)), r, M_A); Piece('poil_t', V, F, lambda P: np.tile(A3(.50, .36, .18), (len(P), 1)), 2600, .06, (0, -.5, .3), r, ray=.004, chauve=lambda P: np.abs(P[:, 0]) > .09)
        MO = matiere('oa', (.020, .014, .012), .15, Coat_Weight=.6); MN = matiere('pa', (.05, .03, .02), .35)
        for c in (-1, 1):
            bosse('oeil', (.055, .085, .125), MO, r, (c * .140, -.475, -.01), (0, c * .15, c * .2)); tube('ant', [(c * .045, -.55, .02), (c * .09, -.66, .10), (c * .13, -.82, .03)], .014, MN, r)
            for j, (y, x, z, yy) in enumerate(((-.24, .30, -.36, -.42), (-.12, .36, -.42, -.05), (.0, .32, -.46, .34))): tube('patte', [(c * .12, y, -.12), (c * x, y + .3 * (yy - y), -.10), (c * x * .92, yy * .8, z * .75), (c * x * .75, yy, z)], .021 if j < 2 else .032, MN, r)
        MW = matiere('aile_a', (.75, .66, .50), .15, Alpha=.20, Specular_IOR_Level=.6); MV = matiere('nerv', (.16, .09, .05), .4); s.W = []
        for c in (-1, 1):
            for L, l, y0 in ((.78, .15, -.10), (.52, .11, .02)):
                e = vide('ea', r); e.location = (c * .12, y0, .17); n = 24; t = np.linspace(0, 1, n); w = l * np.sin(np.pi * np.clip(t * .86 + .06, 0, 1)) ** .7; V = np.stack([np.c_[c * t * L, -w * .7, t * 0], np.c_[c * t * L, w * 1.1, t * 0]], 1).reshape(-1, 3); maille('aile_a', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], MW, e); s.W.append((e, c)); tube('n', [(0, 0, 0), (c * L * .5, -w[12] * .7, 0), (c * L * .97, -w[-2] * .5, 0)], .007, MV, e); tube('n', [(0, 0, 0), (c * L * .45, w[11] * .3, 0), (c * L * .85, w[-4] * .3, 0)], .004, MV, e)
    def pose(s, t, q, pos, vol=1):
        s.r.rotation_quaternion = q; s.r.location = pos
        for i, (e, c) in enumerate(s.W): b = math.sin(2 * math.pi * 11.3 * t) if vol else 0; e.rotation_euler = (.25 * b, -c * (.15 + .75 * b) if vol else -c * .12, -c * (.10 if vol else 1.05))
# ---------------------------------------------------------------- orchidée rose et sous-bois tropical
M_OR = matiere_attr('petale', .5, Subsurface_Weight=.35, Subsurface_Radius=(.08, .04, .04), Subsurface_Scale=.5); M_TG = matiere('tige', (.13, .20, .05), .45); M_FE = [matiere(f'fe{i}', c, .32, Coat_Weight=.2) for i, c in enumerate(((.035, .11, .020), (.06, .17, .030), (.10, .22, .045)))]; [brume(m) for m in M_FE]; MF = feuilles(M_FE, .30); M_EC = mat_nu(m_mele('ecorce', (.055, .045, .030), (.17, .15, .10)), .9); grain(M_EC, 14, .8)
def fleur(p, ax, k, rz=0):
    ax = np.array(ax, float); ax /= np.linalg.norm(ax); q = Vector(ax).to_track_quat('-Y', 'Z') @ Matrix.Rotation(rz, 3, 'Y').to_quaternion()
    for a, L, w, z in ((90, .95, .36, -.02), (210, .92, .34, -.02), (330, .92, .34, -.02), (20, 1.0, .62, .03), (160, 1.0, .62, .03)):
        n, m = 18, 13; V = []; 
        for i in range(n):
            t = i / (n - 1); ww = w * math.sin(math.pi * min(1, t * .80 + .06)) ** .75 * (1 - max(0, t - .8) ** 2 * 9)
            for j in range(m): u = j / (m - 1) * 2 - 1; V.append((L * t, -(z + .22 * t * (1 - t) - .22 * t * t + .10 * (u * u) * ww + .012 * math.sin(7 * t + 5 * u)), ww * u))
        V = fz(V); t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(-1, 1, m), n); c = mx(np.tile(A3(.87, .76, .77), (len(V), 1)), np.tile(A3(.80, .36, .47), (len(V), 1)), np.clip(.25 + .4 * t + .25 * lisse(.5, 1, np.cos(u * 22)) * (1 - t) + .15, 0, 1)); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); W = np.c_[V[:, 0] * ca - V[:, 2] * sa, V[:, 1], V[:, 0] * sa + V[:, 2] * ca] * k; o = peau('petale_f', W @ np.array(q.to_matrix()).T + p, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], c, None, M_OR); o.modifiers.new('e', 'SOLIDIFY').thickness = .012
    V, F = sculpte(lambda P: smin(smin(ell(P, (0, -.14, -.12), (.13, .16, .14)), ell(P, (0, -.24, -.30), (.16, .06, .16)), .06), ell(P, (0, -.12, .06), (.06, .12, .06)), .05), (-.4, -.5, -.6), (.4, .2, .3), .03); c = mx(np.tile(MAG * .9, (len(V), 1)), np.tile(A3(.80, .50, .08), (len(V), 1)), lisse(.09, .03, np.linalg.norm(V - A3(0, -.28, -.05), axis=1))); peau('labelle', V * k @ np.array(q.to_matrix()).T + p, F, c, None, M_OR)
PB = [(-3.2, .5, 1.55), (-1.7, .16, 1.92), (-.6, .02, 2.05), (.5, .0, 2.10), (1.6, .2, 2.30), (3.0, .6, 2.9)]; V = tuyau(PB, ([0, .5, 1], [.13, .095, .07]), 80, 18); C = np.repeat(bezier(PB, 80), 18, 0); d = V - C; maille('branche', C + d * (1 + .14 * bruit(V, 4, 3) + .10 * bruit(V, 11, 2))[:, None], f_tuyau(80, 18), M_EC); Cb = bezier(PB, 400)
TGE = [(1.35, .16, 2.2), (1.55, .1, 3.0), (1.25, .0, 3.75), (.55, -.05, 4.05)]; tube('hampe', TGE, .028, M_TG, None)
for p, ax, k, rz in (((1.62, -.10, 2.95), (-.2, -1, .1), .58, .2), ((1.35, -.12, 3.62), (-.35, -1, .0), .52, -.2), ((.80, -.12, 4.00), (-.3, -1, -.2), .42, .3), ((2.15, .35, 3.45), (.4, -1, .1), .5, .5), ((-1.95, .10, 2.35), (.3, -1, .2), .48, -.3)): fleur(V3(*p), ax, k, rz)
PEND = []
n = 9000; i_ = D.integers(400, size=n); a = np.pi * D.random(n); rb = np.interp(i_ / 400, [0, .5, 1], [.13, .095, .07]); pm = bruit(np.c_[Cb[i_, 0], a, a * 0], 2.2, 4) > .05; p = Cb[i_] + np.c_[np.zeros(n), np.cos(a) * rb, np.sin(a) * rb]; e = p + np.c_[D.normal(size=n) * .02, np.cos(a) * .05, np.sin(a) * .06 + .01]; p, e = p[pm], e[pm]; n = len(p); h = bpy.data.hair_curves.new('mousse'); h.add_curves([2] * n); h.position_data.foreach_set('vector', np.stack([p, e], 1).ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile([.007, .003], n).astype(np.float32)); M_MO = matiere('mousse', (.10, .17, .03), .8); h.materials.append(M_MO); col.objects.link(bpy.data.objects.new('mousse', h))
rq = np.random.default_rng(9); M_VG = m_vegetal('vg', .32); TA = [(.035, .10, .018), (.06, .16, .03), (.11, .22, .05), (.025, .07, .016)]; RA = [rameau(M_VG, rq, TA, 11, 1., (.36, .105), (.10, .10, .04), .30, .95) for _ in range(5)]; FO = [fronde(M_VG, rq, TA, 26, 1., .26) for _ in range(4)]; PA = [fronde(M_VG, rq, TA, 22, 1., .30, .60, True) for _ in range(3)]; M_EL = mat_nu(m_mele('tronc_m', (.045, .055, .025), (.15, .135, .085)), .95); grain(M_EL, 9, .8); brume(M_EL)
for x, y, r_ in ((-3.4, 6.5, .34), (3.0, 8.0, .42), (.6, 12, .5), (-6.5, 11, .55), (6.8, 13, .6), (-2.6, 16, .6), (3.8, 18, .7), (-9, 18, .7)): tronc_([(x, y, -3), (x + .2 * rq.normal(), y, 3), (x + .5 * rq.normal(), y, 10)], r_ * 1.15, r_ * .85, M_EL, 60, 22, .16)
for i in range(13): x = (rq.random() - .5) * 11; y = 4.5 + 9 * rq.random(); tronc_([(x, y, 9), (x + .3 * rq.normal(), y, 5), (x + .8 * rq.normal(), y, 2 + 2 * rq.random()), (x + 1.5 * rq.normal(), y, 7)], .030, .022, M_EL, 40, 7, .05)
for i in range(150): y = 4 + 15 * rq.random() ** 1.2; x = (rq.random() - .5) * (6 + y * .95); buisson(x, y, -1.8 + 7.2 * rq.random(), .8, .8, RA, rq, 15, .75 + .03 * y)
for i in range(46): y = 3.4 + 10 * rq.random(); fougere((rq.random() - .5) * (6 + y), y, -.6 + 2.6 * rq.random(), 1.0 + .7 * rq.random(), FO, rq, 10)
for i in range(16): y = 6 + 9 * rq.random(); fougere((rq.random() - .5) * (6 + y), y, 1 + 3 * rq.random(), 1.9 + rq.random(), PA, rq, 8)
ciel((.12, .19, .08), (.72, .88, .66), .85); lampe((-4.5, -5, 7.5), (0, 0, 2.6), 1.8, 640, (1, .95, .86)); lampe((4, 4.5, 7), (0, 0, 2.8), 1.4, 1500, (1, .95, .72)); lampe((-4, 4, 4), (0, 0, 2.8), 1.8, 520, (.75, .95, .85)); camera(PC, (1.6, 15)); cadre(RA, rq, PC['f'], dict(pose=[(-1.1, -1.05, 5), (1.12, -.98, 4)], gros=[(-1.12, -1.0, 4)], abeille=[(1.1, -1.05, 5)], frappe=[(1.25, -1.25, 5)])[PLAN], .60)
for i in range(16):
    x = -2.7 + 5.4 * D.random()
    if abs(x) > 1.35: pose_r((FO + RA)[D.integers(9)], tuple(Cb[np.argmin(np.abs(Cb[:, 0] - x))] + V3(0, .04, .03)), (D.normal(), .4 + .5 * D.random(), .5), .34 + .25 * D.random(), D)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); J_ = Mante(); A_ = Abeille() if PLAN in ('abeille', 'frappe') else None; ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
qx = lambda a: Matrix.Rotation(a, 3, 'X').to_quaternion(); qy = lambda a: Matrix.Rotation(a, 3, 'Y').to_quaternion(); qzz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion(); br = lambda x, y=0: Cb[np.argmin(np.abs(Cb[:, 0] - x))] + V3(0, y, .085)
PR = [br(-.42, -.05), br(.18, -.06), br(-.34, .06), br(.30, .05)]
def pose(t):   # balancement lent, comme une fleur dans le vent
    bal = math.sin(2 * math.pi * t / 2.6); q = qzz(-1.05 + .03 * bal) @ qy(.05 * bal) @ qx(-.42); pos = V3(-.02 + .05 * bal, 0, 2.42 + .012 * math.sin(2 * math.pi * t / 1.3)); k = E(t, (.5, 0), (.85, 1), (1.8, 1), (2.2, 0)); T = (.55 + .1 * k, .18 * k, .35 * k); f = 0
    if PLAN == 'frappe': f = E(t, (.60, 0), (.72, 1), (1.05, 1), (1.4, .35)); T = (.42, 0, .05)
    if PLAN == 'abeille': T = (.42, .05, -.10 + .10 * math.sin(2 * t))
    J_.pose(t, q, pos, PR, T, ab=.98 + .03 * bal, bras=f, bat=math.sin(20 * t) if f > .9 else 0)
    if A_: p = V3(-1.92 + .10 * math.sin(2.1 * t) + (.15 * min(t, .6) if PLAN == 'frappe' else .12 * t), -.62 + .05 * math.sin(3 * t), 3.06 + .07 * math.sin(4.3 * t)); A_.pose(t, qzz(1.15 + .1 * math.sin(2 * t)) @ qx(-.10), p)
rendu(pose, ACTEURS)
