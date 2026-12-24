"""Scène d'essai « vrai dessin animé » (grille-pain, 10 s, vertical plein écran) : dessins successifs, AUCUNE déformation, pieds fixes, plans coupés net, pas d’ombre sous les personnages (demandes de l’utilisateur).
usage : /root/venvs/img/bin/python essai.py [--images t1,t2,...]   -> dessins/sortie/ESSAI_dessin_anime.mp4 (1080x1920, 30 i/s)"""
import sys, os, subprocess, functools, cv2, numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, "../outils_commun"))
from dessin_anime import *
from PIL import Image, ImageDraw, ImageFont
H = 1920; taille(H)
BRUT = os.environ.get("BRUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "brut")); R = os.path.dirname(ICI)
lire = lambda f: cv2.imread(f)
TETE = {"mouton": (190, 10, 512, 512), "renard": (200, 0, 416, 416)}
BOUCHE = {"mouton": (215, 345, 470, 500), "renard": (320, 200, 545, 315)}
YEUX = {"mouton": (262, 222, 488, 372), "renard": (360, 120, 525, 225)}
BASE = {"mouton": "mouton_presente", "renard": "renard_croise"}
PIED = {"mouton": ((480, 1150), [(500, 1000)], 1060), "renard": ((430, 1185), [(420, 900)], 1080)}
OBJET = {"demi": (230, 400, 256), "doute": (250, 430, 256)}
QUI = lambda n: n.split("_")[0]

@functools.lru_cache(None)
def cle(nom):
    """dessin clé complet (ou buste redessiné posé sur les jambes de la base)"""
    f = f"{ICI}/cles/{nom}.png"
    if nom == BASE[QUI(nom)] or os.path.exists(f) and nom.split("_")[1] not in ("serre", "doute"): return lire(f)
    q = QUI(nom); b = lire(f"{ICI}/cles/{BASE[q]}.png"); v = b.copy(); a = lire(f"{BRUT}/{BASE[q]}_buste_{nom.split('_')[1]}.png")
    o = f"{BRUT}/objet_{nom.split('_')[1]}.png"
    if q == "mouton" and os.path.exists(o):                              # grille-pain retouché (tartines)
        x, y, c = OBJET[nom.split("_")[1]]; e = a.copy(); e[y:y + c, x:x + c] = cv2.resize(lire(o), (c, c), interpolation=cv2.INTER_AREA); a = change(a, e, (x + 4, y + 4, x + c - 4, y + c - 4))
    v[:a.shape[0]] = a; return change(b, v, (0, 0, 832, a.shape[0] - 14), seuil=20)

@functools.lru_cache(None)
def dessin(nom, bouche="base", yeux="base"):
    d = cle(nom); q = QUI(nom); x, y, l, h = TETE[q]
    for var, zone in ((bouche, BOUCHE[q]), (yeux, YEUX[q])):
        if var == "base": continue
        f = f"{BRUT}/{nom}_tete_{var}.png"
        if not os.path.exists(f) and nom.split("_")[1] in ("demi", "doigt", "tendu", "paume"): f = f"{BRUT}/{BASE[q]}_tete_{var}.png"
        if var == "o" and not os.path.exists(f): f = f.replace("_o.png", "_mi.png")
        if not os.path.exists(f): print("manque", nom, var); continue
        v = d.copy(); v[y:y + h, x:x + l] = cv2.resize(lire(f), (l, h), interpolation=cv2.INTER_AREA); d = change(d, v, zone)
    p, t, s = PIED[q]; return Pose(d, p, trous=t, sol=s)

# --------------------------------------------------------------- son : quand chaque réplique commence
A, B, FIN = .30, 5.05, 10.0
P2, P3, P4, P5 = A + 2.80, B - .10, B + 2.42, B + 3.95                   # coupes : mouton | plan large | renard | mouton inquiet | renard sourcil levé
# bouches calées sur les syllabes : (instant dans la réplique, forme)
BA = [(0, "o"), (.16, "o"), (.30, "mi"), (.40, "o"), (.52, "mi"), (.60, "base"), (.76, "mi"), (.84, "base"), (1.02, "mi"), (1.20, "o"), (1.50, "mi"), (1.66, "ferme"),
      (1.84, "o"), (1.98, "mi"), (2.12, "o"), (2.24, "ferme"), (2.32, "base"), (2.62, "ferme"), (2.90, "ferme"), (2.98, "base"), (3.20, "ferme"), (3.28, "base"), (3.48, "mi"), (3.72, "o"), (3.98, "mi"), (4.08, "base")]
BB = [(0, "ouvert"), (.24, "base"), (.40, "o"), (.48, "mi"), (.54, "ouvert"), (.66, "mi"), (.74, "ouvert"), (.90, "mi"), (1.02, "o"), (1.14, "mi"), (1.24, "o"), (1.34, "base"), (1.40, "ouvert"), (1.50, "o"),
      (1.62, "mi"), (1.80, "o"), (1.98, "o"), (2.12, "base")]
def bouche(tab, t):
    r = None
    for a, f in tab:
        if t >= a: r = f
    return r
def suite(t, *ds):
    """dessins successifs : (durée, nom) ; le dernier est tenu."""
    for d, n in ds:
        if t < d: return n
        t -= d
    return ds[-1][1]
cligne = lambda t, *q: any(a <= t < a + .13 for a in q)

DY = 379                                                                 # le salon d'origine commence à cette hauteur dans l'image verticale
def monte_decor():
    """décor prolongé (plafond, sol) + salon d'origine net au milieu"""
    f = f"{ICI}/cles/decor_vertical.png"
    if not os.path.exists(f):
        g = f"{BRUT}/decor_haut.png"; o = cv2.resize(lire(f"{ICI}/cles/decor_salon.png"), (W, 1350), interpolation=cv2.INTER_AREA)
        if not os.path.exists(g): v = cv2.copyMakeBorder(o, DY, H - DY - 1350, 0, 0, cv2.BORDER_REPLICATE); return v
        v = cv2.resize(lire(g), (W, H), interpolation=cv2.INTER_CUBIC); c = cv2.copyMakeBorder(o, DY, H - DY - 1350, 0, 0, cv2.BORDER_REPLICATE)
        M = np.eye(2, 3, dtype=np.float32); mk = np.zeros((H, W), np.uint8); mk[DY + 60:DY + 1290] = 255; gr = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
        _, M = cv2.findTransformECC(gr(c), gr(v), M, cv2.MOTION_AFFINE, (3, 120, 1e-6), mk, 7)          # le salon prolongé s'aligne sur l'original
        v = cv2.warpAffine(v, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        x0, x1 = 400, 700; u = np.linspace(0, 1, x1 - x0)[None, :, None]; gau = cv2.GaussianBlur(v[:DY + 90, x0 - 12:x0], (0, 0), 6).mean(1, keepdims=True); dro = cv2.GaussianBlur(v[:DY + 90, x1:x1 + 12], (0, 0), 6).mean(1, keepdims=True)
        v[:DY + 90, x0:x1] = gau * (1 - u) + dro * u                      # sans le lustre (il passerait derrière le titre)
        m = np.zeros((H, W), np.float32); m[DY + 45:DY + 1300] = 1; m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
        for k in range(3): z = m[..., 0] > .98; v[..., k] *= c[..., k][z].mean() / v[..., k][z].mean()
        cv2.imwrite(f, (v * (1 - m) + c * m).clip(0, 255).astype(np.uint8))
    return lire(f)
decor = 255 * (monte_decor().astype(np.float32) / 255) ** .80
def cadre(z, cx, cy):
    """plan de caméra fixe : fond agrandi ; renvoie l'image et la fonction monde -> écran"""
    im = cv2.warpAffine(decor, np.float32([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    if z > 1.3: im = cv2.GaussianBlur(im, (0, 0), 1.1 * z)              # profondeur de champ en gros plan
    return np.clip(im, 0, 255), lambda x, y: ((x - cx) * z + W / 2, (y - cy) * z + H / 2)
XM, YM, KM, XR, YR, KR = 790, 1262 + DY, .80, 335, 1222 + DY, .90
CAM = {1: (1.72, 700, 1115), 2: (1.12, 560, 1000), 3: (2.05, 398, 862), 4: (2.1, 758, 1060), 5: (2.05, 398, 862)}   # zoom, centre
def pose(im, m, z, nom, x, y, k, **o):
    X, Y = m(x, y); rendre(im, dessin(nom, **o), x=X, y=Y, k=k * z)

@functools.lru_cache(None)
def fond(plan): return cadre(*CAM[plan])

def image(t):
    t = int(t * 15 + 1e-6) / 15                                          # dessins « par deux » : 15 dessins par seconde
    plan = 1 + sum(t >= p - 1e-6 for p in (P2, P3, P4, P5)); im, m = fond(plan); im = im.copy(); z = CAM[plan][0]
    if plan == 1:
        pose(im, m, z, "mouton_presente", XM, YM, KM, bouche=bouche(BA, t - A) or "ferme", yeux="yeux" if cligne(t, A + 1.68) else "base")
    elif plan == 2:
        n = suite(t - P2, (.14, "mouton_demi"), (9, "mouton_serre"))
        pose(im, m, z, "renard_croise", XR, YR, KR, yeux="yeux" if cligne(t, P2 + .95) else "base")
        pose(im, m, z, n, XM, YM, KM, bouche=bouche(BA, t - A) if n == "mouton_serre" else "base")
    elif plan == 3:
        n = suite(t - P3, (.42, "renard_croise"), (.14, "renard_demi"), (9, "renard_doigt"))
        pose(im, m, z, n, XR, YR, KR, bouche=bouche(BB, t - B) or "base", yeux="yeux" if cligne(t, B + 1.04) else "base")
    elif plan == 4:
        pose(im, m, z, "mouton_doute", XM, YM, KM, yeux="yeux" if cligne(t, P4 + .45, P4 + .72) else "base")
    else:
        pose(im, m, z, "renard_croise", XR, YR, KR, yeux="sourcil" if t > P5 + .25 else "base")
    return im

# --------------------------------------------------------------- sous-titres (mot dit en jaune)
F = ImageFont.truetype(f"{R}/neuf99/fonts/oswald-latin-700-normal.ttf", 74)
ST = [(A, [("Neuf", 0, .26), ("euros", .26, .56)]), (A, [("quatre-vingt-", .56, 1.02), ("dix-neuf,", 1.02, 1.8)]), (A, [("ce", 1.84, 1.96), ("grille-pain !", 1.96, 2.79)]),
      (A, [("Même", 2.88, 3.2), ("pas", 3.2, 3.48)]), (A, [("dix", 3.48, 3.72), ("euros !", 3.72, 4.5)]), (B, [("Ah,", 0, .38)]), (B, [("tu", .38, .47), ("crois", .47, .66), ("vraiment", .66, .92)]),
      (B, [("qu’il", .92, 1.1), ("coûte", 1.1, 1.34)]), (B, [("moins", 1.34, 1.48), ("de", 1.48, 1.63), ("dix", 1.63, 1.82), ("euros ?", 1.82, 2.4)])]
@functools.lru_cache(None)
def texte(i, actif):
    im = Image.new("RGBA", (W, 150)); d = ImageDraw.Draw(im); mots = [w for w, _, _ in ST[i][1]]; esp = [0 if w.endswith("-") else 18 for w in mots]
    x = (W - sum(d.textlength(w, font=F) + e for w, e in zip(mots, esp)) + esp[-1]) / 2
    for j, w in enumerate(mots): d.text((x, 14), w, font=F, fill=(255, 212, 59) if j == actif else "white", stroke_width=7, stroke_fill=(18, 14, 20)); x += d.textlength(w, font=F) + esp[j]
    a = np.asarray(im, np.float32); return a[..., 2::-1], a[..., 3:] / 255
YS = 1400                                                                # au-dessus de la zone couverte par les boutons de TikTok / Reels
@functools.lru_cache(None)
def titre():
    im = Image.new("RGBA", (W, 330)); d = ImageDraw.Draw(im); y = 96
    for txt, sz, col in (("LE PRIX EN 99", 104, (255, 212, 59)), ("9,99 €… moins de 10 € ?", 58, "white")):
        f = ImageFont.truetype(f"{R}/neuf99/fonts/oswald-latin-700-normal.ttf", sz); d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col, stroke_width=8, stroke_fill=(18, 14, 20)); y += sz * 1.22
    a = np.asarray(im, np.float32); return a[..., 2::-1], a[..., 3:] / 255
def sous_titre(im, t):
    c, a = titre(); im[:330] = im[:330] * (1 - a) + c * a
    for i, (o, ms) in enumerate(ST):
        if o + ms[0][1] <= t < o + ms[-1][2]:
            j = max(k for k, m in enumerate(ms) if t >= o + m[1]); c, a = texte(i, j); im[YS:YS + 150] = im[YS:YS + 150] * (1 - a) + c * a
    return im

if __name__ == "__main__":
    os.makedirs(f"{ICI}/sortie", exist_ok=True)
    if len(sys.argv) > 2:
        ts = [float(x) for x in sys.argv[2].split(",")]; vs = [cv2.resize(sous_titre(image(t), t).clip(0, 255).astype(np.uint8), None, fx=.3, fy=.3, interpolation=cv2.INTER_AREA) for t in ts]
        n = 6; vs += [np.zeros_like(vs[0])] * (-len(vs) % n); cv2.imwrite(sys.argv[3], np.vstack([np.hstack(vs[i:i + n]) for i in range(0, len(vs), n)])); sys.exit()
    SX = f"{R}/neuf99/audio"; out = f"{ICI}/sortie/ESSAI_dessin_anime.mp4"
    son = [(f"{R}/neuf99/voix/s02a.mp3", A, 1.), (f"{R}/neuf99/voix/s02b.mp3", B, 1.), (f"{SX}/sfx_ding.wav", .02, .22), (f"{SX}/sfx_swish.wav", P2 - .02, .30), (f"{SX}/sfx_swish.wav", P3 + .38, .22), (f"{SX}/sfx_boing.wav", P4 + .02, .35), (f"{SX}/sfx_ding.wav", P5 + .25, .30)]
    son = [x for x in son if x[1] < FIN]; e = []; f = ""
    for i, (p, d, v) in enumerate(son): e += ["-i", p]; f += f"[{i + 1}:a]aresample=48000,volume={v},adelay={int(d * 1000)}:all=1[a{i}];"
    f += "".join(f"[a{i}]" for i in range(len(son))) + f"amix=inputs={len(son)}:normalize=0,alimiter=limit=.95,apad,atrim=0:{FIN}[a]"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", *e, "-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(FIN), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    av, k0 = None, None
    for i in range(int(FIN * 30)):
        t = i / 30; k = int(t * 15 + 1e-6)
        if k != k0: av, k0 = image(t), k
        p.stdin.write(sous_titre(av.copy(), t).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print("ok", out)
