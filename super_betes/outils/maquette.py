"""Minutage provisoire d'un épisode, sans audio : écrit voix/episode.json à partir de script.md
avec des durées de mots estimées (calées sur la voix de la série). Sert à préparer et vérifier l'animation
avant la narration ; narration_elevenlabs.py réécrit episode.json avec les vrais minutages.

Usage : python3 super_betes/outils/maquette.py super_betes/ep04_les_batisseurs
"""
import json, os, re, sys
ep = sys.argv[1]
def sections():
    secs, cur = [], None
    for l in open(os.path.join(ep, "script.md"), encoding="utf-8"):
        if l.startswith("## ") and not l.startswith("## Vérification"):
            m = re.match(r"## (\S+)", l); cur = {"id": "s" + m.group(1).strip(".").lower(), "titre": l[3:].strip(), "repliques": []}; secs.append(cur)
        elif l.startswith("## Vérification"): break
        elif "🗨️" in l and cur is not None:
            cur["repliques"].append(l.split("🗨️", 1)[1].strip().replace("**", "").replace("*", ""))
    return secs
def minutage(texte):
    t = re.sub(r"\[[^\]]*\]", " ", texte)
    mots, x = [], .15
    for w in t.split():
        if not re.search(r"\w", w):
            if "…" in w: x += .5
            continue
        n = len(re.sub(r"\W", "", w))
        d = .1 + .062 * n
        mots.append([x, x + d, w]); x += d + .05
        if w[-1] in ".!?…": x += .45
        elif w[-1] in ",;:": x += .2
    k = .774  # calage sur la vraie voix (épisode 3)
    return [[round(a * k, 3), round(b * k, 3), w] for a, b, w in mots], round((x + .1) * k, 3)
secs = sections(); rep = {}
for s in secs:
    for i, texte in enumerate(s["repliques"]):
        rid = f"{s['id']}_{i:02d}"; mots, d = minutage(texte)
        rep[rid] = {"id": rid, "section": s["id"], "texte": texte, "duree": d, "mots": mots, "maquette": True}
plan = [{"id": s["id"], "titre": s["titre"], "repliques": [f"{s['id']}_{i:02d}" for i in range(len(s["repliques"]))]} for s in secs]
os.makedirs(os.path.join(ep, "voix"), exist_ok=True)
sortie = os.path.join(ep, "voix", "episode.json")
if os.path.exists(sortie) and not any(r.get("maquette") for r in json.load(open(sortie))["repliques"].values()):
    sys.exit("episode.json contient déjà la vraie narration : rien n'est écrit")
json.dump({"sections": plan, "repliques": rep, "maquette": True}, open(sortie, "w"), ensure_ascii=False, indent=1)
print(f"{len(rep)} répliques, {sum(r['duree'] for r in rep.values()) / 60:.1f} min de voix estimée")
