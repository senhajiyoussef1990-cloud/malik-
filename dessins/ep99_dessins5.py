"""Mains vues de dos (épicier, mouton) : elles manquaient, une main gauche se retrouvait au bout du bras droit → ep99_6.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); Z = f"{ICI}/zones"
P = ("Draw only one single isolated cartoon hand, large, in the center of a plain pure white background, in the same drawing style as the reference picture: {s}. "
     "It is a relaxed hand hanging straight down, seen from the back: we see the smooth back of the hand and the knuckles, no palm, no palm lines. The bare wrist comes from the top of the picture, the four slightly curved fingers point straight down, close together, "
     "and the thumb hangs relaxed on the right side, clearly separated from the fingers. Exactly four fingers and one thumb. No body, no face, no clothes, no sleeve, no text.")
NB = "old black and white cartoon, thick clean black ink outline, white skin, chubby hand of an old grocer, no color"; CO = "colored cartoon, dark brown ink outline, light peach skin, small chubby child hand"
L = [{"nom": n, "refs": [f"{Z}/{r}"], "prompt": P.format(s=s), "l": 512, "h": 512, "ref_h": 512, "graine": g} for n, r, s, g in
     (("main_dos_nb_1", "nb_epicier_buste.png", NB, 1), ("main_dos_mouton_1", "mouton_presente_buste.png", CO, 1))]
json.dump(L, open(f"{ICI}/ep99_6.json", "w"), indent=1); print(len(L), "dessins")
