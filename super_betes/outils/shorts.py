#!/usr/bin/env python3
"""Fabrique les Shorts verticaux (1080×1920) à partir de l'épisode rendu.

  python shorts.py ../ep01_les_immortels

Pour chaque Short de SHORTS : découpe les répliques choisies dans sortie/<ep>.mp4,
met l'image 16:9 au centre sur un fond flouté, ajoute le titre accrocheur en haut,
des sous-titres mot à mot (minutage Scribe) et une carte de fin de 3 s qui renvoie vers l'épisode.
Le minutage reprend exactement celui d'anim/episode1.js (PAUSE, OUV_DUREE, KEV_DUREE).
"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI)
ep = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, "ep01_les_immortels")); nom = os.path.basename(ep)
E = json.load(open(os.path.join(ep, "voix", "episode.json")))
PAUSE, OUV, KEV, FIN = .55, 34.4, 23.6, 3.0
SORTIE = os.path.join(RACINE, "anim", "sortie")
VIDEO = os.environ.get("VIDEO") or os.path.join(SORTIE, nom + ".mp4")
TRAVAIL = os.path.join(SORTIE, "shorts"); os.makedirs(TRAVAIL, exist_ok=True)

SHORTS = [
    {"id": "gerard_espace", "repliques": ["s2_04", "s2_05"], "titre": ["CET ANIMAL A SURVÉCU", "DANS L'ESPACE"], "sous": "(sans combinaison)"},
    {"id": "josiane_immortelle", "repliques": ["s1_02", "s1_03"], "titre": ["CETTE MÉDUSE", "NE MEURT JAMAIS"], "sous": "(elle remonte le temps)"},
    {"id": "papy_400_ans", "repliques": ["s3_01", "s3_02"], "titre": ["CE REQUIN A", "PEUT-ÊTRE 400 ANS"], "sous": "(et il nage à 1 km/h)"},
]
EPISODE = {"ep01_les_immortels": "LES IMMORTELS"}.get(nom, nom)

# minutage absolu de chaque réplique dans l'épisode (même calcul que TL dans episode1.js)
R, t = {}, 0.0
for s in E["sections"]:
    if s["id"] == "s0":
        for p, r in zip([.5, 10.8, 20.8], s["repliques"]): R[r] = p
        t = OUV; continue
    u = t + 1.0
    for i, r in enumerate(s["repliques"]):
        if s["id"] == "s5" and i == 0: R[r] = t + .6; u = t + KEV + .3; continue
        R[r] = u; u += E["repliques"][r]["duree"] + PAUSE
    t = u + .9

def ass_temps(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def sous_titres(sh, debut, fin, fichier):
    """Sous-titres façon karaoké : 3 mots max par bloc, le mot prononcé en jaune et un peu plus gros."""
    mots = []
    for r in sh["repliques"]:
        for a, b, m in E["repliques"][r]["mots"]: mots.append([R[r] + a - debut, R[r] + b - debut, m])
    blocs, cur = [], []
    for w in mots:
        cur.append(w)
        if len(cur) == 3 or w[2][-1] in ".,!?…:;" : blocs.append(cur); cur = []
    if cur: blocs.append(cur)
    lignes = []
    for k, bl in enumerate(blocs):
        fin_bloc = min(bl[-1][1] + .35, blocs[k + 1][0][0] if k + 1 < len(blocs) else fin - debut)
        for i, w in enumerate(bl):
            a = w[0] if i else bl[0][0]; b = bl[i + 1][0] if i + 1 < len(bl) else fin_bloc
            txt = " ".join((r"{\c&H003FD2FF&\fscx112\fscy112}" + x[2].upper() + r"{\r}") if j == i else x[2].upper() for j, x in enumerate(bl))
            lignes.append(f"Dialogue: 0,{ass_temps(a)},{ass_temps(b)},Mots,,0,0,0,,{txt}")
    open(fichier, "w").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mots,Inter Display Black,96,&H00FFFFFF,&H00FFFFFF,&H000C1D3A,&H80000000,0,0,0,0,100,100,0,0,1,7,3,8,60,60,1440,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lignes) + "\n")

json.dump([{"id": s["id"], "titre": s["titre"], "sous": s["sous"], "episode": EPISODE} for s in SHORTS], open(os.path.join(TRAVAIL, "spec.json"), "w"), ensure_ascii=False)
subprocess.run(["node", os.path.join(RACINE, "anim", "habillage_short.js"), os.path.join(TRAVAIL, "spec.json"), TRAVAIL], check=True)

for sh in SHORTS:
    debut = R[sh["repliques"][0]] - .35
    dern = sh["repliques"][-1]; fin = R[dern] + E["repliques"][dern]["duree"] + .45
    d = fin - debut; ass = os.path.join(TRAVAIL, sh["id"] + ".ass"); sous_titres(sh, debut, fin, ass)
    tit, carte = os.path.join(TRAVAIL, f"titre_{sh['id']}.png"), os.path.join(TRAVAIL, f"fin_{sh['id']}.png")
    sortie = os.path.join(SORTIE, f"short_{sh['id']}.mp4")
    filtre = (
        f"[0:v]tpad=stop_mode=clone:stop_duration={FIN},split[a][b];"
        "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.18:saturation=1.2[fond];"
        "[b]crop=1500:1080:210:0,scale=1080:778[img];"
        "[fond][img]overlay=0:540[v1];"
        f"[v1][1:v]overlay=0:0:enable='lt(t,{d:.2f})'[v2];"
        f"[v2]ass={ass}:fontsdir=/usr/share/fonts[v3];"
        f"[2:v]format=rgba,fade=in:st=0:d=0.3:alpha=1,setpts=PTS+{d:.2f}/TB[carte];"
        f"[v3][carte]overlay=0:0:enable='gte(t,{d:.2f})'[v];"
        f"[0:a]afade=out:st={d - .4:.2f}:d=0.4,apad=pad_dur={FIN}[aud]"
    )
    subprocess.run(["ffmpeg", "-v", "warning", "-y", "-ss", f"{debut:.3f}", "-t", f"{d:.3f}", "-i", VIDEO,
                    "-loop", "1", "-t", f"{d + FIN:.2f}", "-i", tit, "-loop", "1", "-t", f"{FIN:.2f}", "-i", carte,
                    "-filter_complex", filtre, "-map", "[v]", "-map", "[aud]", "-t", f"{d + FIN:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sortie], check=True)
    print(f"{sortie}  {d + FIN:.1f} s")
