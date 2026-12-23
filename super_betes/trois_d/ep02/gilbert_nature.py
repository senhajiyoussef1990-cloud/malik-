# Gilbert au naturel : uniquement des comportements d'opossum réels (exécuté à la fin de gilbert.py quand le plan commence par n_)
import foret
from vraipeau import bruit as _br_
W2_ = foret.W2; HV = PC.get('hv', 1.)
def relief(x, y):
    x_, y_ = np.asarray(x, float), np.asarray(y, float); B = W2_(x_, y_); h = (.10 * foret.bruit(B, .38, 3) + .022 * foret.bruit(B, 1.5, 5)).reshape(x_.shape); plat = np.ones(x_.shape)
    for a, b, r in PC['co']: plat = plat * lisse(.7, 1.5, np.sqrt(((x_ - a) / r) ** 2 + ((y_ - b) / (r * .62)) ** 2))
    h = h * (.22 + .78 * plat) + .05 * np.clip(y_ - 5, 0, 12)
    return h if PC['l'] != 'route' else h * lisse(1.15, 2.6, y_)
rq = np.random.default_rng(PC['s']); FV_, FO_, RA_, dc_, la_, C0_ = foret.decor(PC, PC['l'], PC['m'], PC['co'], relief, rq)
for u, v, d, n, R, t in PC.get('dev', ()): devant(u, v, d, n, R, t, FO_[:2] + RA_[:3], rq, PC['f'])

main_rose_ = main_rose
M_PR = foret.realiste(matiere_attr('peau_rose', .52, Subsurface_Weight=.18, Subsurface_Radius=(.05, .02, .015), Specular_IOR_Level=.4), 4, 34, 260, .16, .30, rug=.50)
def main_rose(parent, taille=1., pied=False):   # peau rose nue : plis aux articulations, coussinets, teinte inégale
    if 'main' not in SPH: SPH['main'] = main_rose_(parent, 1.) and SPH['main']
    dg = [(-.075, -.02, -.75, .10), (-.045, -.085, -.28, .135), (0, -.10, 0, .145), (.045, -.085, .28, .135), (.075, -.02, .75, .10)]; V, F = SPH['main']; V = V.copy(); e = vide('main', parent); c = np.tile([.66, .315, .285], (len(V), 1)) * (1 + .22 * bruit(V, 26, 1) + .12 * bruit(V, 70, 3))[:, None]
    for x, y, a, l in dg:   # deux plis par doigt, bout plus pâle
        u = V3(math.sin(a), -math.cos(a), 0); p = (V - V3(x, y, 0)) @ u; q = np.linalg.norm((V - V3(x, y, 0))[:, :2] - p[:, None] * u[:2], axis=1); d = np.exp(-(q / .034) ** 2) * (p > .01)
        for r in (.36, .44, .72, .80): k = d * np.exp(-((p - r * l) / .0045) ** 2); V[:, 2] -= .0045 * k * np.sign(V[:, 2] + 1e-6); c *= (1 - .35 * k)[:, None]
        c = mix(c, np.array([.80, .50, .45]), .6 * d * lisse(.80 * l, 1.05 * l, p))
    c = mix(c, np.array([.40, .22, .21]), .55 * lisse(.03, .13, V[:, 1])); foret.peau('main_m', V * taille, F, c, e, M_PR)
    for x, y, a, l in dg: g = griffe(e); u = V3(math.sin(a), -math.cos(a), 0); g.location = (V3(x, y, 0) + u * (l + .012) + V3(0, 0, -.018)) * taille; g.rotation_euler = (.5, 0, a); g.scale = (.62 * taille,) * 3; g.data.materials[0] = M_OS
    return e
AVANT = set(o.name for o in bpy.data.objects); GQ = None
if 'Q' in ACT:
    Q_ = Quad(SP_G); GQ = tete_gilbert(None); QT = maille('queue_g', tuyau([(0, .5, .2), (0, 1, .1), (1, 1, .1), (1, 0, .1)], ([0, 1], [.1, .03])), f_tuyau(), M_QUEUE); teinte_queue(QT)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'renard.py')).read())
R_ = Renard() if 'R' in ACT else None
FIL = maille('fil', tuyau([(0, 0, 0), (0, 0, -.1), (0, 0, -.2)], ([0, 1], [.01, .01]), 16, 8), f_tuyau(16, 8), M_BAVE) if PC.get('bave') else None; GF = bosse('goutte', (.020,) * 3, M_BAVE, None, (0, 0, -5)) if FIL else None
MCH = []
if PC.get('mouches'):   # vraies mouches, à l'échelle : corps, tête rouge, ailes transparentes
    M_MO_ = matiere('mouche', (.012, .013, .016), .3, Coat_Weight=.5); M_TM = matiere('tmouche', (.16, .020, .012), .35); M_AI = matiere('aile_m', (.55, .55, .52), .15, Transmission_Weight=.85, Alpha=.45)
    for k in range(PC['mouches']):
        e = vide('mouche'); bosse('mc', (.017, .030, .016), M_MO_, e, (0, 0, .018)); bosse('mt', (.015, .010, .013), M_TM, e, (0, -.034, .020)); AI = [bosse('ma', (.010, .032, .0012), M_AI, e, (c * .014, .022, .030), (.12, 0, c * .45)) for c in (-1, 1)]
        for c in (-1, 1):
            for y in (-.016, 0, .016): tube('mp', [V3(c * .010, y, .014), V3(c * .028, y * 1.6, .020), V3(c * .038, y * 2.2, .0)], .0013, M_MO_, e)
        MCH.append((e, AI, 6.28 * rq.random(3)))
def vole(t):   # elles tournent, se posent sur le pelage, repartent
    if not MCH: return
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); BASE = V3(-.55, -.35, .72)
    for k, (e, AI, g_) in enumerate(MCH):
        x = -1.15 + .42 * k + .10 * math.sin(g_[0]); y = -.12 - .22 * math.sin(g_[1]); ok, p, n, _ = Q_.C.obj.ray_cast(Q_.C.obj.matrix_world.inverted() @ Vector((x, y - .0, 2.)), Q_.C.obj.matrix_world.inverted().to_3x3() @ Vector((0, 0, -1))); po = np.array(Q_.C.obj.matrix_world @ p) + V3(0, 0, .055) if ok else V3(x, y, .55)
        per = 3.1 + .5 * k; u = (t / per + g_[2] / 6.28) % 1; vol = E(u, (0, 0), (.08, 1), (.52, 1), (.60, 0)); a = 6.28 * (u * 2.3) + g_[0]; fl = po + V3(.55 * math.cos(a) + .12 * math.sin(11 * t + k), .40 * math.sin(a) - .15, .34 + .22 * math.sin(1.7 * a) + .04 * math.sin(17 * t + k)); q = po * (1 - vol) + fl * vol; e.location = q; e.rotation_euler = (.25 * vol, .2 * math.sin(9 * t + k) * vol, g_[1] + (a if vol > .5 else .25 * math.floor(t * 3 + k)))
        for c, o_ in zip((-1, 1), AI): o_.rotation_euler = (.12, c * (.9 * math.sin(210 * t + k) * vol), c * (.45 + .9 * vol))
ACTEURS = [o for o in bpy.data.objects if o.name not in AVANT]
wv = lambda p, t=0: 2 * math.pi * t / p
M3 = lambda ax, a: np.array(Matrix.Rotation(a, 3, ax))
def oreilles(t, *b):   # petits sursauts d'oreille, chacune à son tour
    return max([0] + [t - x for x in b if 0 <= t - x < .5])
def quatre(t, dep, cap, vit, tl=(0, -1.10, .80), rot=(0, 0, 0), qh=.0, **ex):   # à quatre pattes
    Q_.pose(t, dep, cap, vit, None); T = GQ['T']; w = Q_.w; T.scale = (.80,) * 3; T.location = Q_.monde(tl); T.rotation_mode = 'XYZ'; M = Euler((0, 0, Q_.CAP + Q_.lac)).to_matrix() @ Euler(rot).to_matrix(); T.rotation_euler = M.to_euler(); GQ['langue_sol'] = None; expression(GQ, t, **ex)
    b = 0 if vit else .35 * math.sin(.9 * t); P = [Q_.monde(p) for p in ((0, .92, .70), (.05 * math.sin(w), 1.30, .58), (.14 * math.sin(w - .7) + .12 * b, 1.75, .34 + qh), (.20 * math.sin(w - 1.4) + .28 * b, 2.25, .17 + 1.3 * qh), (.24 * math.sin(w - 2.1) + .42 * b, 2.72, .15 + 1.2 * qh))]; bouge(QT, tuyau(P, ([0, .1, .4, .75, 1], [.105, .092, .066, .040, .015])))
def allonge(t, a, pos=(0, 0), lacet=0., souffle=1., amp=.030, tete=(0, 0, 0), dpos=(0, 0, 0), patte=None, affaisse=0., queue_=0., leve=0., rup=(0, 0, 0), **ex):
    """a = 0 debout (tête vers la gauche), a = 1 couché sur le flanc, ventre vers la caméra ; même squelette que la marche"""
    sp = SP_G; s = Q_; k = a; aff = affaisse * (1 - k); zc = .60   # le corps tourne autour de son axe
    R = M3('Z', lacet) @ M3('X', -math.pi / 2 * k * .96) @ M3('Z', -math.pi / 2); re = math.sin(2 * math.pi * t / 2.4) * souffle; V = s.V.copy(); y = V[:, 1]
    courbe = lambda y: -.105 * k * np.clip(np.abs(y) - .15, 0, 9) ** 1.7   # le dos s'arrondit
    V[:, 0] *= 1 + amp * re * np.exp(-((y - .15) / .55) ** 2); V[:, 2] = zc + (V[:, 2] - zc) * (1 + .5 * amp * re * np.exp(-((y - .15) / .55) ** 2)) + courbe(y)
    fl = -.315; dessous = np.clip(fl - V[:, 0], 0, 1); V[:, 0] += k * dessous * .72; V[:, 2] += k * np.sign(V[:, 2] - zc) * dessous * .20   # le flanc s'écrase au sol
    s.C.pose(V); g = float(relief(pos[0], pos[1])); haut = (1 - k) * (sp['haut'] - aff) + k * (.335 - zc * 0); O = V3(pos[0], pos[1], g + haut) - R @ V3(0, 0, zc * k); s.q.rotation_mode = 'XYZ'; s.q.location = O; s.q.rotation_euler = Matrix(R).to_euler(); W_ = lambda p: O + R @ V3(*p)
    lie = {(0, 1): (-.27, -.80, .10), (1, 1): (-.02, -.62, .05), (0, 0): (-.27, .42, -.02), (1, 0): (-.06, .66, -.10)}   # pattes molles
    for J, e_, x, y, z, f, av in s.J:
        c = int(x > 0); st = V3(x * .95, y - .03 + (.10 if x > 0 else -.05) * sp['ec'], aff + .0); lo_ = V3(*lie[(c, av)]); 
        if patte and patte[0] == (c, av):   # la patte vient frotter un point du museau, sans s'étirer au-delà de sa longueur
            h = V3(-.060 * k, -1.10, .80 - .22 * k - aff * .3) + V3(*dpos) + np.array(Euler(tuple(V3(.30, .85, .0) * k + V3(*tete))).to_matrix()) @ (V3(*patte[1]) * .80); u_ = h - V3(x, y, z); u_ *= min(1, 1.0 / np.linalg.norm(u_)); lo_ = lo_ * (1 - patte[2]) + (V3(x, y, z) + u_ - V3(0, .04, 0)) * patte[2] + V3(0, 0, -.16) * math.sin(math.pi * patte[2])
        lo = st * (1 - k) + lo_ * k; a_ = V3(x, y, z + float(courbe(np.array(y)))); mi = (a_ + lo) / 2 + (1 - k) * V3(0, sp['ec'] * .08 if av else -sp['ec'] * .16, .02) + k * V3(-.03, .13 if av else -.15, .02) + aff * V3(np.sign(x) * .22, 0, 0); lo2 = lo + V3(0, .04, sp['zp'] * (1 - k)); J.pose(membre(a_, mi, lo2, sp['ra'] if av else sp['rr'])); av_ = lo2 - mi; av_ /= np.linalg.norm(av_)
        d0 = V3(0, -1, 0) * (1 - k) + k * (av_ + V3(-.35, -.10, -.15)); up = V3(0, 0, 1) * (1 - k) + k * (V3(.25, -1., .25) if av else V3(.25, -.9, .35)); e_.rotation_mode = 'XYZ'; e_.rotation_euler = (Matrix(R) @ repere(d0, up)).to_euler(); p = W_(lo2 - V3(0, .04, sp['zp'] * (1 - k)) + k * av_ * .02); p[2] = max(p[2], float(relief(p[0], p[1])) + .055 * k); e_.location = p
    T = GQ['T']; tl = V3(-.060 * k, -1.10, .80 - .22 * k - aff * .3) + V3(*dpos); T.scale = (.80,) * 3; T.location = W_(tl) + V3(0, 0, .006 * re); T.rotation_mode = 'XYZ'; M = Matrix(R) @ Euler(tuple(V3(.30, .85, .0) * k + V3(*tete))).to_matrix(); M = M.to_quaternion().slerp((Matrix(M3('Z', lacet - math.pi / 2)) @ Euler(rup).to_matrix()).to_quaternion(), leve).to_matrix() if leve > 0 else M; T.rotation_euler = M.to_euler(); gr = np.array(M.transposed() @ Vector((0, 0, -1))); Mn = np.array(M); loc_ = np.array(T.location)
    def langue_sol(P, L):   # la langue sort par le côté de la gueule et se pose par terre
        p0 = loc_ + Mn @ (V3(.0, -.66, -.205) * .80); D_ = Mn @ V3(0, -1, 0); D_ = V3(D_[0], D_[1], 0) * (1 - .72 * k) + V3(0, -1, 0) * .95 * k; D_ /= np.linalg.norm(D_); Q = [p0]
        for i, (u, z) in enumerate(((.14, .025), (.27, .02), (.40, -.05), (.51, -.13))): q = p0 + D_ * u * L / 1.5 * 1.15 + V3(-.035 * i, 0, z + .006 * math.sin(2.618 * t)); q[2] = max(q[2], float(relief(q[0], q[1])) + .040 - .004 * i); Q.append(q)
        return [Mn.T @ (q - loc_) / .80 for q in Q]
    GQ['langue_sol'] = langue_sol if ex.get('langue', 0) > .01 else None; expression(GQ, t, grav=gr, **ex)
    P = [W_((0, .92, .70 - .10 * k)), W_((0, 1.28, .56 - .16 * k))]; b1 = P[1]; sens = R @ V3(0, 1, 0); la = R @ V3(0, 0, 1) * k + V3(0, 1, 0) * (1 - k); la[2] = 0
    for i, (u, v) in enumerate(((.42, -.10), (.92, -.05), (1.40, .16))): q = b1 + sens * u + la * (v - .55 * k * (i + 1) / 3 * u) * (1 + queue_); q[2] = float(relief(q[0], q[1])) + (.12 - .03 * i) * (1 - k) + .062 - .014 * i; P.append(q)
    P[1][2] = max(P[1][2], float(relief(P[1][0], P[1][1])) + .10); bouge(QT, tuyau(P, ([0, .1, .4, .75, 1], [.105, .092, .066, .040, .015]))); s.w = 0
MOU = dict(sortie=(-.02, -.20, -.13), langue=1.5, ouvre=.24, vitreux=1, clig=.36)
def bave(t, per=2.6):   # un filet de salive s'allonge, une goutte tombe
    bpy.context.view_layer.update(); M = GQ['T'].matrix_world; b = np.array(M @ Vector(GQ['bout'])); k = (t % per) / per; L = .02 + .10 * lisse(0, .74, k); z0 = float(relief(b[0], b[1])) + .03; q_ = max(0, (k - .76) * per); z = b[2] - L - 4.5 * q_ * q_; GF.location = (b[0], b[1], z) if z > z0 else (0, 0, -5); e = V3(b[0], b[1], max(z0, b[2] - L * (1 - lisse(.76, .86, k)) - .01)); bouge(FIL, tuyau([b, (b + e) / 2 + V3(.002, 0, 0), e], ([0, .5, 1], [.010, .004, .007]), 16, 8, up=(0, 1, 0)))
def pose(t):
    w = 2 * math.pi * t / SP_G['cycle']; P = {'dessusn': 'dessus', 'grosn': 'gros', 'degoutn': 'degout'}.get(PLAN[2:], PLAN[2:])
    if P == 'marche': quatre(t, PC['dep'], PC['cap'], 1.05, tl=(.015 * math.sin(w), -1.10, .72 + .02 * math.sin(2 * w - .5)), rot=(.26 + .03 * math.sin(2 * w - .8), .05 * math.sin(w), .06 * math.sin(w)), clig=cli(t, 1.1, 3.6), oreille=oreilles(t, 2.2), lat=.3 * math.sin(9 * t))
    elif P == 'portrait': s_ = math.sin(wv(.30, t)) * E(t, (.4, 0), (.7, 1), (1.7, 1), (2.0, .15), (3.0, .15), (3.2, 1)); quatre(t, PC['dep'], PC['cap'], 0, tl=(0, -1.12, .83 + .008 * s_), rot=(.02 + .015 * s_ + .04 * math.sin(1.1 * t), .04 * math.sin(.8 * t), -.26 + E(t, (1.9, 0), (2.25, .30), (3.6, .30), (4.0, 0))), clig=cli(t, 1.9, 3.7), lat=.30 * s_, plisse=.06 + .07 * s_, oreille=oreilles(t, 1.0, 2.9))
    elif P in ('mort', 'morts', 'mortn', 'route', 'flanc', 'dessus', 'arriere', 'mouches'): allonge(t, 1., (0, 0), PC.get('lac', 0.), .7, **MOU)
    elif P in ('gros', 'routeg'): allonge(t, 1., (0, 0), PC.get('lac', 0.), .7, oreille=oreilles(t, 2.0), **MOU); FIL and bave(t)
    elif P == 'nez':   # il est « mort »… son nez le démange : le museau frémit, il rentre la tête et le frotte deux fois de la patte, puis plus rien
        g = E(t, (1.5, 0), (2.1, 1), (3.40, 1), (4.0, 0)); f = math.sin(wv(.64, t - 2.1)) * (2.1 < t < 3.38); fr = E(t, (.7, 0), (.95, 1), (1.6, 1), (2.0, .4), (3.3, .4), (3.6, 0)); allonge(t, 1., (0, 0), 0., .7, patte=((1, 1), (.10, -.74 + .16 * f, .02), g), tete=(.62 * g + .05 * f * g, -.15 * g, .012 * math.sin(38 * t) * fr), dpos=(.21 * g, .10 * g, -.02 * g), plisse=.45 * fr, lat=1.6 * math.sin(30 * t) * fr, oreille=oreilles(t, .8), **dict(MOU, langue=1.5 - 1.3 * g, vitreux=1 - .4 * g, clig=.36 + .5 * g))
    elif P == 'oeil':   # la voie est-elle libre ? l'œil bouge, l'oreille tourne ; non, on attend encore
        o_ = E(t, (.7, 0), (.95, 1), (3.2, 1), (3.5, 0)); allonge(t, 1., (0, 0), 0., .7, oreille=oreilles(t, .35, 1.7, 2.6), **dict(MOU, vitreux=1 - o_, clig=max(.36 - .16 * o_, cli(t, .72, 2.1)), lx=E(t, (1.0, 0), (1.15, .40), (1.75, .40), (1.9, -.35), (2.7, -.35), (2.85, 0)), lz=.10 * o_))
    elif P == 'profil':   # nez au vent
        s_ = math.sin(wv(.24, t)) * E(t, (.2, 0), (.5, 1), (1.5, 1), (1.8, .1), (2.3, .1), (2.5, 1)); m_ = E(t, (0, 0), (1.2, 1), (2.6, 1), (3.8, .2)); quatre(t, PC['dep'], PC['cap'], 0, tl=(0, -1.10, .84 + .05 * m_), rot=(.10 - .26 * m_ + .012 * s_, .03 * math.sin(.9 * t), .10 * math.sin(.7 * t)), clig=cli(t, 1.65, 3.4), lat=.5 * s_, plisse=.08 + .09 * s_, oreille=oreilles(t, 1.3))
    elif P == 'queue': quatre(t, PC['dep'], PC['cap'], .80, tl=(0, -1.10, .74), rot=(.22, 0, 0))
    elif P == 'fouille':   # il remue les feuilles du museau et gratte
        w2 = wv(1.7, t); quatre(t, PC['dep'], PC['cap'], 0, tl=(.05 * math.sin(w2 * .5), -1.10 - .04 * math.sin(w2), .60 + .035 * math.sin(w2 + 1)), rot=(.62 + .10 * math.sin(w2), .10 * math.sin(.5 * w2), .20 * math.sin(.5 * w2 + .6)), clig=cli(t, .9, 2.8), lat=.6 * math.sin(11 * t), plisse=.10 + .10 * math.sin(11 * t), oreille=oreilles(t, 1.9), ouvre=.05 * max(0, math.sin(6 * t)) * (t % 3.4 > 2.2))
    elif P == 'gueule':   # menace : gueule grande ouverte, immobile, souffle rauque
        o_ = E(t, (.35, 0), (.95, 1.)); ha = math.sin(wv(1.15, t)) * o_; quatre(t, PC['dep'], PC['cap'], 0, tl=(0, -1.06, .82 + .02 * o_ + .006 * ha), rot=(-.04 - .16 * o_ + .012 * ha, .02 * math.sin(t), PC.get('lace', -.1) + .05 * math.sin(.8 * t)), ouvre=.92 * o_ + .03 * ha, peur=.25 * o_, plisse=.35 * o_, clig=cli(t, .35, 3.2))
    elif P == 'recule':   # il referme la gueule et recule, ramassé
        f_ = E(t, (.7, 1), (1.5, 0)); quatre(t, PC['dep'], PC['cap'], -.55, tl=(.01 * math.sin(w), -1.05, .74), rot=(.06 - .16 * f_, .03 * math.sin(w), .08 * math.sin(.9 * t)), ouvre=.80 * f_, peur=.45, clig=cli(t, 1.7, 3.0), oreille=oreilles(t, 2.1))
    elif P == 'chute':   # il se fige, ses pattes cèdent, il bascule sur le flanc
        af = E(t, (.55, 0), (1.35, .20)); a = E(t, (1.10, 0), (1.85, 1)); a += .035 * math.exp(-max(0, t - 1.75) * 6) * math.sin(max(0, t - 1.75) * 15) * (t > 1.75); l_ = E(t, (1.5, 0), (2.4, 1)); v = E(t, (.3, 0), (1.2, 1)); allonge(t, min(a, 1.02), (0, 0), 0., 1 - .4 * v, affaisse=af, ouvre=.24 * E(t, (.9, 0), (1.9, 1)), langue=1.5 * l_, vitreux=v, clig=.36 * v)
    elif P == 'reveil':   # d'abord les oreilles, puis l'œil, la tête se lève, écoute ; il se remet sur ses pattes
        v = E(t, (.9, 1), (1.5, 0)); l_ = E(t, (1.5, 1), (1.9, 0)); h_ = E(t, (1.9, 0), (2.5, 1)); a = E(t, (3.5, 1), (4.35, 0)); re = h_ * a; allonge(t, a, (0, 0), 0., .7 + .3 * h_, affaisse=E(t, (4.0, .18), (4.8, 0)), leve=h_, rup=(-.06 * h_, .10 * a, .55 * a + .35 * math.sin(1.5 * (t - 2.2)) * E(t, (2.3, 0), (2.8, 1), (5.4, 1), (6, .3))), dpos=(.34 * re, .06 * re, -.10 * re), langue=1.5 * l_, ouvre=.24 * l_, vitreux=v, clig=max(.36 * v, cli(t, 2.7, 3.6, 4.9)), oreille=oreilles(t, .3, .95, 2.6, 3.1), lat=.4 * math.sin(14 * t) * h_)
    elif P in ('loin', 'route2', 'vient'): quatre(t, PC['dep'], PC['cap'], 1.05, tl=(.015 * math.sin(w), -1.10, .74 + .02 * math.sin(2 * w - .5)), rot=(.20 + .03 * math.sin(2 * w - .8), .05 * math.sin(w), .05 * math.sin(w)), clig=cli(t, 1.4, 3.3), oreille=oreilles(t, 1.2))
    elif P in ('renard', 'renardg'): x_, y_, c_ = PC['ren']; k = E(t, (1.4, 0), (1.9, 1)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.62, 2.72 + .012 * math.sin(2 * t)), rot=(.10, .14 * k, .10 - .25 * k), clig=cli(t, .9, 2.6), oreille=oreilles(t, 1.3))
    elif P == 'approche': x_, y_, c_ = PC['ren']; w = 2 * math.pi * t; R_.joue(t, (x_, y_), c_, PC['vit'], tl=(.02 * math.sin(w), -1.72, 2.42 + .02 * math.sin(2 * w)), rot=(.20 + .02 * math.sin(2 * w), .02 * math.sin(w), .05 * math.sin(1.1 * t)), clig=cli(t, 1.2, 3.1), oreille=oreilles(t, 1.9))
    elif P == 'face':   # le renard s'arrête net, l'opossum ouvre la gueule
        x_, y_, c_ = PC['ren']; o_ = E(t, (.8, 0), (1.35, 1)); ha = math.sin(wv(1.15, t)) * o_; rc = E(t, (1.0, 0), (1.35, 1)); R_.joue(t, (x_ + .10 * rc, y_), c_, 0, tl=(0, -1.72 + .16 * rc, 2.36 + .22 * rc + .010 * math.sin(2 * t)), rot=(.30 - .10 * rc, .20 * E(t, (2.4, 0), (2.9, 1)), -.05), clig=cli(t, 1.02, 3.0), oreille=oreilles(t, .95), abaisse=.25 * rc)
        quatre(t, PC['dep'], PC['cap'], 0, tl=(0, -1.06, .82 + .03 * o_ + .006 * ha), rot=(-.10 - .22 * o_ + .012 * ha, 0, -.04), ouvre=.92 * o_ + .03 * ha, peur=.3 * o_, plisse=.3 * o_, clig=cli(t, .7, 3.4))
    elif P == 'degout':   # l'odeur : il plisse la truffe, recule la tête, éternue
        x_, y_, c_ = PC['ren']; d = E(t, (.6, 0), (.95, 1)); r_ = E(t, (.95, 0), (1.5, 1)); s_ = E(t, (2.0, 0), (2.1, 1), (2.7, 1), (2.95, 0)) * math.sin(wv(.20, t)); R_.joue(t, (x_, y_), c_, 0, tl=(0, -1.78 + .16 * r_, 2.08 + .22 * r_), rot=(.42 - .34 * r_, .04 * r_ + .10 * s_, .06 + .22 * r_ + .16 * s_), plisse=d, ouvre=.10 * r_, abaisse=.75 * d, lz=-.08, clig=max(cli(t, .5, 3.5), .30 * r_, abs(s_) * .8))
    elif P == 'renifle':   # il baisse la tête vers le « mort », renifle, relève brusquement la tête
        x_, y_, c_ = PC['ren']; k = E(t, (.2, 0), (1.3, 1), (3.3, 1), (3.7, 0)); s_ = math.sin(wv(.24, t)) * E(t, (1.2, 0), (1.5, 1), (2.8, 1), (3.0, 0)); d = E(t, (2.9, 0), (3.2, 1)); R_.joue(t, (x_, y_), c_, 0, tl=(.0, -1.66 - .42 * k, 2.45 - 1.36 * k + .018 * s_), rot=(.22 + .50 * k + .03 * s_ - .10 * d * (1 - k), 0, .06 * math.sin(1.3 * t) + .22 * d * (1 - k)), plisse=.12 * k + .8 * d, abaisse=.25 * k + .5 * d, lz=-.15 * k, clig=max(cli(t, .35, 2.0), .3 * d), queue_=.4)
        allonge(t, 1., (PC['dx'], 0), 0., .25, **MOU)
    elif P == 'part':   # il s'en va d'un pas tranquille ; l'opossum ne bouge pas, une oreille suit
        x_, y_, c_ = PC['ren']; w = 2 * math.pi * t; R_.joue(t, (x_, y_), c_, PC['vit'], tl=(.02 * math.sin(w), -1.70, 2.46 + .02 * math.sin(2 * w)), rot=(.16, .02 * math.sin(w), -.05 * math.sin(.9 * t) - .75 * E(t, (1.2, 0), (1.7, 1), (2.4, 1), (3.0, 0))), clig=cli(t, 1.2, 2.5)); allonge(t, 1., (PC['dx'], 0), 0., .4, oreille=oreilles(t, 2.9, 3.9), **MOU)
def pose_(t):
    pose(t); vole(t)
rendu(pose_, ACTEURS)
