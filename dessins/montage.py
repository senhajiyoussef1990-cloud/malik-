"""Rendu d'un épisode en dessin animé : image (4 programmes séparés), son (voix + bruitages, sans musique), versions TikTok et YouTube, sous-titres, couverture.
usage : python montage.py <module> image|son|video|youtube|srt|couverture …   ; --part (interne)"""
import sys, os, subprocess, importlib
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(ICI); SO = f"{ICI}/sortie"; NOMM, A_ = sys.argv[1], sys.argv[2:]; sys.argv = sys.argv[:1]; TMP = f"{SO}/{NOMM}"; os.makedirs(TMP, exist_ok=True)
FPS = 60; DUREE = 1.32                                                   # secondes par morceau
run = lambda c: subprocess.run(c, check=True); _m = {}
def E():
    if "e" not in _m: _m["e"] = importlib.import_module(NOMM)
    return _m["e"]
def taille(): N = int(round(E().EP["TOTAL"] * FPS)); return N, max(4, round(N / FPS / DUREE))
def rendre(js):
    import cv2, numpy as np; cv2.setNumThreads(1); e = E(); N, J = taille()
    for j in js:
        out = f"{TMP}/{j:02d}.mp4"
        if os.path.exists(out): continue
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "12", "-pix_fmt", "yuv420p", "-threads", "1", f"{TMP}/{j:02d}_.mp4"], stdin=subprocess.PIPE)
        for i in range(N * j // J, N * (j + 1) // J): p.stdin.write(e.image(i / FPS).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.rename(f"{TMP}/{j:02d}_.mp4", out); print("morceau", j, flush=True)
def image():
    """4 programmes à la fois, 5 morceaux au plus chacun (la mémoire est rendue à chaque fois) ; un morceau terminé n'est pas refait"""
    from concurrent.futures import ThreadPoolExecutor
    N, J = taille(); reste = [j for j in range(J) if not os.path.exists(f"{TMP}/{j:02d}.mp4")]; n = max(1, min(5, -(-len(reste) // 4))); lots = [reste[i:i + n] for i in range(0, len(reste), n)]; print(N, "images,", J, "morceaux,", len(reste), "à faire", flush=True)
    with ThreadPoolExecutor(4) as ex: codes = list(ex.map(lambda l: subprocess.run([sys.executable, os.path.abspath(__file__), NOMM, "--part", ",".join(map(str, l))]).returncode, lots))
    assert not any(codes), "un morceau a échoué"
def son():
    e = E(); TOT = e.EP["TOTAL"]; X = lambda k: next(f for f in (f"{R}/outils_commun/sfx_{k}.wav", f"{R}/neuf99/audio/sfx_{k}.wav") if os.path.exists(f)); F = e.bruits(); assert sum(k == "ding" for k, *_ in F) <= 1, "une seule cloche"
    a, f, k = [], [], 0
    for p, d, v, m in [(e.VOIX(q), t, 1., 12) for q, t in e.T.items()] + [(X(n), t, v, 1.3) for n, t, v in F]:
        a += ["-i", p]; f.append(f"[{k}:a]aresample=48000,atrim=0:{m},volume={v},adelay={int(max(0, d) * 1000)}:all=1,aformat=channel_layouts=stereo[s{k}]"); k += 1
    f.append("".join(f"[s{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0,apad,atrim=0:{TOT},loudnorm=I=-14:TP=-1.5:LRA=11[a]"); run(["ffmpeg", "-y", "-v", "error", *a, "-filter_complex", ";".join(f), "-map", "[a]", "-ar", "48000", f"{SO}/{NOMM}.wav"]); print(len(e.T), "voix,", len(F), "bruitages")
AAC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart"]; X264 = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "5600k", "-bufsize", "11M", "-pix_fmt", "yuv420p"]
def video():
    N, J = taille(); TOT = E().EP["TOTAL"]; open(f"{TMP}/l.txt", "w").write("".join(f"file '{j:02d}.mp4'\n" for j in range(J)))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{TMP}/l.txt", "-i", f"{SO}/{NOMM}.wav", "-map", "0:v", "-map", "1:a", *X264, "-t", str(TOT), *AAC, f"{SO}/{E().EP['nom']}.mp4"])
def youtube():
    """même vidéo + écran « Abonne-toi » (6 s)"""
    c = E().EP["TOTAL"] - .45; S = f"{SO}/{E().EP['nom']}"; st = "aformat=channel_layouts=stereo:sample_rates=48000"
    fc = (f"[0:v]trim=0:{c},setpts=PTS-STARTPTS,fps=60,format=yuv420p,setsar=1[v0];[1:v]fps=60,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{c},asetpts=PTS-STARTPTS,{st}[a0];"
          f"[2:a]volume=.5,adelay=2050:all=1,{st}[d];[3:a]volume=.35,adelay=100:all=1,{st}[s];[d][s]amix=inputs=2:normalize=0,apad,atrim=0:6[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", S + ".mp4", "-i", f"{R}/outils_commun/fin_abonne_da.mp4", "-i", f"{R}/outils_commun/sfx_pop.wav", "-i", f"{R}/neuf99/audio/sfx_swish.wav", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *X264, *AAC, S + "_YouTube.mp4"])
def srt(): open(f"{SO}/{E().EP['nom']}.srt", "w").write(E().EP["ST"].srt()); print("srt")
def couverture():
    import cv2, numpy as np; e = E(); c = e.couverture().clip(0, 255).astype(np.uint8); S = f"{SO}/{e.EP['nom']}"; cv2.imwrite(S + "_couverture.png", c); cv2.imwrite(S + "_story.png", e.story(c).clip(0, 255).astype(np.uint8)); print("couverture")
if __name__ == "__main__":
    if A_[0] == "--part": rendre([int(x) for x in A_[1].split(",")])
    else: [globals()[x]() for x in A_]
