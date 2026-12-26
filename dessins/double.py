"""Redouble un plan déjà animé : les images sont relues à un autre rythme pour que la bouche suive une réplique neuve. Rien n'est redessiné ni déformé.
Un plan muet animé ici (anime.py) porte à côté de lui <plan>.bouche.json (bouche.py) : l'ouverture de la bouche image par image remplace alors le son.
usage : /root/venvs/img/bin/python double.py <plan.mp4> <sortie.mp4> <voix.wav>[@début-fin] …      début-fin : partie du plan où ce personnage parle (utile à deux personnages)"""
import sys, os, json, subprocess, numpy as np
FPS, SR = 24, 24000; AV, AP = .30, .45                                          # silence avant et après chaque réplique
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def force(y, n):
    """force de la voix à chaque image, de 0 (bouche fermée) à 1 (grande ouverte)"""
    p = SR // FPS; y = np.pad(y, (p, p + max(0, n * p - len(y)))); r = np.array([np.sqrt((y[p + i * p - p // 2:p + i * p + p + p // 2] ** 2).mean()) for i in range(n)]); h = np.percentile(r[r > r.max() * .1], 85); return np.clip(r / h, 0, 1) ** .7
def suivre(src, but, permis):
    """chemin dans les images du plan : avance de 0 à 2 images à chaque pas, le plus près possible de la voix"""
    N, T = len(src), len(but); PAS = ((1, 0.), (0, .10), (2, .07), (3, .35), (-1, .16)); C = np.full((T, N), 1e9); O = np.zeros((T, N), int); emi = lambda t: 1.3 * np.abs(src - but[t]) + np.where(permis, 0, 5); C[0] = emi(0)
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
if __name__ == "__main__":
    P, O = sys.argv[1:3]; l, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", P], capture_output=True, text=True).stdout.split()[0].strip(",").split(","))
    im = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", P, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True).stdout, np.uint8).reshape(-1, l * h * 3 // 2); n = len(im); J = P.replace('.mp4', '.bouche.json'); src = np.clip(np.array(json.load(open(J)), float), 0, 1) if os.path.exists(J) else force(lire(P), n); F, S = [], []
    for a in sys.argv[3:]:
        v, _, z = a.partition("@"); y = np.concatenate([np.zeros(int(AV * SR), np.float32), lire(v), np.zeros(int(AP * SR), np.float32)]); T = int(np.ceil(len(y) / SR * FPS)); y = np.pad(y, (0, T * SR // FPS - len(y))); b = force(y, T); ok = np.ones(n, bool)
        if z: d, e = map(float, z.split("-")); ok[:] = False; ok[int(d * FPS):int(e * FPS)] = True
        f = suivre(src, b, ok); g = lisse(f); F += g; S.append(y); print(v, f"{T / FPS:.2f} s, images {min(f)}-{max(f)}, accord bouche-voix {np.corrcoef(src[g], b)[0, 1]:.2f}, tenues {np.mean(np.diff(g) == 0):.0%}, sauts {np.mean(abs(np.diff(g)) > 2):.0%}")
    y = np.concatenate(S); w = "/tmp/claude-0/s/045238460676/scratchpad/double.f32"; y.astype(np.float32).tofile(w)
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{l}x{h}", "-r", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", w, "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", O], stdin=subprocess.PIPE)
    [q.stdin.write(im[i].tobytes()) for i in F]; q.stdin.close(); q.wait(); print("ok", O, f"{len(F) / FPS:.2f} s")
