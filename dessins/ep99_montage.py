"""Épisode 15 en dessin animé : rendu (4 programmes séparés), son (voix + bruitages, sans musique), versions TikTok et YouTube.
usage : python ep99_montage.py image|son|video|youtube ; python ep99_montage.py --part w (interne)"""
import sys, os, json, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(ICI); SO = f"{ICI}/sortie"; TMP = f"{SO}/ep99long"; os.makedirs(TMP, exist_ok=True)
A_ = sys.argv[1:]; sys.argv = sys.argv[:1]; FPS, TOTAL, J = 60, 116.57, 88; N = int(round(TOTAL * FPS)); NOM = "EP15_Le_prix_en_99"
run = lambda c: subprocess.run(c, check=True)
def rendre(js):
    """rend les morceaux js ; un morceau terminé n'est pas refait (l'effacer pour le refaire)"""
    import cv2, numpy as np, ep99 as E9; cv2.setNumThreads(1)
    for j in js:
        out = f"{TMP}/{j:02d}.mp4"
        if os.path.exists(out): continue
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "12", "-pix_fmt", "yuv420p", "-threads", "1", f"{TMP}/{j:02d}_.mp4"], stdin=subprocess.PIPE)
        for i in range(N * j // J, N * (j + 1) // J): p.stdin.write(E9.image9(i / FPS).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.rename(f"{TMP}/{j:02d}_.mp4", out); print("morceau", j, flush=True)
def image():
    """4 programmes à la fois, chacun pour 5 morceaux au plus : les dessins gardés en réserve sont ainsi rendus à la machine (sinon la mémoire se remplit)"""
    from concurrent.futures import ThreadPoolExecutor
    reste = [j for j in range(J) if not os.path.exists(f"{TMP}/{j:02d}.mp4")]; n = max(1, min(5, -(-len(reste) // 4))); lots = [reste[i:i + n] for i in range(0, len(reste), n)]
    with ThreadPoolExecutor(4) as ex: codes = list(ex.map(lambda l: subprocess.run([sys.executable, os.path.abspath(__file__), "--part", ",".join(map(str, l))]).returncode, lots))
    assert not any(codes), "un morceau a échoué"
def son():
    """voix + bruitages, sans musique ; UNE seule cloche (« ding ») dans tout l'épisode : la bonne réponse du quiz"""
    from ep99_base import T, C, TOTAL as TB, VOIX, a, b, P2; from ep99_plus import NEUFS, PRIX_T, RONDS, CERV; assert abs(TB - TOTAL) < 1e-6
    X = lambda k: f"{R}/outils_commun/sfx_{k}.wav" if k in ("pop", "souffle") else f"{R}/neuf99/audio/sfx_{k}.wav"; q = T["s05a"] + 3.0; F = []
    def f_(k, base, v, *ds): F.extend((k, base + d, v) for d in (ds or (0,)))
    f_("swish", a(1.70), .28); f_("swish", P2 - .02, .22); f_("swish", b(.36), .20); f_("swish", T["o02a"] + .68, .18); f_("swish", T["o02b"] + .04, .18)
    f_("swish", T["o02b"] + 1.5, .2); f_("tele", 13.02, .45); f_("souffle", 13.62, .50)                                         # on entre dans la télé
    f_("pop", T["o04a"], .34, 2.16, 3.04, 3.72); f_("pas", C["curieux"], .16, *[.42 * i for i in range(8)]); f_("boing", T["o04b"] + 1.66, .32)
    f_("pop", T["s03a"] + .04, .34); f_("swish", T["s03a"] + 1.62, .22); f_("pas", C["epicier"], .16, *[.42 * i for i in range(8)]); f_("pop", T["s03b"] + 1.68, .34); f_("grillons", T["s03b"] + 3.35, .30)
    f_("pop", T["o05a"], .30, .42, 1.78); f_("swish", T["o05a"] + 2.74, .24); f_("pas", T["s04a"], .5, 1.95, 2.16, 2.36)
    f_("souffle", C["sortie1"] - .12, .40); f_("boing", T["s04b"] + .04, .50); f_("pop", T["s04b"] + 1.04, .32); f_("pop", T["o08a"], .30, .60, 2.62); f_("swish", T["o08a"] + 1.30, .24)
    f_("swish", C["quiz"] - .02, .28); f_("pas", q, .5, 0, 1, 2); f_("ding", T["s06a"] + .44, .42); f_("swish", T["s06a"] + 1.4, .20); f_("pop", T["s06a"] + 3.27, .32)
    f_("tele", C["entree2"] + .02, .30); f_("souffle", C["entree2"] + .10, .42); f_("swish", T["s06b"] + 2.24, .30); f_("boing", T["s06b"] + 2.62, .26); f_("swish", T["s06b"] + 3.68, .26)
    f_("swish", T["o08b"], .24, .58, .92, 1.26); f_("pop", T["o08b"] + 2.10, .17, *[n[3] for n in NEUFS]); f_("pop", T["o09a"], .34, .11, 1.53, 2.65); f_("swish", T["o09a"], .20, 1.18, 2.30)
    f_("pas", C["joyeux"], .14, *[.42 * i for i in range(7)]); f_("pop", T["o09b"] + .12, .30); f_("billets", T["o09b"] + 2.1, .30); f_("swish", C["magasin"] - .05, .24); f_("pop", C["magasin"] + .32, .13, *[.2 * i for i in range(8)])
    f_("pop", T["o10b"], .30, .24, .54); f_("boing", T["o10b"] + 1.64, .30); f_("swish", C["robes"], .28); f_("pas", T["s07a"], .5, 1.60, 2.98); f_("billets", T["s07a"] + 3.86, .30); f_("pop", T["s07a"] + 4.56, .34)
    f_("pop", T["o12a"], .32, 1.42, 1.86); f_("swish", T["o12b"] + 2.22, .28); f_("souffle", C["sortie2"] - .10, .40); f_("boing", T["s08a"] + 1.62, .30); f_("pop", T["o11b"] + .12, .28); f_("swish", T["o11b"] + 2.30, .22)
    f_("pop", T["o15a"] + 1.02, .20, *[p[4] for p in PRIX_T]); f_("swish", T["s08b"] + 1.70, .26); f_("pop", T["s08b"] + 2.98, .32); f_("pop", T["s09a"] + 2.52, .32); assert sum(k == "ding" for k, *_ in F) == 1
    e, f, k = [], [], 0
    for p, d, v, m in [(VOIX(k_), t, 1., 9) for k_, t in T.items()] + [(X(n), t, v, 1.3 if n != "grillons" else 1.0) for n, t, v in F]:
        e += ["-i", p]; f.append(f"[{k}:a]aresample=48000,atrim=0:{m},volume={v},adelay={int(max(0, d) * 1000)}:all=1,aformat=channel_layouts=stereo[s{k}]"); k += 1
    f.append("".join(f"[s{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0,apad,atrim=0:{TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[a]"); run(["ffmpeg", "-y", "-v", "error", *e, "-filter_complex", ";".join(f), "-map", "[a]", "-ar", "48000", f"{SO}/ep99.wav"]); print(len(T), "voix,", len(F), "bruitages")
AAC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart"]
def video():
    open(f"{TMP}/l.txt", "w").write("".join(f"file '{j:02d}.mp4'\n" for j in range(J)))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{TMP}/l.txt", "-i", f"{SO}/ep99.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "6200k", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-t", str(TOTAL), *AAC, f"{SO}/{NOM}.mp4"])
def youtube():
    """même vidéo + écran « Abonne-toi » en dessin animé (6 s, fin_abonne.py), petit « pop » au clic"""
    c = TOTAL - .45; O = f"{R}/outils_commun/fin_abonne_da.mp4"; X = f"{R}/neuf99/audio/sfx_"; st = "aformat=channel_layouts=stereo:sample_rates=48000"
    fc = (f"[0:v]trim=0:{c},setpts=PTS-STARTPTS,fps=60,format=yuv420p,setsar=1[v0];[1:v]fps=60,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{c},asetpts=PTS-STARTPTS,{st}[a0];"
          f"[2:a]volume=.5,adelay=2050:all=1,{st}[d];[3:a]volume=.35,adelay=100:all=1,{st}[s];[d][s]amix=inputs=2:normalize=0,apad,atrim=0:6[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{SO}/{NOM}.mp4", "-i", O, "-i", f"{R}/outils_commun/sfx_pop.wav", "-i", X + "swish.wav", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "6200k", "-bufsize", "12M", "-pix_fmt", "yuv420p", *AAC, f"{SO}/{NOM}_YouTube.mp4"])
if __name__ == "__main__":
    if A_[0] == "--part": rendre([int(x) for x in A_[1].split(",")])
    else: [globals()[x]() for x in A_]
