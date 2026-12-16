#!/usr/bin/env python3
"""Vidéos « un animal » (≈ 2 min) tirées des épisodes de la saison 1.

  python3 solos.py ep06_les_rapides [s6 s5 …]      (sans section : les six animaux)

Chaque vidéo = accroche (voix neuve + extrait de la section + grand titre)
             + la section de l'animal telle qu'elle est dans l'épisode (moment muet compris)
             + fin (voix neuve sur l'image figée + carte « classement complet / abonne-toi »).
Écrit anim/sortie/solos/<ep>/<n>_<id>.mp4, miniature_<id>.jpg, youtube_<id>.md
et garde les voix dans <ep>/solos/ (accroche/fin, mp3 + solos.json).
"""
import json, os, subprocess, sys, importlib
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI); sys.path.insert(0, ICI)
from solos_saison1 import SOLOS, EPISODES

nom = os.path.basename(os.path.abspath(os.path.join(RACINE, sys.argv[1]))); EP = os.path.join(RACINE, nom)
choix = sys.argv[2:] or ["s6", "s5", "s4", "s3", "s2", "s1"]
VIDEO = os.path.join(RACINE, "anim", "sortie", nom + ".mp4")
SORTIE = os.path.join(RACINE, "anim", "sortie", "solos", nom); os.makedirs(SORTIE, exist_ok=True)
TRAV = os.path.join(RACINE, "anim", "travail", "solos", nom); os.makedirs(TRAV, exist_ok=True)
VOIX = os.path.join(EP, "solos"); os.makedirs(VOIX, exist_ok=True)
TL = json.load(open(os.path.join(RACINE, "anim", "travail", f"tl_{nom}.json"))); S, R = TL["S"], TL["R"]
numero_ep = int(nom[2:4]); titre_ep = EPISODES[nom]
SR = 48000

def run(*a, **k): return subprocess.run(list(a), check=True, **k)
def duree(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

# ------------------------------------------------------------------ voix (ElevenLabs, même narrateur et réglages que les épisodes)
sys.argv = [sys.argv[0], EP]   # narration_elevenlabs lit sys.argv[1] à l'import
import types
src = open(os.path.join(ICI, "narration_elevenlabs.py"), encoding="utf-8").read().split("secs = sections_du_script()")[0]
NE = types.ModuleType("ne"); exec(compile(src, "narration_elevenlabs.py", "exec"), NE.__dict__)
etat_f = os.path.join(VOIX, "solos.json"); etat = json.load(open(etat_f)) if os.path.exists(etat_f) else {}

def voix(cle, texte):
    mp3 = os.path.join(VOIX, cle + ".mp3"); old = etat.get(cle)
    if old and old["texte"] == texte and os.path.exists(mp3): return mp3
    meilleur = None
    for essai in range(3):
        tmp = mp3 + f".{essai}.mp3"; NE.tts(texte, tmp)
        st = NE.stt(tmp); obtenu = st.get("text", "")
        sc = NE.score(texte, obtenu); print(f"  {cle} essai {essai + 1} score {sc:.2f}")
        if not meilleur or sc > meilleur[0]: meilleur = (sc, tmp, obtenu)
        if sc >= .88: break
    os.replace(meilleur[1], mp3)
    for essai in range(3):
        f = mp3 + f".{essai}.mp3"
        if os.path.exists(f): os.remove(f)
    etat[cle] = {"texte": texte, "score": round(meilleur[0], 3), "transcription": meilleur[2], "duree": round(duree(mp3), 2)}
    json.dump(etat, open(etat_f, "w"), ensure_ascii=False, indent=1)
    return mp3

# ------------------------------------------------------------------ musique libre sous l'accroche et la fin (même morceau que la section)
sys.argv = [sys.argv[0]]; MU = importlib.import_module("musique")
def morceaux_section():
    """titre du morceau libre de chaque section, comme musique.py l'a choisi pour l'épisode"""
    def mot(rid, w):
        import unicodedata
        n = lambda s: "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn")
        for a, _, m in R[rid]["mots"]:
            if n(m).strip(".,!?«» :").startswith(n(w)): return R[rid]["t"] + a
        return R[rid]["t"]
    plan = {"ep02": MU.plan_ep02, "ep03": MU.plan_ep03, "ep04": MU.plan_ep04, "ep05": MU.plan_ep05, "ep06": MU.plan_ep06,
            "ep07": MU.plan_ep07, "ep08": MU.plan_ep08}.get(nom[:4], MU.plan_ep01)(S, R, mot)
    out = {}
    for k, (a, b, amb, vol) in enumerate(plan):
        for sid, s in S.items():
            if abs(s["debut"] - a) < .01: out[sid] = (amb, MU.LIBRE[amb][(numero_ep + k) % len(MU.LIBRE[amb])], k)
    return out
MSEC = morceaux_section()

def lit_audio(f):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def ecrit_wav(x, f):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)

def bande(mp3, amb, graine, avant, apres, sortie):
    """voix + musique : la musique joue seule `avant` s, baisse sous la voix, remonte `apres` s à la fin"""
    v = lit_audio(mp3); n = int((avant + len(v) / SR + apres) * SR)
    m = MU.libre(amb, n / SR + 1, graine)[:n] * .5
    env = np.full(n, .28, np.float32); i0, i1 = int(avant * SR), int(avant * SR) + len(v)
    r = int(.35 * SR)
    env[:i0] = 1; env[i0:i0 + r] = np.linspace(1, .28, r)[:max(0, min(r, n - i0))]
    if apres > 0: env[i1:] = np.linspace(.28, 1, n - i1) if n > i1 else env[i1:]
    m *= env[:, None]
    fo = int(.6 * SR); m[-fo:] *= np.linspace(1, 0, fo)[:, None]; fi = int(.15 * SR); m[:fi] *= np.linspace(0, 1, fi)[:, None]
    out = m.copy(); out[i0:i1] += v
    ecrit_wav(out, sortie); return n / SR

# ------------------------------------------------------------------ montage
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
LN = "loudnorm=I=-14:TP=-1.5:LRA=11"

def sources(texte):
    """sources scientifiques de l'épisode qui concernent cet animal (repli : toutes)"""
    md = open(os.path.join(EP, "youtube.md"), encoding="utf-8").read()
    if "📚" not in md: return ""
    ligne = md.split("📚", 1)[1].split("\n", 2)[1].strip()
    return ligne

def un_solo(sid):
    cfg = SOLOS[nom][sid]; sec = S[sid]; ident = cfg["id"]
    sec_md = [l for l in open(os.path.join(EP, "script.md"), encoding="utf-8") if l.startswith(f"## {sid[1:]}. ")][0]
    prenom = sec_md.split(". ", 1)[1].split(",")[0].strip().title().replace("Jean-Claude", "Jean-Claude")
    espece = sec_md.split(",", 1)[1].split("—")[0].strip()
    print(f"== {nom} {sid} {ident} ({prenom}, {espece})")
    acc, fin = voix(ident + "_accroche", cfg["accroche"]), voix(ident + "_fin", cfg["fin"])
    amb, titre_mus, k = MSEC.get(sid, ("theme", "Carefree", 0))
    amb_fin = MSEC.get("sconclusion", ("theme", "", 0))
    da = bande(acc, amb, numero_ep + k, .5, .6, os.path.join(TRAV, f"{ident}_acc.wav"))
    df = bande(fin, amb_fin[0], numero_ep + amb_fin[2], .4, 1.6, os.path.join(TRAV, f"{ident}_fin.wav"))
    a, b = sec["debut"] + .6, sec["fin"] - .6
    img = os.path.join(TRAV, f"{ident}_image.jpg")   # image propre de l'animal (moment muet), pour l'accroche et la miniature
    if "image_r" in cfg: t_img = R[cfg["image_r"][0]]["t"] + cfg["image_r"][1]
    elif numero_ep == 1: t_img = a + {"s3": 9.06}.get(sid, .2)     # épisode 1 : pas de moment muet
    else: t_img = a + 1.6
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{t_img:.2f}", "-i", VIDEO, "-frames:v", "1", "-q:v", "2", img)
    fige = os.path.join(TRAV, f"{ident}_fige.jpg")
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{b - .1:.2f}", "-i", VIDEO, "-frames:v", "1", "-q:v", "2", fige)
    spec = os.path.join(TRAV, f"{ident}_spec.json")
    json.dump([{"id": ident, "l1": cfg["l1"], "l2": cfg["l2"], "sticker": cfg["sticker"], "prenom": prenom.upper(), "num": int(sid[1:]),
                "episode": f"SUPER-BÊTES #{numero_ep} · {titre_ep.upper()}", "numero_ep": numero_ep, "image": img}], open(spec, "w"), ensure_ascii=False)
    run("node", os.path.join(RACINE, "anim", "habillage_solo.js"), spec, TRAV)
    p1, p2, p3 = (os.path.join(TRAV, f"{ident}_{i}.mp4") for i in (1, 2, 3))
    # 1. accroche : image de l'animal qui zoome + grand titre + voix neuve
    run("ffmpeg", "-v", "error", "-y", "-framerate", "30", "-loop", "1", "-t", f"{da:.3f}", "-i", img, "-framerate", "30", "-loop", "1", "-t", f"{da:.3f}", "-i", os.path.join(TRAV, f"titre_{ident}.png"),
        "-i", os.path.join(TRAV, f"{ident}_acc.wav"), "-filter_complex",
        f"[0:v]scale=2304:1296,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30[f];"
        f"[1:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={da - .35:.2f}:d=0.3:alpha=1[t];[f][t]overlay=0:0,fade=out:st={da - .2:.2f}:d=0.2:color=white[v];[2:a]{LN}[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{da:.3f}", *ENC, p1)
    # 2. la section (moment muet, approche, toute la présentation)
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", VIDEO, "-filter_complex",
        f"[0:v]setpts=PTS-STARTPTS,fade=in:st=0:d=0.25:color=white[v];[0:a]asetpts=PTS-STARTPTS,afade=in:d=0.3,afade=out:st={b - a - .5:.2f}:d=0.5[a]",
        "-map", "[v]", "-map", "[a]", *ENC, p2)
    # 3. fin : image figée qui zoome doucement, carte de fin, voix neuve
    run("ffmpeg", "-v", "error", "-y", "-framerate", "30", "-loop", "1", "-t", f"{df:.3f}", "-i", fige, "-framerate", "30", "-loop", "1", "-t", f"{df:.3f}", "-i", os.path.join(TRAV, f"fin_{ident}.png"),
        "-i", os.path.join(TRAV, f"{ident}_fin.wav"), "-filter_complex",
        f"[0:v]scale=2112:1188,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,gblur=sigma=6[f];"
        f"[1:v]format=rgba,fade=in:st=0:d=0.4:alpha=1[c];[f][c]overlay=0:0,fade=out:st={df - .5:.2f}:d=0.5[v];[2:a]{LN}[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{df:.3f}", *ENC, p3)
    liste = os.path.join(TRAV, f"{ident}_liste.txt"); open(liste, "w").write("".join(f"file '{p}'\n" for p in (p1, p2, p3)))
    final = os.path.join(SORTIE, f"{7 - int(sid[1:])}_{ident}.mp4")
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste, "-c", "copy", "-movflags", "+faststart", final)
    os.replace(os.path.join(TRAV, f"miniature_{ident}.jpg"), os.path.join(SORTIE, f"miniature_{ident}.jpg"))
    total = duree(final)
    # texte YouTube
    credit = [titre_mus] + ([amb_fin[1]] if amb_fin[1] and amb_fin[1] != titre_mus else [])
    if numero_ep == 1: musique = f"Musique : composition originale ; accroche et fin : {', '.join('« ' + c + ' »' for c in credit)} de Kevin MacLeod (incompetech.com), licence Creative Commons Attribution 4.0 (creativecommons.org/licenses/by/4.0/)."
    else: musique = f"Musique : {', '.join('« ' + c + ' »' for c in credit)} de Kevin MacLeod (incompetech.com), licence Creative Commons Attribution 4.0 (creativecommons.org/licenses/by/4.0/)."
    import re
    accroche_txt = re.sub(r"\[[^\]]*\]\s*", "", cfg["accroche"]).replace(" … ", " ").strip()
    open(os.path.join(SORTIE, f"youtube_{ident}.md"), "w", encoding="utf-8").write(f"""# {prenom} · {espece} — vidéo « un animal » ({total // 60:.0f}:{total % 60:02.0f})

Fichiers : `{os.path.basename(final)}` · miniature : `miniature_{ident}.jpg`

## Titre
{cfg['titre']} | Super-Bêtes

## Description
{accroche_txt}

{prenom} est le numéro {sid[1:]} du classement « {titre_ep} » de Super-Bêtes. Le classement complet est dans l'épisode {numero_ep} : « Super-Bêtes #{numero_ep} · {titre_ep} », sur la chaîne.

Super-Bêtes te présente les animaux les plus bizarres (et les plus forts) de la planète. Abonne-toi pour ne rater aucune Super-Bête !

📚 Sources scientifiques (épisode complet)
{sources(cfg)}

Animation originale. {musique}
Narration : voix de synthèse (ElevenLabs).

#animaux #science #superbetes

## Tags
{prenom}, {espece}, animaux, animaux incroyables, science, nature, dessin animé, documentaire animalier, Super-Bêtes, {titre_ep}
""")
    print(f"   {final}  {total:.1f} s")
    return final

for sid in choix: un_solo(sid)
