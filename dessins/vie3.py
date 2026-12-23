"""Suite : pose d'ouverture « leve » (grille-pain brandi) : corps sans tête, bouches, clignement."""
import sys, json, os, cv2
sys.argv = ["x"]; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import essai as e
from vie import G
from vie2 import T
k = e.cle("mouton_leve"); cv2.imwrite(f"{ICI}/zones/mouton_leve_plein.png", k[:768]); x, y, l, h = e.TETE["mouton"]
cv2.imwrite(f"{ICI}/zones/mouton_leve_tete.png", cv2.resize(k[y:y + h, x:x + l], (640, 640), interpolation=cv2.INTER_LANCZOS4))
D = [("mouton_leve_tete_ferme", "mouton_leve_tete", "Change only the mouth: his mouth is now closed in a big proud smile."),
     ("mouton_leve_tete_mi", "mouton_leve_tete", "Change only the mouth: his mouth is now only slightly open, talking with a smile."),
     ("mouton_leve_tete_o", "mouton_leve_tete", "Change only the mouth: his mouth is now a small round O, as if saying the sound 'oo'."),
     ("mouton_leve_buste_sanstete", "mouton_leve_plein", T),
     ("mouton_leve_tete_yeux", "mouton_leve_tete", "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking.")]
L = []
for n, f, p in D:
    h, l = cv2.imread(f"{ICI}/zones/{f}.png").shape[:2]; L.append({"nom": n, "refs": [f"{ICI}/zones/{f}.png"], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
json.dump(L, open(f"{ICI}/vie3.json", "w"), indent=1); print(len(L), k.shape)
