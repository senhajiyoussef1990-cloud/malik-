# Kévin l'axolotl sauvage (Ambystoma mexicanum), canal de Xochimilco : python kevin_nature.py sortie/ plan mode images
# Bête brun-vert : peau mate et tachetée, branchies plumeuses, bouche articulée, patte et queue qui repoussent.
import studio, sys, os
os.environ.setdefault('EXPO', '.60')
TRB = any(x in sys.argv for x in ('k_trouble', 'k_pollue')); studio.BR = (.150, .118, .046) if TRB else (.088, .140, .066)
from base1 import *
from scipy.spatial import cKDTree
# cl finesse, p caméra, c visée, f focale, d ouverture, fl net, h cap (0 : face à la caméra ; 1.57 : vers la droite), s décor
PLANS = dict(
 k_nage=dict(cl='moyen', p=(.6, -10.0, 3.1), c=(0, 0, 1.30), f=70, d=.070, fl=(.2, -.3, 1.45), h=1.18, s=21),
 k_loin=dict(cl='large', p=(-.6, -14.5, 2.2), c=(.1, 0, 1.45), f=56, d=.10, fl=(0, -.3, .4), h=1.45, s=22),
 k_marche=dict(cl='moyen', p=(1.5, -9.2, 1.15), c=(.05, 0, .60), f=78, d=.065, fl=(.4, -.5, .4), h=1.20, s=23),
 k_sourire=dict(cl='gros', p=(.45, -7.0, .72), c=(.0, -1.0, .44), f=132, d=.034, fl=(.03, -1.22, .42), h=0., s=24),
 k_profil=dict(cl='gros', p=(1.9, -6.6, .85), c=(.80, 0, .42), f=122, d=.034, fl=(.95, -.25, .42), h=1.32, s=25),
 k_branchie=dict(cl='gros', p=(.2, -5.6, 1.05), c=(.52, -.10, .52), f=200, d=.030, fl=(.60, -.40, .50), h=1.42, s=26),
 k_oeil=dict(cl='gros', p=(1.5, -5.6, .85), c=(.92, -.62, .44), f=315, d=.020, fl=(.85, -.70, .41), h=.90, s=27),
 k_dessus=dict(cl='moyen', p=(-.3, -4.4, 6.9), c=(0, .05, .25), f=66, d=.060, fl=(0, 0, .35), h=1.05, s=28),
 k_dessous=dict(cl='moyen', p=(.9, -4.3, .42), c=(.0, .1, 2.72), f=44, d=.045, fl=(0, -.2, 2.6), h=1.15, s=29),
 k_moignon=dict(cl='moyen', p=(1.2, -8.6, 1.35), c=(.18, 0, .46), f=92, d=.055, fl=(.3, -.5, .3), h=1.02, s=30),
 k_repousse=dict(cl='gros', p=(.7, -6.4, 1.25), c=(.32, -.48, .27), f=132, d=.030, fl=(.26, -.62, .22), h=1.15, s=31),
 k_queue=dict(cl='gros', p=(-2.1, -7.4, 1.15), c=(-1.16, .35, .42), f=112, d=.038, fl=(-1.35, .35, .36), h=1.35, s=32),
 k_aspire=dict(cl='gros', p=(-1.5, -6.9, .80), c=(-1.02, 0, .38), f=112, d=.038, fl=(-1.2, -.2, .32), h=-1.38, s=33),
 k_famille=dict(cl='large', p=(.2, -11.6, 1.9), c=(.1, .4, .92), f=62, d=.080, fl=(0, -.4, .4), h=.62, s=34),
 k_trouble=dict(cl='large', p=(.2, -11.6, 1.9), c=(.1, .4, .92), f=62, d=.080, fl=(0, -.4, .4), h=.62, s=34),
 k_pollue=dict(cl='large', p=(.6, -10.6, 1.35), c=(0, 0, .85), f=62, d=.075, fl=(-.2, -.3, .4), h=-1.30, s=35))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; LEG = 'LEGER' in os.environ; MACRO = PLAN in ('k_branchie', 'k_oeil', 'k_profil', 'k_sourire', 'k_aspire')
# ---------------------------------------------------------------- matières de la bête
def m_axo(nom, **k):   # sous l'eau la peau brille peu ; paillettes dorées (iridophores) semées dans la peau
    m = matiere_attr(nom, .50, Subsurface_Weight=.14, Subsurface_Radius=(.045, .042, .028), Subsurface_Scale=.22, Specular_IOR_Level=.07, Coat_Weight=.0, **k); realiste(m, 9, 48, 170, .36, .08, rug=.68)
    n = m.node_tree; L = n.links.new; b = n.nodes['Principled BSDF']; r = [x for x in n.nodes if x.type == 'ATTRIBUTE' and x.attribute_name == 'repos'][0]; v = n.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 46; L(r.outputs['Vector'], v.inputs['Vector']); mr = n.nodes.new('ShaderNodeMapRange'); [setattr(mr.inputs[i], 'default_value', x) for i, x in ((1, .10), (2, .20), (3, .55), (4, 0))]; L(v.outputs['Distance'], mr.inputs[0])
    t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 7; L(r.outputs['Vector'], t.inputs['Vector']); m2 = n.nodes.new('ShaderNodeMapRange'); [setattr(m2.inputs[i], 'default_value', x) for i, x in ((1, .48), (2, .62), (3, 0), (4, 1))]; L(t.outputs[0], m2.inputs[0]); mu = n.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(mr.outputs[0], mu.inputs[0]); L(m2.outputs[0], mu.inputs[1])
    mi = n.nodes.new('ShaderNodeMix'); mi.data_type = 'RGBA'; s = b.inputs['Base Color'].links[0].from_socket; L(mu.outputs[0], mi.inputs[0]); L(s, mi.inputs[6]); mi.inputs[7].default_value = (.46, .36, .13, 1); L(mi.outputs[2], b.inputs['Base Color']); return m
M_AX = m_axo('peau_a'); M_NA = matiere_attr('voile_a', .46, Subsurface_Weight=.10, Subsurface_Radius=(.04, .04, .03), Subsurface_Scale=.2, Alpha=.88, Specular_IOR_Level=.25); M_BR = matiere_attr('branchie', .55, Subsurface_Weight=.35, Subsurface_Radius=(.06, .02, .02), Subsurface_Scale=.4, Specular_IOR_Level=.2)
FONC, OLIV, CREM, NEUF = A3(.016, .015, .009), A3(.082, .074, .032), A3(.205, .172, .085), A3(.215, .140, .088); BRA = (A3(.050, .014, .013), A3(.185, .040, .034))
ZB = lambda x: -.018 + .062 * lisse(.11, .27, x) - .010 * lisse(.12, 0, x)   # ligne de la bouche, qui remonte aux coins : le sourire
class Axolotl:
    """tête large et plate, trois paires de branchies en panache, petits yeux sans paupières, nageoire du cou au bout de la queue ; avant = -Y"""
    def __init__(s, g=0):
        r = s.r = vide('axolotl'); r.rotation_mode = 'QUATERNION'
        def tete(P):
            y = P[..., 1]; R = np.interp(y, [-1.30, -.70, -.35, .10, .45, .80, 1.3, 1.75], [.17, .155, .185, .195, .150, .110, .060, .012]); kx = np.interp(y, [-.7, .3, .8, 1.75], [1., 1.05, 1.5, 2.4]); d = (np.hypot(P[..., 0] * kx, P[..., 2] * np.interp(y, [.3, 1.0], [1.05, .80])) - R) * .75; d = np.maximum(d, np.maximum(-.75 - y, y - 1.75))
            d = smin(d, ell(P, (0, -.92, .008), (.315, .285, .138)), .10); d = smin(d, ell(P, (0, -1.10, -.008), (.235, .165, .102)), .09)
            for c in (-1, 1): d = smin(d, ell(P, (c * .205, -.72, .02), (.115, .15, .11)), .08); d = smin(d, ell(P, (c * .186, -1.060, .088), (.052, .057, .040)), .035); d = smin(d, ell(P, (c * .20, -.46, -.03), (.085, .11, .09)), .07); d = smin(d, ell(P, (c * .125, .42, -.03), (.075, .13, .085)), .07)
            return d + .008 * np.exp(-((np.mod(y + .02, .105) - .052) / .013) ** 2) * (y > -.45) * (y < .55) * lisse(.03, .10, np.abs(P[..., 0]))
        def f(P): x, y, z = np.abs(P[..., 0]), P[..., 1], P[..., 2]; return np.maximum(tete(P), .0085 * lisse(-.86, -.96, y) - np.abs(z - ZB(x)) - .02 * lisse(-.90, -.84, y))
        s.V0, F = sculpte(f, (-.45, -1.42, -.30), (.45, 1.80, .32), .0088 if MACRO else .0105); V = s.V0; n = len(V); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; s.N = normales(V, F); de = tete(V); zb = ZB(x); s.V1 = V.copy()
        ta = bruit(V, 6.5, 4 + g) * .6 + bruit(V, 15, 2 + g) * .4; c = mx(T1(OLIV, n), T1(FONC * 1.8, n), .8 * lisse(-.10, .40, ta)); c = mx(c, T1(CREM, n), .45 * lisse(.42, .62, bruit(V, 13, 8 + g)) * lisse(-.05, .05, z)); rs = np.random.default_rng(3 + g); q = rs.integers(n, size=1500); ra = (.007 + .021 * rs.random(1500) ** 2.2) * (1 + .5 * (V[q, 1] > -.3)); dd, ii = cKDTree(V[q]).query(V, k=4); ta2 = np.max(lisse(1.15, .65, dd / ra[ii] + .35 * bruit(V, 70, g)[:, None]), 1); c = mx(c, T1(FONC, n), .80 * ta2 * lisse(-.12, .0, z))   # taches sombres irrégulières
        c = mx(c, T1(CREM * .80, n), .80 * lisse(.0, -.11, z)); bo = np.exp(-((z - zb) / .012) ** 2) * lisse(-.84, -.90, y); c = mx(c, T1(FONC * .5, n), .85 * bo); c = mx(c, T1(A3(.20, .075, .065), n), lisse(-.012, -.030, de) * (y < -.80)); s.go = lisse(.0, -.08, z) * np.exp(-((y + .85) / .22) ** 2); s.ma = (z < zb) * lisse(-.78, -.92, y); s.fer = (z < zb) * .0135 * lisse(-.86, -.96, y) * np.exp(-np.abs(zb - z) / .035); s.C = c; s.B = peau('corps', V, F, c, r, M_AX)
        # voile : dos, dessus et dessous de la queue
        m, h = 220, 10; yy = np.linspace(-.50, 1.93, m); hd = np.interp(yy, [-.5, -.2, .4, .9, 1.4, 1.75, 1.93], [0, .035, .10, .185, .20, .12, .0]); hb = np.interp(yy, [.42, .60, .9, 1.35, 1.75, 1.93], [0, .05, .13, .155, .09, 0]); Rz = np.interp(yy, [-.7, -.35, .10, .45, .80, 1.3, 1.75, 1.93], [.15, .18, .186, .150, .125, .070, .012, 0]) * .93; v = np.linspace(0, 1, h)[:, None]; L = []
        for sg, H_ in ((1, hd), (-1, hb)): zz = sg * (Rz[None] + (H_ * (1 + (yy < 1.0 if PLAN == 'k_queue' else 1) * .035 * np.sin(yy * 41 + g) + .03 * np.sin(yy * 23)))[None] * v); L.append(np.stack([.006 * (yy < 1.0 if PLAN == 'k_queue' else 1) * np.sin(yy * 34)[None] * v, np.tile(yy, (h, 1)) + .05 * v * (H_[None] > .01), zz], -1).reshape(-1, 3))
        fq = np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(h - 1) for j in range(m - 1)]); s.W0 = np.concatenate(L); nw = len(s.W0); cw = mx(T1(OLIV * 1.15, nw), T1(FONC * 1.6, nw), lisse(-.1, .5, bruit(s.W0, 7, 3 + g))); q = rs.integers(nw, size=260); dd = cKDTree(s.W0[q]).query(s.W0)[0]; cw = mx(cw, T1(FONC, nw), .75 * lisse(.034, .014, dd)); vv = np.tile(np.repeat(np.linspace(0, 1, h), m), 2); cw = mx(cw, T1(CREM * .9, nw), .35 * lisse(.70, 1., vv)) * (1 + .10 * np.cos(s.W0[:, 1] * 60))[:, None]; s.CW = cw; s.W = peau('voile', s.W0, np.concatenate([fq, fq + m * h]), cw, r, M_NA); s.W.modifiers.new('e', 'SOLIDIFY').thickness = .006
        # branchies : tige charnue et franges très fines, plus longues vers l'arrière
        s.G = []; rq = np.random.default_rng(5 + g); nf, np_, mp = (900, 9, 5) if MACRO else (560, 6, 4); ft, ff = np.array(f_tuyau(16, 9)), np.array(f_tuyau(np_, mp))
        for c in (-1, 1):
            for i, (ya, za, lg, inc) in enumerate(((-.80, .060, .40, .95), (-.70, .050, .50, .55), (-.60, .025, .47, .15))):
                e = vide('branchie', r); e.location = (c * (.235 - .02 * i), ya, za); dr = V3(c * .80, .62, inc); dr /= np.linalg.norm(dr); P = [(0, 0, 0), tuple(dr * lg * .5 + V3(0, 0, .035)), tuple(dr * lg + V3(0, .10, -.02))]; w = tuyau(P, ([0, .25, .6, 1], [.036, .027, .017, .006]), 16, 9); V = [w]; F = [ft]; C = [mx(mx(T1(OLIV * .8, len(w)), T1(FONC * 1.6, len(w)), lisse(-.2, .5, bruit(w, 24, i))), T1(A3(.13, .035, .028), len(w)), .8 * lisse(.25, .9, np.repeat(np.linspace(0, 1, 16), 9)))]; K = [np.zeros(len(w))]; k = len(w); ax = bezier(P, 60); ar = V3(0, 1, .1) - dr * dr[1]; ar /= np.linalg.norm(ar); up = np.cross(dr, ar); up /= np.linalg.norm(up)
                for q in range(nf):
                    u = .08 + .90 * rq.random(); b = ax[int(u * 59)]; sg = 1 if q % 2 else -1; an = sg * (.35 + 1.15 * rq.random()); d = ar * math.cos(an) + up * math.sin(an) + dr * (.30 + .45 * rq.random()) + rq.normal(size=3) * .13; d /= np.linalg.norm(d); l = (.150 - .085 * abs(u - .40) / .6) * (.65 + .55 * rq.random()); co_ = rq.normal(size=3) * .12
                    w = tuyau([tuple(b), tuple(b + d * l * .5 + co_ * l * .3), tuple(b + d * l + co_ * l + V3(0, .015, -.022))], ([0, .5, 1], [.0040, .0034, .0014]), np_, mp); V.append(w); F.append(ff + k); k += len(w); te = np.repeat(np.linspace(0, 1, np_), mp); K.append(te); C.append((BRA[0] * (1 - .55 * te[:, None]) + BRA[1] * .55 * te[:, None] + (BRA[1] - BRA[0]) * .45 * u) * (.65 + .7 * rq.random()))
                V = np.concatenate(V); o = peau('branchie', V, np.concatenate(F), np.concatenate(C), e, M_BR); s.G.append((e, c, i, o, V, np.concatenate(K), dr, ar))
        MNZ = matiere('narine', (.004, .003, .002), .9, Specular_IOR_Level=.05); MO = matiere('oeil_n', (.003, .003, .004), .06, Coat_Weight=1.); MI = matiere_attr('iris_a', .30, Metallic=.25)
        for c in (-1, 1):   # œil rond sans paupière : cristallin noir, fin anneau doré
            e = vide('oeil', r); e.location = (c * .2115, -1.072, .103); e.rotation_euler = (0, c * -.52, c * -.42); o = bosse('truffe', (.024, .034, .034), MI, e, (0, 0, 0)); W = np.array([v.co for v in o.data.vertices]); a = np.arctan2(W[:, 2], W[:, 1]); ro = np.hypot(W[:, 1], W[:, 2]) / .034; ci = mx(T1(A3(.36, .25, .055), len(W)), T1(A3(.09, .055, .018), len(W)), lisse(.2, .8, .5 + .5 * np.sin(a * 19 + 2 * np.sin(a * 5)))); ci = mx(ci, T1(A3(.020, .016, .010), len(W)), lisse(.80, .95, ro)); couleurs(o, ci); bosse('truffe', (.0165, .0225, .0225), MO, e, (c * .0145, 0, 0)); bosse('narine', (.009, .005, .006), MNZ, r, (c * .092, -1.250, .022))
        s.T = Tuyaux(r, M_AX, 34, 16)
    def pose(s, t, q=qz(0), pos=(0, 0, 0), f=.25, A=.05, nage=0., pas=None, gorge=0., bouffee=0., bouche=0., patte=1., queue=1., appui=None, freq=1., courbe=0., yp=0., onde=0):
        # pas : phase de marche ; bouffee : battement des branchies ; bouche : ouverture ; patte, queue : repousse 0..1 ; appui(x, y) : hauteur du sol ; courbe : corps cintré
        s.r.rotation_quaternion = q; s.r.location = pos
        def vague(y):   # onde = 1 : ample au milieu, douce au bout ; la queue reste toujours lisible de profil
            if onde: return A * np.clip((y + .75) / 2.1, 0, 1) ** 1.3 * (1 - .12 * np.clip((y - 1.2) / .75, 0, 1) ** 2) * np.sin(2 * np.pi * f * t - 2.9 * y + .40 * np.clip(y - .3, 0, None) ** 2)
            return A * np.clip((y + .75) / 2.5, 0, 1) ** 1.6 * np.sin(2 * np.pi * f * t - 3.3 * y)
        def dx(y): y = np.asarray(y, float); return vague(y) + courbe * ((y + .1) / 1.6) ** 2 * np.sign(y + .1) + (0 if pas is None else .045 * np.sin(2 * np.pi * pas - 2.6 * y) * np.clip(np.abs(y + .15) / .6, .25, 1.6)) + .03 * nage * np.sin(2 * np.pi * f * t + 1.2) * np.clip(-y, 0, 1.2)
        YC = 1.02; kq = .20 + .80 * queue
        def tq(V):   # queue raccourcie : tout ce qui dépasse YC est tassé vers le moignon
            if queue >= 1: return V
            Y0 = V[:, 1].copy(); u = np.clip((V[:, 1] - YC) / .9, 0, 1.05); V[:, 1] = np.where(V[:, 1] > YC, YC + (V[:, 1] - YC) * kq, V[:, 1]); a = np.clip((Y0 - (YC - .20)) / 1.12, 0, 1); V[:, 2] *= 1 - (1 - queue) ** .7 * (1 - np.sqrt(np.clip(1 - np.clip(a * 1.02, 0, 1) ** 2.2, 0, 1))); return V
        V = s.V0 + s.N * (.028 * gorge * s.go)[:, None]
        V[:, 2] += (1 - min(1, max(0, bouche))) * s.fer   # au repos, les lèvres se touchent
        if bouche > 0: an = -.19 * bouche * s.ma; y_, z_ = V[:, 1] + .86, V[:, 2] - .02; ca, sa = np.cos(an), np.sin(an); V[:, 1] = np.where(s.ma > 0, -.86 + y_ * ca + z_ * sa, V[:, 1]); V[:, 2] = np.where(s.ma > 0, .02 + z_ * ca - y_ * sa, V[:, 2])
        V = tq(V); V[:, 0] += dx(V[:, 1]); maj(s.B, V); W = tq(s.W0.copy()); W[:, 0] += dx(W[:, 1] + .02) + .02 * np.sin(5 * W[:, 1] - 3 * t) * np.abs(W[:, 2]) / .3; maj(s.W, W)
        if queue < 1 or getattr(s, 'q_', 1) < 1:   # chair neuve, plus pâle, qui se pigmente
            j = 1 - lisse(.55, 1., queue); couleurs(s.B, mx(s.C, T1(NEUF, len(s.C)), .72 * j * lisse(YC - .30, YC + .08, s.V0[:, 1] + .07 * bruit(s.V0, 14, 2)))); couleurs(s.W, mx(s.CW, T1(NEUF * .72, len(s.CW)), .80 * j * lisse(YC - .34, YC + .08, s.W0[:, 1] + .07 * bruit(s.W0, 14, 2)))); s.q_ = queue
        for e, c, i, o, V0, K, dr, ar in s.G:
            g = .07 * math.sin(1.3 * freq * t + i + c) + .60 * bouffee; e.rotation_euler = (g * .35, .06 * math.sin(1.7 * freq * t + 2 * i) * c, c * (.30 * nage + g)); l = V0 @ dr; e.location[0] = c * (.235 - .02 * i) + float(dx(e.location[1])); w = K ** 1.5 * (.016 * np.sin(2.1 * freq * t - 9 * l + i) + .010 * np.sin(3.4 * freq * t + 14 * l + 31 * V0[:, 2]) - .045 * bouffee); maj(o, V0 + w[:, None] * ar + (K ** 1.5 * .008 * np.sin(2.6 * freq * t + 11 * l + c))[:, None] * V3(0, 0, 1))
        M = np.array(q.to_matrix()); P_ = A3(*pos); L = []; s.K = []; so = -.275
        for k, (c, y, av) in enumerate(((-1, -.48, 1), (1, -.48, 1), (-1, .42, 0), (1, .42, 0))):
            h = V3(c * .11 + float(dx(y)), y, -.055); g = 1. if k else patte; lev = 0.; av_ = (.03, -.05, .04, -.02)[k]
            if pas is not None: u = (pas + (0, .5, .5, 0)[k] + (0 if av else -.08)) % 1; DU = .70; av_ = STR * (.5 - u / DU) if u < DU else STR * (-.5 + lisse(0, 1, (u - DU) / (1 - DU))); lev = .085 * math.sin(math.pi * max(0, u - DU) / (1 - DU)) ** 1.2
            m0 = V3(c * (.43 if av else .40), y - (.10 if av else -.06) - av_, so + .02)
            if appui is not None: w = M @ m0 + P_; w[2] = float(appui(w[0], w[1])) + .030; m0 = M.T @ (w - P_)
            m0[2] += lev; m1 = V3(c * .25, y + .33, -.13 + .02 * math.sin(3 * t + k)); m = m0 * (1 - nage) + m1 * nage; cd = (h + m) / 2 + V3(c * (.08 + .05 * (1 - nage)), (.09 if av else -.11) * (1 - nage), .060)
            if g < 1: m = m + V3(c * .07 * (1 - lisse(.4, 1, g)), -.03, .075 * (1 - lisse(.3, 1, g)) + .012 * math.sin(2.2 * t)); cd = cd + V3(c * .03, .0, .02 * (1 - g))
            Bz = bezier([h, tuple(cd), tuple(m)], 60); u = np.linspace(0, 1, 24); r0 = np.interp(u, [0, .14, .34, .52, .72, .90, 1], [.052, .064, .055, .043, .046, .034, .036]); al = .62 + .38 * lisse(0, .72, g)   # longueur du membre : moignon arrondi, bourgeon, puis membre entier
            if g < 1: Bz = np.array([Bz[int(v)] for v in np.linspace(0, 59 * al, 12)]); fin_ = .10 / max(al, .3) * .55; r0 = np.interp(u * al, np.linspace(0, 1, 24), r0) * (1 - (.25 - .30 * math.sin(math.pi * min(1, g / .5)) * .4) * lisse(.55, 1, u) * (1 - g)); r0 = r0 * np.sqrt(np.clip(1 - np.clip((u - (1 - fin_)) / fin_, 0, 1) ** 2, .004, 1)); m = Bz[-1] - (Bz[-1] - Bz[-3]) / (np.linalg.norm(Bz[-1] - Bz[-3]) + 1e-9) * .034 * (1 - lisse(.62, .95, g))   # les doigts naissent à l'intérieur du bourgeon
            L.append(([tuple(p) for p in (Bz if g < 1 else Bz[::6])] + ([tuple(m)] if g >= 1 else []), (u, r0), (1, .92))); s.K.append((k, 0, g))
            d0 = V3(c * .62, -1, 0) if nage < .5 else V3(c * .15, 1, -.1); d0 /= np.linalg.norm(d0); l0 = V3(-d0[1], d0[0], 0); nb = 4 if av else 5; te = -.012 - (0 if appui is None else .008) - lev * .35
            for i in range(5):
                j = min(i, nb - 1); w = (j / (nb - 1) - .5) * 1.75; d = d0 * math.cos(w) + l0 * math.sin(w); po = 1. if g >= 1 else lisse(.60 + .07 * abs(j - 1), .86 + .05 * abs(j - 1), g); lg = (.165 if av else .175) * (1 - .30 * abs(w)) * (.02 + .98 * po); e = m + d * lg; e[2] += te * (nage < .5) * po; b = m - d0 * .012; pe = (.30 + .70 * po) * (1 if g >= 1 else .02 + .98 * lisse(.58, .72, g))
                L.append(([tuple(b), tuple(b + d * lg * .55 + V3(0, 0, .014 * po)), tuple(e)], ([0, .25, .6, .92, 1], [.025 * pe, .0185 * pe, .0125 * pe, .0095 * pe, .004 * min(1, pe)]), (1.1, .75))); s.K.append((k, 1, g))
            pl = m + d0 * (.030 * (1 if g >= 1 else .1 + .9 * lisse(.55, .88, g))); L.append(([tuple(m - d0 * .035), tuple(m), tuple(pl + V3(0, 0, .002))], ([0, .3, .7, 1], [z_ * (1 if g >= 1 else .35 + .65 * lisse(.55, .88, g)) * (1 if g >= 1 else .02 + .98 * lisse(.45, .58, g)) for z_ in (.012, .036, .034, .010)]), (1.25, .62))); s.K.append((k, 1, g))   # paume
        def coul(V, u, kk):
            cc = mx(T1(OLIV, len(V)), T1(FONC * 1.7, len(V)), lisse(-.1, .4, bruit(s.Vm, 9, 3))); cc = mx(cc, T1(FONC, len(V)), .8 * lisse(.38, .60, bruit(s.Vm, 37, 1))); cc = mx(cc, T1(CREM * .8, len(V)), .4 * lisse(.35, .65, bruit(s.Vm, 19, 5))); D_ = np.array([k_[1] for k_ in s.K])[kk]; cc = mx(cc, T1(CREM * .85, len(V)), D_ * .45 * lisse(.2, 1, u)); G_ = np.array([k_[2] for k_ in s.K])[kk]; return mx(cc, T1(NEUF, len(V)), .80 * (1 - lisse(.70, 1., G_)) * np.where(D_ > 0, 1, lisse(.42, .80, u * (.62 + .38 * lisse(0, .72, G_)) + .30 * (G_ < .02) * (u > .8))))
        if s.T.o is None: s.Vm = np.concatenate([tuyau(P, r, s.T.n, s.T.m, e) for P, r, e in L])
        s.T.pose(L, coul)
        if patte < 1 or getattr(s, 'p_', 1) < 1: couleurs(s.T.o, coul(s.Vm, s.T.u, s.T.k)); s.p_ = patte
STR = .34
# ---------------------------------------------------------------- fond du canal
g_ = PC['s']; rq = np.random.default_rng(g_); BAS = PLAN == 'k_dessus'
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); r_ = np.hypot(x * .8, y); return (.10 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .8, 3 + g_).reshape(np.shape(x)) + .05 * bruit(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), 2.3, g_).reshape(np.shape(x))) * lisse(1.3, 3.2, r_) + .008 * np.sin(3 * x + 2 * y) + .006 * np.sin(7 * x - 5 * y) + .05 * np.clip(y - 3, 0, 9)
V1, V2 = ((.058, .042, .020), (.105, .080, .040)); M_VA = matiere_attr('vase', .95, Specular_IOR_Level=.15); realiste(M_VA, 2.6, 26, 60, .42, .55, rug=.92); brume(M_VA); sol(relief, 26, 240 if not LEG else 90, lambda V: mx(T1(V1, len(V)), T1(V2, len(V)), .5 + .5 * bruit(V, 4, 1)), M_VA, 4.)
M_VG = m_vegetal('vg', .5, .42); TA = [(.055, .130, .022), (.10, .18, .035), (.15, .20, .05)] if not TRB else [(.085, .080, .022), (.12, .095, .030), (.06, .055, .018)]; CE = [ceratophylle(M_VG, rq, TA) for _ in range(5)]; BA = [(.13, .085, .040), (.19, .13, .065), (.085, .060, .032)]; M_FM = m_vegetal('fm', .8, .12); FM = [feuille_morte(rq, BA[i % 3], M_FM) for i in range(9)]
MO_ = .55 if PLAN in ('k_famille', 'k_trouble') else 1.
def plante(x, y, h, inc=1.): inst(CE[rq.integers(5)], (x, y, float(relief(x, y)) - .05), (1.05 + .35 * rq.random(), .3 * inc * rq.normal(), 6.28 * rq.random()), h)
for i in range(330 if not LEG else 60):   # cératophylle : tiges plumeuses qui montent
    y = (1.9 if not BAS else 2.6) + 10 * rq.random(); x = (rq.random() - .5) * (6.5 + y * 1.5); plante(x, y, 1.4 + 2.4 * rq.random())
for i in range(26): x = (-1) ** i * (2.2 + 2.3 * rq.random()); y = -.2 + 3 * rq.random(); plante(x, y, .7 + .7 * rq.random())
if BAS: [plante((-1) ** i * (1.9 + 1.4 * rq.random()), -1.6 + 3.6 * rq.random(), .6 + .5 * rq.random()) for i in range(26)]
tm = lambda x, y, r0: abs(x) < 2.0 and abs(y) < r0   # couloir où l'animal se déplace : seulement des feuilles à plat
for i in range(360):
    x, y = rq.normal() * 3, -3.5 + 9 * rq.random(); c_ = tm(x, y, .75); k = .14 + .22 * rq.random(); z, r_ = float(relief(x, y)), rq.random(4)
    if c_ and (i % 3 or PC['cl'] == 'gros'): continue
    inst(FM[rq.integers(9)], (x, y, z + (.004 if c_ else .012 + .03 * r_[0])), (.05 * (r_[1] - .5) if c_ else .3 * (r_[1] - .5), .3 * (r_[2] - .5) * (not c_), 6.28 * r_[3]), (k * .8, k * .8, k * .25) if c_ else k)
for i in range(1500 if not LEG else 200): x, y = (rq.random() - .5) * 8, -3 + 7 * rq.random(); inst(FM[rq.integers(9)], (x, y, float(relief(x, y)) + .004), (.3 * rq.normal(), .3 * rq.normal(), 6.28 * rq.random()), .018 + .045 * rq.random() ** 2)   # débris de feuilles
M_GR = matiere_attr('gravier', .85); realiste(M_GR, 6, 40, 90, .4, .4, rug=.85)
for i in range(120): x, y = rq.normal() * 2.4, -2.4 + 6 * rq.random(); k = .015 + .045 * rq.random() ** 3; o = bosse('gravier', (k * 1.3, k, k * .7), M_GR, None, (x, y, float(relief(x, y)) + k * .2), (0, 0, 6 * rq.random()), extra=lambda W: W * (1 + .25 * bruit(W, 2.2, i))[:, None]); couleurs(o, T1(A3(.10, .085, .06) * (.6 + .8 * rq.random()), len(o.data.vertices)))
M_RA = mat_nu(m_mele('racine', (.050, .030, .017), (.150, .090, .050)), .95); grain(M_RA, 26, .9); brume(M_RA)
for i in range(70 if PLAN != 'k_dessous' else 0):   # rideau de racines de saule (ahuejote) au bord du canal
    x = -6.5 + 13 * rq.random(); y = 5.5 + 3.5 * rq.random(); tronc_([(x, y, 6), (x + .25 * rq.normal(), y, 3.4), (x + .5 * rq.normal(), y - .3, 1.2 + rq.random()), (x + .8 * rq.normal(), y - .4, .1 + .8 * rq.random())], .035 + .04 * rq.random() ** 2, .008, M_RA, 26, 6, .15)
xs = (-1) ** g_
if PLAN != 'k_dessous': tronc_([(xs * 1.7, 1.75, .04), (xs * 2.9, 1.7, .22), (xs * 5.0, 1.3, .60)], .10, .16, M_RA, 60, 18, .22)
n = 12000; x = (rq.random(n) - .5) * 12; y = -3 + 9 * rq.random(n); g = (bruit(np.c_[x, y, x * 0], .9, 6 + g_) > .12) & (np.hypot(x * .55, y) > .95); x, y = x[g], y[g]; herbes(x, y, relief(x, y), .04 + .08 * rq.random(len(x)), TA, M_VG, rq, .004, 1., 'algue')
if TRB:   # canal pollué : bouteille et gobelet de plastique à demi enfouis, sac qui pend dans l'eau
    M_PL = matiere('plastique', (.30, .33, .27), .30, Alpha=.60, Specular_IOR_Level=.5); M_PM = matiere('pvc', (.36, .34, .28), .55); M_BO = matiere('bouchon', (.10, .16, .28), .45); [brume(m) for m in (M_PL, M_PM, M_BO)]
    def tour(P, r_, mat, loc, rot, cab=0.): V = tuyau(P, r_, 70, 40); V = V * (1 + cab * bruit(V, 7, 2))[:, None]; o = maille('dechet', V, f_tuyau(70, 40), mat); o.location = loc; o.rotation_euler = rot; o.modifiers.new('e', 'SOLIDIFY').thickness = .008; return o
    bx, by = (2.35, -1.0) if PLAN == 'k_pollue' else (-2.35, -.55); u = np.linspace(0, 1, 40); rb = np.interp(u, [0, .03, .62, .78, .86, 1], [.13, .17, .17, .10, .055, .055]) + .006 * np.sin(u * 95) * (u < .62) * (u > .1); tour([(0, 0, 0), (0, .55, .01), (0, 1.05, 0)], (u, rb), M_PL, (bx, by, .07), (.10, .35, .9 if bx > 0 else -.8), .06); a_ = .9 if bx > 0 else -.8; tour([(0, 0, 0), (0, .04, 0), (0, .09, 0)], ([0, 1], [.062, .062]), M_BO, (bx - math.sin(a_) * 1.03, by + math.cos(a_) * 1.03, .07 + .10), (.10, .35, a_))
    tour([(0, 0, 0), (0, .15, 0), (0, .34, 0)], ([0, 1], [.10, .14]), M_PM, (-bx * (1.12 if bx > 0 else .75), 1.0, .10), (.25, 0, 2.2), .05)
    n, m = 60, 60; U_, W_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m), indexing='ij'); V = np.stack([U_ * (.42 - .20 * W_) + .05 * np.sin(9 * W_ + 3 * U_), .16 * np.cos(U_ * 1.57) * (1 - .4 * W_) + .05 * np.sin(7 * U_ + 5 * W_), W_ * 1.05 + .05 * np.sin(6 * U_)], -1).reshape(-1, 3) + 0.; V += .035 * np.stack([bruit(V, 9, 1), bruit(V, 9, 4), bruit(V, 7, 7)], 1); M_SA = matiere('sac', (.33, .34, .30), .45, Alpha=.82); brume(M_SA); o = maille_np('sac', V, np.array([(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]), M_SA); o.location = (1.25, 1.35, 1.35) if PLAN == 'k_pollue' else (2.6, 2.6, 1.0); o.rotation_euler = (.2, .35, .5)
SURF = PLAN == 'k_dessous'
if SURF or PLAN == 'k_loin':   # la surface vue d'en bas : clarté mouvante, plantes flottantes en contre-jour
    m = bpy.data.materials.new('surface'); m.use_nodes = True; N_ = m.node_tree; e = N_.nodes.new('ShaderNodeEmission'); tc = N_.nodes.new('ShaderNodeTexCoord'); no = N_.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.1; no.inputs['Detail'].default_value = 3; no.inputs['Distortion'].default_value = .5; cr = N_.nodes.new('ShaderNodeValToRGB'); E_ = cr.color_ramp.elements; E_[0].position, E_[0].color = .38, (.085, .15, .05, 1); E_[1].position, E_[1].color = .72, (.60, .76, .34, 1); L = N_.links.new; L(tc.outputs['Object'], no.inputs[0]); L(no.outputs[0], cr.inputs[0]); L(cr.outputs[0], e.inputs[0]); e.inputs[1].default_value = 1.15; L(e.outputs[0], N_.nodes['Material Output'].inputs[0])
    cd = N_.nodes.new('ShaderNodeCameraData'); mr = N_.nodes.new('ShaderNodeMapRange'); [setattr(mr.inputs[i], 'default_value', v) for i, v in ((1, 5.), (2, 17.), (3, 0), (4, .97))]; L(cd.outputs['View Distance'], mr.inputs[0]); e2 = N_.nodes.new('ShaderNodeEmission'); e2.inputs[0].default_value = (*studio.BR, 1); mi = N_.nodes.new('ShaderNodeMixShader'); L(mr.outputs[0], mi.inputs[0]); L(e.outputs[0], mi.inputs[1]); L(e2.outputs[0], mi.inputs[2]); L(mi.outputs[0], N_.nodes['Material Output'].inputs[0])
    if SURF:
        o = maille('surface', np.array([(-40, -30, 5.6), (40, -30, 5.6), (40, 50, 5.6), (-40, 50, 5.6)], float), [(0, 1, 2, 3)], m); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
        M_LE = m_vegetal('flottante', .5, .5); LE = [limbe(.42, .17, .1, .2, 8) for _ in range(1)]
        for i in range(30):
            a, r_ = 6.28 * rq.random(), 1.9 + 4.5 * rq.random(); x, y = r_ * math.cos(a), .8 + r_ * math.sin(a); k = .7 + .8 * rq.random()
            for j in range(8): v, f_ = LE[0]; me = maille_c('fl', v, f_, T1(A3(.05, .13, .025), len(v)), M_LE) if i + j == 0 else bpy.data.meshes['fl']; inst(me, (x, y, 5.5), (-.15 - .2 * rq.random(), 0, j * .785 + rq.random() * .3), k)
            for j in range(7): dx_, dy_ = .10 * rq.normal(), .10 * rq.normal(); tronc_([(x + dx_ * .3, y + dy_ * .3, 5.5), (x + dx_, y + dy_, 5.2), (x + 1.6 * dx_, y + 1.4 * dy_, 4.9 - .3 * rq.random())], .010, .003, M_RA, 8, 4)
neige(330 if not TRB else 900, (9, 9, 4), (-5, -6, .15), *((.003, .009) if not MACRO and PLAN not in ('k_repousse', 'k_queue') else (.0015, .0045)) if not TRB else (.003, .011), (.30, .34, .18) if not TRB else (.26, .21, .10), rq)
def tache(p, W, taille=2., coul=(1, 1, .84), c=(0, 0, .4)): lampe(p, c, taille, W, coul)
if TRB: ciel((.050, .040, .016), (.40, .33, .15), .80); soleil_eau(.55, (1, .86, .52), (.40, -.35, 0), 1.3, .8, 1.5); tache((-4, -6, 5), 170, 3.2, (1, .92, .70)); tache((3.5, 4, 4.5), 260, 2.2, (1, .85, .5))
elif SURF: ciel((.040, .060, .022), (.50, .62, .28), 1.05); soleil_eau(1.6, (1, .98, .70), (.40, -.35, 0), 1.3); tache((-2.5, -4.5, .5), 150, 2.4, (.86, 1, .74), (0, 0, 2.6)); tache((2.0, 3.5, 5.5), 330, 2.2, (.95, 1, .70), (0, 0, 2.6))
else: ciel((.040, .060, .022), (.44, .56, .26), .98); soleil_eau(1.35, (1, .97, .70), (.40, -.35, 0), 1.3, .60, 1.55); tache((-4, -6, 5), 215, 2.8, (1, 1, .86)); tache((2.6, 6.5, 6.5), 1050, 2.6, (.88, 1, .62))
if not SURF: tache((1.5 * PC['p'][0], -6.5, .7), 46 if not TRB else 30, 2.2, (.86, 1, .74) if not TRB else (1, .86, .6))   # la vase claire renvoie un peu de jour sous le ventre
camera(PC, (1.0, 11.5) if not TRB else ((.2, 6.0) if PLAN == 'k_pollue' else (.4, 7.5)))
cadre(CE, rq, PC['f'], dict(k_nage=[(-1.12, -1.05, 5)], k_loin=[(-1.18, -1.12, 5)], k_marche=[(1.15, -1.0, 4)], k_sourire=[(-1.15, -.95, 4)], k_profil=[(-1.15, .95, 3)], k_moignon=[(-1.14, -.98, 4)], k_queue=[(1.15, .95, 3)], k_aspire=[(1.16, .9, 3)], k_famille=[(1.10, -1.0, 5), (-1.12, .95, 3)], k_trouble=[(1.10, -1.0, 5), (-1.12, .95, 3)], k_pollue=[(-1.12, -1.0, 4)], k_dessous=[(-1.10, -.95, 5), (1.12, -.9, 4)]).get(PLAN, []), .75)
# ---------------------------------------------------------------- jeu
AVANT = set(o.name for o in bpy.data.objects); A_ = Axolotl(); AUT = [Axolotl(11), Axolotl(23)] if PLAN == 'k_famille' else []
if PLAN == 'k_aspire': VER = Tuyaux(None, matiere_attr('ver', .4, Subsurface_Weight=.5, Subsurface_Radius=(.05, .01, .01), Subsurface_Scale=.3), 40, 8)
H0 = PC['h']; HB = .305; sol_ = lambda x, y: relief(x, y)
def respire(t, *q): return dict(gorge=sum(E(t, (a, 0), (a + .25, 1), (a + .55, 0)) for a in q), bouffee=sum(E(t, (a + .10, 0), (a + .22, 1), (a + .62, 0)) for a in q))
def avance(t, x0, T=1.55, h=None, **k):   # marche : le pied posé ne glisse pas, la vitesse découle du pas
    v = STR / (.70 * T); h = H0 if h is None else h; d = x0 + v * t; p = (math.sin(h) * d, -math.cos(h) * d); A_.pose(t, qz(h + .035 * math.sin(2 * math.pi * t / T + .6)), (*p, HB + .008 * math.sin(4 * math.pi * t / T)), f=1 / T, A=.10, pas=t / T, appui=sol_, **k)
def _k_nage(t): d = -1.55 + .86 * t; A_.pose(t, qz(H0 + .05 * math.sin(2 * math.pi * 1.25 * t + 2.2)) @ qx(.05 + .03 * math.sin(1.1 * t)), (d * math.sin(H0), -d * math.cos(H0), 1.42 + .10 * math.sin(.9 * t)), f=1.25, A=.26, nage=1., onde=1)
def _k_loin(t): avance(t, -.75, **respire(t, 2.0))
def _k_marche(t): avance(t, -.40, **respire(t, 1.4))
def _k_sourire(t): b = respire(t, 1.1, 3.1); A_.pose(t, qz(H0 - .02 + .10 * E(t, (1.9, 0), (2.5, 1), (3.7, 1), (4.3, .1))), (0, 0, HB + .010 * math.sin(1.4 * t)), f=.18, A=.05, appui=sol_, **b)
def _k_profil(t): A_.pose(t, qz(H0) @ qx(.05 * E(t, (1.6, 0), (2.2, 1), (3.0, .3))), (-.12, 0, HB + .008 * math.sin(1.5 * t)), f=.18, A=.06, appui=sol_, **respire(t, .7, 2.5))
def _k_branchie(t): A_.pose(t, qz(H0), (0, 0, HB + .006 * math.sin(1.5 * t)), f=.18, A=.03, appui=sol_, freq=1.3, **respire(t, .6, 1.9))
def _k_oeil(t): A_.pose(t, qz(H0 + .02 * math.sin(1.1 * t)), (0, 0, HB + .005 * math.sin(1.8 * t)), f=.18, A=.03, appui=sol_, **respire(t, .8))
def _k_dessus(t): avance(t, -.42, 1.7, **respire(t, 1.5))
def _k_dessous(t): d = -1.05 + .62 * t; A_.pose(t, qz(H0) @ qx(.10), (d * math.sin(H0), -d * math.cos(H0), 2.75 + .05 * math.sin(1.4 * t)), f=.95, A=.34, nage=1. - .25 * math.sin(1.3 * t) ** 2)
def _k_moignon(t): avance(t, -.48, 1.65, patte=0., **respire(t, 2.2))
RF = 5.1   # durée de la repousse
def _k_repousse(t): g = min(1, max(0, (t - .30) / (RF - .30))); A_.pose(t, qz(H0), (0, 0, HB + .003 * math.sin(4.2 * t)), f=.18, A=.012, appui=sol_, patte=1. if g >= .999 else g, freq=1.6, **respire(t, 1.3, 3.4))
def _k_queue(t): g = min(1, max(0, (t - .55) / 2.2)); g = g * g * (3 - 2 * g); A_.pose(t, qz(H0), (0, 0, HB), f=.55, A=.10, appui=sol_, queue=1. if g >= .999 else g)
TA_ = 2.35   # il gobe le ver : la gueule s'ouvre et se referme en moins d'un dixième de seconde
def _k_aspire(t):
    b = E(t, (TA_, 0), (TA_ + .07, 1), (TA_ + .11, 1), (TA_ + .24, 0)); l = E(t, (.8, 0), (2.0, .55), (TA_ - .02, .55), (TA_ + .08, 1), (TA_ + .6, .8)); go = E(t, (TA_ + .02, 0), (TA_ + .12, 1.7), (TA_ + .55, .3), (TA_ + .85, 1.1), (TA_ + 1.25, 0)); bf = E(t, (TA_ + .10, 0), (TA_ + .20, 1), (TA_ + .55, 0)) + E(t, (.5, 0), (.62, .7), (.95, 0)); d = .10 + .20 * l
    A_.pose(t, qz(H0) @ qx(.16 * l), (math.sin(H0) * d, -math.cos(H0) * d, HB), f=.18, A=.05, appui=None, bouche=b, gorge=go, bouffee=bf); k = lisse(TA_ + .02, TA_ + .085, t); M = np.array(qz(H0).to_matrix()); bou = M @ A3(0, -1.10, 0) + A3(math.sin(H0) * d, -math.cos(H0) * d, .20); w0 = A3(-1.66, -.36, .035); w0[2] = float(relief(w0[0], w0[1])) + .02; q = np.linspace(0, 1, 7); P = []
    for u in q: p = w0 + A3((u - .5) * .34, .05 * math.sin(6 * u + 5.5 * t), .012 + .05 * max(0, math.sin(5 * u - 6.5 * t)) * (u > .3) + .09 * max(0, u - .6) * (1 + math.sin(4 * t))); a = min(1, max(0, k * 1.5 - .5 * (1 - u) * (k < 1))); P.append(tuple(p * (1 - a) + (bou + (p - w0) * .10) * a))
    rr = .0105 if k < 1 else .0005; VER.pose([(P, ([0, .1, .9, 1], [rr * .6, rr, rr * .9, rr * .4]), (1, 1))], lambda V, u, kk: mx(T1(A3(.20, .026, .019), len(V)), T1(A3(.10, .016, .013), len(V)), .5 + .5 * np.sin(u * 70)))
def _k_famille(t):
    A_.pose(t, qz(H0), (0, -.25, HB + .008 * math.sin(1.4 * t)), f=.18, A=.09, appui=sol_, **respire(t, .7)); X = ((-1.95, 1.10, -.45, 1.12), (1.95, 1.25, -.55, .72))
    for i, (a, (x, y, h, k)) in enumerate(zip(AUT, X)): a.r.scale = (k,) * 3; a.pose(t + 1.7 * i, qz(h), (x, y, float(relief(x, y)) + HB * k), f=.18, A=.10, courbe=.14 * (1 - 2 * i), **respire(t, 1.2 - .7 * i))
def _k_trouble(t): A_.pose(t, qz(H0), (0, -.25, HB + .008 * math.sin(1.4 * t)), f=.18, A=.09, appui=sol_, **respire(t, .7))
def _k_pollue(t): avance(t, -.55, 1.9, **respire(t, 1.0))
JEU = globals()['_' + PLAN]; JEU(0); ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
rendu(JEU, ACTEURS, marge=.08)
