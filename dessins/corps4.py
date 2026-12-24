"""Quatrième série de postures (épisodes 39 à 43) : mouton affalé, mouton jambes croisées debout, renard sur le pouf, renard un pied en avant. → corps4.json"""
import json, sys; sys.argv = sys.argv[:1]
from corps import modele, RN, MT, ST, ICI
D = [("corps_mouton_affale", "mouton", f"{MT} The costume is now posed slumped and exhausted, sitting low on a wide plain bright green box, seen from the front in slight three-quarter view, torso leaning backwards, both legs stretched far out in front and spread apart, heels on the ground, tips of the shoes up. {ST}"),
     ("corps_mouton_reveur", "mouton", f"{MT} The costume is now posed standing in a dreamy relaxed attitude, seen from the front in slight three-quarter view, one leg straight, the other leg crossed in front of it with the tip of the shoe on the ground. {ST}"),
     ("corps_renard_pouf", "renard", f"{RN} The costume is now posed sitting on a low plain bright green box, seen from the front in slight three-quarter view, torso upright leaning a little forward, knees apart, both legs bent, both shoes flat on the ground. {ST}"),
     ("corps_renard_pas", "renard", f"{RN} The costume is now posed standing with one foot resting on a small low plain bright green box, that knee bent and raised, the other leg straight, seen from the front in slight three-quarter view, confident attitude. {ST}")]
L = [{"nom": n, "refs": [modele(q)], "prompt": p, "l": 832, "h": 1216, "ref_h": 1024, "graine": 1} for n, q, p in D]
json.dump(L, open(f"{ICI}/corps4.json", "w"), ensure_ascii=False, indent=1); print([d["nom"] for d in L])
