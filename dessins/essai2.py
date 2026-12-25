"""Scène d'essai v2 « personnages vivants » (grille-pain, 10 s, 1080x1920, 30 i/s). Retour de l'utilisateur : « les personnages sont figés ».
Tout ce qui bouge est un dessin entier ou une partie dessinée qui tourne, rigide, sur son articulation : aucune déformation, pieds fixes, pas d'ombre.
usage : /root/venvs/img/bin/python essai2.py [--images t1,t2,... sortie.jpg]"""
import sys, os, subprocess, functools
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import essai as E
from essai import *
from dessin_vivant import *
CAM.update({1: (1.62, 758, 1100), 5: (1.50, 380, 965)})                    # plus large : mains et grille-pain dans le cadre
FPS = 30; B1 = f"{ICI}/brut"
E.BOUCHE["mouton"] = (215, 340, 492, 500)
COU = {"mouton": (462, 470), "renard": (418, 296)}
OREILLES = [((296, 312), "g"), ((530, 296), "d")]                        # articulations des oreilles du mouton
COUDE = {"mouton": ((398, 535), 0), "renard": ((566, 500), 42)}          # mouton : épaule (cachée derrière le gilet) ; renard : coude
AVANT = {"mouton": [(383, 470), (379, 500), (377, 560), (380, 596), (352, 672), (60, 672), (60, 355), (262, 355), (268, 440), (330, 480)],
         "renard": [(566, 458), (640, 420), (690, 330), (770, 330), (770, 480), (690, 505), (570, 552), (545, 530), (545, 470)]}

def plein(b, h=1216): v = np.full((h, 832, 3), 255, np.uint8); v[:b.shape[0], :b.shape[1]] = b; return v
def pad(m, h=1216): v = np.zeros((h, 832), bool); v[:m.shape[0]] = m; return v

@functools.lru_cache(None)
def sans(q, pose):
    """(corps sans tête, masque de la tête) pour une pose"""
    p = cle(f"{q}_{pose}"); base = BASE[q].split("_")[1]
    f = f"{B1}/{q}_{pose}_buste_sanstete.png"; ref = pose
    if not os.path.exists(f): f = f"{B1}/{q}_{base}_buste_sanstete.png"; ref = base
    s = lire(f); r = cle(f"{q}_{ref}")[:s.shape[0]]; s = accorde(r, s); bas = {"mouton": 520, "renard": 345}[q]
    d = masque_diff(r, s); d[bas:] = False; lab, n = ndi.label(d); d = lab == 1 + np.argmax(ndi.sum(d, lab, range(1, n + 1)))
    if pose == "doute": d &= ~(polygone(d.shape, TARTINES[0]) | polygone(d.shape, TARTINES[1]))
    m = pad(d); g = m.copy()
    if pose == "leve": g[:s.shape[0] - 16] = True                        # tête et bras se touchent : le buste vient tout entier du dessin sans tête
    a = cv2.GaussianBlur(ndi.binary_dilation(g, iterations=2).astype(np.float32), (0, 0), 1.2)[..., None]
    return (p * (1 - a) + plein(s) * a).astype(np.uint8), m

@functools.lru_cache(None)
def oreilles():
    """(masques gauche/droite, tête sans oreilles dans le repère du dessin)"""
    x, y, l, h = TETE["mouton"]; b = cle("mouton_presente"); z = b[y:y + h, x:x + l]
    s = accorde(z, cv2.resize(lire(f"{B1}/mouton_presente_tete_sansoreilles.png"), (l, h), interpolation=cv2.INTER_AREA)); d = masque_diff(z, s, mini=900)
    m = np.zeros(b.shape[:2], bool); m[y:y + h, x:x + l] = d; m[:230] = False; m[375:] = False; v = b.copy(); v[y:y + h, x:x + l] = s
    X = np.arange(832)[None, :]; g, r = m & (X < 291), m & (X >= 522); large = ndi.binary_dilation(g, iterations=9) & (X < 288) | ndi.binary_dilation(r, iterations=9) & (X >= 528)
    og = [(266, 278), (240, 293), (215, 306), (203, 312), (197, 321), (201, 329), (215, 341), (238, 353), (262, 356), (282, 353), (281, 340), (284, 328), (291, 321), (287, 312), (290, 301), (292, 292), (284, 293), (272, 288)]
    od = [(534, 265), (560, 266), (580, 272), (600, 277), (640, 296), (662, 307), (671, 320), (664, 331), (640, 348), (615, 356), (590, 357), (560, 346), (538, 336), (537, 322), (532, 311), (528, 306), (519, 291), (528, 284), (534, 274)]
    g, r = polygone(b.shape, og), polygone(b.shape, od)                  # contour exact des deux oreilles
    return g, r, v, large                                                # large : zone de laine redessinée derrière les oreilles

@functools.lru_cache(None)
def corps(q, pose, coupe=False):
    """calques du corps : (corps, avant-bras ou None)"""
    s, _ = sans(q, pose); p, t, sol = PIED[q]; c = detoure(s, t, sol)
    if not coupe: return c, None
    pol = polygone(s.shape, AVANT[q])
    if q == "mouton":                                                    # la manche continue un peu sous le gilet : pas de vide quand le bras tourne
        br = calque(c, pol, .4); clair = np.median(br[496:512, 355:364].reshape(-1, 4), 0); fonce = np.median(br[566:592, 364:372].reshape(-1, 4), 0)
        for X in range(374, 402):
            y1 = int(603 - 1.25 * (X - 374)); y0 = 482; br[y0:min(558, y1), X] = clair; br[min(558, y1):y1, X] = fonce
        cv2.line(br, (372, 606), (402, 568), (31, 42, 66, 255), 5, cv2.LINE_AA)          # le trait du dessous suit la même pente
        return calque(c, ~pol, .4), br
    dis = disque(s.shape, COUDE[q][0], COUDE[q][1]); return calque(c, ~pol | dis), calque(c, pol | (dis & pol))

@functools.lru_cache(None)
def tete(q, pose, bouche="base", yeux="base"):
    d = dessin(f"{q}_{pose}", bouche, yeux).brut.copy(); _, m = sans(q, pose); p, t, sol = PIED[q]
    if q == "mouton":
        v, la = oreilles()[2:]; a = cv2.GaussianBlur(la.astype(np.float32), (0, 0), .8)[..., None]; d = (d * (1 - a) + v * a).astype(np.uint8)
        if pose == "leve":                                               # tête complète dessinée sans le bras devant : oreille du fond et visière entières
            x, y, l, h = TETE[q]; e = np.full(d.shape, 255, np.uint8); e[y:y + h, x:x + l] = cv2.resize(lire(f"{B1}/mouton_leve_tete_seule.png"), (l, h), interpolation=cv2.INTER_AREA)
            z = np.zeros(m.shape, bool); z[:460, :330] = True; a = cv2.GaussianBlur(z.astype(np.float32), (0, 0), .8)[..., None]
            d = (d * (1 - a) + e * a).astype(np.uint8); m = m.copy(); m[:, :330] = False; m[:444, :330] = True
    return calque(detoure(d, t, None), m)

@functools.lru_cache(None)
def tete_avant(bouche, yeux):
    """pose « leve » : visage et laine, devant le bras (sans l'oreille du fond ni le bout de la visière, qui restent derrière)"""
    c = tete("mouton", "leve", bouche, yeux); X = np.arange(832)[None, :]; Y = np.arange(c.shape[0])[:, None]
    d = (X < 288) & (Y < 246) | polygone(c.shape, [(225, 246), (303, 262), (305, 279), (312, 289), (329, 293), (327, 318), (318, 332), (317, 352), (300, 362), (225, 362)])
    return calque(c, ~d, .5)

TARTINES = [[(317, 474), (322, 465), (334, 460), (362, 462), (374, 470), (377, 482), (385, 514), (330, 518)], [(378, 482), (381, 470), (392, 461), (414, 458), (430, 464), (437, 476), (434, 490), (426, 520), (382, 516)]]
@functools.lru_cache(None)
def devant():
    """tartines de la pose inquiète : elles restent devant le menton"""
    c = corps("mouton", "doute")[0]; return calque(c, polygone(c.shape, TARTINES[0]) | polygone(c.shape, TARTINES[1]), .5)
@functools.lru_cache(None)
def cou_doute():
    """un peu de cou derrière les tartines : pas de vide sous le menton"""
    v = np.zeros((1216, 832, 4), np.float32); m = polygone(v.shape, [(362, 455), (440, 452), (446, 492), (374, 506)]); v[m] = (128, 172, 226, 255); return v
@functools.lru_cache(None)
def oreille(i): return calque(detoure(cle("mouton_presente"), PIED["mouton"][1], None), oreilles()[i])

@functools.lru_cache(None)
def entier(q, pose): return detoure(cle(f"{q}_{pose}"), *PIED[q][1:])

def perso(im, m, z, q, pose, x, y, k, bouche="base", yeux="base", corp=0., tet=0., bras=None, org=0., ord_=0.):
    """angles en degrés (sens horaire) : corp = tout le corps autour des pieds, tet = tête, bras = avant-bras, org/ord_ = oreilles"""
    X, Y = m(x, y); G = place(X, Y, k * z, PIED[q][0]) @ rot(PIED[q][0], corp)
    if (q, pose) == ("mouton", "demi"): return pose_calque(im, entier(q, pose), G)       # dessin de passage : posé d'un seul bloc
    c, a = corps(q, pose, bras is not None)
    if a is not None and q == "mouton": pose_calque(im, a, G @ rot(COUDE[q][0], bras))
    if pose == "doute": pose_calque(im, cou_doute(), G)
    T = G @ rot(COU[q], tet)
    if pose == "leve": pose_calque(im, tete(q, pose, bouche, yeux), T)                     # bras levé devant la tête
    pose_calque(im, c, G)
    if q == "mouton":
        for i, (b, _) in enumerate(OREILLES):
            if i == 0 and pose != "leve": pose_calque(im, oreille(0), T @ rot(b, org))         # l'oreille du fond passe derrière la laine
    pose_calque(im, tete_avant(bouche, yeux) if pose == "leve" else tete(q, pose, bouche, yeux), T)
    if q == "mouton": pose_calque(im, oreille(1), T @ rot(OREILLES[1][0], ord_))
    if pose == "doute": pose_calque(im, devant(), G)
    if a is not None and q == "renard": pose_calque(im, a, G @ rot(COUDE[q][0], bras))

VA, VB = voix(f"{R}/neuf99/voix/s02a.mp3"), voix(f"{R}/neuf99/voix/s02b.mp3")
va, vb = lambda t: lire_env(VA, t - A), lambda t: lire_env(VB, t - B)
retard = lambda f, t, d=.10, g=2.4: g * (f(t - d) - f(t))                # l'oreille traîne derrière la tête

# --------------------------------------------------------------- jeu des acteurs, plan par plan
a = lambda x: A + x; b = lambda x: B + x
def tenue(f, c=0., amp=.38, pas=1.1, d=.26):
    """le cou tient la tête : à partir d'une courbe de mouvements f, garde une pose par tranche de temps (la plus marquée), la tient sans bouger, puis passe à la suivante d'un geste court"""
    K = []
    def cle(v):
        while len(K) < 2 or K[-1][0] < v + .4:                           # clés calculées à la demande
            if not K: K.append((c, amp * f(c))); K.append((c + .12, K[0][1])); cle.i = 0; continue
            a_ = c + .12 + pas * cle.i; cle.i += 1; u = max((a_ + .05 * j for j in range(1, int(pas / .05))), key=lambda w: abs(amp * f(w) - K[-1][1])); n = amp * f(u); u = max(u - d / 2, K[-1][0] + .04)
            K.extend([(u, K[-1][1]), (u + d, n)] if abs(n - K[-1][1]) > .4 else [(u + d, K[-1][1])])
        return cles(v, *K)
    return cle
tete1 = tenue(lambda t: cles(t, (0, 3), (a(.02), 3), (a(.22), -4), (a(.55), 1.5), (a(.84), 4), (a(1.02), -3), (a(1.3), -4), (a(1.62), 2), (a(1.86), 3), (a(2.06), -3), (a(2.34), -5), (a(2.7), 1)), 0.)
def corps1(t): return cles(t, (0, .9), (a(.25), -.7), (a(.85), .7), (a(1.2), -.8), (a(1.75), .8), (a(2.3), -1.0), (a(2.8), .2))
def bras1(t): return cles(t, (a(1.72), 9), (a(1.84), 0), (a(1.96), -4), (a(2.1), 4), (a(2.24), 0), (a(2.4), 7), (a(2.75), 2))
def geste1(t): return "leve" if t < a(1.72) else "tendu" if t < a(1.88) else "presente"
def corps2(t): return cles(t, (P2, 0), (P2 + .2, -1.0), (P2 + .5, 1.6), (P2 + .8, -1.6), (P2 + 1.1, 1.6), (P2 + 1.4, -1.4), (P2 + 1.7, 1.0), (P2 + 2, 0))
tete2 = tenue(lambda t: cles(t, (P2, 0), (P2 + .3, -2.4), (P2 + .6, 2.4), (P2 + .9, -2.4), (P2 + 1.2, 2.4), (P2 + 1.5, -2), (P2 + 1.9, 1)), P2)
renard2 = tenue(lambda t: cles(t, (P2, -1), (P2 + .5, 0), (P2 + .95, 5), (P2 + 1.5, 5), (P2 + 1.85, 1)), P2)
tete3 = tenue(lambda t: cles(t, (P3, 1), (b(0), 0), (b(.14), -5), (b(.36), -3), (b(.56), 4), (b(.78), 1), (b(.95), 5), (b(1.15), 0), (b(1.36), 4.5), (b(1.62), -1), (b(1.84), 4), (b(2.15), -2)), P3)
def corps3(t): return cles(t, (P3, 0), (b(.15), -1.0), (b(.62), 1.3), (b(1.3), .8), (b(1.9), 1.5), (b(2.4), .6))
def bras3(t): return cles(t, (b(.5), 14), (b(.66), -4), (b(.84), 9), (b(1.02), -6), (b(1.2), 9), (b(1.38), -5), (b(1.58), 7), (b(1.78), -5), (b(2.05), 3), (b(2.3), 0))
tete4 = tenue(lambda t: cles(t, (P4, 2), (P4 + .3, -4), (P4 + .75, -4), (P4 + 1.0, 2), (P4 + 1.55, 2.6)), P4)
tete5 = tenue(lambda t: cles(t, (P5, 0), (P5 + .28, -5), (P5 + .6, 5), (P5 + 1.0, 3.5)), P5)
tombe = lambda t: cles(t, (P4 + .12, 0), (P4 + .5, 17), (P4 + .66, 12), (P4 + .8, 14))

def camera(plan, t):
    z, cx, cy = CAM[plan]; deb = (0, P2, P3, P4, P5, FIN); u = (t - deb[plan - 1]) / (deb[plan] - deb[plan - 1])
    return z * (1 + .035 * u), cx, cy
def image(t):
    plan = 1 + sum(t >= p - 1e-6 for p in (P2, P3, P4, P5)); z, cx, cy = camera(plan, t); im, m = cadre(z, cx, cy); im = im.astype(np.float32)
    if plan == 1:
        h = tete1(t); r = retard(tete1, t); g = geste1(t)
        perso(im, m, z, "mouton", g, XM, YM, KM, bouche(BA, t - A) or "base", "yeux" if cligne(t, a(.66), a(1.72)) else "base", corps1(t), h * (.7 if g == "leve" else 1), None if g == "leve" else bras1(t), r, r)
    elif plan == 2:
        perso(im, m, z, "renard", "croise", XR, YR, KR, yeux="yeux" if cligne(t, P2 + .62) else "sourcil" if t > P2 + .95 else "base", corp=cles(t, (P2, 0), (P2 + 1, .7), (P2 + 2, .2)), tet=renard2(t))
        n = suite(t - P2, (.13, "demi"), (9, "serre")); r = retard(tete2, t, g=3.2)
        perso(im, m, z, "mouton", n, XM, YM, KM, bouche(BA, t - A) if n == "serre" else "base", "joie" if n == "serre" and t > a(4.0) else "base", corps2(t), tete2(t) * (.6 if n == "serre" else 1), None, r, r)
    elif plan == 3:
        n = suite(t - P3, (.42, "croise"), (.13, "demi"), (9, "doigt"))
        perso(im, m, z, "renard", n, XR, YR, KR, bouche(BB, t - B) or "base", "yeux" if cligne(t, b(1.04)) else "base", corps3(t), tete3(t), bras3(t) if n == "doigt" else None)
    elif plan == 4:
        d = tombe(t); r = retard(tete4, t)
        perso(im, m, z, "mouton", "doute", XM, YM, KM, yeux="yeux" if cligne(t, P4 + .62, P4 + .82) else "regard" if t > P4 + .95 else "base", corp=cles(t, (P4, 0), (P4 + .4, 1.0), (P4 + 1.5, .6)), tet=tete4(t), org=-d + r, ord_=d + r)
    else:
        n = suite(t - P5, (.30, "croise"), (9, "paume"))
        perso(im, m, z, "renard", n, XR + 47, YR, KR, yeux="sourcil" if t > P5 + .22 else "base", corp=cles(t, (P5, 0), (P5 + .4, -.8), (P5 + 1, .4)), tet=tete5(t))
    return im

if __name__ == "__main__":
    os.makedirs(f"{ICI}/sortie", exist_ok=True)
    if ARGS:
        ts = [float(x) for x in ARGS[1].split(",")]; n = 6; vs = [cv2.resize(sous_titre(image(t), t).clip(0, 255).astype(np.uint8), None, fx=.3, fy=.3, interpolation=cv2.INTER_AREA) for t in ts]
        vs += [np.zeros_like(vs[0])] * (-len(vs) % n); cv2.imwrite(ARGS[2], np.vstack([np.hstack(vs[i:i + n]) for i in range(0, len(vs), n)])); sys.exit()
    from multiprocessing import Pool
    N = int(FIN * FPS); tmp = f"{ICI}/sortie/morceaux"; os.makedirs(tmp, exist_ok=True)
    def morceau(j):
        cv2.setNumThreads(1); d, f = N * j // 4, N * (j + 1) // 4
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "8", "-pix_fmt", "yuv420p", "-threads", "1", f"{tmp}/{j}.mp4"], stdin=subprocess.PIPE)
        for i in range(d, f): t = i / FPS; p.stdin.write(sous_titre(image(t), t).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); return j
    with Pool(4) as P: P.map(morceau, range(4))
    open(f"{tmp}/l.txt", "w").write("".join(f"file '{j}.mp4'\n" for j in range(4)))
    SX = f"{R}/neuf99/audio"; out = f"{ICI}/sortie/ESSAI_dessin_anime_v2.mp4"
    son = [(f"{R}/neuf99/voix/s02a.mp3", A, 1.), (f"{R}/neuf99/voix/s02b.mp3", B, 1.), (f"{SX}/sfx_ding.wav", .02, .22), (f"{SX}/sfx_swish.wav", P2 - .02, .30), (f"{SX}/sfx_swish.wav", P3 + .38, .22), (f"{SX}/sfx_boing.wav", P4 + .05, .35), (f"{SX}/sfx_ding.wav", P5 + .25, .30)]
    e = []; f = ""
    for i, (p, d, v) in enumerate(son): e += ["-i", p]; f += f"[{i + 1}:a]aresample=48000,volume={v},adelay={int(d * 1000)}:all=1[a{i}];"
    f += "".join(f"[a{i}]" for i in range(len(son))) + f"amix=inputs={len(son)}:normalize=0,alimiter=limit=.95,apad,atrim=0:{FIN}[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{tmp}/l.txt", *e, "-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(FIN), "-movflags", "+faststart", out], check=True); print("ok", out)
