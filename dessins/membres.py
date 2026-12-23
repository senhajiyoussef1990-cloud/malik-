"""Bustes sans bras (pour les bras articulés de bras.py) → membres.json"""
import sys, json, os, cv2
sys.argv = ["x"]; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import essai as e
from vie import G
cv2.imwrite(f"{ICI}/zones/mouton_sanstete_plein.png", e.lire(f"{ICI}/brut/mouton_presente_buste_sanstete.png")); cv2.imwrite(f"{ICI}/zones/renard_doigt_plein.png", e.cle("renard_doigt")[:768])
D = [("mouton_buste_sansbras", "mouton_sanstete_plein", "Remove both arms completely: no sleeves, no hands, no toaster, no toast. Only the empty headless orange tweed vest with the white shirt collar, the red bow tie, all the buttons, the pockets and the trousers remain. The whole front of the vest is visible, closed by a complete dark ink outline on both sides and around both armholes. Plain white background where the arms were."),
     ("renard_buste_sansbras", "renard_doigt_plein", "Remove both arms completely: no sleeves, no hands, no cuffs. The fox now has no arms: only his head, neck, orange tie and the sleeveless body of his brown pinstripe suit jacket and vest remain, with the lapels, the white pocket square, the buttons, the pocket flaps and the gold chain, closed by a complete dark ink outline on both sides from the shoulders down to the hem. Plain white background where the arms were.")]
L = []
for n, f, p in D:
    h, l = cv2.imread(f"{ICI}/zones/{f}.png").shape[:2]; L.append({"nom": n, "refs": [f"{ICI}/zones/{f}.png"], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
json.dump(L, open(f"{ICI}/membres.json", "w"), indent=1); print([(x["nom"], x["l"], x["h"]) for x in L])
