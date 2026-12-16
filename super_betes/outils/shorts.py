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

# Montage « accroche » : chaque Short enchaîne des phrases choisies dans l'épisode (réplique, 1re phrase, dernière phrase),
# pas forcément à la suite : l'accroche la plus forte d'abord, puis la présentation de l'animal, puis la chute.
SEGMENTS = {
    "gilbert_fait_le_mort": [["s6_02", 2, 4], ["s6_00", 1, 2], ["s6_02", 5, 6], ["s6_03", 1, 2], ["s6_04", 1, 1], ["s6_05", 2, 3]],
    "vanessa_femme_fatale": [["s4_00", 1, 2], ["s4_01", 0, 0], ["s4_03", 0, 4], ["s4_04", 0, 2]],
    "mireille_mille_visages": [["s1_00", 3, 3], ["s1_00", 5, 5], ["s1_02", 1, 7], ["s1_03", 2, 3], ["s1_04", 2, 2]],
    "roger_six_autobus": [["s3_03", 3, 4], ["s3_00", 3, 5], ["s3_03", 1, 2], ["s3_04", 0, 2]],
    "mimi_bat_roger": [["s2_00", 1, 9], ["s2_02", 0, 2], ["s2_05", 2, 3]],
    "rocky_poing_80kmh": [["s1_00", 2, 2], ["s1_01", 3, 4], ["s1_02", 2, 3], ["s1_03", 1, 2], ["s1_03", 4, 4], ["s1_04", 0, 1]],
    "herve_artiste": [["s1_02", 1, 2], ["s1_00", 2, 2], ["s1_01", 0, 0], ["s1_01", 2, 4], ["s1_02", 0, 0], ["s1_05", 3, 3]],
    "didier_vu_espace": [["s6_04", 1, 2], ["s6_01", 0, 2], ["s6_02", 0, 5]],
    "thierry_garconniere": [["s2_01", 3, 3], ["s2_00", 1, 1], ["s2_02", 0, 1], ["s2_03", 1, 1], ["s2_04", 1, 2], ["s2_05", 4, 4]],
    "dorothee_mortelle": [["s1_02", 1, 1], ["s1_00", 2, 2], ["s1_01", 0, 5], ["s1_02", 2, 4]],
    "bertrand_crapaud": [["s3_00", 5, 5], ["s3_01", 3, 3], ["s3_02", 0, 0], ["s3_03", 1, 5], ["s3_04", 0, 3]],
    "laurent_coude": [["s6_01", 0, 4], ["s6_02", 1, 4], ["s6_02", 5, 7]],
    "frederic_389": [["s1_02", 0, 0], ["s1_00", 1, 2], ["s1_01", 1, 4], ["s1_02", 1, 3], ["s1_05", 1, 1]],
    "hugo_menteur": [["s6_02", 3, 3], ["s6_00", 0, 2], ["s6_01", 0, 1], ["s6_02", 0, 1], ["s6_02", 4, 4]],
    "odile_ejectable": [["s3_03", 3, 3], ["s3_00", 1, 2], ["s3_01", 1, 2], ["s3_03", 1, 2], ["s3_04", 1, 2]],
    "odette_53_mois": [["s1_03", 2, 2], ["s1_00", 1, 4], ["s1_02", 0, 1], ["s1_03", 0, 1], ["s1_05", 3, 4]],
    "hippolyte_papa_enceint": [["s2_02", 3, 3], ["s2_00", 0, 2], ["s2_02", 1, 2], ["s2_03", 3, 5], ["s2_04", 0, 2]],
    "sabine_maman_buffet": [["s5_01", 2, 3], ["s5_00", 1, 5], ["s5_02", 0, 1], ["s5_03", 3, 5]],
    "melanie_300000": [["s6_02", 3, 4], ["s6_00", 1, 4], ["s6_02", 0, 0], ["s6_02", 2, 2], ["s6_02", 5, 6], ["s6_03", 4, 5]],
    "raymond_chaleur": [["s5_02", 3, 3], ["s5_00", 0, 3], ["s5_02", 1, 2], ["s5_03", 0, 3], ["s5_04", 2, 3]],
    "etienne_eclair": [["s2_03", 2, 2], ["s2_00", 0, 5], ["s2_01", 0, 1], ["s2_03", 0, 0], ["s2_03", 3, 3]],
}

# minutage absolu de chaque réplique : celui du rendu (anim/travail/tl_<ep>.json, écrit par rendu_episode.js)
TL = json.load(open(os.path.join(RACINE, "anim", "travail", f"tl_{nom}.json")))["R"]
R = {k: v["t"] for k, v in TL.items()}

def phrases(rid):
    """phrases de la réplique ; pour une 1re réplique d'animal, l'interpellation ajoutée avant « Numéro… » est ignorée"""
    import unicodedata
    m = TL[rid]["mots"]; out, cur = [], []
    nm = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
    saute = 0
    if rid.endswith("_00") and rid != "s0_00":
        i = next((j for j, w in enumerate(m) if nm(w[2]).startswith("numero")), 0)
        saute = i - 1 if i > 0 and nm(m[i - 1][2]).startswith("et") else i
    for i, w in enumerate(m):
        if i < saute: continue
        cur.append(i)
        if w[2][-1] in ".!?…" or i == len(m) - 1: out.append(cur); cur = []
    return out

def morceaux(sh):
    """[(début absolu, fin absolue, mots de la tranche)] : répliques entières, ou phrases choisies (SEGMENTS)."""
    if sh["id"] not in SEGMENTS:
        debut = R[sh["repliques"][0]] - .35; dern = sh["repliques"][-1]; fin = R[dern] + TL[dern]["d"] + .45
        return [(debut, fin, [[R[r] + a, R[r] + b, m] for r in sh["repliques"] for a, b, m in TL[r]["mots"]])]
    out = []
    for rid, p0, p1 in SEGMENTS[sh["id"]]:
        ph = phrases(rid); idx = [i for p in ph[p0:p1 + 1] for i in p]; m = TL[rid]["mots"]
        a = R[rid] + m[idx[0]][0] - .2; b = R[rid] + m[idx[-1]][1] + .35
        if idx[-1] + 1 < len(m): b = min(b, R[rid] + m[idx[-1] + 1][0] - .05)
        out.append((a, b, [[R[rid] + m[i][0], R[rid] + m[i][1], m[i][2]] for i in idx]))
    return out

def ass_temps(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def sous_titres(morc, fin, fichier):
    """Sous-titres façon karaoké : 3 mots max par bloc, le mot prononcé en jaune et un peu plus gros."""
    mots, t0, debut = [], 0, 0
    for a, b, ms in morc:
        mots += [[x - a + t0, y - a + t0, m] for x, y, m in ms]; t0 += b - a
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
    morc = morceaux(sh); n = len(morc)
    d = sum(b - a for a, b, _ in morc); ass = os.path.join(TRAVAIL, sh["id"] + ".ass"); sous_titres(morc, d, ass)
    tit, carte = os.path.join(TRAVAIL, f"titre_{sh['id']}.png"), os.path.join(TRAVAIL, f"fin_{sh['id']}.png")
    sortie = os.path.join(SORTIE, f"short_{sh['id']}.mp4")
    entrees = []
    for a, b, _ in morc: entrees += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", VIDEO]
    raccord = "".join(f"[{i}:v]setpts=PTS-STARTPTS[v{i}];[{i}:a]asetpts=PTS-STARTPTS,afade=in:d=0.04,afade=out:st={morc[i][1] - morc[i][0] - .06:.3f}:d=0.06[a{i}];" for i in range(n)) \
        + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];"
    filtre = (
        raccord + f"[cv]tpad=stop_mode=clone:stop_duration={FIN},split[a][b];"
        "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.18:saturation=1.2[fond];"
        + ("[b]scale=1080:608[img];[fond][img]overlay=0:625[v1];" if sh.get("plein") else  # scène large : image entière
           "[b]crop=1500:1080:210:0,scale=1080:778[img];[fond][img]overlay=0:540[v1];") +
        f"[v1][{n}:v]overlay=0:0:enable='lt(t,{d:.2f})'[v2];"
        f"[v2]ass={ass}:fontsdir=/usr/share/fonts[v3];"
        f"[{n + 1}:v]format=rgba,fade=in:st=0:d=0.3:alpha=1,setpts=PTS+{d:.2f}/TB[carte];"
        f"[v3][carte]overlay=0:0:enable='gte(t,{d:.2f})'[v];"
        f"[ca]afade=out:st={d - .4:.2f}:d=0.4,apad=pad_dur={FIN}[aud]"
    )
    subprocess.run(["ffmpeg", "-v", "warning", "-y", *entrees,
                    "-loop", "1", "-t", f"{d + FIN:.2f}", "-i", tit, "-loop", "1", "-t", f"{FIN:.2f}", "-i", carte,
                    "-filter_complex", filtre, "-map", "[v]", "-map", "[aud]", "-t", f"{d + FIN:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sortie], check=True)
    print(f"{sortie}  {d + FIN:.1f} s  ({n} extraits)")
