import sys, subprocess, numpy as np
sys.path.insert(0, sys.argv[1] + "/quiz/outils")
import generer as g
from generer import *
OUT = sys.argv[2]
voix = OUT + "/voix.mp3"
dv = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", voix]))
DUREE = round(dv + 1.0, 2)

def carte(base, t):
    im = base.copy(); d = g.Dessin(im)
    logo(d, W / 2, 300, 80)
    p = min(1.0, t / 0.35)
    f = police(FONT_TITRE, int(160 * (1 + 0.3 * (1 - p) ** 3)))
    d.text((W / 2, 640), "BON SCORE ?", font=f, fill=JAUNE, anchor="mm")
    texte_centre(d, ["Teste ton cerveau avec", "le vrai test de QI"], police(FONT_TEXTE, 58), W / 2, 760, BLANC, 1.3)
    if t > 0.5:
        q = min(1.0, (t - 0.5) / 0.25)
        a = int(255 * q)
        fa = police(FONT_TITRE, 72)
        txt = "LIEN EN BIO"
        wt = d.textlength(txt, font=fa)
        w = wt + 200
        cy = 1060 + (1 - q) * 30
        d.rounded_rectangle([W / 2 - w / 2, cy - 66, W / 2 + w / 2, cy + 66], radius=66, fill=JAUNE + (a,))
        x = W / 2 - wt / 2 + 34
        d.text((x, cy), txt, font=fa, fill=NUIT + (a,), anchor="mm" if False else "lm")
        # flèche vers le haut (vers la bio), qui rebondit
        b = 8 * abs(np.sin(t * 5))
        ax, ay = W / 2 - wt / 2 - 20, cy - b
        d.polygon([(ax, ay - 34), (ax - 28, ay - 2), (ax - 11, ay - 2), (ax - 11, ay + 32), (ax + 11, ay + 32), (ax + 11, ay - 2), (ax + 28, ay - 2)], fill=NUIT + (a,))
        d.text((W / 2, 1200), "monqitest.com", font=police(FONT_TITRE, 70), fill=BLANC + (a,), anchor="mm")
    pied(d)
    return im

for th in ("foot", "logique", "culture"):
    base = fond(th)
    carte(base, DUREE).convert("RGB").save(f"{OUT}/fin-{th}.png")
    mp4 = f"{OUT}/fin-{th}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-i", voix,
        "-filter_complex", f"[2:a]adelay=200|200,aresample={SR},pan=mono|c0=c0[v];[1:a][v]amix=inputs=2:duration=first:normalize=0,atrim=0:{DUREE}[a]",
        "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "1", "-t", str(DUREE), "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for k in range(int(round(DUREE * FPS))):
        ff.stdin.write(carte(base, k / FPS).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    print(mp4, DUREE)
