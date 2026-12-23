"""Bras articulés dessinés : la manche est retracée à chaque image (épaule, coude, poignet), dans le trait et les couleurs des dessins clés ;
la main est un vrai dessin découpé. Rien n'est étiré : chaque image est un nouveau dessin de la manche."""
import cv2, math, numpy as np

def pt(p): return np.array(p, np.float64)
def dirige(deg): a = math.radians(deg); return pt((math.cos(a), math.sin(a)))          # 0 = droite, 90 = bas (repère écran)
def squelette(S, a1, l1, a2, l2):
    """épaule, coude, poignet à partir des angles du bras et de l'avant-bras"""
    S = pt(S); E = S + l1 * dirige(a1); return S, E, E + l2 * dirige(a2)
def applique(M, p): return (M @ np.array([p[0], p[1], 1.]))[:2]

class Style:
    """clair, ombre, reflet, trait en BGR ; r = rayons épaule, coude, poignet ; ep = épaisseur du trait ; tissu = échantillon répété"""
    def __init__(s, clair, ombre, reflet, trait, r, ep, manchette, r_man, l_man, bombe, tissu=None, ombre_f=.7):
        s.clair, s.ombre, s.reflet, s.trait = (np.float32(c) for c in (clair, ombre, reflet, trait)); s.r, s.ep = r, ep; s.man = [np.float32(c) for c in manchette]; s.r_man, s.l_man, s.bombe, s.tissu, s.ombre_f = r_man, l_man, bombe, tissu, ombre_f

def ligne(S, E, W, n=60, rond=.42):
    """axe de la manche, coude arrondi ; renvoie points et position (0 épaule, 1 coude, 2 poignet)"""
    A, B = E + (S - E) * rond, E + (W - E) * rond; P, U = [], []
    for t in np.linspace(0, 1, n): P.append(S + (A - S) * t); U.append((1 - rond) * t)
    for t in np.linspace(0, 1, n)[1:]: P.append((1 - t) ** 2 * A + 2 * t * (1 - t) * E + t * t * B); U.append(1 - rond + 2 * rond * t)
    for t in np.linspace(0, 1, n)[1:]: P.append(B + (W - B) * t); U.append(1 + rond + (1 - rond) * t)
    return np.array(P), np.array(U)

def boudin(taille, P, R):
    m = np.zeros(taille, np.uint8)
    for p, r in zip(P, R): cv2.circle(m, (int(round(p[0] * 16)), int(round(p[1] * 16))), int(round(r * 16)), 255, -1, cv2.LINE_AA, 4)
    return m.astype(np.float32) / 255
def decale(m, dx, dy): return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]), borderMode=cv2.BORDER_REPLICATE)
def poly(taille, pts): m = np.zeros(taille, np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
def pli(taille, a, b, creux, ep):
    """trait de pli effilé, légèrement courbe"""
    a, b = pt(a), pt(b); d = b - a; n = pt((-d[1], d[0])); H, B = [], []
    for t in np.linspace(0, 1, 14):
        c = a + d * t + n * creux * 4 * t * (1 - t); w = ep * (1 - t) ** .8 * min(1, .35 + t * 5); u = n / (np.linalg.norm(n) + 1e-6); H.append(c + u * w / 2); B.append(c - u * w / 2)
    return poly(taille, H + B[::-1])

def manche(im, M, st, S, E, W, plis=1., avant=False):
    """dessine la manche et le poignet dans l'image (float32 BGR) ; M : repère du dessin → image.
    avant : ne dessine que l'avant-bras (quand il passe devant la veste)"""
    k = math.hypot(M[0, 0], M[1, 0]); q = 2; S, E, W = (applique(M, p) for p in (S, E, W)); g = (max(st.r) + st.ep + st.l_man + 6) * k; Q = np.array([S, E, W])
    x0, y0 = np.floor(Q.min(0) - g).astype(int); x1, y1 = np.ceil(Q.max(0) + g).astype(int); x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.shape[1], x1), min(im.shape[0], y1)
    if x1 <= x0 or y1 <= y0: return
    o = pt((x0, y0)); s = k * q; T = ((y1 - y0) * q, (x1 - x0) * q); S, E, W = ((p - o) * q for p in (S, E, W)); u = (W - E) / (np.linalg.norm(W - E) + 1e-6); n = pt((-u[1], u[0]))
    P, U = ligne(S, E, W); R = np.interp(U, [0, 1, 2], st.r) * s; yy, xx = np.mgrid[0:T[0], 0:T[1]].astype(np.float32); av = (xx - W[0]) * u[0] + (yy - W[1]) * u[1]
    i = int(np.searchsorted(U, 1.62)); D = lambda e, c: np.maximum(boudin(T, P[:i], R[:i] + e), boudin(T, P[i - 1:], R[i - 1:] + e) * np.clip(.5 - av + c, 0, 1))      # bout plat, sans entamer le haut du bras replié
    F = D(0, 0); O = D(st.ep * s, st.ep * s)
    if avant:
        j = int(np.searchsorted(U, 1.02)); O = np.minimum(O, boudin(T, P[j:], R[j:] + st.ep * s))
    c = np.empty(T + (3,), np.float32); c[:] = st.clair
    if st.tissu is not None:                                             # tissu : chaque moitié suit la direction de son segment
        t = st.tissu; bi = (S - E) / (np.linalg.norm(S - E) + 1e-6) - u * -1 * -1; cote = (xx - E[0]) * ((W - E) / (np.linalg.norm(W - E) + 1e-6) - (S - E) / (np.linalg.norm(S - E) + 1e-6))[0] + (yy - E[1]) * ((W - E) / (np.linalg.norm(W - E) + 1e-6) - (S - E) / (np.linalg.norm(S - E) + 1e-6))[1]
        for a, b, m in ((S, E, cote <= 0), (E, W, cote > 0)):
            v = b - a; an = math.atan2(v[1], v[0]) - math.pi / 2; C, D = math.cos(an) * s, math.sin(an) * s; A = np.float32([[C, -D, a[0]], [D, C, a[1]]])
            w = cv2.warpAffine(t, A, (T[1], T[0]), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); c[m] = w[m]
    z = lambda m, e: cv2.GaussianBlur(m, (0, 0), max(.3, e * s))[..., None]
    r = st.r[1]; om = z(F * (1 - decale(F, -.42 * r * s, -.5 * r * s)), 1.6) * st.ombre_f; c = c * (1 - om) + (st.ombre if st.tissu is None else c * .62) * om
    re = z(F * (1 - decale(F, 3.2 * s, 4.2 * s)), 1.); c = c * (1 - re) + (st.reflet if st.tissu is None else c * 1.35 + 8) * re
    a, b = (S - E) / (np.linalg.norm(S - E) + 1e-6), u; pl = 1 - max(0, -float(a @ b)) ** 3; bis = a + b                      # plis : d'autant plus marqués que le coude est plié
    if np.linalg.norm(bis) > .15 and plis:
        bis /= np.linalg.norm(bis); I = E + bis * r * 1.12 * s; tr = np.zeros(T, np.float32)
        for d, lo, cr in ((-28, 1.15, .10), (4, .95, -.08), (34, 1.25, -.12)):
            v = dirige(math.degrees(math.atan2(-bis[1], -bis[0])) + d); tr = np.maximum(tr, pli(T, I + v * r * .05 * s, I + v * r * lo * s * (.5 + .5 * pl), cr, 3.4 * s))
        tr = (tr * F * min(1, pl * 1.3) * plis * .85)[..., None]; c = c * (1 - tr) + st.trait * tr
    F3 = F[..., None]; c = st.trait * (1 - F3) + c * F3; al = O
    H = []; h = st.r_man * s; L = st.l_man * s; bo = st.bombe * s                                                                # poignet : bande bombée vers le coude
    for t in np.linspace(-1, 1, 21): H.append(W + n * h * t - u * bo * (1 - t * t))
    H = np.array(H + [W + u * L - n * -h * 1, W + u * L - n * h]); m = poly(T, H); e = st.ep * .92 * s
    mo = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(e) * 2 + 1,) * 2)); som = z(m * (1 - decale(m, -.4 * st.r_man * s, -.5 * st.r_man * s)), 1.4) * .8
    cm = st.man[0] * (1 - som) + st.man[1] * som; m3 = m[..., None]; cm = st.trait * (1 - m3) + cm * m3; mo3 = mo[..., None]; c = c * (1 - mo3) + cm * mo3; al = np.maximum(al, mo)
    pre = np.dstack([c * al[..., None], al]); pre = cv2.resize(pre, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); z0 = im[y0:y1, x0:x1]; z0 *= 1 - pre[..., 3:]; z0 += pre[..., :3]

def cale(ancre, angle0, vers, angle, k=1., miroir=False):
    """matrice qui pose une main (ancre au poignet, direction angle0 dans son dessin) sur le poignet « vers » dans la direction « angle »"""
    f = -1. if miroir else 1.; a0 = 180 - angle0 if miroir else angle0; r = math.radians(angle - a0); C, D = math.cos(r) * k, math.sin(r) * k
    R = np.array([[C, -D, 0], [D, C, 0], [0, 0, 1.]]) @ np.array([[f, 0, -f * ancre[0]], [0, 1, -ancre[1]], [0, 0, 1.]]); R[0, 2] += vers[0]; R[1, 2] += vers[1]; return R
