"""Épisode 15 en dessin animé : rendu (4 programmes séparés), son (voix + bruitages, sans musique), versions TikTok et YouTube.
usage : python ep99_montage.py image|son|video|youtube ; python ep99_montage.py --part w (interne)"""
import sys, os, json, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(ICI); SO = f"{ICI}/sortie"; TMP = f"{SO}/ep99"; os.makedirs(TMP, exist_ok=True)
A_ = sys.argv[1:]; sys.argv = sys.argv[:1]; FPS, TOTAL, J = 60, 61.6, 44; N = int(round(TOTAL * FPS)); NOM = "EP15_Le_prix_en_99"
run = lambda c: subprocess.run(c, check=True)
def rendre(w):
    """morceaux w, w + 4, ... ; un morceau terminé n'est pas refait (l'effacer pour le refaire)"""
    import cv2, numpy as np, ep99 as E9; cv2.setNumThreads(1)
    for j in range(w, J, 4):
        out = f"{TMP}/{j:02d}.mp4"
        if os.path.exists(out): continue
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "12", "-pix_fmt", "yuv420p", "-threads", "1", f"{TMP}/{j:02d}_.mp4"], stdin=subprocess.PIPE)
        for i in range(N * j // J, N * (j + 1) // J): p.stdin.write(E9.image9(i / FPS).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.rename(f"{TMP}/{j:02d}_.mp4", out); print("morceau", j, flush=True)
def image():
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--part", str(w)]) for w in range(4)]; assert not any([p.wait() for p in ps]), "un morceau a échoué"
def son():
    from ep99_base import T, C, a, b, P2, P4, P5; V = lambda k: f"{R}/neuf99/voix/{k}.mp3"; X = lambda k: f"{R}/neuf99/audio/sfx_{k}.wav"; q = T["s05a"] + 3.0
    fx = [("ding", .02, .22), ("swish", a(1.70), .28), ("swish", P2 - .02, .22), ("swish", b(.36), .22), ("boing", P4 + .05, .35), ("ding", P5 + .40, .30),
          ("tele", 10.02, .45), ("swish", 10.72, .35), ("ding", T["s03a"] + .04, .28), ("swish", T["s03a"] + 1.62, .25), ("swish", T["s03b"] + 1.64, .22), ("grillons", 17.55, .30),
          ("boing", T["s04b"] + .04, .55), ("swish", T["s04b"] + 1.02, .25), ("swish", C["quiz"] - .02, .30), *[("pas", q + i, .55) for i in range(3)], ("ding", T["s06a"] + .44, .50), ("swish", T["s06a"] + 1.4, .22), ("ding", T["s06a"] + 3.25, .28),
          ("swish", T["s06b"] + 2.24, .35), ("boing", T["s06b"] + 2.62, .28), ("swish", T["s06b"] + 3.68, .28), ("swish", C["robes"], .30), ("pas", T["s07a"] + 1.60, .5), ("pas", T["s07a"] + 2.98, .5), ("caisse", T["s07a"] + 4.02, .34),
          ("boing", T["s08a"] + 1.62, .38), ("swish", T["s08b"] + 1.70, .28), ("ding", T["s08b"] + 2.98, .30), ("swish", T["s09a"] + 2.5, .28), ("ding", T["s16a"] + 3.3, .25)]
    pas = [("pas", 13.98 + i * .42, .16) for i in range(8)]; fx += pas + [("pas", T["s04a"] + u, .5) for u in (1.95, 2.16, 2.36)]
    e, f, k = [], [], 0
    for p, d, v, m in [(V(k_), t, 1., 9) for k_, t in T.items()] + [(X(n), t, v, 1.3 if n != "grillons" else 1.0) for n, t, v in fx]:
        e += ["-i", p]; f.append(f"[{k}:a]aresample=48000,atrim=0:{m},volume={v},adelay={int(max(0, d) * 1000)}:all=1,aformat=channel_layouts=stereo[s{k}]"); k += 1
    f.append("".join(f"[s{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0,apad,atrim=0:{TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[a]"); run(["ffmpeg", "-y", "-v", "error", *e, "-filter_complex", ";".join(f), "-map", "[a]", "-ar", "48000", f"{SO}/ep99.wav"])
AAC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart"]
def video():
    open(f"{TMP}/l.txt", "w").write("".join(f"file '{j:02d}.mp4'\n" for j in range(J)))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{TMP}/l.txt", "-i", f"{SO}/ep99.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "9000k", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-t", str(TOTAL), *AAC, f"{SO}/{NOM}.mp4"])
def youtube():
    """même vidéo + écran « Abonne-toi » (6 s), cloche au clic"""
    c = TOTAL - .45; n = 6.; O = f"{R}/outils_commun/fin_abonne.mp4"
    fc = (f"[0:v]trim=0:{c},setpts=PTS-STARTPTS,fps=60,format=yuv420p[v0];[0:v]trim=start={TOTAL - .9}:duration=0.02,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={n},fps=60,boxblur=14[fo];[1:v]fps=60,setsar=1[ca];[fo][ca]overlay=0:555:shortest=1,format=yuv420p,trim=0:{n},setpts=PTS-STARTPTS[v1];[v0][v1]concat=n=2:v=1:a=0[v];"
          f"[0:a]atrim=0:{c},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo:sample_rates=48000[a0];[2:a]volume=.5,adelay=2050|2050,apad,atrim=0:{n},aformat=channel_layouts=stereo:sample_rates=48000[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{SO}/{NOM}.mp4", "-i", O, "-i", f"{R}/neuf99/audio/sfx_ding.wav", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "9000k", "-bufsize", "18M", "-pix_fmt", "yuv420p", *AAC, f"{SO}/{NOM}_YouTube.mp4"])
if __name__ == "__main__":
    if A_[0] == "--part": rendre(int(A_[1]))
    else: [globals()[x]() for x in A_]
