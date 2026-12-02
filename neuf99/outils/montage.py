"""Épisode LE PRIX EN 99 — FORMAT VERTICAL PLEIN ÉCRAN (refonte saison 2) : montage final et livrables.

Mise en page 1080×1920 : titre en haut, image 1080×1350 (4:5) qui remplit l'écran, sous-titres « karaoké » (le mot dit
s'allume en jaune) posés DANS l'image, pas de musique, bruitages sur les temps forts.
Deux vidéos : <NOM>.mp4 (TikTok / Reels / Facebook : sans écran de fin, la vidéo boucle) et <NOM>_YouTube.mp4 (+ écran « Abonne-toi »).
Usage : python3 outils/montage.py
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
O = os.path.join(os.path.dirname(R), "outils_commun")
W, H, FPS = 1080, 1920, 30
BAND_Y, BW, BH = 285, 1080, 1350
S = json.load(open(P("specification.json")))
TITRE, SOUS, NOM = S["titre"], S["sous"], S["nom"]
FILIGRANE = "© Ne suis pas les moutons"
F_T, F_C, F_I = P("fonts/oswald-latin-700-normal.ttf"), P("fonts/inter-latin-700-normal.ttf"), P("fonts/roboto-latin-500-italic.ttf")

def run(c): subprocess.run(c, check=True)
def fnt(f, s): return ImageFont.truetype(f, s)
def centre(d, y, txt, f, fill="white", stroke=2):
    d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")

plans = json.load(open(P("travail/plans.json")))
mn = json.load(open(P("travail/minutage.json")))
TOTAL = sum(s["dur"] for s in plans)
T0 = {s["n"]: s["t0"] for s in plans}
LG = {lid: (s["t0"] + st, du) for s in plans for lid, (st, du, who) in s["lignes"].items()}
os.makedirs(P("sortie"), exist_ok=True)

def calque():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sz = 92
    while d.textlength(TITRE, font=fnt(F_T, sz)) > W - 120: sz -= 2
    centre(d, 118, TITRE, fnt(F_T, sz)); centre(d, 222, SOUS, fnt(F_I, 40))
    f = fnt(F_C, 26); d.text((W - d.textlength(FILIGRANE, font=f) - 30, BAND_Y + BH + 16), FILIGRANE, font=f, fill=(255, 255, 255, 140))
    im.save(P("travail/calque.png"))

# ------------------------------------------------ sous-titres karaoké : 3 mots max, le mot prononcé en jaune et un peu plus gros
def morceaux(mots, maxw=3, maxc=20):
    out, cur = [], []
    for w, a, b in mots:
        if cur and (len(cur) >= maxw or len(" ".join(x[0] for x in cur + [[w]])) > maxc): out.append(cur); cur = []
        cur.append([w, a, b])
        if w[-1] in ".?!…:" and len(cur) >= 1: out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for c in out:
        if res and len(c) == 1 and c[0][0] in "?!:;": res[-1].append(c[0]); continue
        res.append(c)
    return res

def tc(t, srt=False):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(s % 1 * 1000):03d}" if srt else f"{h}:{m:02d}:{s:05.2f}"

def sous_titres():
    ev, srt = [], []
    for s in plans:
        for lid, (st, du, who) in s["lignes"].items():
            if lid == "s16a": continue          # la phrase finale est déjà écrite à l'écran
            t0 = s["t0"] + st; cs = morceaux(mn[lid]["mots"])
            for j, c in enumerate(cs):
                fin = t0 + (cs[j + 1][0][1] - 0.02 if j + 1 < len(cs) else c[-1][2] + 0.25)
                srt.append((t0 + c[0][1], fin, " ".join(x[0] for x in c)))
                for i, (w, a, b) in enumerate(c):
                    a0 = t0 + a; a1 = t0 + c[i + 1][1] if i + 1 < len(c) else fin
                    txt = " ".join(("{\\c&H00D2FF&\\fscx112\\fscy112}" + x[0] + "{\\c&HFFFFFF&\\fscx100\\fscy100}") if k == i else x[0] for k, x in enumerate(c))
                    ev.append(f"Dialogue: 0,{tc(a0)},{tc(a1)},{'Narr' if who == 'narr' else 'Perso'},,0,0,0,,{txt}")
    mv = H - (BAND_Y + BH) + 150
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Narr,Inter,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,{mv},1
Style: Perso,Inter,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
    open(P("travail/sous_titres.ass"), "w").write(ass)
    with open(P(f"sortie/{NOM}.srt"), "w") as f:
        for i, (a, b, t) in enumerate(srt, 1): f.write(f"{i}\n{tc(a, True)} --> {tc(b, True)}\n{t}\n\n")

# ------------------------------------------------ son : voix + bruitages (pas de musique)
def son():
    inp, flt, k = [], [], 0
    for lid, (t, du) in LG.items():
        inp += ["-i", P(f"voix/{lid}.mp3")]; d = int(t * 1000); flt.append(f"[{k}]adelay={d}|{d},aformat=channel_layouts=stereo[v{k}]"); k += 1
    nv = k
    a, b = LG["s02a"], LG["s02b"]
    sfx = [("caisse", 0.15, .55),                                    # cha-ching sur « 9,99 € »
           ("tele", T0[2] - 1.1, .5), ("swish", T0[2] - .25, .45),   # on plonge dans la télé
           ("boing", LG["s04b"][0] + .05, .6),                       # la casquette du mouton saute
           ("swish", T0[4], .35), ("ding", T0[5] + .05, .5),          # quiz, puis réponse
           ("swish", T0[7], .45), ("boing", LG["s08a"][0] + LG["s08a"][1] * .6, .5),
           ("ding", LG["s08b"][0] + .4, .35)]
    q = next(s for s in plans if s["n"] == 4); qa = q["lignes"]["s05a"]; fin = q["t0"] + qa[0] + qa[1]
    sfx += [("pas", fin + k3, .5) for k3 in (0, 1, 2)]                 # tic-tac du compte à rebours
    for name, t, g in sfx:
        inp += ["-i", P(f"audio/sfx_{name}.wav")]; d = int(max(0, t) * 1000)
        flt.append(f"[{k}]atrim=0:0.9,volume={g},adelay={d}|{d},aformat=channel_layouts=stereo[x{k}]"); k += 1
    flt.append("".join(f"[v{i}]" for i in range(nv)) + "".join(f"[x{i}]" for i in range(nv, k)) + f"amix=inputs={k}:normalize=0,atrim=0:{TOTAL:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(flt), "-map", "[a]", "-ar", "48000", P("travail/mix.wav")])

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "6000k", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
def video(subs, out):
    vf = (f"[0:v]setsar=1[b];color=black:s={W}x{H}:r={FPS}[bg];[bg][b]overlay=0:{BAND_Y}:shortest=1[v1];[v1][1:v]overlay=0:0[v3]")
    vf += f";[v3]ass={P('travail/sous_titres.ass')}:fontsdir={P('fonts')}[v]" if subs else ";[v3]null[v]"
    run(["ffmpeg", "-y", "-v", "error", "-i", P("travail/bande.mp4"), "-loop", "1", "-i", P("travail/calque.png"), "-i", P("travail/mix.wav"),
         "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-t", f"{TOTAL:.2f}", *ENC, out])

def youtube():   # même vidéo + écran « Abonne-toi » (6 s), sans musique, cloche au clic
    src, out = P(f"sortie/{NOM}.mp4"), P(f"sortie/{NOM}_YouTube.mp4"); carte = f"{O}/fin_abonne.mp4"
    N = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", carte], capture_output=True, text=True).stdout)
    coupe = TOTAL - .45
    fc = (f"[0:v]trim=0:{coupe:.3f},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v0];"
          f"[0:v]trim=start={TOTAL - .9:.3f}:duration=0.04,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={N},fps=30[fond];"
          f"[1:v]fps=30,setsar=1[carte];[fond][carte]overlay=0:{BAND_Y + (BH - 810) // 2}:shortest=1,format=yuv420p,trim=0:{N},setpts=PTS-STARTPTS[v1];[v0][v1]concat=n=2:v=1:a=0[v];"
          f"[0:a]atrim=0:{coupe:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo:sample_rates=48000[a0];"
          f"[2:a]volume=0.5,adelay=2050|2050,apad,atrim=0:{N},aformat=channel_layouts=stereo:sample_rates=48000[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", carte, "-i", P("audio/sfx_ding.wav"), "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *ENC, out])

def couverture():   # gros plan du mouton stupéfait + 4 mots
    im = Image.open(P("travail/couv_src.jpg")).convert("RGB"); w, h = im.size
    im = im.crop((int(w * .2), 0, int(w * .8), h)).resize((BW, BH), Image.LANCZOS)
    c = Image.new("RGB", (W, H), "black"); c.paste(im, (0, BAND_Y)); d = ImageDraw.Draw(c)
    centre(d, 70, "9,99 € =", fnt(F_T, 150), fill=(255, 210, 58), stroke=6); centre(d, 1500, "10 € ?", fnt(F_T, 210), fill=(255, 210, 58), stroke=8)
    badge = S["badge"]; f = fnt(F_T, 54); bw = d.textlength(badge, font=f)
    d.rounded_rectangle([(W - bw) / 2 - 26, 1760, (W + bw) / 2 + 26, 1846], 16, fill=(200, 30, 30)); d.text(((W - bw) / 2, 1766), badge, font=f, fill="white")
    c.save(P(f"sortie/{NOM}_couverture.png"))

if __name__ == "__main__":
    calque(); sous_titres(); son()
    video(True, P(f"sortie/{NOM}.mp4"))
    video(False, P(f"sortie/{NOM}_sans_sous_titres.mp4"))
    youtube(); couverture()
    print(f"OK  durée {TOTAL:.1f}s")
