"""Nouveaux personnages dessinés d'un seul tenant (tête, cou, buste) : listes de dessins. usage : python neuf.py mouton|renard  → neuf_<q>.json + zones/n_<q>_tete.png"""
import cv2, json, sys, os
ICI = os.path.dirname(os.path.abspath(__file__)); BOITE = {"mouton": (170, 0, 500), "renard": (205, 0, 430)}      # tête et cou (x, y, côté) dans le dessin entier
MAITRE = {"mouton": "debout", "renard": "net"}
RESTE = " Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same clothes, plain white background."
BOUCHES = {"mi": "Change only the mouth: his mouth is now only slightly open, a small flat opening, as if saying the sound 'eh'.", "o": "Change only the mouth: his mouth is now a small round O, as if saying the sound 'oo'.",
           "a": "Change only the mouth: he is speaking, mouth open in a medium rounded shape, a bit of tongue visible, lower jaw slightly lowered.", "yeux": "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking."}
PLUS = {"mouton": {"doux": "Change only the eyebrows: thin soft eyebrows, slightly raised, a naive, kind and curious expression, not angry at all.", "choc": "Change only the eyes and the eyebrows: eyes wide open, alarmed, eyebrows raised very high."}, "renard": {"sourcil": "Change only the eyebrows and eyes: one eyebrow is now raised very high in doubt, the eyes look at the viewer."}}
BRAS = {"mouton": {"sb": "Remove both arms completely: no sleeves, no hands, no cuffs. The front of the orange herringbone vest is fully visible, closed by a complete dark ink outline on both sides and around both armholes. Plain white background where the arms were.",
                   "panique": "Change only the arms: he now raises both forearms, away from his body, both open hands at shoulder height beside him, palms forward, fingers spread, alarmed. The hands do not touch or cover his head, neck or vest."},
        "renard": {"sb": "Remove both arms completely: no sleeves, no hands, no cuffs. The front of the brown pinstripe jacket is fully visible, closed by a complete dark ink outline on both sides and around both armholes. Plain white background where the arms were.",
                   "doigt": "Change only his raised arm: the forearm points up away from his body, the index finger is raised, pointing up, the other fingers are folded. The hand does not touch or cover his head, neck or tie."}}
def liste(q):
    f = f"{ICI}/brut/n_{q}_{MAITRE[q]}.png"; b = cv2.imread(f); x, y, c = BOITE[q]; t = f"{ICI}/zones/n_{q}_tete.png"; cv2.imwrite(t, cv2.resize(b[y:y + c, x:x + c], (640, 640), interpolation=cv2.INTER_CUBIC))
    L = [dict(nom=f"n_{q}_{n}", refs=[f], prompt=p + RESTE, l=832, h=1216, ref_h=1216, graine=1) for n, p in BRAS[q].items()] + [dict(nom=f"n_{q}_tete_{n}", refs=[t], prompt=p + RESTE, l=640, h=640, ref_h=640, graine=1) for n, p in {**BOUCHES, **PLUS[q]}.items()]
    json.dump(L, open(f"{ICI}/neuf_{q}.json", "w"), ensure_ascii=False, indent=1); print(q, len(L))
if __name__ == "__main__": [liste(q) for q in sys.argv[1:]]
