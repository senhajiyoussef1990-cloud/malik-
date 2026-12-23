# Luciole façon macro-photo : cuticule ponctuée et duvet doré, pattes rigides à articulations (longueurs fixes), tarses à 5 articles et griffes, antennes à 11 articles, lanterne marbrée. Avant = -Y, haut = +Z, 1 unité = 1 cm
from oiseaux import *
from nature import *
from vraipeau import *
from arthro import soies
import studio
A3 = lambda *c: np.array(c, float); T1 = lambda c, n: np.tile(np.asarray(c, float), (n, 1)); mx = lambda a, b, k: a * (1 - np.asarray(k)[:, None]) + b * np.asarray(k)[:, None]; unit = lambda v: np.asarray(v, float) / (np.linalg.norm(v) + 1e-9)
RL = np.random.default_rng(41)
M_CU = matiere_attr('cuticule', .46, Coat_Weight=.10, Coat_Roughness=.35, Specular_IOR_Level=.38); realiste(M_CU, 8, 60, 85, .22, .55, rug=.48)          # élytres : cuir mat, finement ponctué
M_PR = matiere_attr('bouclier', .42, Coat_Weight=.15, Coat_Roughness=.30, Subsurface_Weight=.30, Subsurface_Radius=(.10, .06, .02)); realiste(M_PR, 10, 50, 70, .16, .45, rug=.42)
M_CO = matiere_attr('corps_l', .40, Coat_Weight=.20, Coat_Roughness=.25); realiste(M_CO, 9, 55, 90, .25, .45, rug=.40)
M_PA = matiere_attr('patte_l', .38, Coat_Weight=.20, Coat_Roughness=.25, Subsurface_Weight=.12, Subsurface_Radius=(.04, .02, .01)); realiste(M_PA, 14, 60, 120, .20, .35, rug=.38)
M_DU = matiere('duvet', (.42, .30, .14), .45); poil_doux(M_DU) if False else None
M_DE = matiere('duvet_e', (.20, .13, .06), .45); M_DN = matiere('duvet_n', (.12, .075, .035), .45); M_OE = matiere('oeil_l', (.010, .008, .008), .16, Coat_Weight=.7, Coat_Roughness=.05); M_MD = matiere('mandib', (.10, .028, .012), .28, Coat_Weight=.4); M_GR = matiere('griffe_l', (.055, .022, .010), .3)
def facettes(m):   # œil composé : fines facettes en relief
    n = m.node_tree; b = n.nodes['Principled BSDF']; tc = n.nodes.new('ShaderNodeTexCoord'); v = n.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 150; bp = n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .004; bp.invert = True; n.links.new(tc.outputs['Object'], v.inputs['Vector']); n.links.new(v.outputs['Distance'], bp.inputs['Height']); n.links.new(bp.outputs[0], b.inputs['Normal'])
facettes(M_OE)
def peau_(nom, V, F, c, parent, mat): V = np.asarray(V, float); o = maille_np(nom, V, np.asarray(F), mat, parent); couleurs(o, np.clip(c, 0, 1)); return repos(o, V)
def grille(n, m): return [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]
def norm_g(V, n, m): G = V.reshape(n, m, 3); N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; return N.reshape(-1, 3)
def m_lanterne(nom):   # cire pâle, marbrée, qui s'allume en vert-jaune ; la teinte des sommets module la lumière
    m = matiere_attr(nom, .42, Subsurface_Weight=.35, Subsurface_Radius=(.06, .06, .02), Coat_Weight=.1); realiste(m, 12, 60, 80, .25, .4, rug=.42); n = m.node_tree; b = n.nodes['Principled BSDF']; at = n.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'; g = n.nodes.new('ShaderNodeVectorMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = (.62, 1.18, .10); n.links.new(at.outputs['Color'], g.inputs[0]); n.links.new(g.outputs[0], b.inputs['Emission Color']); return m, b.inputs['Emission Strength']
class Baton:   # article rigide le long de +Z, posé entre deux points (local au corps)
    def __init__(s, nom, L, ray, teinte, parent, poils=0, lp=.03, n=26, m=12, courbe=.0, mat=None, ecr=(1, .82)):
        s.e = vide(nom, parent); V = tuyau([(0, 0, 0), (0, courbe, L * .5), (0, 0, L)], ray, n, m, ecr, (0, 1, 0)); t = np.repeat(np.linspace(0, 1, n), m); c = teinte(t) if callable(teinte) else T1(teinte, len(V)); s.o = peau_(nom, V, f_tuyau(n, m), c, s.e, mat or M_PA); s.L = L
        if poils: i = RL.integers(m * 2, len(V) - m, poils); C = np.c_[0 * t, courbe * np.sin(np.pi * t), t * L]; N = V[i] - C[i]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; soies(s.e, V[i], N * .75 + A3(0, 0, .9), lp * (.6 + .7 * RL.random(poils)), .0011, M_DU, 0.)
    def va(s, a, b, haut=(0, 0, 1)):
        z = unit(np.asarray(b) - a); y = np.asarray(haut, float); y = unit(y - z * (y @ z)); x = np.cross(y, z); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, a; s.e.matrix_basis = Matrix(M.tolist())
class Luciole:
    def __init__(s, k=1., male=False):
        r = s.r = vide('luciole'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.k = k; s.male = male
        BRUN, CREM, OCRE, ROU, NOIR = A3(.034, .020, .014), A3(.70, .50, .22), A3(.72, .47, .17), A3(.60, .085, .030), A3(.014, .009, .008)
        if male: BRUN, CREM = A3(.034, .024, .020), A3(.52, .40, .22)
        # abdomen : segments emboîtés
        def fa(P): y = P[..., 1]; sg = ((y + .10) / .128) % 1; return ell(P, (0, .40, -.045), (.178, .60, .098)) - .011 * sg * lisse(.98, .80, y) * lisse(-.12, 0, y)
        V, F = sculpte(fa, (-.32, -.35, -.25), (.32, 1.10, .2), .0125); y = V[:, 1]; sg = ((y + .10) / .128) % 1; c = mx(T1(BRUN * 1.5, len(V)), T1(OCRE * .55, len(V)), lisse(.78, .97, sg) * .8); s.ML, s.em = m_lanterne('lanterne')
        s0, s1 = (.44, .86) if male else (.53, .86); lum = (y > s0) & (V[:, 2] < -.045 + .03 * lisse(s0, s0 + .15, y)); tri = np.asarray(F); g = lum[tri].mean(1) > .5; peau_('abd', V, tri[~g], c, r, M_CO); q = .80 + .20 * bruit(V, 16) + .10 * bruit(V, 44); q = q * (1 - .55 * lisse(.86, .99, sg)) * lisse(-.005, .05, .178 - np.abs(V[:, 0])) * lisse(s0 - .02, s0 + .035, y) * lisse(.90, .80, y) + .06; s.LA = peau_('lanterne', V, tri[g], T1((.74, .74, .46), len(V)) * q[:, None], r, s.ML)
        i = RL.integers(0, len(V), 1500); i = i[(V[i, 2] < .02) & (y[i] > -.1)]; N = (V[i] - A3(0, .4, -.045)) / A3(.178, .6, .098) ** 2; N /= np.linalg.norm(N, axis=1, keepdims=True); soies(r, V[i], N * .5 + A3(0, 1, 0), .035 * (.6 + .6 * RL.random(len(i))), .0010, M_DU, .1)
        # thorax (dessous) et écusson
        V, F = sculpte(lambda P: smin(ell(P, (0, -.17, -.035), (.165, .24, .115)), ell(P, (0, -.12, .05), (.15, .16, .075)), .05), (-.3, -.5, -.25), (.3, .2, .22), .013); peau_('thorax', V, F, mx(T1(BRUN * 1.7, len(V)), T1(OCRE * .45, len(V)), .5 + .5 * bruit(V, 7)), r, M_CO); i = RL.integers(0, len(V), 900); N = unit(A3(0, 0, -1)) * .3 + (V[i] - A3(0, -.17, -.035)); soies(r, V[i], N / .15 + A3(0, .8, 0), .035, .0010, M_DU, .1)
        # élytres : bord externe évasé, duvet doré couché vers l'arrière
        s.E = []; n, m = 90, 45; t = np.repeat(np.linspace(0, 1, n), m); u = np.tile(np.linspace(0, 1, m), n)
        for c in (-1, 1):
            w = .212 * np.clip(1 - np.clip((t - .70) / .30, 0, 1) ** 2.3, 0, 1) ** .52 * (.84 + .20 * np.sin(np.pi * np.minimum(1, t * .85 + .10))) * (.80 + .20 * lisse(0, .10, t)) + .0015; h = .118 * (1 - (u * .97) ** 2.5) * (.80 + .30 * np.sin(np.pi * np.minimum(1, t + .10))) - .055 * t ** 1.6 + .010 * lisse(.86, 1, u); h = h * (.72 + .28 * lisse(0, .12, t)) - .10 * (1 - (u * .97) ** 2.5) * (1 - np.clip(1 - np.clip((t - .70) / .30, 0, 1) ** 2.6, 0, 1) ** .5); h += .0022 * np.cos(u * 26) * (1 - u) * lisse(1, .7, t) + .0022 * bruit(np.c_[u * 5, t * 14, 0 * t + c], 1.); V = np.c_[c * w * u, 1.13 * t - .05 * (1 - t) ** 3 - .03 * u * (1 - t) ** 4, h]
            co = T1(BRUN, len(V)) * (1 + .20 * np.cos(u * 26) * (1 - u) + .25 * bruit(np.c_[u * 3, t * 9, 0 * t], 1.3))[:, None]; bo = np.maximum(lisse(.875, .935, u + .012 * np.sin(t * 40)), lisse(.085, .03, u)); st = 0 * u if male else lisse(.060, .020, np.abs(u - (.64 - .36 * t) - .012 * np.sin(t * 23))) * lisse(.02, .1, t) * lisse(.80, .55, t); co = mx(co, T1(CREM, len(V)), np.maximum(bo * .92, st * .80)); e = vide('elytre', r); e.location = (0, -.225, .062); o = peau_('elytre', V, grille(n, m), co, e, M_CU); so = o.modifiers.new('e', 'SOLIDIFY'); so.thickness = .012; so.offset = -1
            N = norm_g(V, n, m); N *= np.sign(N[:, 2:3] + 1e-9); i = RL.integers(0, len(V), 3600); soies(e, V[i] + N[i] * .001, N[i] * .34 + A3(0, 1, 0) + .16 * RL.normal(size=(len(i), 3)), .034 * (.6 + .7 * RL.random(len(i))), .00062, M_DE, 0.); s.E.append((e, c))
        # bouclier (pronotum) : dôme au milieu, large rebord plat translucide
        n, m = 60, 61; v = np.repeat(np.linspace(.0, 1, n), m); u = np.tile(np.linspace(-1, 1, m), n); W = .238 * np.clip(1 - (1 - v) ** 2.2, 0, 1) ** .52 * (1 - .05 * lisse(.85, 1, v)) + .002; do = np.exp(-((u / .56) ** 2) ** 1.3) * np.sin(np.pi * np.clip(v * .82 + .13, 0, 1)); V = np.c_[W * u, -.640 + .435 * v - .035 * (1 - np.abs(u) ** 2) * (1 - v) + .022 * np.cos(u * np.pi) * v ** 4, .062 + .054 * v ** .8 + .050 * do - .030 * np.abs(u) ** 2.6 * (.4 + .6 * v) + .008 * lisse(.86, 1, np.abs(u)) + .002 * bruit(np.c_[u * 4, v * 6, 0 * u], 1.5)]
        co = T1(OCRE * (A3(1.05, .82, .80) if male else 1), len(V)) * (1 + .16 * bruit(np.c_[u * 4, v * 4, 0 * u], 1.2))[:, None]; q = np.hypot((np.abs(u) - .24) / .30, (v - .58) / .30); co = mx(co, T1(ROU * (1.1 if male else 1), len(V)), lisse(1.15, .55, q)); co = mx(co, T1(NOIR, len(V)), lisse(1.05, .75, np.hypot(u / .24, (v - .62) / .26)) if male else lisse(.150, .085, np.abs(u) + .03 * np.sin(v * 17)) * lisse(.16, .30, v)); o = peau_('bouclier', V, grille(n, m), co, r, M_PR); so = o.modifiers.new('e', 'SOLIDIFY'); so.thickness = .012; so.offset = -1
        N = norm_g(V, n, m); N *= np.sign(N[:, 2:3] + 1e-9); i = RL.integers(0, len(V), 1700); soies(r, V[i] + N[i] * .001, N[i] * .45 + A3(0, .9, 0) + .2 * RL.normal(size=(len(i), 3)), .026 * (.6 + .7 * RL.random(len(i))), .00060, M_DU, 0.)
        # tête : gros yeux, front ocre, antennes, palpes, mandibules
        T = s.T = vide('tete_l', r); T.location = (0, -.485, -.022); V, F = sculpte(lambda P: smin(smin(ell(P, (0, -.02, 0), (.092, .095, .072)), ell(P, (0, -.100, -.030), (.046, .050, .036)), .03), ell(P, (0, -.075, .030), (.050, .040, .030)), .03), (-.2, -.25, -.15), (.2, .15, .15), .0068); peau_('tete', V, F, mx(T1(OCRE * A3(.85, .62, .45), len(V)), T1(BRUN, len(V)), lisse(-.04, .03, V[:, 1])) * (1 + .3 * bruit(V, 20))[:, None], T, M_CO); i = RL.integers(0, len(V), 500); i = i[V[i, 1] < 0]; soies(T, V[i], V[i] / .09 * .7 + A3(0, -.5, .2), .022, .0009, M_DU, .1); s.AN = []; s.MD = []
        for c in (-1, 1):
            bosse('oeil', (.060, .066, .068), M_OE, T, (c * .086, -.030, .006)); e = vide('md', T); e.location = (c * .034, -.128, -.034); s.MD.append((e, c)); tube('mand', [(0, 0, 0), (c * .012, -.040, -.006), (-c * .008, -.072, -.012), (-c * .034, -.086, -.014)], .0085, M_MD, e)
            for y0, l in ((-.112, .11), (-.104, .075)): P = [(c * .040, y0, -.052), (c * .066, y0 - l * .35, -.080), (c * .060, y0 - l * .75, -.112), (c * .046, y0 - l, -.128)]; o = maille('palpe', tuyau(P, (np.linspace(0, 1, 13), [.007, .009, .0095, .0065, .009, .0100, .0068, .0095, .0105, .0072, .011, .0105, .003]), 40, 9), f_tuyau(40, 9), M_PA, T); couleurs(o, T1(OCRE * .45, 360))
            na, ma = 144, 9; a = maille('antenne', tuyau([(0, 0, 0), (0, 0, .1), (0, 0, .2)], ([0, 1], [.01, .01]), na, ma), f_tuyau(na, ma), M_PA, T); u_ = np.repeat(np.linspace(0, 1, na), ma); couleurs(a, mx(T1(BRUN * 1.5, len(u_)), T1(OCRE * .6, len(u_)), lisse(.86, 1, (u_ * 11) % 1))); repos(a, None, (na, ma)); s.AN.append((a, c))
        ks = np.linspace(0, 11, 89); s.ra = (ks / 11, (.0122 - .0056 * ks / 11) * (.74 + .30 * np.clip(np.sin(np.pi * (ks % 1)) ** .4, 0, 1))); s.ra[1][-1] = .002
        # pattes : fémur en fuseau, tibia fin, tarse à cinq articles et deux griffes
        cf = lambda t: mx(T1(OCRE * .62, len(t)), T1(BRUN * 1.15, len(t)), lisse(.45, .85, t)); ct = lambda t: T1(BRUN * 1.35, len(t)) * (1.2 - .4 * t)[:, None]; s.P = []; s.L1 = (.29, .29, .33); s.L2 = (.27, .28, .34)
        for c in (-1, 1):
            for k_ in range(3):
                h = Baton('hanche', .12, ([0, .4, 1], [.040, .036, .022]), cf, r, 20, .025); f_ = Baton('femur', s.L1[k_], ([0, .08, .38, .80, .95, 1], [.016, .023, .034, .023, .019, .010]), cf, r, 110, .026); ti = Baton('tibia', s.L2[k_], ([0, .06, .5, .92, 1], [.012, .016, .0145, .018, .012]), ct, r, 150, .028); ta = Baton('tarse', .17, ([0, .05, .19, .21, .25, .37, .39, .43, .54, .56, .60, .72, .74, .80, 1], [.008, .0105, .0125, .0070, .0105, .0125, .0070, .0105, .0125, .0070, .0125, .0165, .0065, .0080, .0085]), ct, r, 120, .020, 60, 10)
                for q in (-1, 1): tube('eperon', [(q * .012, 0, s.L2[k_] - .012), (q * .020, 0, s.L2[k_] + .012), (q * .021, 0, s.L2[k_] + .030)], .0028, M_GR, ti.e); tube('gr', [(q * .004, 0, .166), (q * .014, .004, .186), (q * .021, -.010, .198)], .0036, M_GR, ta.e)
                s.P.append((h, f_, ti, ta, c, k_))
        # ailes fumées, déjà floutées par le battement : éventail de copies très transparentes
        s.NW = 9; MW = matiere('aile_l', (.16, .13, .11), .25, Alpha=.085, Specular_IOR_Level=.5); MV = matiere('nerv_l', (.07, .045, .03), .4, Alpha=.16); s.W = []
        for c in (-1, 1):
            for j in range(s.NW):
                e = vide('aile', r); e.location = (c * .10, -.10, .075); n = 34; t_ = np.linspace(0, 1, n); w = .30 * np.sin(np.pi * np.clip(t_ * .80 + .10, 0, 1)) ** .75; V = np.stack([np.c_[c * t_ * 1.22, -w * .34, .02 * np.sin(t_ * 9)], np.c_[c * t_ * 1.18, w * .35, .03 * np.sin(t_ * 7)], np.c_[c * t_ * 1.10, w * 1.1, .02 * np.sin(t_ * 9 + 1)]], 1).reshape(-1, 3); X = [maille('aile', V, [(3 * i + q, 3 * i + 1 + q, 3 * i + 4 + q, 3 * i + 3 + q) for i in range(n - 1) for q in range(2)], MW, e)]
                for f0, f1, rr in ((-.33, -.30, .007), (-.1, .15, .003), (.2, .6, .003), (.5, 1.0, .0025)): X.append(tube('nv', [(0, 0, 0), (c * .55, w[15] * f0, .01), (c * 1.08, w[-5] * f1, 0)], rr, MV, e))
                s.W.append((e, c, j, X))
        l = bpy.data.lights.new('lueur', 'POINT'); l.color = (.50, 1., .10); l.shadow_soft_size = .13; s.lu = bpy.data.objects.new('lueur', l); col.objects.link(s.lu); s.lu.parent = r; s.lu.location = (0, .70, -.235); s.l = l
    def _pose(s, t, M, pieds, feu, tete, ant, mand, vol, mains, abaisse=0.):   # M : matrice du corps ; pieds : (c, k) -> (point du monde, normale)
        r = s.r; r.location = M.to_translation(); r.rotation_quaternion = M.to_quaternion(); Mk = M @ Matrix.Scale(s.k, 4); I = np.array(Mk.inverted()); loc = lambda p: I[:3, :3] @ np.asarray(p, float) + I[:3, 3]; s.em.default_value = .02 + 2.7 * feu; s.l.energy = 11 * feu * s.k ** 2; s.T.rotation_euler = tete
        for e, c in s.E: e.rotation_euler = (.72 * vol, -c * .60 * vol, -c * (.004 + 1.0 * vol))
        for e, c, j, X in s.W:
            f = j / (s.NW - 1); b = 1.05 * math.cos(math.pi * f) + .10 * math.sin(2 * math.pi * 7 * t + j); e.rotation_euler = (.25 * math.sin(math.pi * f), -c * (.22 + .85 * b), -c * (.05 + .10 * b))
            for o in X: o.hide_render = not vol
        for e, c in s.MD: e.rotation_euler = (0, 0, c * (.05 + .42 * mand))
        for a, c in s.AN: q = ant[0 if c < 0 else 1]; w = .035 * math.sin(2.7 * t + 1.9 * c); d = A3(c * math.sin(q[0]) * math.cos(q[1]), -math.cos(q[0]) * math.cos(q[1]), math.sin(q[1])); b0 = A3(c * .030, -.088, .040); p1 = b0 + A3(c * .05, -.055, .055); bouge(a, tuyau([b0, p1, p1 + d * .22 + A3(0, 0, .02), p1 + d * .44 + A3(0, 0, .006 + w * .4), p1 + d * .64 + A3(c * w, 0, -.045 + w)], s.ra, 144, 9))
        for h_, f_, ti, ta, c, k in s.P:
            h0 = A3(c * .055, (-.33, -.16, .05)[k], -.085); h = A3(c * (.120, .125, .115)[k], (-.35, -.15, .10)[k], -.115)
            if pieds is None: p = A3(c * (.26, .34, .27)[k], (-.66, -.16, .52)[k] + .02 * math.sin(3 * t + k + c), (-.34, -.37, -.33)[k]); nl = A3(0, 0, 1)
            else: p, nw = pieds[c, k]; p = loc(p); nl = unit(I[:3, :3] @ np.asarray(nw, float))
            if (c, k) in mains: q, w = mains[c, k]; p = p * (1 - w) + np.asarray(q, float) * w
            an = p + nl * .022; v = an - h; D_ = np.linalg.norm(v); L1, L2 = s.L1[k], s.L2[k]; D2_ = min(D_, (L1 + L2) * .985); z = v / (D_ + 1e-9); an = h + z * D2_; a = (L1 ** 2 - L2 ** 2 + D2_ ** 2) / (2 * D2_); hh = math.sqrt(max(1e-5, L1 ** 2 - a * a)); po = A3(c * .75, (-.30, .05, .38)[k], 1.); po = unit(po - z * (po @ z)); ge = h + z * a + po * hh; h_.va(h0, h); f_.va(h, ge, po); ti.va(ge, an, po); o_ = A3(c * .55, (-1, -.35, 1)[k], 0) if (c, k) not in mains or mains[c, k][1] < .5 else A3(-c * .3, -.6, .6); o_ = unit(o_ - nl * (o_ @ nl)); ta.va(an, an + o_ * .17 - nl * .012, nl)
    def sur(s, t, sup, s_, v=0., sens=1, psi=0., d=0., h=.195, tang=0., roul=0., feu=0., tete=(0, 0, 0), ant=None, mand=0., mains={}, foulee_=.34, ecart=1., pos=(0, 0, 0)):
        """posée sur un support ; d : distance parcourue (les pieds restent collés pendant l'appui) ; psi : cap par rapport au support"""
        k = s.k; ca, sa = math.cos(psi) * sens, math.sin(psi); P, T, S, N = sup.rep(s_, v); f = T * ca + S * sa; X = np.cross(-f, N); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = X, -f, N, P + N * h * k; M = Matrix(M.tolist()) @ Matrix.Rotation(roul, 4, 'Y') @ Matrix.Rotation(tang, 4, 'X') @ Matrix.Translation(Vector(pos)); D = {}; St = foulee_ * k
        for c in (-1, 1):
            for i in range(3):
                u = d / St + (.5 if (i + (c > 0)) % 2 else 0.) + .06 * i; fr = u - math.floor(u); ap = .66
                if fr < ap: of, le = St * (ap / 2 - fr), 0
                else: q = (fr - ap) / (1 - ap); q = q * q * (3 - 2 * q); of, le = St * ap * (q - .5) - 0 * q, .075 * k * math.sin(math.pi * (fr - ap) / (1 - ap))
                a = k * ((.60, .10, -.50)[i]) + of; b = k * c * ((.27, .40, .34)[i]) * ecart; p, _, _, n_ = sup.rep(s_ + ca * a - sa * b, v + sa * a + ca * b * 1.); D[c, i] = (p + n_ * le, n_)
        s._pose(t, M, D, feu, tete, ant or s.antennes(t), mand, 0, mains); s.M = M
    def antennes(s, t, e=.62, l=.18, a=.16): return [(e + a * math.sin(1.9 * t + 2 * i) + .5 * a * math.sin(4.3 * t + i), l + a * math.sin(2.3 * t + 1.3 + 2.2 * i)) for i in range(2)]
    def vole(s, t, pos, lac, tang=-.55, roul=0., feu=0.): M = Matrix.Translation(Vector(pos)) @ Matrix.Rotation(lac, 4, 'Z') @ Matrix.Rotation(roul, 4, 'Y') @ Matrix.Rotation(tang, 4, 'X'); s._pose(t, M, None, feu, (.25, 0, 0), s.antennes(t, .75, .35), 0, 1, {}); s.M = M
class Support:   # courbe régulière (abscisse en longueur) avec repère : T le long, S en travers, N vers le haut
    def __init__(s, P, S=(0, 1, 0), n=400):
        C = bezier(P, 900); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s.L = L[-1]; q = np.linspace(0, s.L, n); s.q = q; s.C = np.stack([np.interp(q, L, C[:, i]) for i in range(3)], 1); T = np.gradient(s.C, axis=0); s.T = T / np.linalg.norm(T, axis=1, keepdims=True); S = np.tile(A3(*S), (n, 1)); S = S - s.T * (S * s.T).sum(1, keepdims=True); s.S = S / np.linalg.norm(S, axis=1, keepdims=True); s.N = np.cross(s.T, s.S)
    def _i(s, A, x): return np.array([np.interp(x, s.q, A[:, i]) for i in range(3)])
    def abs(s, x): return s.q[np.argmin(np.abs(s.C[:, 0] - x))]   # abscisse du point de coordonnée x
class Feuille(Support):   # grande feuille de graminée : nervures parallèles, gouttière centrale
    def __init__(s, P, larg, mat, teinte=((.050, .130, .026), (.17, .26, .075)), pli=.13, S=(0, 1, 0), bout=5, m=61, rq=None, ep=.012, n=400):
        super().__init__(P, S, n); s.w0 = larg; s.pli = pli; rq = rq or np.random.default_rng(3); n = len(s.q); qn = s.q / s.L; s.w = larg * np.minimum(1, .45 + qn * 1.6) * (1 - qn ** bout) + .004; u = np.linspace(-1, 1, m); U, Q = np.meshgrid(u, qn); W = s.w[:, None]; onde = .012 * larg * np.sin(Q * 31 + 3 * U) * np.abs(U) ** 2; nerv = np.cos(U * larg * 78) * .0028 + .004 * np.exp(-(U / .05) ** 2); Z = pli * np.abs(U) ** 1.3 * W / .62 + onde + nerv; V = (s.C[:, None] + s.S[:, None] * (U * W)[..., None] + s.N[:, None] * Z[..., None]).reshape(-1, 3); U, Q = U.ravel(), Q.ravel(); a, b = np.array(teinte); k = .5 + .5 * np.cos(U * larg * 78); c = a * (.80 + .45 * k)[:, None] * (1 + .30 * bruit(np.c_[U * 2, Q * 6, 0 * U], 1.4) + .22 * bruit(np.c_[U * 14, Q * 5, 0 * U + 4], 1.6))[:, None]; c = mx(c, T1(b, len(U)), .85 * lisse(.10, .02, np.abs(U))); se = lisse(.60, .95, .5 * np.abs(U) ** 3 + .75 * bruit(np.c_[U * 3, Q * 18, 0 * U + 9], 1.3) + .22); c = mx(c, T1((.24, .17, .06), len(U)), .55 * se * (np.abs(U) > .5)); s.o = maille_np('feuille', V, np.array(grille(n, m)), mat); couleurs(s.o, np.clip(c, 0, 1)); so = s.o.modifiers.new('e', 'SOLIDIFY'); so.thickness = ep; so.offset = -1
        k = 900; i = rq.integers(0, n - 6, k); g = rq.choice([-1, 1], k); B = s.C[i] + s.S[i] * (g * s.w[i])[:, None] + s.N[i] * (pli * s.w[i] / .62)[:, None]; soies(None, B, s.S[i] * g[:, None] + .5 * s.T[i] + .3 * rq.normal(size=(k, 3)), .035 * (.5 + rq.random(k)), .0013, M_PO, 0.)
    def rep(s, x, v=0.): x = float(np.clip(x, 0, s.L)); C, T, S, N = (s._i(A, x) for A in (s.C, s.T, s.S, s.N)); w = float(np.interp(x, s.q, s.w)); u = float(np.clip(v / w, -.98, .98)); z = s.pli * abs(u) ** 1.3 * w / .62; dz = s.pli * 1.3 * abs(u) ** .3 * np.sign(u) / .62; n = unit(N - S * dz); return C + S * u * w + N * (z + .004), T, unit(S + N * dz), n
class Tige(Support):   # tige ronde : v tourne autour
    def __init__(s, P, r, mat, teinte=(.10, .17, .045), S=(1, 0, 0)):
        super().__init__(P, S); s.r = r; n = len(s.q); m = 24; a = np.linspace(0, 2 * np.pi, m, endpoint=False); R = r * (1 - .30 * s.q / s.L); s.R = R; no = 1 + .22 * np.exp(-((s.q - s.L * .35) / (.8 * r)) ** 2); V = (s.C[:, None] + (s.S[:, None] * np.sin(a)[None, :, None] + s.N[:, None] * np.cos(a)[None, :, None]) * (R * no)[:, None, None] * (1 + .035 * np.cos(a * 9))[None, :, None]).reshape(-1, 3); c = T1(teinte, len(V)) * (1 + .28 * np.tile(np.cos(a * 9), n) * .6 + .3 * bruit(V, 2.2))[:, None]; s.o = maille('tige', V, f_tuyau(n, m), mat); couleurs(s.o, np.clip(c, 0, 1)); g = np.random.default_rng(7); i = g.integers(0, len(V), 2600); D = V[i] - np.repeat(s.C, m, 0)[i]; soies(None, V[i], D / r + .6 * g.normal(size=(2600, 3)) * .5, .05 * (.4 + g.random(2600)), .0013, M_PO, 0.)
    def rep(s, x, v=0.): x = float(np.clip(x, 0, s.L)); C, T, S, N = (s._i(A, x) for A in (s.C, s.T, s.S, s.N)); R = float(np.interp(x, s.q, s.R)); a = np.clip(v / (R + .10), -1.9, 1.9); n = S * math.sin(a) + N * math.cos(a); return C + n * R, T, S * math.cos(a) - N * math.sin(a), n
M_PO = matiere('poil_h', (.45, .52, .30), .4)
