# Josiane, méduse immortelle (Turritopsis), version documentaire : python josiane_nature.py sortie/ plan mode images   (1 unité = 4 mm)
import sys, studio
studio.BR = (.005, .042, .088) if 'jo_tortue' not in sys.argv else (.010, .080, .145)
from base1 import *
if sys.argv[2] in ('jo_dessus', 'jo_polype', 'jo_bourgeon', 'jo_coule', 'jo_boule', 'jo_repousse'): studio.BR = (.003, .024, .052)
TAU = 2 * math.pi
PLANS = dict(
 jo_banc=dict(cl='large', dec='eau', p=(0, -15, .6), c=(0, 0, 2.6), f=46, d=.10, fl=(-.6, -1.5, 2.4)),
 jo_nage=dict(cl='moyen', dec='eau', p=(-1.0, -9.4, 1.2), c=(.15, 0, 2.05), f=62, d=.09, fl=(0, -.45, 2.0)),
 jo_estomac=dict(cl='gros', dec='eau', p=(-1.2, -6.2, 2.9), c=(.0, 0, 2.30), f=112, d=.06, fl=(0, -.22, 2.25)),
 jo_tent=dict(cl='gros', dec='eau', p=(2.0, -5.6, 1.0), c=(.30, 0, 1.55), f=98, d=.07, fl=(.28, -.55, 1.65)),
 jo_dessous=dict(cl='moyen', dec='haut', p=(-1.1, -3.4, -3.6), c=(.05, .1, 1.45), f=54, d=.07, fl=(0, -.1, 1.6)),
 jo_dessus=dict(cl='moyen', dec='fond', p=(-.8, -4.2, 8.4), c=(.05, -.05, 1.9), f=62, d=.10, fl=(0, -.15, 2.6)),
 jo_petite=dict(cl='large', dec='feuille', p=(1.6, -17, 2.6), c=(.4, 0, 2.7), f=58, d=.16, fl=(-1.2, -.4, 2.6)),
 jo_polype=dict(cl='moyen', dec='fond', p=(-1.4, -8.6, 1.7), c=(.05, .1, 1.18), f=76, d=.08, fl=(0, -.45, 1.2)),
 jo_bourgeon=dict(cl='gros', dec='fond', p=(.9, -5.6, 1.5), c=(.22, 0, 1.22), f=94, d=.05, fl=(.10, -.15, 1.3)),
 jo_vieille=dict(cl='moyen', dec='eau', p=(1.3, -8.2, 2.3), c=(.0, 0, 1.95), f=72, d=.09, fl=(0, -.4, 2.0)),
 jo_coule=dict(cl='moyen', dec='fond', p=(-1.6, -9.4, 1.5), c=(0, 0, 1.25), f=64, d=.09, fl=(0, -.35, .7)),
 jo_boule=dict(cl='gros', dec='fond', p=(1.1, -6.4, 1.5), c=(0, 0, .56), f=86, d=.06, fl=(0, -.32, .5)),
 jo_repousse=dict(cl='gros', dec='fond', p=(1.1, -6.4, 1.5), c=(0, 0, .56), f=86, d=.06, fl=(0, -.32, .5)),
 jo_cell=dict(cl='gros', dec='cell', p=(0, -7, .4), c=(0, 0, 0), f=52, d=.16, fl=(0, -.35, 0)),
 jo_tortue=dict(cl='large', dec='eau', p=(-3, -44, 27), c=(0, 0, 32.2), f=44, d=.5, fl=(0, -1, 32)),
 jo_remonte=dict(cl='large', dec='haut', p=(-.6, -9.6, -2.4), c=(.2, .4, 2.6), f=40, d=.09, fl=(0, -.4, 1.8)))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; DEC = PC['dec']; P_ = PLAN[3:]
rq = np.random.default_rng(9)
# ---------------------------------------------------------------- l'eau : dégradé, rayons du soleil qui convergent, miroitement de la surface
def eau(bas, haut, soleil, ray=1., force=1., surf=0.):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; nn = N.nodes.new; L = N.links.new; bg = N.nodes.get('Background') or nn('ShaderNodeBackground'); out = N.nodes.get('World Output') or nn('ShaderNodeOutputWorld'); L(bg.outputs[0], out.inputs[0])
    S = V3(*soleil); S /= np.linalg.norm(S); A = np.cross(S, (0, 0, 1.) if abs(S[2]) < .95 else (0, 1., 0)); A /= np.linalg.norm(A); B = np.cross(S, A); tc = nn('ShaderNodeTexCoord')
    def dot(v): q = nn('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; L(tc.outputs['Generated'], q.inputs[0]); q.inputs[1].default_value = tuple(v); return q.outputs['Value']
    def op(o, a, b=None):
        q = nn('ShaderNodeMath'); q.operation = o
        for i, x in enumerate((a, b)):
            if x is None: continue
            L(x, q.inputs[i]) if hasattr(x, 'links') else setattr(q.inputs[i], 'default_value', x)
        return q.outputs[0]
    def plage(s, a, b, c, d): q = nn('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; [setattr(q.inputs[i], 'default_value', v) for i, v in ((1, a), (2, b), (3, c), (4, d))]; L(s, q.inputs[0]); return q.outputs[0]
    a, b, s = dot(A), dot(B), dot(S); r = op('SQRT', op('ADD', op('ADD', op('MULTIPLY', a, a), op('MULTIPLY', b, b)), 1e-5)); cb = nn('ShaderNodeCombineXYZ'); L(op('DIVIDE', a, r), cb.inputs[0]); L(op('DIVIDE', b, r), cb.inputs[1])
    no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 4.2; no.inputs['Detail'].default_value = 3; no.inputs['Roughness'].default_value = .6; L(cb.outputs[0], no.inputs['Vector']); rai = op('MULTIPLY', plage(no.outputs[0], .42, .74, 0, 1), op('POWER', plage(s, .15, 1.0, 0, 1), 1.5))
    halo = op('POWER', plage(s, .1, 1.0, 0, 1), 4.); lum = op('ADD', op('MULTIPLY', rai, .55 * ray), op('MULTIPLY', halo, .9 * ray))
    if surf:   # la surface vue d'en dessous
        dz = op('MAXIMUM', dot((0, 0, 1)), .12); c2 = nn('ShaderNodeCombineXYZ'); L(op('DIVIDE', dot((1, 0, 0)), dz), c2.inputs[0]); L(op('DIVIDE', dot((0, 1, 0)), dz), c2.inputs[1]); vo = nn('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value = 5.; vo.inputs['Detail'].default_value = 3; vo.inputs['Distortion'].default_value = 1.6; L(c2.outputs[0], vo.inputs['Vector']); lum = op('ADD', lum, op('MULTIPLY', op('MULTIPLY', plage(vo.outputs[0], .46, .68, 0, 1), plage(s, .60, .99, 0, 1)), surf))
    cr = nn('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'EASE'; e = cr.color_ramp.elements; e[0].position, e[0].color = .0, (*bas, 1); e[1].position, e[1].color = 1., (*haut, 1); L(plage(dot((0, 0, 1)), -.35, .75, 0, 1), cr.inputs[0])
    mx_ = nn('ShaderNodeVectorMath'); mx_.operation = 'SCALE'; mx_.inputs[0].default_value = (.20, .62, .85); L(lum, mx_.inputs['Scale']); ad = nn('ShaderNodeVectorMath'); ad.operation = 'ADD'; L(cr.outputs[0], ad.inputs[0]); L(mx_.outputs[0], ad.inputs[1]); L(ad.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = force
# ---------------------------------------------------------------- matières de la gelée
def voile_dist(m, reste=.25):   # les bêtes lointaines se fondent dans l'eau
    n = m.node_tree; x = [q for q in n.nodes if q.type == 'MIX_SHADER'][-1]; l = x.inputs[0].links; s = l[0].from_socket if l else None; cd = n.nodes.new('ShaderNodeCameraData'); mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value, mr.inputs[4].default_value = 1, reste; n.links.new(cd.outputs['View Distance'], mr.inputs[0]); mu = n.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; n.links.new(mr.outputs[0], mu.inputs[0]); n.links.new(s, mu.inputs[1]); n.links.new(mu.outputs[0], x.inputs[0]); BRUMES.append(mr); return m
def alpha_attr(nom, rug, a, lueur, coul_l, **k):   # matière colorée par sommet, translucide, fondue avec la distance
    m = matiere_attr(nom, rug, **k); n = m.node_tree; b = n.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value = lueur
    if coul_l is None: n.links.new([q for q in n.nodes if q.type == 'ATTRIBUTE'][0].outputs['Color'], b.inputs['Emission Color'])
    else: b.inputs['Emission Color'].default_value = (*coul_l, 1)
    t = n.nodes.new('ShaderNodeBsdfTransparent'); x = n.nodes.new('ShaderNodeMixShader'); v = n.nodes.new('ShaderNodeValue'); v.name = 'alpha'; v.outputs[0].default_value = a; L = n.links.new; L(v.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(b.outputs[0], x.inputs[2]); L(x.outputs[0], n.nodes['Material Output'].inputs[0]); return m
def opacite(m, base, force): n = [q for q in m.node_tree.nodes if q.type == 'MATH' and q.operation == 'MULTIPLY_ADD'][0]; n.inputs[1].default_value = force; n.inputs[2].default_value = base
class Matieres:
    def __init__(s, k=''):
        s.CL = voile_dist(m_gelee('cloche' + k, (.60, .78, .86), (.42, .72, .95), .020, .66, 3.1, .20)); s.SU = voile_dist(m_gelee('sous_ombrelle' + k, (.60, .72, .82), (.50, .72, .95), .016, .30, 2.4, .12)); s.CA = voile_dist(m_gelee('canal' + k, (.75, .78, .80), (.7, .86, 1.), .24, .36, 1.5, .24))
        for m, e, f in ((s.CL, 26, .10), (s.SU, 14, .12)):   # fines irrégularités de la gelée
            n = m.node_tree; r = n.nodes.new('ShaderNodeAttribute'); r.attribute_name = 'repos'; t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = e; t.inputs['Detail'].default_value = 4; b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = f; b.inputs['Distance'].default_value = .02; b.name = 'relief'; n.links.new(r.outputs['Vector'], t.inputs['Vector']); n.links.new(t.outputs[0], b.inputs['Height']); n.links.new(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
        s.ES = realiste(matiere_attr('estomac' + k, .35, Subsurface_Weight=.5, Subsurface_Radius=(.10, .03, .02), Coat_Weight=.4, Coat_Roughness=.15), 14, 70, 46, .42, .55); b = s.ES.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (.80, .06, .02, 1); b.inputs['Emission Strength'].default_value = .13
        s.TE = voile_dist(alpha_attr('tentacule' + k, .35, .50, .10, (.55, .78, 1.), Subsurface_Weight=.3)); s.BU = voile_dist(m_gelee('vacuole' + k, (.95, .72, .60), (1., .62, .45), .05, .55, 2.0, .16))
F_GR = lambda n, m: np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(m)])
bat = lambda p: np.where(p % 1 < .26, np.sin(np.clip(p % 1, 0, .26) / .26 * np.pi / 2) ** 2, np.cos(np.clip((p % 1 - .26) / .74, 0, 1) * np.pi / 2) ** 2)
class Meduse:
    """cloche transparente, estomac rouge en croix surmonté de grosses vacuoles, quatre canaux, couronne de tentacules très fins à bulbes orangés ;  age 0..1 : flétrie ;  boule 0..1 : roulée en boule"""
    def __init__(s, k=1., nt=90, M=None, seme=4, jeune=False):
        s.M = M or Matieres(); r = s.r = vide('meduse'); r.rotation_mode = 'QUATERNION'; r.scale = (k,) * 3; s.nt = nt; s.je = jeune; s.a = np.linspace(math.pi / 2, 0, 34); m = 72; s.m = m; s.th = np.linspace(0, TAU, m, endpoint=False); F = F_GR(34, m); s.t0 = None
        s.CL = maille_np('cloche', s.cloche(0, 1, 1), F, s.M.CL, r); repos(s.CL, s.cloche(0, 1, 1)); s.SU = maille_np('ombrelle', s.cloche(0, .87, .80), F, s.M.SU, r); repos(s.SU, s.cloche(0, .87, .8)); s.VE = maille_np('velum', s.velum(0), F_GR(6, m), s.M.SU, r)
        def f(P):
            d = ell(P, (0, 0, .55), (.13, .13, .17))
            for c, e in ((-1, 0), (1, 0), (0, -1), (0, 1)): d = smin(d, ell(P, (c * .118, e * .118, .555), (.108 if c else .070, .108 if e else .070, .160)), .035); d = smin(d, ell(P, (c * .050, e * .050, .335), (.044, .044, .070)), .035)
            return d + .007 * np.sin(P[..., 2] * 64 + 4 * np.arctan2(P[..., 1], P[..., 0])) + .006 * bruit(P, 22, 3)
        s.E0, F = sculpte(f, (-.3, -.3, .05), (.3, .3, .8), .012); V = s.E0; c = mx(T1((.46, .016, .010), len(V)), T1((.70, .10, .026), len(V)), .5 + .5 * bruit(V, 14, 2)); c = mx(c, T1((.85, .66, .45), len(V)), lisse(.33, .27, V[:, 2])); s.ES = peau('estomac', V, F, c, r, s.M.ES)
        g = np.random.default_rng(seme); s.ja = g.random((nt, 7)); U_, FU = [], []; S_ = None   # vacuoles : grosses bulles au-dessus de l'estomac
        a1 = np.linspace(0, np.pi, 9); a2 = np.linspace(0, TAU, 12, endpoint=False); S_ = np.stack([np.sin(a1)[:, None] * np.cos(a2), np.sin(a1)[:, None] * np.sin(a2), np.tile(np.cos(a1)[:, None], (1, 12))], -1).reshape(-1, 3); FS = F_GR(9, 12)[:, ::-1]
        for i in range(26): a = 2.4 * i; q = .150 * math.sqrt(i / 26); R_ = .036 + .016 * g.random(); FU.append(FS + len(S_) * i); U_.append(S_ * R_ + V3(q * math.cos(a), q * math.sin(a), .725 - 1.6 * q * q + .012 * g.normal()))
        s.U0 = np.concatenate(U_); s.BU = maille_np('vacuoles', s.U0, np.concatenate(FU), s.M.BU, r); s.CN = Tuyaux(r, s.M.CA, 24, 7); s.TE = Tuyaux(r, s.M.TE, 56 if PC['cl'] == 'gros' else 44, 6)
    def prof(s, a, k, er, eh):
        jr = 1.12 if s.je else 1.; R = .62 * er * jr; H = (.86 if s.je else 1.) * eh * (1 + .10 * k); z = H * np.sin(a) ** .90; q = np.cos(a) ** .80; return R * q * (1 - .30 * k * (1 - z / (1.03 * eh * (1 + .1 * k))) ** .8) * (1 - .05 * k), z
    def cloche(s, k, er, eh, age=0., b=0., t=0.):
        R, z = s.prof(s.a, k, er, eh); th = s.th; o = 1 + .012 * np.cos(4 * th)[None] + age * (.055 * np.cos(7 * th + 1.) + .05 * np.cos(3 * th + 2) + .03 * np.sin(13 * th))[None] * np.cos(s.a)[:, None]; V = np.stack([R[:, None] * np.cos(th) * o, R[:, None] * np.sin(th) * o, z[:, None] + age * .035 * np.sin(5 * th + 6 * s.a[:, None])], -1).reshape(-1, 3)
        if b > 0:   # la cloche se referme en boule
            p = np.linspace(0, np.pi, len(s.a)); D = np.stack([np.sin(p)[:, None] * np.cos(th), np.sin(p)[:, None] * np.sin(th), np.tile(np.cos(p)[:, None], (1, s.m))], -1).reshape(-1, 3); q = .36 * er * (1 + .075 * bruit(D, 2.2, 1) + .030 * bruit(D, 4.5, 4)); W = D * q[:, None] * (1.10, 1.0, .86) + V3(0, 0, .30); V = V * (1 - b) + W * b
        return V
    def velum(s, k, b=0., er=.97): R, _ = s.prof(np.array([0.]), k, er, 1); q = np.linspace(1, .60 - .1 * k, 6); V = np.stack([R * q[:, None] * np.cos(s.th), R * q[:, None] * np.sin(s.th), np.tile((-.10 * (1 - q) * (1 if k < .5 else 1.6))[:, None], (1, s.m))], -1).reshape(-1, 3); return V * (1 - b) + V3(0, 0, .12) * b
    def pose(s, ph, q=qz(0), pos=(0, 0, 0), onde=0., amp=1., age=0., boule=0., calme=0.):   # ph : battements écoulés ; onde : tours de l'ondulation des tentacules ; calme : tentacules étalés de la descente
        s.r.rotation_quaternion = q; s.r.location = pos; k = float(bat(ph)) * amp + .55 * age; er = 1 - .26 * age; eh = 1 - .34 * age; b = boule
        maj(s.CL, s.cloche(k, er, eh, age, b)); maj(s.SU, s.cloche(k, .87 * er, .80 * eh, age, b)); maj(s.VE, s.velum(k, b, .97 * er)); w = TAU * onde
        def mv(V0): V = V0.copy(); V[:, :2] *= 1 - .07 * k; V[:, 2] = V[:, 2] * (1 - .30 * age) + .03 * k; V[:, 0] += .018 * math.sin(w) * (V0[:, 2] < .4) * (.4 - V0[:, 2]) * 4; V = V * (1 - .35 * b) + V3(0, 0, .15) * b; return V * (.8 if s.je else 1) + V3(0, 0, .08 if s.je else 0)
        maj(s.ES, mv(s.E0)); maj(s.BU, mv(s.U0)); L = []; f1 = max(.02, 1 - b)
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2; aa = np.linspace(1.35, 0, 8); R, z = s.prof(aa, k, .885 * er, .815 * eh); L.append(([(R_ * math.cos(a) * f1, R_ * math.sin(a) * f1, z_ * f1 + .3 * b) for R_, z_ in zip(R, z)], ([0, 1], [.010 * f1, .009 * f1]), (1, 1)))
        R, _ = s.prof(np.array([0.]), k, .985 * er, 1); R0 = float(R[0]); aa = np.linspace(0, TAU, 25); L.append(([(R0 * math.cos(a) * f1, R0 * math.sin(a) * f1, .3 * b) for a in aa], ([0, 1], [.013 * f1, .013 * f1]), (1, 1))); s.CN.pose(L, lambda V, u, k_: T1((.7, .8, .9), len(V))); L = []; u = np.linspace(0, 1, 15)
        for i in range(s.nt):
            J = s.ja[i]; a = TAU * (i + .5 * J[0]) / s.nt; lg = (1.15 + .85 * J[1]) * (1 - .80 * age) * (1 - .98 * b) * (.75 if s.je else 1); d = V3(math.cos(a), math.sin(a), 0); n = V3(-d[1], d[0], 0); kr = bat(ph - .34 * u) * amp
            ec = (.30 + .30 * J[2]) * u ** .8 * (1.35 - 1.0 * kr) - .16 * u ** 2 * J[3]; tb = -u ** 1.15 * (.80 + .22 * kr) + .10 * np.sin(math.pi * u) * J[4]; ec2 = u * (.95 - .15 * J[2]) ; tb2 = .10 * np.sin(math.pi * u) - .34 * u ** 1.8 + .30 * J[4] * u; ec = ec * (1 - calme) + ec2 * calme; tb = tb * (1 - calme) + tb2 * calme
            on = .060 * u * np.sin(6.5 * u - w + 9 * J[0]) + .05 * u ** 2 * np.sin(10 * u - w + 20 * J[5]) + age * .09 * u * np.sin(8 * u + 30 * J[5]); ev = .035 * u ** 2 * np.sin(11 * u - w + 25 * J[6]); P = [tuple(d * (R0 * f1 + (e + e2) * lg) + n * o_ + V3(0, 0, z_ * lg + .22 * b)) for e, z_, o_, e2 in zip(ec, tb, on * (.3 + .7 * min(1, lg)), ev)]
            e_ = (1.35 if s.nt < 20 else .80 if PC['cl'] == 'gros' else 1.) * max(.05, 1 - b); L.append((P, ([0, .010, .030, .060, .45, .97, 1], [.008 * e_, .0155 * e_, .0145 * e_, .0056 * e_, .0044 * e_, .0030 * e_, .0022 * e_]), (1, 1)))
        s.TE.pose(L, lambda V, u, k_: mx(mx(T1((.70, .74, .78), len(V)), T1((.78, .22, .06), len(V)), lisse(.070, .028, u)), T1((.90, .88, .86), len(V)), .6 * lisse(.93, .99, u)))
        for m, (b0, f0), op_ in ((s.M.CL, (.020, .66), .50), (s.M.SU, (.016, .30), .35)):
            if age or b: opacite(m, b0 + (.10 * age + (op_ - .10) * b), f0 + .12 * age)
        if b > 0 or age: q_ = s.M.CL.node_tree.nodes['Principled BSDF'].inputs; q_['Base Color'].default_value = (.60 + .18 * b, .78 - .36 * b, .86 - .54 * b, 1); s.M.CL.node_tree.nodes['relief'].inputs['Strength'].default_value = .10 + .75 * b; q_['Roughness'].default_value = .12 + .30 * b; q_['Coat Weight'].default_value = .6 - .45 * b; q_['Emission Color'].default_value = (.42 + .5 * b, .72 - .37 * b, .95 - .70 * b, 1); q_['Emission Strength'].default_value = .20 - .12 * b; q_['Subsurface Weight'].default_value = .6 * b; q_['Subsurface Radius'].default_value = (.10, .045, .03)
# ---------------------------------------------------------------- polypes
class Colonie:
    """tiges fines engainées, chacune coiffée d'un polype à tentacules épars ; pousse(i) de 0 à 1"""
    def __init__(s, L, nt=18): s.P = L; s.nt = nt; s.MT = realiste(matiere_attr('polype', .45, Subsurface_Weight=.45, Subsurface_Radius=(.08, .04, .03)), 12, 50, 60, .3, .3); b = s.MT.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (.9, .55, .40, 1); b.inputs['Emission Strength'].default_value = .045; s.MF = voile_dist(alpha_attr('tpol', .4, .78, .06, (.8, .85, 1.), Subsurface_Weight=.3)); s.T = Tuyaux(None, s.MT, 40, 10); s.F = Tuyaux(None, s.MF, 18, 6)
    def tete(s, i, w): x, y, H, j, k = s.P[i][:5]; b = .055 * math.sin(w + 6 * j); return V3(x + .16 * k + b, y - .06 * k, float(relief(x, y)) + H)
    def pose(s, w, pousse=None):   # w : phase (radians) du balancement
        L, M = [], []
        for i, (x, y, H, j, k, *o) in enumerate(s.P):
            g = 1. if pousse is None else pousse(i); g = max(g, .001); z = float(relief(x, y)); h = lisse(.45, 1., g); c0 = s.tete(i, w); b_ = V3(*o[0]) if o else V3(x, y, z - .05); c = b_ + (c0 - b_) * g; ax = [tuple(b_), tuple(b_ + (c - b_) * .5 + V3(-.05 * k, .02, .02) * g), tuple(b_ + (c - b_) * .8), tuple(c)]; e = min(1, .15 + g * 1.2)
            L.append((ax, ([0, .3, .70, .76, .84, .92, .97, 1], [q * e for q in (.017, .014, .0150, .024 + .012 * h, .036 + .014 * h, .030 + .006 * h, .018, .010)]), (1, 1)))
            for n in range(s.nt): a = 2.39996 * n + 6 * j; r = n / s.nt; e2 = .8 + .4 * math.sin(n * 5.1 + j * 9); d = V3(math.cos(a), math.sin(a), 0); q = .5 + .5 * math.sin(w + 5 * j + 1.3 * n); lg = .30 * e2 * h * (1.1 - .35 * r) + .002; zt = (-.19 + .15 * r) * e * min(1, H / .5); B = c + V3(0, 0, zt) + d * .030 * e; mt = .25 + .55 * r; M.append(([tuple(B), tuple(B + d * lg * .50 + V3(0, 0, lg * mt * (.45 + .1 * q))), tuple(B + d * lg * (.95 + .08 * q) + V3(.10 * lg * math.sin(w + n), 0, lg * mt * (.75 - .28 * q)))], ([0, .3, .93, 1], [.0085 * h + .0004, .0062 * h + .0004, .0050 * h + .0004, .004 * h + .0004]), (1, 1)))
        s.T.pose(L, lambda V, u, k: mx(mx(T1((.26, .165, .075), len(V)) * (1 + .25 * np.sin(u * 150))[:, None], T1((.66, .42, .32), len(V)), lisse(.62, .74, u)), T1((.82, .30, .17), len(V)), .75 * lisse(.76, .84, u) * lisse(1.0, .93, u))); s.F.pose(M, lambda V, u, k: T1((.76, .70, .66), len(V)))
# ---------------------------------------------------------------- tortue marine (longueur de la tête : 1)
class Tortue:
    def __init__(s, k):
        s.r = vide('tortue'); s.r.rotation_mode = 'QUATERNION'; s.r.scale = (k,) * 3; r = s.r
        def ecailles(nom, ech, fin, bord, rug, rel, lar=(.015, .075), stries=0.):   # plaques séparées par un trait clair
            m = matiere_attr(nom, rug, Specular_IOR_Level=.4); n = m.node_tree; L = n.links.new; a = [q for q in n.nodes if q.type == 'ATTRIBUTE'][0]; rp = n.nodes.new('ShaderNodeAttribute'); rp.attribute_name = 'repos'; v = n.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; v.inputs['Randomness'].default_value = .8; L(rp.outputs['Vector'], v.inputs['Vector']); p = n.nodes.new('ShaderNodeMapRange'); p.interpolation_type = 'SMOOTHSTEP'; p.inputs[1].default_value, p.inputs[2].default_value = lar; dist = v.outputs[0]
            if fin:
                v2 = n.nodes.new('ShaderNodeTexVoronoi'); v2.feature = 'DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value = fin; L(rp.outputs['Vector'], v2.inputs['Vector']); sx = n.nodes.new('ShaderNodeSeparateXYZ'); L(rp.outputs['Vector'], sx.inputs[0]); mk = n.nodes.new('ShaderNodeMapRange'); mk.inputs[1].default_value, mk.inputs[2].default_value = -.02, .10; L(sx.outputs[0], mk.inputs[0]); mz = n.nodes.new('ShaderNodeMapRange'); mz.inputs[1].default_value, mz.inputs[2].default_value = -.13, -.07; L(sx.outputs[2], mz.inputs[0]); mm = n.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L(mk.outputs[0], mm.inputs[0]); L(mz.outputs[0], mm.inputs[1]); mi = n.nodes.new('ShaderNodeMix'); L(mm.outputs[0], mi.inputs[0]); L(v2.outputs[0], mi.inputs[2]); L(v.outputs[0], mi.inputs[3]); dist = mi.outputs[0]
            L(dist, p.inputs[0]); no = n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech * 2.2; no.inputs['Detail'].default_value = 6; L(rp.outputs['Vector'], no.inputs['Vector']); sc_ = n.nodes.new('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .3, .7, .55, 1.45; 
            if stries:   # stries qui rayonnent depuis le centre de chaque plaque
                vc = n.nodes.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value = ech; vc.inputs['Randomness'].default_value = .8; L(rp.outputs['Vector'], vc.inputs['Vector']); dv = n.nodes.new('ShaderNodeVectorMath'); dv.operation = 'SUBTRACT'; L(rp.outputs['Vector'], dv.inputs[0]); L(vc.outputs['Position'], dv.inputs[1]); nz = n.nodes.new('ShaderNodeVectorMath'); nz.operation = 'NORMALIZE'; L(dv.outputs[0], nz.inputs[0]); ns = n.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 5.; ns.inputs['Detail'].default_value = 4; ad = n.nodes.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (1, 1, 1); L(nz.outputs[0], ad.inputs[0]); L(vc.outputs['Color'], ad.inputs[2]); L(ad.outputs[0], ns.inputs['Vector']); mr.inputs[3].default_value, mr.inputs[4].default_value = .30, 2.1; mix = n.nodes.new('ShaderNodeMix'); mix.inputs[0].default_value = stries; L(no.outputs[0], mix.inputs[2]); L(ns.outputs[0], mix.inputs[3]); L(mix.outputs[0], mr.inputs[0])
            else: L(no.outputs[0], mr.inputs[0])
            L(a.outputs['Color'], sc_.inputs[0]); L(mr.outputs[0], sc_.inputs['Scale']); x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(p.outputs[0], x.inputs[0]); x.inputs[6].default_value = (*bord, 1); L(sc_.outputs[0], x.inputs[7]); L(x.outputs[2], n.nodes['Principled BSDF'].inputs['Base Color']); b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = rel; b.inputs['Distance'].default_value = .03; ha = n.nodes.new('ShaderNodeMath'); ha.operation = 'MULTIPLY_ADD'; ha.inputs[1].default_value = .9; L(no.outputs[0], ha.inputs[0]); L(p.outputs[0], ha.inputs[2]); L(ha.outputs[0], b.inputs['Height']); L(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal']); brume(m); return m
        MP = ecailles('peau_t', 5.5, 12., (.34, .30, .20), .55, .7, (.012, .055)); MC = ecailles('carapace', 1.15, None, (.030, .020, .010), .62, .8, (.006, .030), .75); MN = ecailles('nageoire', 5.5, None, (.32, .28, .18), .55, .6, (.010, .045))
        def tete(P):   # crâne, joues, bec crochu ; la gueule est fendue
            d = smin(ell(P, (.30, 0, .10), (.46, .335, .33)), ell(P, (.72, 0, .06), (.30, .215, .225)), .18); d = smin(d, ell(P, (.93, 0, -.02), (.085, .085, .150)), .08); d = smin(d, ell(P, (-.55, 0, .0), (.85, .40, .37)), .28)
            for c in (1, -1): d = smin(d, ell(P, (.55, c * .205, .20), (.15, .06, .07)), .06); d = np.maximum(d, -ell(P, (.52, c * .285, .115), (.095, .055, .080)))
            return np.maximum(d, -np.maximum(P[..., 2] + .035 + .10 * np.clip(P[..., 0] - .75, 0, 1), .10 - P[..., 0]))
        def gorge(P): return np.maximum(smin(ell(P, (-.55, 0, -.08), (.85, .38, .34)), ell(P, (.08, 0, -.11), (.30, .25, .17)), .2), P[..., 2] - .05 + 0 * P[..., 0])
        def mach(P): d = smin(ell(P, (.40, 0, -.10), (.50, .245, .160)), ell(P, (.80, 0, -.060), (.12, .100, .095)), .08); d = np.maximum(d, P[..., 2] + .055); return np.maximum(d, -ell(P, (.45, 0, .0), (.36, .165, .105)))
        cp = lambda V: mx(T1((.085, .070, .038), len(V)), T1((.42, .38, .26), len(V)), lisse(.05, -.16, V[:, 2] + .04 * bruit(V, 6, 2)))
        for nom, f, lo, hi in (('tete', tete, (-1.6, -.5, -.5), (1.15, .5, .6)), ('gorge', gorge, (-1.6, -.5, -.6), (.6, .5, .2)), ('mach', mach, (-.1, -.4, -.4), (1.1, .4, .1))):
            V, F = sculpte(f, lo, hi, .022); c = cp(V)
            if nom != 'gorge': c = mx(c, T1((.30, .23, .12), len(V)), lisse(.78, .92, V[:, 0]))
            if nom == 'mach': c = mx(c, T1((.42, .13, .11), len(V)), lisse(-.09, -.06, V[:, 2]) * (np.abs(V[:, 1]) < .15))
            o = peau(nom, V, F, c, r, MP); setattr(s, nom, o)
        MB = matiere('palais', (.34, .10, .09), .5); s.pal = bosse('palais', (.36, .17, .03), MB, r, (.50, 0, -.030)); MO = m_iris('oeil_t', (.030, .018, .008), (.012, .008, .005), .55, (.05, .04, .03)); [bosse('globe', (.078,) * 3, MO, r, (.52, c * .212, .115), (0, 0, 0 if c < 0 else math.pi)) for c in (1, -1)]
        MPa = matiere('paup_t', (.10, .085, .05), .6)
        for c in (1, -1): V, F = calotte(.089); o = maille('paup', V, F, MPa, r); o.location = (.52, c * .210, .115); o.rotation_euler = (c * .30, .10, 0); V, F = calotte(.086); o = maille('paup', V, F, MPa, r); o.location = (.52, c * .208, .112); o.rotation_euler = (math.pi - c * .62, 0, 0)
        for c in (1, -1): bosse('narine', (.014, .010, .014), matiere('narine', (.01, .01, .01), .6), r, (.965, c * .035, .10))
        def car(P): d = ell(P, (-3.0, 0, .12), (2.45, 1.80, .88)); d = smin(d, ell(P, (-4.2, 0, .02), (1.2, 1.0, .45)), .4); d = smin(d, ell(P, (-3.05, 0, .02), (2.72, 2.02, .17)), .16); return np.maximum(d, -(P[..., 2] + .10) - .0) + .025 * np.cos(P[..., 1] * 9) * np.exp(-(P[..., 1] / .5) ** 2)
        def ven(P): return np.maximum(ell(P, (-2.8, 0, -.05), (2.35, 1.55, .64)), P[..., 2] + .02)
        V, F = sculpte(car, (-6., -2.3, -.4), (-.2, 2.3, 1.3), .075); s.car = peau('carapace', V, F, mx(T1((.085, .050, .022), len(V)), T1((.20, .125, .050), len(V)), .5 + .5 * bruit(V, 3.3, 1)), r, MC); V, F = sculpte(ven, (-5.2, -1.8, -.9), (-.3, 1.8, .2), .075); peau('plastron', V, F, T1((.50, .46, .32), len(V)), r, MC); s.N = []
        for c in (1, -1):
            for av in (1, 0):
                b_, f_ = ([(-1.25, .75, -.05), (-1.05, 1.6, -.02), (-1.95, 2.7, 0), (-3.35, 3.4, 0)], [(-2.1, .75, -.05), (-2.15, 1.5, -.02), (-2.85, 2.4, 0), (-3.40, 3.44, 0)]) if av else ([(-4.3, .8, -.05), (-4.6, 1.3, -.05), (-5.3, 1.75, -.05)], [(-4.8, .55, -.05), (-5.2, .95, -.05), (-5.55, 1.6, -.05)])
                V, F = aileron(b_, f_, (0, 0, 1), .17 if av else .12, 40, 24); V[:, 1] *= c; s.N.append((peau('nageoire', V, F, mx(T1((.075, .060, .034), len(V)), T1((.34, .30, .20), len(V)), lisse(.02, -.08, V[:, 2])), r, MN), V, c, av))
    def pose(s, pos, q, ph, ouvre):
        s.r.location = pos; s.r.rotation_quaternion = q; s.mach.location = (.06, 0, -.03); s.mach.rotation_euler = (0, .42 * ouvre, 0); s.gorge.scale = (1, 1, 1 + .22 * ouvre)
        for o, V, c, av in s.N:
            y = np.abs(V[:, 1]) - .75; W = V.copy(); k = np.clip(y / 3.2, 0, 1)
            if av: a = .62 * np.sin(TAU * (ph - .16 * k)) * (.35 + .75 * k); W[:, 2] += np.sin(a) * y; W[:, 1] = c * (.75 + np.cos(a) * y); W[:, 0] += .30 * k * (math.cos(TAU * ph) - 1)
            else: W[:, 2] += .18 * y * math.sin(TAU * ph + 1)
            maj(o, W)
# ---------------------------------------------------------------- décors
TA = [(.040, .105, .030), (.060, .125, .030), (.105, .105, .035)]; M_PO = m_vegetal('posidonie', .4, .5)
bosse_ = dict(jo_polype=.62, jo_bourgeon=.62, jo_boule=.34, jo_repousse=.34, jo_coule=.34).get(PLAN, .0)
def relief(x, y): x, y = np.asarray(x, float), np.asarray(y, float); P = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); r = np.hypot(x, y); return (.45 * bruit(P, .30, 3) + .16 * bruit(P, 1.0, 5) + .05 * bruit(P, 3.4, 2) + .018 * bruit(P, 9, 4)).reshape(np.shape(x)) - .55 + bosse_ * np.exp(-(r / 1.6) ** 2) + .06 * np.clip(y - 4, 0, 20) + (-.7 if DEC != 'fond' else 0)
def herbier(n, y0, y1, k0=10, k1=9, l=.024, larg=1.1):
    RU = [ruban(rq, TA, M_PO, l, 60, .03) for _ in range(7)]
    for i in range(n): y = y0 + (y1 - y0) * rq.random() ** .8; x = (rq.random() - .5) * (8 + y * larg); inst(RU[rq.integers(7)], (x, y, -2.5 if DEC != 'fond' else float(relief(x, y)) - .2), (1.52 + .10 * rq.normal(), .10 * rq.normal(), 6.28 * rq.random()), k0 + k1 * rq.random())
def fond_rocheux():
    M = realiste(matiere_attr('roche', .9), 1.1, 6, 11, .35, .9); brume(M); sol(relief, 44, 330, lambda V: mx(mx(T1((.050, .040, .036), len(V)), T1((.19, .145, .115), len(V)), .5 + .5 * bruit(V, 2.2, 1)), T1((.26, .080, .105), len(V)), .85 * lisse(.10, .5, bruit(V, 1.3, 7) + .3 * bruit(V, 6, 1))), M, 4., 1.8)
    MG = [matiere(f'grain{i}', c, .6, Subsurface_Weight=.15) for i, c in enumerate(((.42, .36, .27), (.30, .20, .13), (.50, .46, .40), (.24, .10, .11), (.13, .13, .13)))]; [brume(m) for m in MG]; ro = [bosse(f'gr{i}', (1, .8, .7), MG[i % 5], None, (0, -90, -90), extra=lambda W, i=i: W * (1 + .22 * bruit(W, 1.7, i) + .08 * bruit(W, 5, i))[:, None]).data for i in range(10)]   # grains de sable et débris de coquilles
    for i in range(1500): x, y = (rq.random() - .5) * 11, -4.5 + 11 * rq.random(); inst(ro[rq.integers(10)], (x, y, float(relief(x, y)) + .005), tuple(rq.random(3) * 6.28), .014 + .055 * rq.random() ** 3)
    n = 9000; x, y = (rq.random(n) - .5) * 17, -4 + 15 * rq.random(n); g = (bruit(np.c_[x, y, x * 0], .8, 2) > .05) & (np.hypot(x, y) > (.9 if P_ in ('boule', 'repousse') else .5)) & ((y > -1) | (np.abs(x) > 1.6)); x, y = x[g], y[g]; herbes(x, y, relief(x, y), .06 + .24 * rq.random(len(x)) ** 1.6, [(.17, .045, .035), (.22, .09, .045), (.07, .11, .035)], M_PO, rq, .0065, .9, 'gazon')
    herbier(60, 11, 36, 13, 9, .020, 1.3)
if DEC == 'fond':
    fond_rocheux(); eau((.002, .012, .030), (.008, .068, .135), (.35, .55, .75), .16, 1.); soleil_eau(1.1, (.55, .82, 1), (.42, -.35, 0), 1.0, .35, 2.6)
elif DEC in ('eau', 'feuille'):
    eau((.0015, .010, .028), (.007, .064, .130), (.25, .75, .62), .20, 1.) if P_ != 'tortue' else eau((.002, .022, .050), (.014, .115, .200), (-.2, .7, .68), .34, 1.); soleil_eau(.9, (.55, .82, 1), (.42, -.35, 0), 1.0, .4, 2.4)
    if P_ == 'tortue': pass
    elif DEC == 'feuille':   # une feuille de posidonie toute proche donne l'échelle
        MF = realiste(m_vegetal('posi_pres', .45, .35), 1.6, 9, 22, .35, .3); n, m = 120, 41; t = np.linspace(0, 1, n)[:, None]; u = np.linspace(-1, 1, m)[None]
        for x0, y0, la, g, c in ((3.7, .9, 1.25, .0, (.040, .078, .024)), (6.0, 3.6, 1.25, 2., (.040, .055, .018)), (-6.6, 4.5, 1.2, 4., (.028, .048, .018))): V = np.stack([x0 + la * u + 1.1 * np.sin(t * 3 + g) - .5, y0 + .10 * u ** 2 + .8 * np.sin(t * 2.4 + g) + .12 * u * np.sin(t * 5 + g), -9 + 24 * t + 0 * u], -1).reshape(-1, 3); C_ = T1(c, len(V)) * (1 + .22 * np.cos(np.tile(u, (n, 1)).ravel() * 22) + .25 * bruit(V, 1.2, g))[:, None]; C_ = mx(C_, T1((.085, .062, .038), len(V)), .8 * lisse(.2, .8, bruit(V, .9, g + 1))); o = maille_np('feuille', V, F_GR(n, m)[[k for k in range((n - 1) * m) if k % m != m - 1]], MF); couleurs(o, C_); repos(o, V)
        herbier(26, 15, 36, 16, 10, .020, 1.4)
    else: herbier(34, 13, 36, 16, 10, .020, 1.4)
elif DEC == 'haut': eau((.002, .016, .042), (.007, .056, .118) if P_ == 'remonte' else (.006, .050, .105), (.10, .42, .90) if P_ == 'remonte' else (.35, .95, .75), 0.27 if P_ == 'remonte' else .22, 1., .15 if P_ == 'remonte' else .07); soleil_eau(.8, (.6, .85, 1), (.3, -.2, 0), 1.0, .5, 2.2)
if DEC != 'cell':
    if P_ == 'tortue': neige(260, (60, 60, 34), (-30, -30, 15), .03, .10, (.22, .34, .44), rq); lampe((-14, -26, 56), (0, 0, 30), 14, 9000, (.65, .88, 1)); lampe((-4, 26, 62), (6, 0, 32), 16, 7000, (.45, .75, 1))
    else:
        cy, cz = (0, 1.6) if DEC != 'fond' else (0, 1.0); neige(420, (13, 14, 9), (-6.5, -6.5, -1.5 if DEC == 'haut' else -.5), .003, .013, (.20, .32, .42), rq); lampe((-3.5, -4.5, cz + 3.9), (0, 0, cz), 2.0, 230, (.70, .88, 1)); lampe(*(((2.6, 3.6, cz + 2.2), (0, 0, cz), 1.6, 460) if P_ != 'remonte' else ((2.0, 12, 12), (0, 1.5, 3), 4, 3600)), (.50, .80, 1)); lampe((-3.2, 2.4, cz - .8), (0, 0, cz), 1.2, 150, (.9, .78, 1))
        if DEC == 'fond': lampe((3.6, -3.2, 3.6), (0, 0, .5), 1.6, 120, (1, .86, .68))
        if DEC == 'feuille': lampe((9, -9, 6), (4.5, 1, 2.6), 4, 900, (.75, .92, 1))
        if P_ == 'banc': lampe((-7, -6, 9), (0, 2, 2.5), 4, 900, (.62, .86, 1)); lampe((6, 7, 7), (0, 1, 2.5), 4, 1100, (.45, .78, 1))
else: eau((.010, .003, .010), (.040, .010, .018), (.3, .6, .6), 0., 1.); lampe((-4, -5, 5), (0, 0, 0), 2, 190, (.95, .92, 1)); lampe((3, 4, 3), (0, 0, 0), 2.4, 620, (1, .55, .42)); lampe((3, -3, -4), (0, 0, 0), 2, 160, (.6, .8, 1))
AVANT = set(o.name for o in bpy.data.objects)
# ---------------------------------------------------------------- mouvements ; boucles de 72 images (3 s)
T3 = 3.; B3 = lambda n, t, d=0.: n * t / T3 + d; os_ = lambda t, a, p=0.: a * math.sin(TAU * t / T3 + p)
bob = lambda ph, a: -a * math.cos(TAU * (ph - .20))   # petit bond à chaque battement
if P_ == 'banc':
    BM = [(-1.9, -2.2, 2.0, 1.0, .22, .3, 1.15, .0), (1.7, -.6, 3.3, .85, -.30, 1.0, 1.3, .4), (-3.9, 2.0, 3.8, .75, .38, 2.0, 1.4, .7), (4.4, 1.6, 1.6, .80, -.18, .6, 1.25, .2), (.5, 4.2, 1.2, .70, .12, 1.7, 1.5, .55), (3.0, 6.0, 5.2, .70, -.4, .2, 1.4, .85), (-1.4, 7.0, 5.9, .60, .2, 2.4, 1.6, .15), (-5.6, 6.0, 1.6, .60, .3, 1.2, 1.5, .5)]; MM = Matieres(); J_ = [Meduse(b[3], 90 if i < 2 else 56, MM, 4 + i) for i, b in enumerate(BM)]
    def pose(t):
        for j, (x, y, z, k, inc, la, f, d) in zip(J_, BM): ph = f * t + d; v = .34 * f * k; h = v * t + bob(ph, .05 * k); j.pose(ph, qz(la + .12 * t) @ qy(inc + .05 * math.sin(t + la)) if 0 else qy(inc + .05 * math.sin(t + la)) @ qz(la + .12 * t), (x + math.sin(inc) * h, y, z - 1.0 + math.cos(inc) * h), onde=.5 * f * t + d)
elif P_ == 'nage':
    J = Meduse(1.); J2 = Meduse(.8, 60, J.M, 8)
    def pose(t): ph = 1.2 * t + .85; h = .30 * t + bob(ph, .055) - .55; i = .30 + .05 * math.sin(1.1 * t); J.pose(ph, qy(i) @ qz(.3 + .15 * t), (-.55 + math.sin(i) * h, 0, 1.75 + math.cos(i) * h), onde=.6 * t); p2 = 1.4 * t; h = .28 * t + bob(p2, .04); J2.pose(p2, qy(-.4) @ qz(.5), (3.3 - .4 * h, 5.2, 2.9 + h), onde=.7 * t)
elif P_ == 'estomac':
    J = Meduse(1.)
    def pose(t): ph = B3(3, t); J.pose(ph, qy(.14 + os_(t, .03)) @ qz(.35 + os_(t, .10, 1.)), (os_(t, .02), 0, 1.72 + bob(ph, .035)), onde=B3(2, t))
elif P_ == 'tent':
    J = Meduse(1.)
    def pose(t): ph = B3(3, t); J.pose(ph, qy(-.16 + os_(t, .04)) @ qz(.2 + os_(t, .08, 1.)), (os_(t, .03), 0, 1.80 + bob(ph, .04)), onde=B3(2, t))
elif P_ == 'dessous':
    J = Meduse(1.)
    def pose(t): ph = B3(3, t); J.pose(ph, qx(-.25 + os_(t, .04)) @ qy(os_(t, .05, 1.)) @ qz(.4 + os_(t, .10, 2.)), (os_(t, .05), 0, 1.75 + bob(ph, .05)), onde=B3(2, t))
elif P_ == 'dessus':   # elle se laisse descendre, tentacules étalés en étoile
    J = Meduse(1.)
    def pose(t): J.pose(.62, qx(.10 + os_(t, .05)) @ qy(os_(t, .06, 1.2)) @ qz(.2 + os_(t, .06)), (os_(t, .06), 0, 2.0 + os_(t, .05, 2.)), onde=B3(1, t), amp=.25 + .10 * math.sin(TAU * t / T3), calme=.92)
elif P_ == 'petite':
    J = Meduse(.80)
    def pose(t): ph = B3(4, t); J.pose(ph, qy(.20 + os_(t, .05)) @ qz(.35 + os_(t, .10, 1.)), (-1.3 + os_(t, .10), -.3, 2.35 + bob(ph, .04) + os_(t, .06, 2.)), onde=B3(2, t))
elif P_ in ('polype', 'bourgeon'):
    g = np.random.default_rng(12); LP = [(q * math.cos(a), q * math.sin(a) * .8, .50 + .75 * g.random(), g.random(), g.normal()) for _ in range(26) for a, q in ((6.28 * g.random(), .12 + .95 * g.random() ** .8),)]
    if P_ == 'bourgeon': LP = [(-.05, 0, .98, .2, .25), (-.62, .35, .80, .6, -.4), (.70, .55, .92, .8, .5), (-.28, .95, 1.15, .4, -.2), (1.15, 1.1, .7, .1, .4), (-1.2, .9, .9, .9, -.3), (.35, 1.6, 1.1, .3, .2)]
    CO = Colonie(LP, 20); MJ = Matieres('j'); opacite(MJ.CL, .05, .75); opacite(MJ.SU, .03, .4); MB = Matieres('b'); opacite(MB.CL, .16, .75); BO_ = []   # bourgeons : petites méduses encore fermées, sous les polypes
    for i in range(len(LP)):
        for k in range((3 if i == 0 else 2) if P_ == 'bourgeon' else (i * 7 % 3)): a = (-.5 if P_ == 'bourgeon' else 6.28 * g.random()) + 2.3 * k; R_ = .055 + .035 * g.random(); BO_.append((i, k, a, R_, bosse('bourg', (R_, R_, R_ * 1.15), MB.CL, None, (0, 0, 0)), bosse('coeur', (R_ * .45, R_ * .45, R_ * .6), MB.ES, None, (0, 0, 0))))
    PD = Tuyaux(None, CO.MT, 8, 6)
    def bourgeons(w, sauf=()):
        L = []
        for i, k, a, R_, o, c in BO_: b = CO.tete(i, w) + V3(0, 0, -.27 - .055 * k); d = V3(math.cos(a), math.sin(a), .25); e = b + d * (.05 + R_) ; o.location = c.location = tuple(e); q = 1 + .03 * math.sin(2 * w + k + i); o.scale = (q, q, 1); L.append(([tuple(b), tuple(b + d * .03), tuple(b + d * .06)], ([0, 1], [.010, .008]), (1, 1)))
        PD.pose(L, lambda V, u, k: T1((.55, .34, .24), len(V)))
    if P_ == 'polype':
        J = Meduse(.22, 12, MJ, 3, True); J2 = Meduse(.22, 12, MJ, 5, True); J3 = Meduse(.62, 60, None, 6)
        def pose(t): w = TAU * t / T3; CO.pose(w); bourgeons(w); p = B3(6, t); J.pose(p, qy(.35 + os_(t, .1)) @ qz(.4), (1.02 + os_(t, .10), .3, 1.72 + bob(p, .03) + os_(t, .08, 1)), onde=B3(3, t)); p = B3(6, t, .4); J2.pose(p, qy(-.3 + os_(t, .1, 2)) @ qz(1.), (-1.12 + os_(t, .08, 2), -.2, 1.50 + bob(p, .03) + os_(t, .07)), onde=B3(3, t)); p = B3(4, t, .2); J3.pose(p, qy(.2) @ qz(.4), (-1.72 + os_(t, .06), 4.2, 1.80 + bob(p, .05)), onde=B3(2, t))
    else:
        K = .23; J = Meduse(K, 10, MJ, 3, True)
        def pose(t):   # une petite méduse, tenue par le sommet, bat, tire, se détache, se redresse et s'en va
            w = 1.6 * t; CO.pose(w); bourgeons(w); L0 = 1.35; b = CO.tete(0, w) + V3(.06, -.10, -.22); k = lisse(L0, L0 + .6, t); u = max(0., t - L0); ph = 1.9 * t + .1; a = -1.25 + .10 * math.sin(6 * t) * (1 - k) + 1.60 * lisse(L0 + .1, L0 + 1.3, t); ax = V3(math.sin(a), 0, math.cos(a)); H = .88 * K; c = b - V3(-.95, 0, .3) * H * .5
            c = c + V3(.34 * lisse(0, .8, u) * min(u, .8) + .10 * u, -.10 * u, -.05 * lisse(0, .7, u) + .115 * max(0, u - .5) ** 1.7 + bob(ph, .02) * k + .018 * float(bat(ph)) * (1 - k)); J.pose(ph, qy(a) @ qz(.4), tuple(c - ax * H * .5), onde=1.3 * t, amp=.45 + .55 * k)
elif P_ == 'vieille':   # flétrie, elle bat faiblement et s'enfonce
    J = Meduse(1., 78)
    def pose(t): ph = .62 * t + .1; a = .62; J.pose(ph, qy(-.45 - .22 * t / 3 + .06 * math.sin(1.7 * t)) @ qx(.12 * math.sin(1.1 * t)) @ qz(.3 + .1 * t), (.35 - .10 * t, 0, 2.15 - .20 * t + .03 * float(bat(ph))), onde=.35 * t, amp=.35, age=a, calme=.25)
elif P_ == 'coule':
    J = Meduse(1., 78); Z0 = float(relief(0, 0))
    def pose(t): d = 2.9; k = min(1, t / d); z = 2.35 * (1 - k) ** 1.15; r = lisse(2.7, 3.5, t); J.pose(.2, qy(.55 + .25 * math.sin(1.8 * t) * (1 - r) + .35 * r) @ qx(.2 * math.sin(1.3 * t + 1) * (1 - r)) @ qz(.4), (-.35 * (1 - k) + .12 * math.sin(2 * t) * (1 - k) - .30 * r * .6, 0, Z0 + .34 + z - .04 * r), onde=.4 * t, amp=.15, age=.72 + .1 * r, calme=.55 * (1 - r) + .30 * r)
elif P_ in ('boule', 'repousse'):
    J = Meduse(1., 78); Z0 = float(relief(0, 0))
    if P_ == 'repousse':
        J.t0 = 0; LP = []; ST = []
        for x, y, H, j, k in ((-.10, -.10, .92, .2, .1), (.62, -.15, .62, .5, .5), (-.70, .05, .70, .8, -.4), (.25, .45, 1.10, .3, .2), (-.42, .55, .95, .65, -.1), (1.05, .35, .72, .15, .3), (-1.15, .45, .60, .4, -.4)): z = float(relief(x, y)); LP.append((x, y, H, j, k, (x, y, z - .03)) if abs(x) > .2 else (x, y, H, j, k, (x, y, Z0 + .34))); ST.append((x, y))
        CO = Colonie(LP, 18); DB = [.35, .9, 1.05, .6, 1.3, 1.7, 1.8]; SO = Tuyaux(None, CO.MT, 30, 8); pou = lambda t, i: lisse(DB[i], DB[i] + 2.1, t)
    def pose(t):
        if P_ == 'boule': b = lisse(.9, 3.1, t); J.pose(.2 , qy(.90 * (1 - b)) @ qz(.4), (-.18 * (1 - b), 0, Z0 + .30 * (1 - b) + .0 * b - .10 * b + .008 * math.sin(5 * t)), onde=.3 * t, amp=.15, age=.82 + .10 * lisse(0, 1.2, t), boule=b, calme=.30)
        else:
            J.pose(.2, qz(.4), (0, 0, Z0 - .10 - .10 * lisse(1.2, 3.8, t)), amp=.15, age=.92, boule=1.); w = 1.4 * t; CO.pose(w, lambda i: pou(t, i)); L = []
            for i, (x, y) in enumerate(ST):
                k = lisse(DB[i] - .8, DB[i] + .3, t); q = np.linspace(0, max(.02, k), 6); L.append(([(x * u + .10 * math.sin(4 * u + i) * u * (1 - u), y * u + .12 * math.sin(3 * u + 2 * i) * u * (1 - u), float(relief(x * u, y * u)) + .014) for u in q], ([0, .9, 1], [.020, .015, .008]), (1, 1)))
            x, y = ST[0]; h = .02 + .035 * pou(t, 0); L.append(([(0, 0, Z0 + .05), (x * .8, y * .6, Z0 + .22), (x, y, Z0 + .33), (x + .016 * h, y, Z0 + .33 + h)], ([0, .9, 1], [.0155, .0155, .013]), (1, 1)))   # pied de la tige centrale, ancré dans la boule qui s'affaisse
            SO.pose(L, lambda V, u, k: T1((.50, .30, .19), len(V)))
elif P_ == 'cell':   # tissu vu au microscope : chaque noyau adulte s'éclaircit, certains se divisent
    g = np.random.default_rng(3); MEM_ = m_gelee('membrane', (.95, .66, .58), (1., .50, .38), .03, .60, 2.8, .16); NOY = realiste(alpha_attr('noyau', .4, .92, .40, None, Subsurface_Weight=.3), 5, 18, 14, .4, .4); GRA = matiere('granule', (.95, .55, .30), .4); GRA.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .5, .25, 1); GRA.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .25; CE = []
    for lay, (yy, n) in enumerate(((0., 0), (1.5, 1))):
        for i in range(-6, 7):
            for j in range(-4, 5):
                x, z = (i + .5 * (j % 2) + .4 * n) * 1.04 + .10 * g.normal(), j * .90 + .10 * g.normal()
                if abs(x) > 3.1 + .35 * yy or abs(z) > 1.95 + .2 * yy: continue
                R_ = .60 + .05 * g.normal(); V, F = calotte(1., 36, 24, math.pi); W = V * (1 + .05 * bruit(V, 1.8, 9 * g.random()))[:, None]; o = maille_np('cell', W * R_, np.array(F), MEM_); f = 1.0 * g.random() + .22 * abs(x + 3) ; N_ = []
                for c in (0, 1): V2, F2 = calotte(1., 24, 16, math.pi); V2 = V2 * (1 + .07 * bruit(V2, 2.2, i + 3 * j))[:, None]; n_ = maille_np('noyau', V2, np.array(F2), NOY); repos(n_, V2 * .4 + V3(i, j, lay)); couleurs(n_, T1((.6, .1, .05), len(V2))); N_.append(n_)
                gr = [bosse('gran', (.018 + .022 * g.random(),) * 3, GRA, None, (0, 0, 0)) for _ in range(9 if lay == 0 else 0)]; CE.append((o, W * R_, V3(x, yy + .10 * g.normal(), z), R_, f, g.random() < .42, g.random() * 6.28, N_, gr, g.normal(size=(len(gr), 3))))
    def pose(t):
        for o, W, c, R_, f, div, an, N_, gr, jg in CE:
            c = c + V3(.03 * math.sin(1.1 * t + an), 0, .03 * math.cos(.9 * t + 2 * an)); k = lisse(f, f + 1.1, t); s = lisse(f + .5, f + 2.0, t) if div else 0.; d = V3(math.cos(an), 0, math.sin(an)); x = W @ d; V = W + np.outer(x, d) * .28 * s; r2 = np.linalg.norm(V - np.outer(V @ d, d), axis=1, keepdims=True); V = V - (V - np.outer(V @ d, d)) * (.34 * s * np.exp(-(x / (.22 * R_)) ** 2))[:, None]; maj(o, V); o.location = tuple(c); rn = .235 * (1 - .16 * s)
            for n_, e in zip(N_, (1, -1)): n_.location = tuple(c + d * e * .30 * s); n_.scale = (rn * (1 if e > 0 or s > 0 else .96),) * 3; n = len(n_.data.vertices); couleurs(n_, T1(V3(.62, .10, .035) * (1 - k) + V3(.16, .62, .72) * k, n))
            for q, v in zip(gr, jg): v = v / np.linalg.norm(v) * R_ * .72; b = .5 * t + an; q.location = tuple(c + V3(v[0] * math.cos(b) - v[2] * math.sin(b), v[1], v[0] * math.sin(b) + v[2] * math.cos(b)))
elif P_ == 'tortue':   # la tortue surgit du bleu, ouvre le bec, avale la méduse et passe
    TO = Tortue(9.); J = Meduse(1.5, 60); pj = V3(-4.5, -2.0, 31.4)
    def pose(t):
        L0 = 2.05; v = 9.2; x = pj[0] + 6.2 + v * (L0 - t) * (1. if t < L0 else .75); yaw = math.pi + .42 - .10 * t; q = qz(yaw) @ qy(-.05 + .05 * math.sin(1.5 * t)); av = V3(math.cos(yaw), math.sin(yaw), 0); c = pj + V3(0, 0, .8) - av * (6.2 + v * (L0 - t) * (1. if t < L0 else .8)); ph = 1.5 * t; TO.pose(tuple(c), q, .42 * t + .1, E(t, (1.05, 0), (1.80, 1), (2.02, 1), (2.32, 0)))
        a = lisse(1.75, 2.10, t); g_ = 1.5 * (1 - .999 * lisse(2.10, 2.16, t)); J.r.scale = (g_,) * 3; J.pose(ph, qy(.2 - 1.1 * a) @ qz(.4), tuple(pj + V3(.9 * a + .0, .3 * a, .15 * t + bob(ph, .06) - .1 * a)), onde=.7 * t)
elif P_ == 'remonte':
    J = Meduse(1.); J2 = Meduse(.7, 56, J.M, 8); J3 = Meduse(.6, 48, J.M, 11)
    def pose(t): ph = 1.15 * t + .8; h = .36 * t + bob(ph, .06) - .5; i = .16 + .06 * math.sin(.9 * t); J.pose(ph, qy(i) @ qx(-.12) @ qz(.3 + .14 * t), (-.35 + math.sin(i) * h, 0, 2.0 + h), onde=.58 * t); p2 = 1.35 * t; h = .30 * t + bob(p2, .04); J2.pose(p2, qy(-.25) @ qz(.5 + .1 * t), (2.5 - .25 * h, 3.0, 3.6 + h), onde=.65 * t); p2 = 1.45 * t + .5; h = .28 * t + bob(p2, .04); J3.pose(p2, qy(.3) @ qz(1.), (-3.3 + .3 * h, 5.0, 5.6 + h), onde=.7 * t)
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
camera(PC, dict(tortue=(4, 75), petite=(2, 34), cell=(2, 12), banc=(3, 24)).get(P_, (1.5, 20)))
def pose_(t):
    sc.cycles.transparent_max_bounces = 14; pose(t)
    if len(bpy.data.objects) != pose_.n: ACTEURS.extend(o for o in bpy.data.objects if o.name not in AVANT and o not in ACTEURS); pose_.n = len(bpy.data.objects)
pose_.n = -1; pose_(0.)   # crée tout de suite les tubes, pour que le décor et le cadre les connaissent
rendu(pose_, ACTEURS)
