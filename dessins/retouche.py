"""Remet le dessin de départ là où l'animation a inventé quelque chose (main en trop, buée…) : le décor étant fixe, la reprise ne se voit pas. Rien n'est recalculé.
usage : /root/venvs/img/bin/python retouche.py <liste.json> <dossier> [noms…]      consignes : film/retouches.json, par nom de plan :
  "sauf"  : polygones rendus au dessin de départ         "garde" : polygones animés, tout le reste rendu au dessin de départ
  "bouche": [x0, y0, x1, y1] fenêtre de la bouche (noir et blanc)
  "boucle": {"zone": polygone, "images": [a, b]}  passé l'image b, la zone rejoue a-b en aller-retour (personnage voisin qui déraille)
  "greffe": [{"images": [a, b], "zone": polygone, "depuis": [c, d], "repere": [x0, y0, x1, y1]}]  sur a-b, la zone (bras inventé) vient de l'image propre de c-d où le repère (le corps) est à la même place ; numéros avant « images »
  "rejoue": {"zone": polygone, "images": [a, b]}  la zone (personnage qui écoute, bouche fermée) joue a-b en aller-retour pendant tout le plan ; numéros avant « images » ; une liste s'il y en a plusieurs
  "mur"   : [x0, y0, x1, y1]  bout de mur nu : ses gris sont ramenés à ceux du dessin, image par image (lumière qui dérive), noirs et blancs intacts
  "recale": [x0, y0, x1, y1]  bout de décor : si l'image entière glisse (caméra), chaque image est ramenée à sa place d'après cette fenêtre ; hors de la zone décodée, dessin de départ ; « zoom » au lieu de la fenêtre : la caméra avance ou recule, mesuré sur les détails de toute la zone
  "trait" : [x0, y0, x1, y1, noir]  fond uni (planche) repeint à droite du bord noir du personnage, là où l'ancien contour laisse un trait fantôme
  "rouge" : true  bouche en couleur (intérieur rouge sombre)
  "cadre" : [x0, y0, x1, y1]  plan resserré sur cette fenêtre (« bouche » se lit après)
  "images": [première, dernière] images gardées          "nez"   : [x, y, "gauche|droite|deux"] place du nez de celui qui parle, pour mesurer sa bouche
résultat : <dossier>/net/<nom>.mp4 (et .bouche.json)"""
import sys, os, json, glob, subprocess, cv2, numpy as np
sys.path.insert(0, "../outils_commun"); from anime import cadre
def sombre(z, rouge): return (z[..., 2] - z[..., 1] > 40) & (z[..., 1] < 85) if rouge else z.max(2) < 95
def bord_noir(l, noir):                                                         # milieu du premier trait sombre qui suit la dernière partie claire (la manche) d'une ligne d'image
    c = np.nonzero(l > 98)[0]; c = c.max() if len(c) else 0
    for i in range(c + 1, len(l) - 1):
        if l[i] < noir and l[i] <= l[i - 1] and l[i] < l[i + 1]: return i
    return c + 4
L = {x["nom"]: x for x in json.load(open(sys.argv[1]))}; D = sys.argv[2]; R = json.load(open("film/retouches.json")); os.makedirs(f"{D}/net", exist_ok=True)
for n in sys.argv[3:] or [n for n in L if os.path.exists(f"{D}/{n}.mp4")]:
    x, r = L[n], R.get(n, {}); fond = cadre(x["image"], x["l"], x["h"], x.get("gris")).astype(np.float32); f = sorted(glob.glob(f"{D}/{n}/*.png")); a, b = r.get("images", [0, len(f) - 1]); T = f; f = f[a:b + 1]
    M = np.zeros((x["h"], x["l"]), np.float32) if "garde" in r else np.ones((x["h"], x["l"]), np.float32); [cv2.fillPoly(M, [np.array(p, np.int32)], 1.) for p in r.get("garde", [])]; [cv2.fillPoly(M, [np.array(p, np.int32)], 0.) for p in r.get("sauf", [])]
    W = {i: k for k, i in enumerate(T)}; G = None
    if "recale" in r:                                                          # E : grossissement (logarithme) et place du centre de la zone, image par image, lissés
        z = [v * 16 for v in x["zone"]]; cx, cy = (z[2] + z[3]) / 2, (z[0] + z[1]) / 2; E = np.zeros((len(T), 3)); gr = lambda i: cv2.cvtColor(i.astype(np.uint8), cv2.COLOR_BGR2GRAY)
        if r["recale"] == "zoom":
            sift = cv2.SIFT_create(4000); mz = np.zeros((x["h"], x["l"]), np.uint8); mz[z[0] + 8:z[1] - 8, z[2] + 8:z[3] - 8] = 255; k0, d0 = sift.detectAndCompute(gr(fond), mz)
            for k, i in enumerate(T):
                k1, d1 = sift.detectAndCompute(gr(cv2.imread(i)), mz); q = [m for m, o in cv2.BFMatcher().knnMatch(d1, d0, k=2) if m.distance < .75 * o.distance]
                A = cv2.estimateAffinePartial2D(np.float32([k1[m.queryIdx].pt for m in q]), np.float32([k0[m.trainIdx].pt for m in q]), method=cv2.RANSAC, ransacReprojThreshold=2.5)[0]; E[k] = np.log(np.hypot(A[0, 0], A[1, 0])), A[0, 0] * cx + A[0, 1] * cy + A[0, 2] - cx, A[1, 0] * cx + A[1, 1] * cy + A[1, 2] - cy
        else:
            x0, y0, x1, y1 = r["recale"]; m = 48; X, Y = max(x0 - m, 0), max(y0 - m, 0); K = gr(fond)[Y:y1 + m, X:x1 + m]; pic = lambda a, b, c: (a - c) / (2 * (a - 2 * b + c) - 1e-9)
            for k, i in enumerate(T):
                s = cv2.matchTemplate(K, gr(cv2.imread(i))[y0:y1, x0:x1], cv2.TM_CCOEFF_NORMED); u, v = cv2.minMaxLoc(s)[3]; u, v = min(max(u, 1), s.shape[1] - 2), min(max(v, 1), s.shape[0] - 2); E[k] = 0, X + u + pic(s[v, u - 1], s[v, u], s[v, u + 1]) - x0, Y + v + pic(s[v - 1, u], s[v, u], s[v + 1, u]) - y0
        k = np.arange(len(T)); g = np.stack([np.polyval(np.polyfit(k, E[:, c], 5), k) for c in range(3)], 1); e = np.exp(g[:, 0]); G = [np.float32([[e[k], 0, cx + g[k, 1] - e[k] * cx], [0, e[k], cy + g[k, 2] - e[k] * cy]]) for k in range(len(T))]
        print(n, "décor remis en place : taille", e[[a, b]].round(3), "glissement", g[a, 1:].round(1), "à", g[b, 1:].round(1), "px, écart au lissage", np.abs(E - g)[a:b + 1].max(0).round(3))
        H = np.zeros((x["h"], x["l"]), np.float32); H[z[0]:z[1], z[2]:z[3]] = 1; M *= cv2.erode(np.min([cv2.warpAffine(H, G[k], (x["l"], x["h"])) for k in range(a, b + 1)], 0), np.ones((33, 33))).astype(np.float32)
    def pris(i): return cv2.imread(i) if G is None else cv2.warpAffine(cv2.imread(i), G[W[i]], (x["l"], x["h"]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    def lu(i):
        i = pris(i).astype(np.float32)
        if "mur" not in r: return i
        x0, y0, x1, y1 = r["mur"]; m, d = i[y0:y1, x0:x1].mean(), (fond[y0:y1, x0:x1] - i[y0:y1, x0:x1]).mean(); return np.clip(i + d * i * (255 - i) / (m * (255 - m)), 0, 255)
    M = cv2.GaussianBlur(M, (0, 0), 3.5)[..., None]; V = [(lu(i) * M + fond * (1 - M)).round().astype(np.uint8) for i in f]; o = f"{D}/net/{n}.mp4"
    for G in r.get("greffe", []):
        x0, y0, x1, y1 = G["repere"]; w = cv2.createHanningWindow((x1 - x0, y1 - y0), cv2.CV_32F); lit = lambda k: cv2.cvtColor(pris(T[k])[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32); c, d = G["depuis"]; R0 = lit(c); de = {k: cv2.phaseCorrelate(R0, lit(k), w)[0] for k in range(c, d + 1)}
        Z = np.zeros((x["h"], x["l"]), np.float32); cv2.fillPoly(Z, [np.array(G["zone"], np.int32)], 1.); Z = cv2.GaussianBlur(Z, (0, 0), 2.)[..., None]
        for k in range(max(G["images"][0], a), min(G["images"][1], b) + 1):
            p = cv2.phaseCorrelate(R0, lit(k), w)[0]; s = min(de, key=lambda q: np.hypot(de[q][0] - p[0], de[q][1] - p[1])); m = cv2.warpAffine(pris(T[s]), np.float32([[1, 0, p[0] - de[s][0]], [0, 1, p[1] - de[s][1]]]), (x["l"], x["h"]), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            V[k - a] = (m * Z + V[k - a] * (1 - Z)).round().astype(np.uint8)
    for J in ([r["rejoue"]] if isinstance(r.get("rejoue"), dict) else r.get("rejoue", [])):
        u, v = J["images"]; Z = np.zeros((x["h"], x["l"]), np.float32); cv2.fillPoly(Z, [np.array(J["zone"], np.int32)], 1.); Z = cv2.GaussianBlur(Z, (0, 0), 3.5)[..., None]
        for i in range(len(V)): t = i % (2 * (v - u)); q = T[u + t if t <= v - u else 2 * v - u - t]; V[i] = ((lu(q) * M + fond * (1 - M)) * Z + V[i] * (1 - Z)).round().astype(np.uint8)
    if "trait" in r:
        x0, y0, x1, y1, noir = r["trait"]; k = np.linspace(0, 1, y1 - y0)[:, None, None]; X = np.arange(x0, x1)
        for i in V:                                                             # à droite du contour : la planche ; sur le contour : un trait noir régulier
            z = i[y0:y1, x0:x1].astype(np.float32); p = i[y0 - 4:y0, x0:x1].mean(0)[None] * (1 - k) + i[y1:y1 + 4, x0:x1].mean(0)[None] * k; g = cv2.GaussianBlur(i[y0:y1, x0 - 60:x1], (0, 0), .8).max(2).astype(int)
            c = np.array([bord_noir(l, noir) - 60 for l in g], np.float32); w = np.linspace(-1, 1, len(c)); q = np.ones(len(c))
            for _ in range(8): h = np.polyval(np.polyfit(w, c, 5, w=q), w); q = 1 / np.maximum(abs(c - h), 1) ** .5      # courbe régulière : les pointes isolées ne comptent presque pas
            c = h.astype(np.float32); e = np.clip(np.minimum(np.arange(y1 - y0), np.arange(y1 - y0)[::-1]) / 5, 0, 1)[:, None]
            u = X[None] - x0 - c[:, None]; m = (np.clip((u - 1.5) / 1.5, 0, 1) * e)[..., None]; z = z * (1 - m) + p * m; t = (np.clip((3.6 - abs(u)) / 1.4, 0, 1) * e)[..., None]; i[y0:y1, x0:x1] = (z * (1 - t) + np.minimum(z, 8) * t).round().astype(np.uint8)
    if "boucle" in r:
        u, v = r["boucle"]["images"]; Z = np.zeros((x["h"], x["l"]), np.float32); cv2.fillPoly(Z, [np.array(r["boucle"]["zone"], np.int32)], 1.); Z = cv2.GaussianBlur(Z, (0, 0), 3.5)[..., None]; W = list(V)
        for i in range(v + 1, len(V)): t = (i - v) % (2 * (v - u)); W[i] = (V[v - t if t <= v - u else u + t - (v - u)] * Z + V[i] * (1 - Z)).round().astype(np.uint8)
        V = W
    if "cadre" in r: x0, y0, x1, y1 = r["cadre"]; V = [cv2.resize(i[y0:y1, x0:x1], (x["l"], x["h"]), interpolation=cv2.INTER_LANCZOS4) for i in V]
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{x['l']}x{x['h']}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE); [q.stdin.write(i.tobytes()) for i in V]; q.stdin.close(); q.wait()
    if "bouche" in r:                                                           # bouche mesurée dans une fenêtre fixe : ce qui s'assombrit quand elle s'ouvre
        x0, y0, x1, y1 = r["bouche"]; Z = np.array([sombre(cv2.GaussianBlur(i[y0:y1, x0:x1], (0, 0), 1.5).astype(int), r.get("rouge")).sum() for i in V], float); Z -= np.percentile(Z, 8); Z = np.convolve(np.pad(Z, 1, "edge"), [.25, .5, .25], "valid"); Z = np.clip(Z / np.percentile(Z, 88), 0, 1) ** .7; json.dump([round(float(z), 3) for z in Z], open(o.replace(".mp4", ".bouche.json"), "w")); print(n, len(V), "images, bouche", " ".join(f"{int(z * 9)}" for z in Z))
    elif "nez" in r:
        from bouche import bouche; Z = bouche(V, *r["nez"]); json.dump([round(float(z), 3) for z in Z], open(o.replace(".mp4", ".bouche.json"), "w")); print(n, len(V), "images, bouche", " ".join(f"{int(z * 9)}" for z in Z))
    else: print(n, len(V), "images")
