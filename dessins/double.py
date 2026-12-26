"""Redouble un plan déjà animé : les images sont relues à un autre rythme pour que la bouche suive une réplique neuve. Rien n'est redessiné ni déformé.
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
def suivre(src, but, permis, cap):
    """chemin dans les images du plan : le plus près possible de la voix ; permis[t, i] : l'image i peut servir à l'instant t ; cap[t] : image où l'on serait en avançant régulièrement, pour ne pas tourner en rond"""
    N, T = len(src), len(but); PAS = ((1, 0.), (0, .10), (2, .07), (3, .35), (-1, .16 if not DEUX else .02), (-2, .4 if not DEUX else .1)); C = np.full((T, N), 1e9); O = np.zeros((T, N), int); I = np.arange(N); emi = lambda t: 1.3 * np.abs(src - but[t]) + np.where(permis[t], 0, 5) + (0 if np.isnan(cap[t]) else .9 * np.abs(I - cap[t]) / permis[t].sum()); C[0] = emi(0) * 3
    for t in range(1, T):
        for d, c in PAS:
            v = np.full(N, 1e9)
            if d >= 0: v[d:] = C[t - 1][:N - d] + c
            else: v[:d] = C[t - 1][-d:] + c
            m = v < C[t]; C[t][m] = v[m]; O[t][m] = d
        C[t] += emi(t) * (6 if t == T - 1 else 1)                                   # la dernière image finit bouche fermée
    f = [int(C[-1].argmin())]
    for t in range(T - 1, 0, -1): f.append(f[-1] - O[t][f[-1]])
    return f[::-1]
def lisse(F):
    """jamais plus de 3 images identiques de suite : on glisse vers l'image voisine"""
    F = list(F)
    for i in range(3, len(F)):
        if F[i] == F[i - 1] == F[i - 2] == F[i - 3]: F[i] = F[i - 4] if i > 3 and F[i - 4] != F[i] else F[i]
    return F
def taille(P):
    l, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", P], capture_output=True, text=True).stdout.split()[0].strip(",").split(","))
    im = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", P, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True).stdout, np.uint8).reshape(-1, l * h * 3 // 2); return l, h, im
def plan(P):
    l, h, im = taille(P); J = P.replace(".mp4", ".bouche.json"); return l, h, im, np.clip(np.array(json.load(open(J)), float), 0, 1) if os.path.exists(J) else force(lire(P), len(im))
if __name__ == "__main__":
    PL, O = sys.argv[1:3]; Q = [plan(p) for p in PL.split("+")]; l, h = Q[0][:2]; DEUX = len(Q) == 2
    if DEUX: im, src, na = np.concatenate([Q[0][2][:0:-1], Q[1][2]]), np.concatenate([Q[0][3][:0:-1], Q[1][3]]), len(Q[0][2]) - 1            # a à l'envers puis b : l'image commune est au milieu
    else: im, src = Q[0][2:]; na = 0
    n = len(im); S, B = [np.zeros(int(AV * SR), np.float32)], []; t = AV
    for k, a in enumerate(sys.argv[3:]):
        v, _, z = a.partition("@"); y = lire(v); ok = np.ones(n, bool)
        if z in ("a", "b"): ok[:] = False; ok[:na + 1] = z == "a"; ok[na:] = z == "b"
        elif z: d, e = map(float, z.split("-")); ok[:] = False; ok[int(d * FPS):int(e * FPS)] = True
        B.append((t, t + len(y) / SR, ok, v)); S += [y, np.zeros(int((ENTRE if k < len(sys.argv) - 4 else AP) * SR), np.float32)]; t += len(y) / SR + ENTRE
    y = np.concatenate(S); T = int(np.ceil(len(y) / SR * FPS)); y = np.pad(y, (0, T * SR // FPS - len(y))); b = np.zeros(T); permis = np.ones((T, n), bool); cap = np.full(T, np.nan)
    for d, e, ok, v in B: i, j = int(d * FPS), min(T, int(np.ceil(e * FPS))); b[i:j] = force(y[i * SR // FPS:j * SR // FPS], j - i); permis[i:j] = ok; w = np.flatnonzero(ok); cap[i:j] = np.linspace(w[0], w[-1], j - i)
    f = suivre(src, b, permis, cap); g = lisse(f)
    for d, e, ok, v in B: i, j = int(d * FPS), min(T, int(np.ceil(e * FPS))); print(v, f"{e - d:.2f} s, images {min(f[i:j])}-{max(f[i:j])}, accord bouche-voix {np.corrcoef(src[g[i:j]], b[i:j])[0, 1]:.2f}, hors de sa partie {np.mean([not ok[q] for q in g[i:j]]):.0%}")
    print(f"retours en arrière {np.mean(np.diff(g) < 0):.0%}, tenues {np.mean(np.diff(g) == 0):.0%}, sauts {np.mean(abs(np.diff(g)) > 3):.0%}, bouche à la fin {src[g[-1]]:.2f}"); w = f"/tmp/claude-0/s/045238460676/scratchpad/double_{os.getpid()}.f32"; y.astype(np.float32).tofile(w)
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{l}x{h}", "-r", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", w, "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", O], stdin=subprocess.PIPE)
    [q.stdin.write(im[i].tobytes()) for i in g]; q.stdin.close(); q.wait(); os.remove(w); print("ok", O, f"{len(g) / FPS:.2f} s")
