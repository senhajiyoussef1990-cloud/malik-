"""Suite de vie.py : corps sans tête pour les poses « serre » et « doute » (avec les tartines retouchées), yeux de joie."""
import sys, json, os, cv2
sys.argv = ["x"]; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import essai as e
from vie import G
for n in ("serre", "doute"): cv2.imwrite(f"{ICI}/zones/mouton_{n}_plein.png", e.cle(f"mouton_{n}")[:768])
T = "Remove the head completely: no head, no cap, no ears, no wool, no face. Only the headless clothes, both arms, both hands and the toaster with its slices of toast remain, with an empty open shirt collar and the red bow tie. Plain white background where the head was."
D = [("mouton_doute_buste_sanstete", "mouton_doute_plein", T), ("mouton_serre_buste_sanstete", "mouton_serre_plein", T),
     ("mouton_serre_tete_joie", "mouton_serre_tete", "Change only the eyes: his eyes are now closed with joy, curved like two happy arches.")]
L = []
for n, f, p in D:
    h, l = cv2.imread(f"{ICI}/zones/{f}.png").shape[:2]; L.append({"nom": n, "refs": [f"{ICI}/zones/{f}.png"], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
json.dump(L, open(f"{ICI}/vie2.json", "w"), indent=1); print(len(L))
