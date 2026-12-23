"""3e série : le personnage « cerveau » sans bras + expressions → ep99_3.json"""
import json, os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); Z, B = f"{ICI}/zones", f"{ICI}/brut"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same black, white and grey colors, plain white background."
Image.open(f"{B}/nb_cerveau.png").convert("RGB").crop((0, 0, 832, 832)).save(f"{Z}/nb_cerveau_buste.png")
D = [("nb_cerveau_corps", f"{Z}/nb_cerveau_buste.png", 832, 832, "Remove both arms, all the hands and all the white gloves completely. The round brain body is complete, with its folds and a complete dark ink outline on both sides. The face, the bowler hat and the two legs stay. Plain white background where the arms and gloves were outside of the body."),
     ("nb_cerveau_corps_ouvert", f"{B}/nb_cerveau_corps.png", 832, 832, "Change only the mouth: his mouth is now wide open in a big happy smile, showing the tongue, as if saying 'yes'."),
     ("nb_cerveau_corps_yeux", f"{B}/nb_cerveau_corps.png", 832, 832, "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking.")]
json.dump([{"nom": n, "refs": [f], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1} for n, f, l, h, p in D], open(f"{ICI}/ep99_3.json", "w"), indent=1); print(len(D))
