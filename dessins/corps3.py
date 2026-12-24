"""Troisième série de postures (épisodes 37 et 38) : mouton en fente, mouton qui court sur place, renard sur un tabouret haut ; tabouret et haltère. → corps3.json"""
import json, sys; sys.argv = sys.argv[:1]
from corps import modele, RN, MT, ST, OB, ICI
import os
D = [("corps_mouton_fente", "mouton", f"{MT} The costume is now posed in a big side lunge like a gymnast stretching: one leg bent, the other leg stretched out straight to the side, both shoes flat on the ground, torso upright. {ST}"),
     ("corps_mouton_course", "mouton", f"{MT} The costume is now posed running in place, seen from the front in slight three-quarter view: one knee raised high in front with the foot in the air, the other leg straight standing on the ground, torso upright. {ST}"),
     ("corps_renard_tabouret", "renard", f"{RN} The costume is now posed sitting on a tall narrow plain bright green box as high as a bar stool, seen from the front in slight three-quarter view, torso upright, one leg bent with the foot resting halfway up the box, the other leg stretched down with the shoe on the ground, relaxed elegant attitude. {ST}")]
L = [{"nom": n, "refs": [modele(q)], "prompt": p, "l": 832, "h": 1216, "ref_h": 1024, "graine": 1} for n, q, p in D]
L += [{"nom": "meuble_tabouret", "refs": [], "prompt": f"A tall round wooden bar stool with a round burgundy leather seat, three or four dark wooden legs and a round foot ring. {OB}", "l": 512, "h": 832, "graine": 3},
      {"nom": "haltere", "refs": [], "prompt": f"A small gym dumbbell seen exactly from the side, horizontal, two round dark red weights and a shiny steel handle in the middle. {OB}", "l": 640, "h": 384, "graine": 3}]
json.dump(L, open(f"{ICI}/corps3.json", "w"), ensure_ascii=False, indent=1); print([d["nom"] for d in L])
