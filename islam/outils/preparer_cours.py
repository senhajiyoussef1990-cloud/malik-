#!/usr/bin/env python3
"""lecon.py -> segments.json (voix) + tableaux.json (écran) + LECON.md (relecture). Usage : python preparer_cours.py lecon01"""
import json, re, runpy, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1] / "cours" / sys.argv[1]; sys.path.insert(0, str(D.parent)); L = runpy.run_path(str(D / "lecon.py"))
segs, recit = [], []      # "@096001" = verset récité (vrai enregistrement), placé après la phrase qui précède
for i, t in enumerate(L["T"]):
    j = 0
    for x, s in t["d"]:
        if x[0] == "@": recit.append(dict(apres=segs[-1]["id"], verset=x[1:], silence=s))
        else: segs.append(dict(id=f"t{i:02}p{j}", scene=i, texte=x, silence=s)); j += 1
(D / "segments.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1))
# phonétique affichée sous l'arabe : chaque passage doit être dans cours/phonetique.json
FP = D.parent / "phonetique.json"; PH = json.loads(FP.read_text())
if neuves := {k: v for k, v in L.get("P", {}).items() if PH.get(k) != v}: PH.update(neuves); FP.write_text(json.dumps(PH, ensure_ascii=False, indent=1))      # écrite dans la leçon (communs.py)
cle = lambda s: re.sub(r"[\s،]+", " ", s.replace("<br>", " ")).strip()
vu = {cle(m) for x in [s["texte"] for s in segs] + [json.dumps(t["e"], ensure_ascii=False) + t.get("s", "") for t in L["T"]] for m in re.findall(r"[\u0600-\u06ff][\u0600-\u06ff\s،]*[\u0600-\u06ff]", x.replace("<br>", " "))}
if vu - set(PH): raise SystemExit(f"phonétique à ajouter dans cours/phonetique.json : {vu - set(PH)}")
(D / "tableaux.json").write_text(json.dumps(dict(numero=L["NUMERO"], titre=L["TITRE"], plan=L["PLAN"], recitations=recit, phon={k: PH[k] for k in sorted(vu)}, tableaux=[{k: v for k, v in t.items() if k != "d"} for t in L["T"]]), ensure_ascii=False, indent=1).replace(" »", "\u00a0»").replace("« ", "«\u00a0").replace(" ۝", "\u00a0۝").replace(" ?", "\u00a0?").replace(" !", "\u00a0!").replace(" ;", "\u00a0;").replace(" :", "\u00a0:"))   # jamais seuls en début de ligne
for i, x in enumerate(L["T"]):      # une ligne ne peut pas attendre une phrase qui n'existe pas
    if tard := [e for e in x["e"] if any(isinstance(e.get(k), int) and e[k] >= len(x["d"]) for k in ("q", "qf", "r"))]: raise SystemExit(f"tableau {i} ({x.get('h')}) : {len(x['d'])} phrases seulement, {tard}")
m = [f"# Leçon {L['NUMERO']} : {L['TITRE']}\n\nStatut : écrit, à faire relire. Fichier fabriqué depuis `lecon.py`.\n\n## Ce que dit le professeur\n"]; p = -1
for t in L["T"]:
    if t["p"] != p and t["p"]: m.append(f"\n### {t['p']}. {L['PLAN'][t['p'] - 1]}\n")
    p = t["p"]
    if t.get("h"): m.append(f"**{t['h']}**\n")
    m.append(" ".join(("[Appel à la prière complet, voix humaine]" if x == "@adhan" else "[Second appel complet, voix humaine]" if x == "@iqama" else f"[Coran {int(x[1:4])}:{int(x[4:7])}{'-%d' % int(x[-3:]) if '-' in x else ''}, récité par Aaqib Azeez]" if x[0] == "@" else x) + (f" [silence {s:g} s]" if s >= 1.5 else "") for x, s in t["d"]) + "\n")
    if t.get("s"): m.append(f"*Source : {t['s']}*\n")
m.append("\n## Sources vérifiées\n\n" + L["SOURCES"] + "\n\n## À demander au relecteur\n\n" + L["RELECTEUR"] + "\n")
(D / "LECON.md").write_text("\n".join(m)); print(len(segs), "phrases,", sum(len(s["texte"]) for s in segs), "caractères")
