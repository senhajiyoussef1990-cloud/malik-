#!/usr/bin/env python3
"""lecon.py -> segments.json (voix) + tableaux.json (écran) + LECON.md (relecture). Usage : python preparer_cours.py lecon01"""
import json, re, runpy, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1] / "cours" / sys.argv[1]; L = runpy.run_path(str(D / "lecon.py"))
segs = [dict(id=f"t{i:02}p{j}", scene=i, texte=x, silence=s) for i, t in enumerate(L["T"]) for j, (x, s) in enumerate(t["d"])]
(D / "segments.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1))
(D / "tableaux.json").write_text(json.dumps(dict(numero=L["NUMERO"], titre=L["TITRE"], plan=L["PLAN"], tableaux=[{k: v for k, v in t.items() if k != "d"} for t in L["T"]]), ensure_ascii=False, indent=1))
m = [f"# Leçon {L['NUMERO']} : {L['TITRE']}\n\nStatut : écrit, à faire relire. Fichier fabriqué depuis `lecon.py`.\n\n## Ce que dit le professeur\n"]; p = -1
for t in L["T"]:
    if t["p"] != p and t["p"]: m.append(f"\n### {t['p']}. {L['PLAN'][t['p'] - 1]}\n")
    p = t["p"]
    if t.get("h"): m.append(f"**{t['h']}**\n")
    m.append(" ".join(x + (f" [silence {s:g} s]" if s >= 1.5 else "") for x, s in t["d"]) + "\n")
    if t.get("s"): m.append(f"*Source : {t['s']}*\n")
m.append("\n## Sources vérifiées\n\n" + L["SOURCES"] + "\n\n## À demander au relecteur\n\n" + L["RELECTEUR"] + "\n")
(D / "LECON.md").write_text("\n".join(m)); print(len(segs), "phrases,", sum(len(s["texte"]) for s in segs), "caractères")
