"""Variantes d'une scène entière : bouches, paupières, fond vert (pour séparer le personnage du décor). usage : python variantes.py scène … → var_<scène>.json"""
import cv2, json, os, sys; ARGS = sys.argv[1:]
from scene_vivante import VERT, lis
ICI = os.path.dirname(os.path.abspath(__file__)); RESTE = " Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same light, same clothes, same background."
V = {"mi": "Change only the mouth of the {}: the mouth is now only slightly open, a small flat opening, as if saying the sound 'eh'.", "o": "Change only the mouth of the {}: the mouth is now a small round O, as if saying the sound 'oo'.",
     "a": "Change only the mouth of the {}: he is speaking, mouth open in a medium rounded shape, a bit of tongue visible, lower jaw slightly lowered.", "yeux": "Change only the eyes of the {}: both eyes are now fully closed, eyelids down, blinking.",
     "choc": "Change only the eyes and eyebrows of the {}: eyes wide open, alarmed, eyebrows raised very high.", "joie": "Change only the mouth of the {}: a big joyful open smile."}
N = {"mouton": "sheep", "renard": "fox"}
# scène : personnage : (cadre du fond vert (x, y, côté), cadre de la tête (x, y, côté), variantes)
S = {"sA_duo": {"mouton": ((300, 425, 468), (440, 435, 270), ("mi", "o", "a", "yeux")), "renard": ((70, 445, 330), (100, 452, 230), ("yeux",))}}
def crop(sc, n, c, k): x, y, l = c; f = f"{ICI}/zones/{n}.png"; cv2.imwrite(f, cv2.resize(lis(sc)[y:y + l, x:x + l], (k, k), interpolation=cv2.INTER_CUBIC)); return f
def liste(sc):
    L = []
    for q, (cv_, ct, vs) in S[sc].items():
        f = crop(sc, f"{sc}_{q}_tete", ct, 640); L += [dict(nom=f"{sc}_{q}_{v}", refs=[f], prompt=V[v].format(N[q]) + RESTE, l=640, h=640, ref_h=640, graine=1) for v in vs]
        L.append(dict(nom=f"{sc}_{q}_vert", refs=[crop(sc, f"{sc}_{q}_cadre", cv_, 768)], prompt=f"Keep only the {N[q]}. " + VERT.replace("the character", f"the {N[q]}"), l=768, h=768, ref_h=768, graine=1))
    json.dump(L, open(f"{ICI}/var_{sc}.json", "w"), ensure_ascii=False, indent=1); print(sc, len(L))
if __name__ == "__main__": [liste(s) for s in ARGS]
