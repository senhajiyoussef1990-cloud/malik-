#!/usr/bin/env python3
"""Fabrique les Shorts verticaux (1080×1920) à partir de l'épisode rendu.

  python shorts.py ../ep01_les_immortels

Pour chaque Short de SHORTS : découpe les répliques choisies dans sortie/<ep>.mp4,
met l'image 16:9 au centre sur un fond flouté, ajoute le titre accrocheur en haut,
des sous-titres mot à mot (minutage Scribe) et une carte de fin de 3 s qui renvoie vers l'épisode.
Le minutage vient d'anim/travail/tl_<ep>.json (rendu_episode.js --tl).
"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI)
ep = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, "ep01_les_immortels")); nom = os.path.basename(ep)
FIN = 3.0
SORTIE = os.path.join(RACINE, "anim", "sortie")
VIDEO = os.environ.get("VIDEO") or os.path.join(SORTIE, nom + ".mp4")
TRAVAIL = os.path.join(SORTIE, "shorts"); os.makedirs(TRAVAIL, exist_ok=True)

TOUS = {
    "ep01_les_immortels": ("LES IMMORTELS", [
        {"id": "gerard_espace", "repliques": ["s2_04", "s2_05"], "titre": ["CET ANIMAL A SURVÉCU", "DANS L'ESPACE"], "sous": "(sans combinaison)", "plein": True},
        {"id": "josiane_immortelle", "repliques": ["s1_02", "s1_03"], "titre": ["CETTE MÉDUSE", "NE MEURT JAMAIS"], "sous": "(elle remonte le temps)", "plein": True},
        {"id": "papy_400_ans", "repliques": ["s3_01", "s3_02"], "titre": ["CE REQUIN A", "PEUT-ÊTRE 400 ANS"], "sous": "(et il nage à 1 km/h)", "plein": True},
    ]),
    "ep02_les_arnaqueurs": ("LES ARNAQUEURS", [
        {"id": "gilbert_fait_le_mort", "repliques": ["s6_02", "s6_03"], "titre": ["CET ANIMAL", "FAIT LE MORT"], "sous": "(et il sent le cadavre)", "plein": True},
        {"id": "vanessa_femme_fatale", "repliques": ["s4_02", "s4_03", "s4_04"], "titre": ["LA LUCIOLE", "FEMME FATALE"], "sous": "(premier rendez-vous… et dernier)"},
        {"id": "mireille_mille_visages", "repliques": ["s1_02", "s1_03"], "titre": ["CETTE PIEUVRE A", "MILLE VISAGES"], "sous": "(elle imite ses ennemis)"},
    ]),
    "ep03_les_costauds": ("LES COSTAUDS", [
        {"id": "roger_six_autobus", "repliques": ["s3_03", "s3_04"], "titre": ["CE SCARABÉE TIRE", "6 AUTOBUS"], "sous": "(à condition de manger sa bouse)", "plein": True},
        {"id": "mimi_bat_roger", "repliques": ["s2_02", "s2_03"], "titre": ["PLUS FORT QUE", "L'INSECTE LE PLUS FORT"], "sous": "(et grand comme un point)", "plein": True},
        {"id": "rocky_poing_80kmh", "repliques": ["s1_02", "s1_03"], "titre": ["CETTE CREVETTE", "BOXE À 80 KM/H"], "sous": "(et frappe deux fois)", "plein": True},
    ]),
}
import textes_saison1
TOUS.update(textes_saison1.TOUS)
EPISODE, SHORTS = TOUS[nom]

# minutage absolu de chaque réplique : celui du rendu (anim/travail/tl_<ep>.json, écrit par rendu_episode.js)
TL = json.load(open(os.path.join(RACINE, "anim", "travail", f"tl_{nom}.json")))["R"]
R = {k: v["t"] for k, v in TL.items()}

def ass_temps(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def sous_titres(sh, debut, fin, fichier):
    """Sous-titres façon karaoké : 3 mots max par bloc, le mot prononcé en jaune et un peu plus gros."""
    mots = []
    for r in sh["repliques"]:
        for a, b, m in TL[r]["mots"]: mots.append([R[r] + a - debut, R[r] + b - debut, m])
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
    dern = sh["repliques"][-1]; fin = R[dern] + TL[dern]["d"] + .45
    d = fin - debut; ass = os.path.join(TRAVAIL, sh["id"] + ".ass"); sous_titres(sh, debut, fin, ass)
    tit, carte = os.path.join(TRAVAIL, f"titre_{sh['id']}.png"), os.path.join(TRAVAIL, f"fin_{sh['id']}.png")
    sortie = os.path.join(SORTIE, f"short_{sh['id']}.mp4")
    filtre = (
        f"[0:v]tpad=stop_mode=clone:stop_duration={FIN},split[a][b];"
        "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.18:saturation=1.2[fond];"
        + ("[b]scale=1080:608[img];[fond][img]overlay=0:625[v1];" if sh.get("plein") else  # scène large : image entière
           "[b]crop=1500:1080:210:0,scale=1080:778[img];[fond][img]overlay=0:540[v1];") +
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
