#!/usr/bin/env python3
"""Vidéos « un animal » en vertical 9:16 (YouTube Shorts, Instagram Reels, Facebook).

  python3 vertical.py ep01_les_immortels [s6 s5 …]

Part des morceaux déjà montés par solos.py (accroche, section, fin) et les recompose en 1080×1920 :
  bandeau titre en haut (N° · prénom + grand titre), l'image de l'épisode en grand au milieu sur fond flouté,
  sous-titres mot à mot en bas (lisibles sans le son), carte de fin verticale.
Écrit anim/sortie/verticales/<ep>/<n>_<id>.mp4, couverture_<id>.jpg et texte_<id>.md.
Les mots des voix d'accroche et de fin sont repérés une fois par la transcription ElevenLabs (gardés dans solos.json).
"""
import json, os, re, subprocess, sys, types
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI); sys.path.insert(0, ICI)
from solos_saison1 import SOLOS, EPISODES

nom = os.path.basename(os.path.abspath(os.path.join(RACINE, sys.argv[1]))); EP = os.path.join(RACINE, nom)
choix = sys.argv[2:] or ["s6", "s5", "s4", "s3", "s2", "s1"]
ANIM = os.path.join(RACINE, "anim")
SOLO = os.path.join(ANIM, "sortie", "solos", nom)
SORTIE = os.path.join(ANIM, "sortie", "verticales", nom); os.makedirs(SORTIE, exist_ok=True)
TRAV = os.path.join(ANIM, "travail", "solos", nom)
VOIX = os.path.join(EP, "solos")
TL = json.load(open(os.path.join(ANIM, "travail", f"tl_{nom}.json"))); S, R = TL["S"], TL["R"]
numero_ep = int(nom[2:4]); titre_ep = EPISODES[nom]
Y = 600                      # haut de la zone image (1080×608)
MAX = 179.5                  # limite des Shorts (3 min)
# passages retirés pour rester sous 3 min : répliques entières de la section (ids du script)
COUPES = {"gerard_espace": ["s2_01", "s2_07"], "jean_michel_coucou": ["s2_06", "s2_07"]}

def run(*a, **k): return subprocess.run(list(a), check=True, **k)
def duree(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

etat_f = os.path.join(VOIX, "solos.json"); etat = json.load(open(etat_f))
NE = None
def mots_voix(cle):
    """[(début, fin, mot)] de la voix neuve (transcription ElevenLabs, gardée dans solos.json)"""
    global NE
    if "mots" not in etat[cle]:
        if NE is None:
            argv = sys.argv; sys.argv = [argv[0], EP]
            src = open(os.path.join(ICI, "narration_elevenlabs.py"), encoding="utf-8").read().split("secs = sections_du_script()")[0]
            NE = types.ModuleType("ne"); exec(compile(src, "narration_elevenlabs.py", "exec"), NE.__dict__); sys.argv = argv
        st = NE.stt(os.path.join(VOIX, cle + ".mp3"))
        etat[cle]["mots"] = [[round(w["start"], 3), round(w["end"], 3), w["text"]] for w in st.get("words", []) if w.get("type") == "word"]
        json.dump(etat, open(etat_f, "w"), ensure_ascii=False, indent=1)
    return etat[cle]["mots"]

def ass_temps(t): t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def sous_titres(mots, fichier, fin_video):
    """sous-titres façon Shorts : 2 lignes max, le mot prononcé en jaune"""
    mots = [(a, b, m) for a, b, m in mots if m and not m.startswith(("(", "["))]
    colle = []
    for a, b, m in mots:   # une ponctuation seule (« : », « » », « ? ») reste avec le mot d'avant
        if colle and not re.search(r"\w", m) and "«" not in m: colle[-1] = (colle[-1][0], b, colle[-1][2] + "\u00a0" + m)
        else: colle.append((a, b, m))
    mots = colle
    blocs, cur = [], []
    for w in mots:
        txt = " ".join(x[2] for x in cur + [w])
        if cur and (len(txt) > 26 or re.search(r"[.!?…]$", cur[-1][2]) or w[0] - cur[-1][1] > .7): blocs.append(cur); cur = []
        cur.append(w)
    if cur: blocs.append(cur)
    lignes = []
    for i, bl in enumerate(blocs):
        fin_bloc = min(bl[-1][1] + .6, blocs[i + 1][0][0] if i + 1 < len(blocs) else fin_video)
        for j, (a, b, m) in enumerate(bl):
            deb = a if j else a - .05; fin = bl[j + 1][0] if j + 1 < len(bl) else fin_bloc
            txt = " ".join(("{\\c&H3FD2FF&}" + x.upper() + "{\\c&HFFFFFF&}") if k == j else x.upper() for k, (_, _, x) in enumerate(bl))
            lignes.append(f"Dialogue: 0,{ass_temps(deb)},{ass_temps(fin)},Sous,,0,0,0,,{txt}")
    open(fichier, "w", encoding="utf-8").write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sous,Montserrat Black,76,&H00FFFFFF,&H00FFFFFF,&H000C1D3A,&H99000000,0,0,0,0,100,100,0,0,1,7,4,8,60,60,1262,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lignes) + "\n")

FLOU = "scale=-2:480,crop=270:480,boxblur=12:2,scale=1080:1920,eq=brightness=-0.14:saturation=1.1"
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30"]

def un_vertical(sid):
    cfg = SOLOS[nom][sid]; ident = cfg["id"]; n = 7 - int(sid[1:])
    src = os.path.join(SOLO, f"{n}_{ident}.mp4")
    p1, p2, p3 = (os.path.join(TRAV, f"{ident}_{i}.mp4") for i in (1, 2, 3))
    da, db, df = duree(p1), duree(p2), duree(p3); T = T0 = duree(src)
    sec = S[sid]; a, b = sec["debut"] + .6, sec["fin"] - .6
    print(f"== {nom} {sid} {ident}  {da:.1f} + {db:.1f} + {df:.1f} = {T:.1f} s")
    # mots, sur le temps de la vidéo finale
    mots = [(x + .5, y + .5, m) for x, y, m in mots_voix(ident + "_accroche")]
    for rid, r in R.items():
        for x, y, m in r["mots"]:
            t = r["t"] + x
            if a <= t < b - .2: mots.append((t - a + da, r["t"] + y - a + da, m))
    mots += [(x + .4 + da + db, y + .4 + da + db, m) for x, y, m in mots_voix(ident + "_fin")]
    mots.sort()
    # coupes (Shorts ≤ 3 min) : de juste avant la réplique à juste avant la suivante, sur le temps de la vidéo finale
    trous = []
    for rid in COUPES.get(ident, []):
        suiv = min((r["t"] for r in R.values() if r["t"] > R[rid]["t"] + .1), default=b + a)
        trous.append((R[rid]["t"] - .3 - a + da, min(suiv, b) - .3 - a + da))
    def decale(x): return x - sum(max(0, min(x, y1) - y0) for y0, y1 in trous)
    if trous:
        mots = [(decale(x), decale(y), m) for x, y, m in mots if not any(y0 <= x < y1 for y0, y1 in trous)]
        T = decale(T)
    ass = os.path.join(TRAV, f"{ident}_v.ass"); sous_titres(mots, ass, T)
    garde = "not(" + "+".join(f"between(t,{y0:.3f},{y1:.3f})" for y0, y1 in trous) + ")" if trous else None
    # habillage
    spec = json.load(open(os.path.join(TRAV, f"{ident}_spec.json")))
    for s in spec: s["y_video"] = Y; s["titre_ep"] = titre_ep.upper()
    specv = os.path.join(TRAV, f"{ident}_specv.json"); json.dump(spec, open(specv, "w"), ensure_ascii=False)
    run("node", os.path.join(ANIM, "habillage_vertical.js"), specv, TRAV)
    img, fige = os.path.join(TRAV, f"{ident}_image.jpg"), os.path.join(TRAV, f"{ident}_fige.jpg")
    out = os.path.join(SORTIE, f"{n}_{ident}.mp4")
    fc = (f"[0:v]split[i1][i2];[i1]{FLOU}[b1];"
          f"[i2]scale=2304:1296,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x608:fps=30[f1];"
          f"[b1][f1]overlay=0:{Y},fade=out:st={da - .2:.2f}:d=0.2:color=white,setsar=1[v1];"
          f"[1:v]setpts=PTS-STARTPTS,split[j1][j2];[j1]{FLOU}[b2];[j2]scale=1080:608[f2];[b2][f2]overlay=0:{Y},setsar=1[v2];"
          f"[2:v]{FLOU}[b3];[4:v]format=rgba,fade=in:st=0:d=0.4:alpha=1[c3];[b3][c3]overlay=0:0,fade=out:st={df - .5:.2f}:d=0.5,setsar=1[v3];"
          f"[v1][v2][v3]concat=n=3:v=1:a=0,fps=30[vc];"
          f"[3:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[h];[vc][h]overlay=0:0:enable='lt(t,{da + db:.3f})'[vh];"
          + (f"[vh]select='{garde}',setpts=N/FRAME_RATE/TB[vs];[5:a]aselect='{garde}',asetpts=N/SR/TB[a];[vs]" if garde else "[vh]") + f"ass={ass}:fontsdir={os.path.join(ANIM, 'fonts', 'statique')}[v]")
    run("ffmpeg", "-v", "error", "-y",
        "-framerate", "30", "-loop", "1", "-t", f"{da:.3f}", "-i", img,
        "-i", p2,
        "-framerate", "30", "-loop", "1", "-t", f"{df:.3f}", "-i", fige,
        "-framerate", "30", "-loop", "1", "-t", f"{T0:.3f}", "-i", os.path.join(TRAV, f"haut_{ident}.png"),
        "-framerate", "30", "-loop", "1", "-t", f"{df:.3f}", "-i", os.path.join(TRAV, f"finv_{ident}.png"),
        "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "[a]" if garde else "5:a", *ENC, *(["-c:a", "aac", "-b:a", "192k"] if garde else ["-c:a", "copy"]), "-t", f"{T:.3f}", "-movflags", "+faststart", out)
    os.replace(os.path.join(TRAV, f"miniature_v_{ident}.jpg"), os.path.join(SORTIE, f"couverture_{ident}.jpg"))
    # texte de publication court (Shorts / Reels / Facebook)
    md = open(os.path.join(SOLO, f"youtube_{ident}.md"), encoding="utf-8").read()
    desc = md.split("## Description\n", 1)[1].split("\n\n")[0].strip()
    prenom = spec[0]["prenom"].title()
    open(os.path.join(SORTIE, f"texte_{ident}.md"), "w", encoding="utf-8").write(f"""# {prenom} · vertical ({T // 60:.0f}:{T % 60:02.0f})

Fichiers : `{os.path.basename(out)}` · couverture : `couverture_{ident}.jpg`

## Titre (YouTube Shorts)
{cfg['titre']} #shorts

## Légende (Instagram / Facebook / description du Short)
{desc}

N°{sid[1:]} du classement « {titre_ep} ». Le classement complet : épisode {numero_ep} de Super-Bêtes, sur la chaîne YouTube.

#animaux #nature #science #superbetes #shorts #reels

## Crédits (à mettre dans la description YouTube)
""" + md.split("📚", 1)[1].split("\n#", 1)[0].replace(" Sources scientifiques (épisode complet)\n", "📚 Sources : ", 1).strip() + "\n")
    print(f"   {out}  {duree(out):.1f} s" + ("   ⚠ plus de 3 min" if T > MAX else ""))

for sid in choix: un_vertical(sid)
