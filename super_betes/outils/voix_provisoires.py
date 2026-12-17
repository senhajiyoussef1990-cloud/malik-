"""Voix provisoires (muettes) pour animer un épisode avant d'enregistrer la vraie narration.

Usage : python3 outils/voix_provisoires.py ep09_les_gloutons
Pour chaque réplique 🗨️ du script : un mp3 silencieux de la durée estimée (≈ 0,32 s par mot + 0,5 s par fin de phrase)
et un minutage des mots régulier, marqués "provisoire": true dans voix/repliques.json.
narration_elevenlabs.py régénère ensuite ces répliques avec la vraie voix (il ne les réutilise pas).
"""
import json, os, re, subprocess, sys
sys.argv = [sys.argv[0], sys.argv[1]]
ep = sys.argv[1]
src = open(os.path.join(os.path.dirname(__file__), "narration_elevenlabs.py"), encoding="utf-8").read()
ns = {"__name__": "x", "sys": sys}
exec(src.split("secs = sections_du_script()")[0], ns)   # fonctions sans lancer la génération
dossier = os.path.join(ep, "voix"); os.makedirs(dossier, exist_ok=True)
sortie = os.path.join(dossier, "repliques.json")
etat = json.load(open(sortie)) if os.path.exists(sortie) else {}
secs = ns["sections_du_script"]()
for s in secs:
    for i, texte in enumerate(s["repliques"]):
        rid = f"{s['id']}_{i:02d}"; mp3 = os.path.join(dossier, rid + ".mp3")
        old = etat.get(rid)
        if old and not old.get("provisoire"): continue          # vraie voix déjà là
        if old and old.get("texte") == texte and os.path.exists(mp3) and old.get("K") == .728: continue
        K = .728   # calé sur la vraie voix de l'épisode 8
        propre = re.sub(r"\[[^\]]*\]", " ", texte).replace("…", " … ")
        t, mots = 0.25, []
        for m in propre.split():
            if m == "…": t += .6 * K; continue
            d = (.18 + .045 * len(m)) * K
            mots.append([round(t, 3), round(t + d, 3), m]); t += d + .06 * K
            if m[-1] in ".?!": t += .5 * K
            elif m[-1] in ",:;": t += .2 * K
        duree = round(t + .3, 3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(duree), "-c:a", "libmp3lame", "-b:a", "64k", mp3], check=True)
        etat[rid] = {"id": rid, "section": s["id"], "texte": texte, "fichier": rid + ".mp3", "duree": duree, "mots": mots, "score": 0, "provisoire": True, "K": .728, "transcription": "", "evenements": []}
json.dump(etat, open(sortie, "w"), ensure_ascii=False, indent=1)
plan = [{"id": s["id"], "titre": s["titre"], "repliques": [f"{s['id']}_{i:02d}" for i in range(len(s["repliques"]))]} for s in secs]
json.dump({"sections": plan, "repliques": etat}, open(os.path.join(dossier, "episode.json"), "w"), ensure_ascii=False, indent=1)
tot = sum(etat[r]["duree"] for p in plan for r in p["repliques"])
print(ep, len(etat), "répliques,", round(tot), "s de voix estimée")
