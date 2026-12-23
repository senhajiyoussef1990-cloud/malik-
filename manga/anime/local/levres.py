"""Bouches dessinées au trait : efface entièrement la bouche du dessin puis pose une bouche d'anime nette, sans toucher au reste du visage.
usage : levres.py epNN ... -> anime/epNN/bouches/bouches.json (positions) + anime/epNN/bouches_n/cle_{f,m,e,o,u}.png (collées sur nettes/)
f fermée, m entrouverte, e étirée (é, i), o ouverte (a), u ronde (o, ou). levres_opt.json : 'epNN:cle' -> 'non' ou {coins:[[x,y],[x,y]], haut:[x,y], bas:[x,y], ouvert:bool, taille:1, sourire:0} (pixels de nettes/)"""
import sys, json, os, types; from serie import dossier; os.environ["HF_HUB_DISABLE_XET"] = "1"; sys.modules.setdefault('torchvision', types.ModuleType('torchvision'))   # seuls les points du visage servent
import cv2, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
#        largeur, hauteur, dents, langue, carrure
FORMES = {'m': (.60, .17, 0, .30, 1), 'e': (.84, .27, .40, .30, .8), 'o': (.72, .52, .20, .42, .85), 'u': (.36, .38, 0, .28, 1)}
PERSO = {'FERRAND': {'taille': 1.5, 'libre': True}}   # visage large et barbe : bouche plus grande, qui s'ouvre jusqu'à la barbe
def courbe(P, n=40):   # Bézier cubique
    t = np.linspace(0, 1, n)[:, None]; P = [np.asarray(p, float) for p in P]; return (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t ** 2 * P[2] + t ** 3 * P[3]
class Bouche:
    def __init__(s, im, pts, F, opt, v):   # im RVB float 0..255, pts coins gauche/droite + haut + bas, F largeur du visage, v les 28 points du visage
        s.im = im; G, H, D, B = [np.asarray(p, float) for p in pts]; s.F = F; v = np.asarray(v, float); s.v = v
        a = v[17:23].mean(0) - v[11:17].mean(0); a = a if np.linalg.norm(a) > .15 * F else v[4] - v[0]; a = a / (np.linalg.norm(a) + 1e-6); a = a * (np.sign(a[0]) or 1)   # inclinaison de la tête
        tour = lambda p, i, j: float(np.clip(((p - v[i]) @ a - (v[j] - p) @ a) / (abs((v[j] - v[i]) @ a) + 1e-6), -1, 1)); s.lacet = opt.get('lacet', max(tour(v[23], 0, 4), tour((G + D) / 2, 1, 3), key=abs))   # -1 de profil vers la gauche, 0 de face, 1 vers la droite
        if 'coins' not in opt and np.linalg.norm(D - G) < .1 * F: m = (G + D) / 2; G, D = m - a * .075 * F, m + a * .075 * F; H = B = m; opt = {'ouvert': False, **opt}   # bouche minuscule : la pente mesurée ne vaut rien
        s.G, s.D = G, D; L = np.linalg.norm(D - G); s.ex = (D - G) / L; s.ey = np.array([-s.ex[1], s.ex[0]]); s.L = L
        s.c = (G + D) / 2; s.t = float(np.clip((((H + B) / 2 - s.c) @ s.ex) / L, -.28, .28)); s.ouvert = opt.get('ouvert', (B - H) @ s.ey > .19 * L)
        s.creux = float(np.clip(((H - s.c) @ s.ey) / L, -.12, .16)) if not s.ouvert else float(np.clip(((H - s.c) @ s.ey) / L, -.03, .12))   # >0 sourire, <0 moue
        g = np.sign(s.lacet) or 1; s.tb = float(g * np.clip(max(g * s.t, .25 * abs(s.lacet)), 0, .31))   # la moitié éloignée du visage est plus courte
        s.ligne = s.creux; A = opt.get('action', '')   # l'expression demandée au dessin décide : sourire, neutre ou triste
        if any(q in A for q in ('smil', 'smirk', 'grin', 'laugh')): s.creux = max(s.creux, .05 if s.ouvert else .035)
        elif any(q in A for q in ('cry', 'tear', 'sad', 'sob', 'worr', 'scared', 'desper', 'guilt', 'asham')): s.creux = min(s.creux, -.045)
        else: s.creux = min(s.creux, -.01)
        s.creux = opt.get('sourire', s.creux); s.etire = opt.get('etire', [1.18, 1.18] if (B - H) @ s.ey > .7 * L else [1, 1]); s.forme = opt.get('forme'); s.seuil = opt.get('seuil', 45); s.part = opt.get('part', .1); s.fin = opt.get('trait', 16); s.plus = opt.get('peaux', []); s.libre = opt.get('libre', False);  s.haut, s.bas = (H - s.c) @ s.ey, (B - s.c) @ s.ey; s.W = float(np.clip(L, .19 * F * (1 - .3 * abs(s.lacet)), .27 * F * (1 - .15 * abs(s.lacet)))) * opt.get('taille', 1)
        s.p0 = s.t * L; g = int(g); s.decale = -g if abs(s.lacet) > .3 and s.contour(0, g) - L / 2 < .17 * F else 0   # coin de la bouche tout près du bord du visage
        s.decale = opt.get('decale', s.decale); s.peau = s.teinte(); u, v = s.grille(); joue = np.median(s.im[(-g * u > .1 * L) & (-g * u < .8 * L) & (np.abs(v) < .1 * F)], 0); s.ecart = np.abs(s.im - joue).sum(-1) if s.decale else np.min([np.abs(s.im - q).sum(-1) for q in s.peaux], 0); s.ecart = cv2.morphologyEx((s.ecart > 80).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
        s.fond = s.efface(); s.ecart = np.abs(s.fond - joue).sum(-1) if s.decale else np.min([np.abs(s.fond - q).sum(-1) for q in s.peaux], 0); s.ecart = cv2.morphologyEx((s.ecart > 75).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    def contour(s, y, g):   # distance du milieu de la bouche au contour du visage (repères), à la hauteur y, côté g
        q = np.array([[(p - s.c) @ s.ex, (p - s.c) @ s.ey] for p in (s.v[[0, 1, 2]] if g < 0 else s.v[[4, 3, 2]])]); o = np.argsort(q[:, 1]); return g * float(np.interp(y, q[o, 1], q[o, 0]))
    def bord(s, y, g, vertical=False, brut=False):   # distance au bord réel (couleur), contrôlée par les repères
        m = 1.2 * s.F; d = 0; h, w = s.ecart.shape
        while d < m:
            p = s.pt(s.p0, d) if vertical else s.pt(s.p0 + g * d, y); x, z = int(p[0]), int(p[1])
            if not (0 <= x < w and 0 <= z < h) or s.ecart[z, x]: break
            d += 1
        if vertical: return d if d > .1 * s.F else m
        c = s.contour(y, g) - g * s.p0
        if brut: return d if .3 * s.L < d < c + .1 * s.F else np.nan
        return d if (.3 * s.L < d < c + .1 * s.F if s.decale else abs(d - c) < .1 * s.F) else .93 * c
    def limite(s, v, k, e):   # position du bord du visage à chaque hauteur ; les hauteurs où l'ancienne bouche le cache sont déduites des voisines
        Y = np.arange(-e, e + .005, .01) * s.F; X = np.array([s.bord(q, k, brut=True) for q in Y]); ok = ~np.isnan(X)
        if not ok.any(): X = np.array([.93 * (s.contour(q, k) - k * s.p0) for q in Y]); ok[:] = True
        X = np.interp(Y, Y[ok], X[ok]); X = np.minimum(np.minimum(X, np.append(X[1:], X[-1])), np.append(X[0], X[:-1])); return k * s.p0 + np.interp(v, Y, X) - .014 * s.F
    def largeurs(s, l, haut, bas):   # (demi-largeur gauche, droite, décalage) : la bouche suit le côté du visage et ne dépasse jamais
        n = [l * (1 + 2 * s.tb), l * (1 - 2 * s.tb)]; c = s.p0; marge = .022 * s.F; Y = np.linspace(haut, 0 if s.libre else bas, 5)
        for i, g in enumerate((-1, 1)):
            place = min(s.bord(y, g) for y in Y) - marge; trop = n[i] - place
            if trop > 0:   # d'abord on raccourcit ce côté (jusqu'à 45 %), puis on recule la bouche vers l'intérieur
                a = min(trop, .45 * n[i]); n[i] -= a; c -= g * (trop - a)
        return n[0], n[1], c
    def grille(s):
        y, x = np.mgrid[0:s.im.shape[0], 0:s.im.shape[1]].astype(np.float32); d = np.stack([x - s.c[0], y - s.c[1]], -1); return d @ s.ex, d @ s.ey
    def teinte(s):   # couleur de peau juste autour de la bouche
        u, v = s.grille(); hb = max(s.bas, 0); r = ((u / (.5 * s.L + .05 * s.F)) ** 2 + ((v - hb / 2) / (hb / 2 + .06 * s.F)) ** 2); z = (r > 1) & (r < 1.8); p = s.im[z]; m = np.median(p, 0); s.peaux = [m]; s.tour = z; sat = lambda c: 1 - c.min() / (c.max() + 1e-6)
        peau = lambda c: not (c.max() < m.max() and sat(c) < sat(m) - .2) and not (c[1] / (c[0] + 1e-6) < min(.3, m[1] / (m[0] + 1e-6) - .22))   # ni fond gris sombre, ni écharpe rouge
        if len(p) > 200:   # visage à moitié dans l'ombre : deux couleurs de peau
            cv2.setRNGSeed(7); _, et, C = cv2.kmeans(p.astype(np.float32), 3, None, (3, 20, 1.), 2, cv2.KMEANS_PP_CENTERS); s.peaux += [C[i] for i in range(3) if (et == i).mean() > .14 and .42 < C[i].max() / m.max() < 2.2 and C[i][0] >= C[i][2] - 25 and peau(C[i])]
        s.peaux += [np.median(s.im[int(y) - 4:int(y) + 5, int(x) - 4:int(x) + 5].reshape(-1, 3), 0) for x, y in s.plus]   # couleurs de peau indiquées à la main
        q = p[np.abs(p - m).sum(1) < 60]; return np.median(q, 0) if len(q) > 50 else m
    def efface(s):
        u, v = s.grille(); im = s.im.astype(np.uint8); F, L = s.F, s.L
        ecart = np.min([np.abs(s.im - q).sum(-1) for q in s.peaux], 0); source = 0
        if s.ouvert:   # tout le trou de la bouche, contour compris ; seules les zones de peau servent à le remplir (ni contour du visage ni reflet)
            E = L / 2 * np.where(u < 0, s.etire[0], s.etire[1]); hh = max(-s.haut, .02 * F); bb = max(s.bas, .02 * F); cy = (s.haut + s.bas) / 2; b = (s.bas - s.haut) / 2   # coins à v = 0 ; l'ovale centré couvre les bouches grandes ouvertes
            r = lambda mu, mv: ((u / (E + mu * F)) ** 2 + (v / (np.where(v < 0, hh, bb) + mv * F)) ** 2 < 1) | ((s.forme != 'D') & ((u / (E + mu * F)) ** 2 + ((v - cy) / (b + mv * F)) ** 2 < 1))
            m = cv2.dilate((r(.0, .01) | (r(.02, .05) & (ecart > 36))).astype(np.uint8), np.ones((5, 5), np.uint8)); m &= r(.022, .055).astype(np.uint8)
            n, C = cv2.connectedComponents(m); garde = np.unique(C[r(-.03, -.0)]); m = (np.isin(C, garde) & (C > 0)).astype(np.uint8)
            if s.decale: k = -int(np.sign(s.decale)); m &= (u * k < s.limite(v, k, .25)).astype(np.uint8)
            source = cv2.dilate((ecart > s.seuil).astype(np.uint8), np.ones((9, 9), np.uint8))
        else:   # trait de la bouche et petite ombre sous la lèvre : tout ce qui se détache de la peau lissée, sans toucher au contour du visage
            k = int(.075 * F) | 1; lisse = cv2.medianBlur(im, min(k, 99)); e = np.abs(s.im - lisse).sum(-1) > s.fin; y = s.ligne * L * (1 - np.clip(2 * u / L, -1, 1) ** 2)
            z = (np.abs(u) < L / 2 + .045 * F) & (v > min(s.haut, s.bas, 0) - .035 * F) & (v < max(s.haut, s.bas, 0) + .085 * F); bord = z & ~cv2.erode(z.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            n, C, _, G = cv2.connectedComponentsWithStats((z & e).astype(np.uint8)); touche = np.concatenate([np.unique(C[bord]), [i for i in range(n) if abs((G[i] - s.c) @ s.ex) > .42 * L]])
            for i in np.unique(C[z & e]):   # un bout du contour de la mâchoire n'est pas une bouche : autour, ce n'est pas de la peau
                q = (C == i).astype(np.uint8); an = (cv2.dilate(q, np.ones((13, 13), np.uint8)) > 0) & (q == 0)
                if i and (ecart[an] > 70).mean() > .12: touche = np.append(touche, i)
            libre = z & e & ~np.isin(C, touche); trait = e & (np.abs(u) < L / 2 + .012 * F) & (np.abs(v - y) < .03 * F)
            m = cv2.dilate((libre | trait).astype(np.uint8), np.ones((9, 9), np.uint8))
            if s.decale:   # profil : l'effacement s'arrête au vrai bord du visage, lu juste au-dessus et juste au-dessous du trait
                k = -int(np.sign(s.decale)); limite = s.limite(v, k, .09)
                m &= ((u * k < limite) & (cv2.erode((ecart < 60).astype(np.uint8), np.ones((3, 3), np.uint8)) | (np.abs(v - y) < .012 * F))).astype(np.uint8); source = cv2.dilate((ecart > 45).astype(np.uint8), np.ones((7, 7), np.uint8))   # profil : on ne touche pas au contour
        n, C = cv2.connectedComponents((np.maximum(m, source) == 0).astype(np.uint8)); N = np.bincount(C[s.tour], minlength=n).astype(float); N[0] = 0
        garde = np.flatnonzero((N > s.part * N.sum()) | (N == N.max())) if N.sum() else np.arange(1, n)   # seulement la peau qui touche la bouche : ni le décor derrière le contour, ni les vêtements
        bon = np.isin(C, garde[garde > 0]).astype(np.float32); f = np.zeros_like(s.im); reste = np.ones(m.shape, np.float32)   # moyenne pondérée de la peau voisine, de plus en plus loin : aucun contour fantôme
        x0, y0 = np.maximum((s.c - .9 * F).astype(int), 0); x1, y1 = (s.c + .9 * F).astype(int); Z = np.s_[y0:y1, x0:x1]; fz = np.zeros_like(s.im[Z]); rz = np.ones(m[Z].shape, np.float32)
        for q in ((.012, .025, .05, .1) if s.ouvert else (.008, .016, .032, .064)):
            p = gaussian_filter(bon[Z], q * F); w = np.clip(p / .25, 0, 1) * rz; fz += w[..., None] * gaussian_filter(s.im[Z] * bon[Z][..., None], (q * F, q * F, 0)) / np.maximum(p, 1e-4)[..., None]; rz -= w
        fz += rz[..., None] * s.peau; d = s.im.copy(); d[Z] = gaussian_filter(fz, (3, 3, 0)); a = gaussian_filter(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), 2)[..., None]; a = np.where(m[..., None] > 0, 1, a)
        g = s.im - gaussian_filter(s.im, (2, 2, 0)); g[np.abs(g).sum(-1) > 14] = 0; g = np.roll(g * bon[..., None], -int(.12 * F), 0)   # grain du dessin repris un peu plus bas
        return s.im * (1 - a) + (d + g * .8) * a
    def pt(s, x, y): return s.c + s.ex * x + s.ey * y
    def dessine(s, e):
        k = 4; f = s.fond.copy(); p = s.peau; lum = p.max() / 255; trait = p * np.array([.36, .24, .24]); W = s.W; t = 0
        r = int(.6 * max(W, s.L) + .25 * s.F); x0, y0 = np.maximum((s.c - r).astype(int), 0); x1, y1 = np.minimum((s.c + r).astype(int), [f.shape[1], f.shape[0]]); z = f[y0:y1, x0:x1]; h, w = z.shape[:2]
        O = cv2.resize(z, (w * k, h * k), interpolation=cv2.INTER_CUBIC); P = lambda c: np.round((np.array([s.pt(*q) for q in c]) - [x0, y0] + .5) * k * 16).astype(np.int32)
        ep = max(2.1, .0075 * s.F)
        def plume(c, e0, e1=.25, coul=trait):   # trait plein au milieu, effilé aux bouts
            q = P(c); n = len(q)
            for i in range(n - 1): a = np.sin(np.pi * (i + .5) / n) ** .6; cv2.line(O, tuple(map(int, q[i])), tuple(map(int, q[i + 1])), coul.tolist(), max(1, round(e0 * k * (e1 + (1 - e1) * a))), cv2.LINE_AA, 4)
        if e == 'f':
            g, d, c = s.largeurs(.46 * W, -.02 * W, .02 * W); y = s.creux * W * 1.3; plume(courbe([(c - g, 0), (c - g * .45, y), (c + d * .45, y), (c + d, 0)]), ep)
        else:
            la, ht, de, lg, q = FORMES[e]; l = la * W / 2; g = float(np.clip(s.creux / .07, -1, 1)) * (e != 'u'); ht *= W; ht = ht if s.libre else min(ht, max(.5 * ht, (s.bord(0, 0, True) - .05 * s.F) / .8)); hu = ht * (.36 - .30 * g if g > 0 else .36 - .22 * g); hb = ht - hu; cr = s.creux * W * la; lg_, ld_, c = s.largeurs(l, -hu * .7, hb * .8 + cr)
            th = np.linspace(np.pi, 0, 60); xs = np.cos(th); co = 1 - xs ** 2; xs = np.where(xs < 0, xs * lg_, xs * ld_)
            H = np.stack([c + xs, cr * co - hu * np.sin(th) ** q + .10 * ht], -1); B = np.stack([c + xs, cr * co + hb * np.sin(th) ** q + .10 * ht], -1); T = np.concatenate([H, B[::-1]]); b = hb + cr + .10 * ht; ha = cr - hu + .10 * ht
            M = np.zeros(O.shape[:2], np.uint8); cv2.fillPoly(M, [P(T)], 255, cv2.LINE_AA, 4); m = M[..., None] / 255
            fonce = np.clip(p * [.46, .20, .20] + [6, 0, 4], 0, 255); langue = np.clip(p * [.84, .50, .50] + np.array([18, 14, 22]) * lum, 0, 255); dents = np.clip(np.array([246, 238, 230]) * (.08 + .88 * lum), 0, 255)
            I = np.full_like(O, 1) * fonce
            A = np.zeros_like(M); yl = b - ht * lg; q = courbe([(c - lg_, b - ht * .1), (c - lg_ * .5, yl), (c + ld_ * .5, yl), (c + ld_, b - ht * .1)]); cv2.fillPoly(A, [P(np.concatenate([q, [(c + ld_, b + ht), (c - lg_, b + ht)]]))], 255, cv2.LINE_AA, 4); a = A[..., None] / 255; I = I * (1 - a) + langue * a
            if de: A[:] = 0; n = H.copy(); n[:, 1] += ht * de * np.sin(th) ** .5; cv2.fillPoly(A, [P(np.concatenate([H, n[::-1]]))], 255, cv2.LINE_AA, 4); a = A[..., None] / 255; I = I * (1 - a) + dents * a
            O = O * (1 - m) + I * m; O = np.ascontiguousarray(O.astype(np.float32)); plume(B, ep * .7, .5, p * np.array([.55, .38, .36])); plume(H, ep * 1.15, .45)
        n = cv2.resize(O, (w, h), interpolation=cv2.INTER_AREA); n = gaussian_filter(n, (.8, .8, 0)); neuf = f.copy(); neuf[y0:y1, x0:x1] = np.where(np.abs(n - z).sum(-1, keepdims=True) > 1.5, n, z)
        d = (np.abs(neuf - s.im).sum(-1) > 1).astype(np.uint8); d = cv2.dilate(d, np.ones((5, 5), np.uint8)); a = np.maximum(gaussian_filter(d.astype(np.float32), 1.5) * 1.0, 0); a[cv2.erode(d, np.ones((3, 3), np.uint8)) > 0] = 1
        return np.clip(neuf, 0, 255).astype(np.uint8), a, (x0, y0, x1, y1)
S = None
def visages(im, seuil=.35):
    global S
    if S is None: import onnxruntime as ort; from huggingface_hub import hf_hub_download; S = ort.InferenceSession(hf_hub_download('deepghs/anime_face_detection', 'face_detect_v1.1_s/model.onnx'), providers=['CPUExecutionProvider'])
    k = 640 / max(im.size); w, h = [max(32, round(v * k / 32) * 32) for v in im.size]; a = np.asarray(im.resize((w, h)), np.float32).transpose(2, 0, 1)[None] / 255
    o = S.run(None, {S.get_inputs()[0].name: a})[0][0].T; o = o[o[:, 4] > seuil]; o = o[np.argsort(-o[:, 4])]; R = []
    for x, y, bw, bh, s in o[:, :5]:
        b = [(x - bw / 2) * im.width / w, (y - bh / 2) * im.height / h, (x + bw / 2) * im.width / w, (y + bh / 2) * im.height / h]
        if all(max(0, min(b[2], r[2]) - max(b[0], r[0])) * max(0, min(b[3], r[3]) - max(b[1], r[1])) < .3 * (b[2] - b[0]) * (b[3] - b[1]) for r in R): R.append(b)
    return R
def parlants(ep):   # images où l'on voit celui qui parle : [cle, perso, rang du visage ou None]
    J = {j['cle']: j for j in json.load(open(f'../{ep}/images.json'))}; L = []
    for p in json.load(open(f'{dossier(ep)}/script.json'))['plans']:
        v = p.get('voix')
        if not v or v.get('off') and p['plan'] != 'feed' or p['plan'] == 'planche': continue
        for c in (p['id'], p['id'] + '_2', p['id'] + '_3', *([p['id'] + '_c0'] if p['plan'] == 'feed' else [])):   # feed : live vu dans un téléphone
            j = J.get(c)
            if not j: continue
            if j.get('duo'): r = [d[0] for d in j['duo']]; v['perso'] in r and L.append((c, v['perso'], (r.index(v['perso']) + .5) / len(r), j['duo'][r.index(v['perso'])][1]))
            elif j['perso'] == v['perso']: L.append((c, v['perso'], None, j['action']))
    return L
def points(ep, L):   # {cle: [largeur du visage, 4 points de la bouche, confiance]} en pixels de nettes/ (= images/ x 1,5), gardés tant que l'image ne change pas
    F = f'../{ep}/bouches/points.json'; P = json.load(open(F)) if os.path.exists(F) else {}; D = None
    for cle, k, rang, _ in L:
        f = f'../{ep}/images/{cle}.jpg'; t = os.path.getsize(f)
        if cle in P and P[cle]['t'] == t and 'v' in P[cle]: continue
        if D is None: import torch; torch.set_num_threads(4); from anime_face_detector.detector import LandmarkDetector, get_checkpoint_path; D = LandmarkDetector(get_checkpoint_path('hrnetv2'), device='cpu')
        im = Image.open(f).convert('RGB'); V = visages(im); P[cle] = {'t': t, 'v': None}
        if rang is not None: V = sorted(V, key=lambda b: abs((b[0] + b[2]) / 2 / im.width - rang))
        if V: q = D(np.asarray(im)[:, :, ::-1].copy(), [np.array(V[0] + [1], np.float32)])[0]['keypoints']; P[cle].update(v=(q[:, :2] * 1.5).round(1).tolist()); q = q[24:28]; P[cle].update(F=float(V[0][2] - V[0][0]) * 1.5, p=(q[:, :2] * 1.5).round(1).tolist(), s=round(float(q[:, 2].min()), 2))
        json.dump(P, open(F, 'w'))
    return P
def pistes(ep):   # {plan: 'ffmoe…'} : position de la bouche 12 fois par seconde, d'après la voix (force du son + timbre des voyelles)
    import subprocess; R = dossier(ep); E = json.load(open(f'{R}/travail/episode.json')); O = {}; sr = 16000
    for p in E['plans']:
        if not p.get('voix') or p['voix'].get('off') and p['plan'] != 'feed': continue
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f"{R}/voix/{p['id']}.wav", '-af', f"atempo={E['rythme']}", '-ac', '1', '-ar', str(sr), '-f', 's16le', '-']), np.int16) / 32768; a, b = p['voixCoupe']; x = x[int(a * sr):int(b * sr)]
        n = int(np.ceil(len(x) / sr * 12)); x = np.pad(x, 1024); f = np.fft.rfftfreq(2048, 1 / sr); S = np.stack([np.abs(np.fft.rfft(x[int((i + .5) * sr / 12):][:2048] * np.hanning(len(x[int((i + .5) * sr / 12):][:2048])), 2048)) ** 2 for i in range(n)]) if n else np.zeros((0, 1025))
        B = lambda u, v: S[:, (f >= u) & (f < v)].sum(1) + 1e-9; am = np.sqrt(B(150, 4000)); am = am / np.percentile(am, 92); ouv = np.log(B(600, 1150) / B(200, 480)); cla = np.log(B(1700, 3200) / B(200, 1150)); forts = am > .3
        z = lambda q: (q - np.median(q[forts])) / (q[forts].std() + 1e-6) if forts.sum() > 3 else q * 0; ouv, cla = z(ouv), z(cla); s = ''; tenue = 0
        for i in range(n):
            creux = 0 < i < n - 1 and am[i] < .72 * min(am[i - 1], am[i + 1])   # entre deux syllabes la bouche se referme
            e = 'f' if am[i] < .13 or creux and am[i] < .4 else 'm' if am[i] < .34 or creux else 'o' if ouv[i] > .35 else 'e' if cla[i] > .1 else 'u' if ouv[i] < -.3 else 'm' if am[i] < .6 else 'o'
            if s and e == s[-1]:
                tenue += 1
                if e != 'f' and tenue >= 2: e = 'm' if e != 'm' else 'e' if cla[i] > 0 else 'u'
            if not s or e != s[-1]: tenue = 0
            s += e
        O[p['id']] = s
    return O
def une(a):
    ep, cle, k, q, o = a; R = f'../{ep}'
    if o == 'non' or 'p' not in q: return cle, None, 'fixe'
    if ep.startswith('epJ') and q['s'] < .25 and 'coins' not in o: return cle, None, 'fixe : bouche introuvable (profil)'
    im = Image.open(f'{R}/nettes/{cle}.jpg').convert('RGB'); P = [q['p'][i] for i in (0, 1, 2, 3)]; e = im.width / Image.open(f'{R}/images/{cle}.jpg').width / 1.5   # points notés à l'échelle 1,5
    if 'coins' in o: P = [o['coins'][0], o.get('haut', np.mean(o['coins'], 0)), o['coins'][1], o.get('bas', o.get('haut', np.mean(o['coins'], 0)))]
    if P[0][0] > P[2][0]: P[0], P[2] = P[2], P[0]
    v = np.asarray(q['v'], float) * e; P = [np.asarray(p, float) * e for p in P]; FV = q['F'] * e; W, H = im.size; X, Y = np.maximum((np.mean(P, 0) - 1.1 * FV).astype(int), 0); im = im.crop((X, Y, min(W, int(X + 2.2 * FV)), min(H, int(Y + 2.2 * FV))))   # on ne travaille que sur le visage
    if 'peaux' in o: o = {**o, 'peaux': [np.asarray(p, float) * e - [X, Y] for p in o['peaux']]}
    B = Bouche(np.asarray(im, np.float32), [p - [X, Y] for p in P], FV, o, v - [X, Y]); base = 'o' if B.ouvert else 'f'
    J = f'{R}/refaits.json'
    if base == 'f' and os.path.exists(J) and json.load(open(J)).get(cle) is True:   # trait effacé puis réparé par nettete.py : on le redessine d'une plume nette, une fois
        n, m, _ = B.dessine('f'); g = Image.open(f'{R}/nettes/{cle}.jpg').convert('RGB'); g.paste(Image.fromarray(n), (int(X), int(Y)), Image.fromarray((m * 255).astype(np.uint8))); g.save(f'{R}/nettes/{cle}.jpg', quality=95); print(ep, cle, 'trait redessiné', flush=True)
        B = Bouche(np.asarray(g.crop((X, Y, X + im.width, Y + im.height)), np.float32), [p - [X, Y] for p in P], FV, {**o, 'ouvert': False}, v - [X, Y])
    for e in 'fmeou':
        if e != base: n, m, (x0, y0, x1, y1) = B.dessine(e); Image.fromarray(np.dstack([n, (m * 255).astype(np.uint8)])[y0:y1, x0:x1]).save(f'{R}/bouches_n/{cle}_{e}.png')
    return cle, [float((X + x0) / W), float((Y + y0) / H), float((x1 - x0) / W), float((y1 - y0) / H), base], f'{base} sourire {B.creux:.2f} confiance {q["s"]} côté {B.lacet:.2f}'
if __name__ == '__main__':
    from multiprocessing import get_context
    OPT = json.load(open('levres_opt.json')) if os.path.exists('levres_opt.json') else {}
    for a in sys.argv[1:]:
        ep, _, c = a.partition(':'); R = f'../{ep}'; os.makedirs(f'{R}/bouches', exist_ok=True); os.makedirs(f'{R}/bouches_n', exist_ok=True); L = parlants(ep); Q = points(ep, L); F = f'{R}/bouches/bouches.json'
        J = json.load(open(F)) if c and os.path.exists(F) else {}
        with get_context("spawn").Pool(2) as p:
            for cle, v, info in p.imap(une, [(ep, cle, k, Q[cle], o if o == 'non' else {'action': act, **PERSO.get(k, {}), **o}) for cle, k, _, act in L for o in [OPT.get(f'{ep}:{cle}', {})] if not c or cle in c.split(',')]): J[cle] = v; print(ep, cle, info, flush=True)
        json.dump(J, open(F, 'w')); json.dump(pistes(ep), open(f'{R}/bouches/pistes.json', 'w'), indent=0)
    print('LEVRES OK')
