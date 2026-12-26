"""Redouble un plan déjà animé : les images sont relues à un autre rythme pour que la bouche suive une réplique neuve, d'un mouvement continu à 60 images par seconde (fluide.py).
Un plan muet animé ici (anime.py) porte à côté de lui <plan>.bouche.json (bouche.py) : l'ouverture de la bouche image par image remplace alors le son.
usage : /root/venvs/img/bin/python double.py <plan.mp4> <sortie.mp4> <voix.wav>[@début-fin] …
  début-fin : partie du plan (secondes) où ce personnage parle, utile à deux personnages ; entre deux répliques la caméra ne coupe pas, les images s'enchaînent
  <a.mp4>+<b.mp4> : deux plans partis du même dessin, un par personnage qui parle ; on passe de l'un à l'autre par leur image commune (@a et @b désignent leurs parties)"""
import sys, os, json, subprocess, numpy as np
FPS, SR = 24, 24000; AV, AP, ENTRE = .30, .45, .28                               # silence avant la première réplique, après la dernière, entre deux
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def force(y, n):
    """force de la voix à chaque image, de 0 (bouche fermée) à 1 (grande ouverte)"""
    p = SR // FPS; y = np.pad(y, (p, p + max(0, n * p - len(y)))); r = np.array([np.sqrt((y[p + i * p - p // 2:p + i * p + p + p // 2] ** 2).mean()) for i in range(n)]); h = np.percentile(r[r > r.max() * .1], 85); return np.clip(r / h, 0, 1) ** .7
def taille(P):
    l, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", P], capture_output=True, text=True).stdout.split()[0].strip(",").split(","))
    im = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", P, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True).stdout, np.uint8).reshape(-1, l * h * 3 // 2); return l, h, im
def plan(P):
    l, h, im = taille(P); J = P.replace(".mp4", ".bouche.json"); return l, h, im, np.clip(np.array(json.load(open(J)), float), 0, 1) if os.path.exists(J) else force(lire(P), len(im))
def zone(P):
    """retouches.json, au nom du deuxième plan : "couche": {"zone": polygone, "seul": true}  la partie de l'image qui appartient à son personnage ; seul : le premier plan garde son personnage tout du long"""
    n = os.path.basename(P)[:-4]; R = json.load(open("film/retouches.json")).get(n, {}) if "film/ici" in P else {}; return R.get("couche")
if __name__ == "__main__":
    import cv2, fluide as F
    PL, O = sys.argv[1:3]; PL = PL.split("+"); V = [F.images(p) for p in PL]; h, l = V[0][0].shape[:2]; DEUX = len(PL) == 2; src = [np.clip(np.array(json.load(open(J)), float), 0, 1) if os.path.exists(J := p.replace(".mp4", ".bouche.json")) else force(lire(p), len(v)) for p, v in zip(PL, V)]; SEG, S, t = [], [np.zeros(int(AV * SR), np.float32)], AV
    for k, a in enumerate(sys.argv[3:]): v, _, z = a.partition("@"); y = lire(v); SEG.append((t, t + len(y) / SR, z, v)); S += [y, np.zeros(int((ENTRE if k < len(sys.argv) - 4 else AP) * SR), np.float32)]; t += len(y) / SR + ENTRE
    y = np.concatenate(S); T = int(np.ceil(len(y) / SR * FPS)); y = np.pad(y, (0, T * SR // FPS - len(y))); C = zone(PL[1]) if DEUX else None; na = len(V[0]) - 1; COU = []
    def piste(im, src, part):
        """part(z) : images où ce personnage dit la réplique z, None s'il l'écoute bouche fermée"""
        n = len(im); b = np.zeros(T); permis = np.ones((T, n), bool); cap = np.full(T, np.nan); K = []
        for d, e, z, v in SEG:
            ok = part(z)
            if ok is None: continue
            i, j = int(d * FPS), min(T, int(np.ceil(e * FPS))); b[i:j] = force(y[i * SR // FPS:j * SR // FPS], j - i); permis[i:j] = ok; w = np.flatnonzero(ok); cap[i:j] = np.linspace(w[0], w[-1], j - i); K.append((v, i, j))
        x = F.suivre(src, b, permis, cap, .8); o = np.interp(x, np.arange(n), src); [print(v, f"{(j - i) / FPS:.2f} s, images {x[i:j].min():.0f}-{x[i:j].max():.0f}, accord bouche-voix {np.corrcoef(o[i:j], b[i:j])[0, 1]:.2f}") for v, i, j in K]; print("  ", F.bilan(x), f", bouche à la fin {o[-1]:.2f}"); return F.Plan(im), F.a60(x)
    if DEUX:
        n = na + len(V[1]); im = V[0][:0:-1] + V[1]; I = np.arange(n); A_, B_ = I <= na, I >= na; sa, sb = src[0][:0:-1], src[1]
        if C:                                                                         # chacun sa partie de l'image et son propre mouvement
            COU.append(piste(V[0], src[0], lambda z: np.ones(len(V[0]), bool) if z == "a" else None) if C.get("seul") else piste(im, np.concatenate([sa, sb * 0]), lambda z: A_ if z == "a" else None)); COU.append(piste(im, np.concatenate([sa * 0, sb]), lambda z: B_ if z == "b" else None) if not C.get("seul") else piste(V[1], src[1], lambda z: np.ones(len(V[1]), bool) if z == "b" else None))
        else: COU.append(piste(im, np.concatenate([sa, sb]), lambda z: {"a": A_, "b": B_}[z]))
    else:
        def part(z):
            if not z: return np.ones(len(V[0]), bool)
            d, e = map(float, z.split("-")); return (np.arange(len(V[0])) >= int(d * FPS)) & (np.arange(len(V[0])) < int(e * FPS))
        COU.append(piste(V[0], src[0], part))
    M = None
    if C: M = np.zeros((h, l), np.float32); cv2.fillPoly(M, [np.array(C["zone"], np.int32)], 1.); M = cv2.GaussianBlur(M, (0, 0), 3.5)[..., None]
    def vue(k):
        a = COU[0][0](COU[0][1][k])
        if M is None: return a
        return (a * (1 - M) + COU[1][0](COU[1][1][k]) * M).round().astype(np.uint8)
    w = f"/tmp/claude-0/s/045238460676/scratchpad/double_{os.getpid()}.f32"; y.astype(np.float32).tofile(w); X = len(COU[0][1]); F.ecris(vue, X, l, h, w, SR, O); os.remove(w); print("ok", O, f"{X / F.FS:.2f} s")
