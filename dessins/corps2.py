"""Deuxième passe : enlève les manches et les mains que le dessin a ajoutées aux nouveaux corps. usage : python corps2.py nom [nom …] → corps2.json"""
import sys, os, json
ICI = os.path.dirname(os.path.abspath(__file__))
R = "Remove both arms completely: no sleeves, no hands, no cuffs, no wristwatch. Only the sleeveless body remains: the shirt collar, the orange tie, the front of the brown pinstripe suit jacket and vest with the lapels, the white pocket square, the buttons and the gold chain, closed by a complete dark ink outline on both sides from the shoulders down to the hem. The place where the arms were shows the jacket, the trousers and the background."
M = "Remove both arms completely: no sleeves, no hands. Only the sleeveless body remains: the cream shirt collar, the red bow tie and the complete orange herringbone vest with its buttons and pockets, closed by a complete dark ink outline on both sides from the shoulders down to the hem. The place where the arms were shows the vest, the trousers and the background."
G = " Keep everything else exactly identical: same size, same position, same legs, same shoes, same drawing style. No head, no neck. Plain pure white background."
L = [{"nom": f"{n}_sb", "refs": [f"{ICI}/brut/{n}.png"], "prompt": (R if "renard" in n else M) + G, "l": 832, "h": 1216, "ref_h": 1216, "graine": 1} for n in sys.argv[1:]]
json.dump(L, open(f"{ICI}/corps2.json", "w"), ensure_ascii=False, indent=1); print([d["nom"] for d in L])
