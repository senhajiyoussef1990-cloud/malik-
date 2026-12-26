#!/usr/bin/env python3
"""lecon.py -> segments.json (voix) + tableaux.json (écran) + LECON.md (relecture). Usage : python preparer_cours.py lecon01"""
import json, re, runpy, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1] / "cours" / sys.argv[1]; L = runpy.run_path(str(D / "lecon.py"))
segs, recit = [], []      # "@096001" = verset récité (vrai enregistrement), placé après la phrase qui précède
for i, t in enumerate(L["T"]):
    j = 0
    for x, s in t["d"]:
        if x[0] == "@": recit.append(dict(apres=segs[-1]["id"], verset=x[1:], silence=s))
        else: segs.append(dict(id=f"t{i:02}p{j}", scene=i, texte=x, silence=s)); j += 1
(D / "segments.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1))
(D / "tableaux.json").write_text(json.dumps(dict(numero=L["NUMERO"], titre=L["TITRE"], plan=L["PLAN"], recitations=recit, tableaux=[{k: v for k, v in t.items() if k != "d"} for t in L["T"]]), ensure_ascii=False, indent=1).replace(" »", "\u00a0»").replace("« ", "«\u00a0").replace(" ۝", "\u00a0۝"))   # jamais seuls en début de ligne
m = [f"# Leçon {L['NUMERO']} : {L['TITRE']}\n\nStatut : écrit, à faire relire. Fichier fabriqué depuis `lecon.py`.\n\n## Ce que dit le professeur\n"]; p = -1
for t in L["T"]:
    if t["p"] != p and t["p"]: m.append(f"\n### {t['p']}. {L['PLAN'][t['p'] - 1]}\n")
    p = t["p"]
    if t.get("h"): m.append(f"**{t['h']}**\n")
    m.append(" ".join((f"[Coran {int(x[1:4])}:{int(x[4:7])}{'-%d' % int(x[-3:]) if '-' in x else ''}, récité par Saad Al-Ghamidi]" if x[0] == "@" else x) + (f" [silence {s:g} s]" if s >= 1.5 else "") for x, s in t["d"]) + "\n")
    if t.get("s"): m.append(f"*Source : {t['s']}*\n")
m.append("\n## Sources vérifiées\n\n" + L["SOURCES"] + "\n\n## À demander au relecteur\n\n" + L["RELECTEUR"] + "\n")
(D / "LECON.md").write_text("\n".join(m)); print(len(segs), "phrases,", sum(len(s["texte"]) for s in segs), "caractères")
