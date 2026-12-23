"""Scène d'essai v3 (grille-pain, 10 s, 1080x1920, 60 i/s). Retour : « c'est pas encore ça, il faut plus d'images par seconde ».
Les bras sont redessinés à chaque image (bras.py) : le geste entier est visible, sans saut d'une pose à l'autre. Pieds fixes, pas d'ombre, rien ne s'étire.
usage : /root/venvs/img/bin/python essai3.py [--images t1,t2,... sortie.jpg]"""
import sys, os, math, subprocess, functools
ARGS3 = sys.argv[1:]; sys.argv = sys.argv[:1]
import essai2 as V
from essai2 import *
import bras as AR
from mains import main, tissu_renard
FPS = 60
V.CAM[3] = (V.CAM[3][0] * .97, V.CAM[3][1] + 12, V.CAM[3][2]); V.CAM[5] = (1.43, 392, 975)
CR = AR.Style((206, 235, 250), (146, 179, 223), (232, 246, 254), (29, 38, 62), (44, 46, 38), 5, ((214, 239, 252), (160, 190, 228)), 37, 30, 11)
BR = AR.Style((36, 50, 91), (22, 31, 57), (60, 80, 130), (14, 16, 24), (35, 36, 31), 4.4, ((236, 243, 245), (190, 205, 212)), 27, 6, 11, tissu=tissu_renard())
EPAULE = {"mouton": ((395, 520), (572, 503)), "renard": ((295, 384), (520, 384))}      # épaules gauche / droite (à l'écran)

@functools.lru_cache(None)
def nu(q):
    """corps sans bras ni tête"""
    base = cle({"mouton": "mouton_presente", "renard": "renard_croise"}[q]).copy(); s = lire(f"{B1}/{q}_buste_sansbras.png"); h = 752
    if q == "renard":
        d = cle("renard_doigt")[:768]; s = accorde(d, s); n, m = sans("renard", "croise"); a = cv2.GaussianBlur(ndi.binary_dilation(m, iterations=2).astype(np.float32), (0, 0), 1.2)[:768, :, None]; s = (s * (1 - a) + n[:768] * a).astype(np.uint8)
    else: s = accorde(sans("mouton", "presente")[0][:768], s)
    base[:h] = s[:h]; p, t, sol = PIED[q]; c = detoure(base, t, sol)
    def vide(y0, y1, x0, x1, f):                                         # emmanchure vidée jusqu'au bord de la veste : la manche passe derrière
        z = base[y0:y1, x0:x1].astype(int); d = ndi.binary_opening(f(z)); L = np.array([x0 + np.where(l)[0].max() if l.any() else -1 for l in d]); ok = L > 0; Y = np.arange(y0, y1)
        L = ndi.gaussian_filter1d(ndi.median_filter(np.interp(Y, Y[ok], L[ok]), 9), 3); m = np.ones(c.shape[:2], bool); a, b = Y[ok].min() - 9, Y[ok].max() + 9
        for y in range(a, b): m[y, :int(L[min(max(y, Y[0]), Y[-1]) - y0]) + 2] = False
        n = calque(c, m, .7); al = n[..., 3]; al = al / 255 if al.max() > 1.5 else al; o = ndi.binary_opening(al > .5, np.ones((3, 3)), iterations=4)      # pointes de trait restées seules
        k = np.ones(c.shape[:2], bool); zz = (slice(a - 14, b + 14), slice(x0 - 60, x1 + 14)); k[zz] = ndi.binary_dilation(o, iterations=2)[zz]; return calque(n, k, .7)
    if q == "renard": c = vide(340, 455, 280, 326, lambda z: (z[..., 2] - z[..., 0] > 105) & (z[..., 2] > 150))
    else: c = vide(440, 580, 345, 392, lambda z: (z.min(-1) > 150) & (z[..., 2] < 254) & (z[..., 2] - z[..., 0] > 12))
    return c

SOUS = {"mouton": ((240, 330), [(200, 262), (232, 274), (335, 363), (400, 375), (470, 376), (512, 364), (640, 232), (655, 223), (700, 223), (760, 212), (900, 212), (900, 700), (0, 700), (0, 262)]),
        "renard": ((240, 180), [(285, 284), (318, 284), (324, 294), (390, 320), (450, 354), (475, 354), (508, 304), (530, 300), (900, 300), (900, 600), (0, 600), (0, 284)])}      # col et veste restés collés sous le menton
@functools.lru_cache(None)
def tete_nette(q, bouche, yeux):
    c = tete(q, {"mouton": "presente", "renard": "croise"}[q], bouche, yeux); (x, y), P = SOUS[q]; return calque(c, ~polygone(c.shape, [(x + a * .4, y + b * .4) for a, b in P]), .7)

def canal(t, K, retard=(0, 0, .025, .025, .055)):
    """angles et longueurs du bras à l'instant t ; l'avant-bras puis la main suivent avec un léger retard"""
    return [cles(t - r, *[(u, v[i]) for u, v in K]) for i, r in enumerate(retard)]
def main_(*a, **o): bras_(*a, **o, manche=False)
def bras_(im, G, st, S, c, nom, mir=False, ph=0., t=0., avant=False, seul=False, manche=True):
    a1, l1, a2, l2, ah = c; a1 += .7 * math.sin(4.1 * t + ph); a2 += 1.1 * math.sin(4.9 * t + ph + 1); q = AR.squelette(S, a1, l1, a2, l2)
    if manche: AR.manche(im, G, st, *q, avant=avant)
    if seul: return
    k, an, di = main(nom); pose_calque(im, k, G @ AR.cale(an, di, q[2] + AR.dirige(a2) * (st.l_man - 3), ah, 1, mir))

def acteur(im, m, z, q, x, y, k, t, L, R, bouche="base", yeux="base", corp=0., tet=0., org=0., ord_=0., hausse=0.):
    """personnage articulé ; L, R = (angles, main, miroir)"""
    if R[1] in ("r_doigt", "r_paume") and 100 < R[0][4] % 360 < 258: R = (R[0], "r_repos")              # bras replié vers la poitrine : jamais la paume, le dos de la main
    if R[1] == "r_repos": R = (R[0], "r_repos", True)                    # dessin d'une main droite : en miroir sur le bras gauche, sinon le pouce se retrouve en bas
    if R[1] == "m_ouverte" and 60 < R[0][4] % 360 < 170: R = (R[0], "m_dos", True)                      # bras pendant : on voit le dos de la main, pouce vers le corps
    if R[1] == "m_doigt": R = (R[0], "m_montre" if 100 < R[0][4] % 360 < 262 else "m_doigt")      # bras gauche : vers la gauche on voit le dos de la main, sinon la paume ; jamais de miroir
    X, Y = m(x, y); G = place(X, Y, k * z, PIED[q][0]) @ rot(PIED[q][0], corp); T = G @ rot(COU[q], tet); sl, sr = ((a, b - hausse) for a, b in EPAULE[q]); h = tete_nette(q, bouche, yeux)
    if q == "mouton":
        pose_calque(im, oreille(0), T @ rot(OREILLES[0][0], org)); bras_(im, G, CR, sl, *L, ph=0, t=t); pose_calque(im, nu(q), G)
        pose_calque(im, h, T); pose_calque(im, oreille(1), T @ rot(OREILLES[1][0], ord_)); bras_(im, G, CR, sr, *R, ph=2, t=t)
    else:                                                                # la manche sort de sous la veste, l'avant-bras passe devant
        for s_, c, ph in ((sl, L, 0), (sr, R, 2)): bras_(im, G, BR, s_, *c, ph=ph, t=t, seul=True)
        pose_calque(im, nu(q), G)
        for s_, c, ph, dv in ((sl, L, 0, L[0][2] < 76 or L[0][2] > 255), (sr, R, 2, 104 < R[0][2] < 285)):
            bras_(im, G, BR, s_, *c, ph=ph, t=t, avant=True) if dv else main_(im, G, BR, s_, *c, ph=ph, t=t)
        pose_calque(im, h, T)

# --------------------------------------------------------------- gestes : (instant, (bras, longueur, avant-bras, longueur, main))
GL = [(0, (220, 112, 239, 128, 195)), (a(.12), (227, 112, 250, 128, 203)), (a(.42), (213, 112, 230, 128, 187)), (a(.78), (227, 112, 251, 128, 203)), (a(1.12), (214, 112, 232, 128, 188)), (a(1.4), (222, 112, 243, 128, 198)), (a(1.64), (232, 114, 255, 130, 206)),
      (a(1.98), (111, 132, 216, 86, 185)), (a(2.14), (121, 130, 205, 80, 198)), (a(2.26), (126, 130, 211, 82, 199)), (a(2.42), (116, 130, 204, 80, 193)), (a(2.6), (122, 130, 209, 81, 198)), (a(2.8), (119, 130, 206, 80, 195))]
GR = [(0, (22, 108, 292, 90, 304)), (a(.12), (17, 108, 280, 90, 290)), (a(.42), (27, 108, 302, 90, 318)), (a(.78), (17, 108, 279, 90, 289)), (a(1.12), (26, 108, 300, 90, 315)), (a(1.4), (20, 108, 287, 90, 299)), (a(1.68), (11, 108, 302, 92, 320)),
      (a(2.02), (61, 117, 171, 100, 178)), (a(2.17), (53, 117, 180, 97, 187)), (a(2.28), (57, 117, 184, 107, 191)), (a(2.44), (51, 117, 177, 91, 184)), (a(2.6), (56, 117, 182, 105, 189)), (a(2.8), (54, 117, 180, 98, 187))]
R0, L0 = (75, 125, 183, 150, 186), (102, 131, 6, 150, 8)                 # bras croisés du renard
FR = [(b(.28), R0), (b(.38), (81, 125, 172, 150, 174)), (b(.63), (68, 130, 341, 114, 338)), (b(.78), (77, 130, 327, 107, 322)), (b(.90), (79, 130, 317, 107, 306)), (b(1.04), (75, 130, 334, 107, 334)), (b(1.20), (78, 130, 320, 107, 312)),
      (b(1.36), (74, 130, 336, 107, 336)), (b(1.50), (80, 130, 314, 107, 305)), (b(1.72), (74, 130, 350, 102, 356)), (b(1.88), (80, 130, 336, 98, 338)), (b(2.06), (77, 130, 345, 100, 350)), (b(2.4), (80, 130, 340, 98, 343))]
FL = [(b(.28), L0), (b(.38), (105, 131, -3, 150, -2)), (b(.66), (92, 156, 106, 138, 112)), (b(.82), (97, 156, 90, 138, 88)), (b(1.0), (95, 156, 94, 138, 93)), (b(1.7), (97, 156, 90, 138, 89)), (b(2.4), (95, 156, 94, 138, 93))]
HR = [(P5 + .16, R0), (P5 + .28, (72, 125, 191, 150, 194)), (P5 + .54, (64, 132, -18, 110, -16)), (P5 + .70, (74, 132, -2, 104, 4)), (P5 + .86, (71, 132, -7, 105, -3)), (P5 + 1, (72, 132, -5, 104, -1))]
HL = [(u, (177 - v[0], v[1], 180 - v[2], v[3], 180 - v[4])) for u, v in HR]; HL[0] = (HR[0][0], L0)
BA3 = [(0, "o"), (.10, "a"), (.17, "o"), (.28, "mi"), (.34, "mi"), (.40, "o"), (.50, "mi"), (.60, "a"), (.68, "base"), (.76, "mi"), (.84, "a"), (.92, "base"), (1.02, "mi"), (1.10, "mi"), (1.20, "o"), (1.32, "a"), (1.40, "mi"), (1.50, "o"), (1.60, "mi"), (1.66, "sourire"),
       (1.84, "o"), (1.95, "mi"), (2.02, "mi"), (2.16, "mi"), (2.24, "ferme"), (2.31, "a"), (2.38, "base"), (2.50, "a"), (2.58, "mi"), (2.66, "sourire")]
BB3 = [(0, "mi"), (.05, "ouvert"), (.22, "mi"), (.28, "base"), (.40, "o"), (.48, "mi"), (.54, "ouvert"), (.66, "mi"), (.74, "ouvert"), (.84, "mi"), (.92, "i"), (1.02, "o"), (1.10, "mi"), (1.17, "i"), (1.25, "o"), (1.36, "base"), (1.40, "ouvert"), (1.50, "o"),
       (1.58, "mi"), (1.68, "o"), (1.76, "i"), (1.86, "mi"), (1.94, "o"), (2.06, "mi"), (2.12, "base")]
def paupiere(t, *ts):
    """clignement en trois temps : mi-clos, fermé, mi-clos"""
    for c in ts:
        d = t - c
        if 0 <= d < .035 or .115 <= d < .16: return "mipaupiere"
        if .035 <= d < .115: return "yeux"
    return None

def image3(t):
    plan = 1 + sum(t >= p - 1e-6 for p in (P2, P3, P4, P5)); z, cx, cy = V.camera(plan, t); im, m = cadre(z, cx, cy); im = im.astype(np.float32)
    if plan == 1:
        f = lambda u: tete1(u) + cles(u, (0, 5), (a(1.6), 6), (a(1.98), -2), (a(2.2), 0)); r = retard(f, t); bas = t > a(1.86)
        acteur(im, m, z, "mouton", XM, YM, KM, t, (canal(t, GL), "m_grille"), (canal(t, GR), "m_doigt" if bas else "m_ouverte", bas), bouche(BA3, t - A) or "sourire", paupiere(t, a(.60), a(1.80)) or "base", corps1(t) * 1.2, f(t), r, r)
    elif plan == 2:
        perso(im, m, z, "renard", "croise", XR, YR, KR, yeux="yeux" if cligne(t, P2 + .62) else "sourcil" if t > P2 + .95 else "base", corp=cles(t, (P2, 0), (P2 + 1, .7), (P2 + 2, .2)), tet=renard2(t))
        r = retard(tete2, t, g=3.2); perso(im, m, z, "mouton", "serre", XM, YM, KM, bouche(BA, t - A), "joie" if t > a(4.0) else "base", corps2(t), tete2(t) * .6, None, r, r)
    elif plan == 3:
        y = "yeux" if cligne(t, b(1.04)) else "base"; o = bouche(BB3, t - B) or "base"
        R = canal(t, FR); n = "r_repos" if R[2] < 250 and t < b(.6) else "r_doigt" if t < b(1.61) else "r_paume"
        acteur(im, m, z, "renard", XR, YR, KR, t, (canal(t, FL), "r_repos"), (R, n), o, y, corps3(t), tete3(t))
    elif plan == 4:
        d = tombe(t); r = retard(tete4, t); p = paupiere(t, P4 + .60)
        perso(im, m, z, "mouton", "doute", XM, YM, KM, yeux=p or ("regard" if t > P4 + .95 else "base"), corp=cles(t, (P4, 0), (P4 + .4, 1.0), (P4 + 1.5, .6)), tet=tete4(t), org=-d + r, ord_=d + r)
    else:
        y = "sourcil" if t > P5 + .22 else "base"; c = cles(t, (P5, 0), (P5 + .28, .8), (P5 + .55, -.9), (P5 + 1, .2)); x = XR + 62
        R, L = canal(t, HR), canal(t, HL); n = "r_repos" if R[2] > 80 else "r_paume"
        acteur(im, m, z, "renard", x, YR, KR, t, (L, n, n == "r_paume"), (R, n), yeux=y, corp=c, tet=tete5(t), hausse=cles(t, (P5 + .28, -3), (P5 + .55, 9), (P5 + .8, 6)))
    return im

if __name__ == "__main__":
    os.makedirs(f"{ICI}/sortie", exist_ok=True)
    if ARGS3[:1] == ["--images"]:
        ts = [float(x) for x in ARGS3[1].split(",")]; n = 6; vs = [cv2.resize(sous_titre(image3(t), t).clip(0, 255).astype(np.uint8), None, fx=.3, fy=.3, interpolation=cv2.INTER_AREA) for t in ts]
        vs += [np.zeros_like(vs[0])] * (-len(vs) % n); cv2.imwrite(ARGS3[2], np.vstack([np.hstack(vs[i:i + n]) for i in range(0, len(vs), n)])); sys.exit()
    N = int(FIN * FPS); tmp = f"{ICI}/sortie/morceaux3"; os.makedirs(tmp, exist_ok=True); J = 12
    def morceau(j):
        d, f = N * j // J, N * (j + 1) // J
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "8", "-pix_fmt", "yuv420p", "-threads", "1", f"{tmp}/{j}.mp4"], stdin=subprocess.PIPE)
        for i in range(d, f): t = i / FPS; p.stdin.write(sous_titre(image3(t), t).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); return j
    if ARGS3[:1] == ["--part"]:                                          # quatre programmes séparés (OpenCV se bloque si on duplique un processus déjà démarré)
        cv2.setNumThreads(1)
        for j in range(int(ARGS3[1]), J, 4): morceau(j); print("morceau", j, flush=True)
        sys.exit()
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--part", str(w)]) for w in range(4)]; assert not any([p.wait() for p in ps]), "un morceau a échoué"
    open(f"{tmp}/l.txt", "w").write("".join(f"file '{j}.mp4'\n" for j in range(J)))
    SX = f"{R}/neuf99/audio"; out = f"{ICI}/sortie/ESSAI_dessin_anime_v3.mp4"
    son = [(f"{R}/neuf99/voix/s02a.mp3", A, 1.), (f"{R}/neuf99/voix/s02b.mp3", B, 1.), (f"{SX}/sfx_ding.wav", .02, .22), (f"{SX}/sfx_swish.wav", a(1.70), .28), (f"{SX}/sfx_swish.wav", P2 - .02, .22), (f"{SX}/sfx_swish.wav", b(.36), .22), (f"{SX}/sfx_boing.wav", P4 + .05, .35), (f"{SX}/sfx_ding.wav", P5 + .40, .30)]
    e = []; f = ""
    for i, (p, d, v) in enumerate(son): e += ["-i", p]; f += f"[{i + 1}:a]aresample=48000,volume={v},adelay={int(d * 1000)}:all=1[a{i}];"
    f += "".join(f"[a{i}]" for i in range(len(son))) + f"amix=inputs={len(son)}:normalize=0,alimiter=limit=.95,apad,atrim=0:{FIN}[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{tmp}/l.txt", *e, "-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(FIN), "-movflags", "+faststart", out], check=True); print("ok", out)
