"""Variantes d'une scène entière : bouches, paupières, fond vert (pour séparer le personnage du décor). usage : python variantes.py scène … → var_<scène>.json"""
import cv2, json, os, sys; ARGS = sys.argv[1:]
from scene_vivante import VERT, lis
ICI = os.path.dirname(os.path.abspath(__file__)); RESTE = " Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same light, same clothes, same background."
SL = " It is a simple classic cartoon mouth drawn with a dark outline: no lips, no lipstick, no pink around the mouth."
V = {"mi": "Change only the mouth of the {}: the mouth is now only slightly open, a small flat dark opening, as if saying the sound 'eh'." + SL, "o": "Change only the mouth of the {}: the mouth is now a small round dark O, as if saying the sound 'oo'." + SL,
     "a": "Change only the mouth of the {}: he is speaking, mouth open in a medium rounded dark shape with a small tongue inside, lower jaw slightly lowered." + SL, "yeux": "Change only the eyes of the {}: both eyes are now fully closed, eyelids down, blinking.",
     "choc": "Change only the eyes and eyebrows of the {}: eyes wide open, alarmed, eyebrows raised very high.", "joie": "Change only the mouth and the eyebrows of the {}: a big joyful open cartoon smile, eyebrows raised happily." + SL, "sourcil": "Change only the eyebrows and the eyes of the {}: one eyebrow is raised very high in doubt."}
FOND = "Remove the {} completely, with his clothes, his hands and everything he holds. Show the empty room behind him: the wall, the furniture and the objects continue naturally. Keep everything else exactly identical: same framing, same light, same line style, same colors."
VR = " Keep everything else exactly identical: same head, same face, same body, same position, same size, same framing, same line style, same colors, same plain flat bright green background."
N = {"mouton": "sheep", "renard": "fox"}
# scène : personnage : (cadre du fond vert (x, y, côté), cadre de la tête (x, y, côté), variantes)
TAILLE = 576
S = {"sA_duo": {"mouton": ((300, 425, 468), (440, 435, 270), ("mi", "o", "a", "yeux", "choc")), "renard": ((70, 445, 330), (100, 452, 230), ("yeux",))},
     "sB3_renard": {"renard": ((0, 40, 768), (340, 225, 370), ("mi", "o", "a", "yeux", "sourcil"))},
     "sC_mouton": {"mouton": ((40, 265, 680), (255, 415, 330), ("mi", "o", "a", "yeux"))}}
# poses dessinées à partir du personnage sur fond vert : nom : (personnage, consigne)
G = {"sA_duo": {"mouton": {"p1i": "Change only his arm on the left side of the picture, the arm without the phone: it is now half raised, the elbow bent beside his body, the open hand at shoulder height, away from his face and his ear, palm forward. The hand holding the phone does not move.",
                          "p1": "Change only his arm on the left side of the picture, the arm without the phone: it is now raised high beside him, the open hand at the height of his eyes, well away from his head and his ear, palm forward, fingers spread, an alarmed gesture. The hand holding the phone does not move."}},
     "sC_mouton": {"mouton": {"p1i": "Change only his arm on the right side of the picture, the arm without the phone: the elbow is bent beside his body and the loosely closed hand is at chest height, away from his body, as if about to rise. The hand holding the phone does not move.",
                              "p1": "Change only his arm on the right side of the picture, the arm without the phone: the elbow is bent beside his body and the hand is raised at the height of his shoulder, away from his ear, the index finger pointing up and the other fingers closed. The hand holding the phone does not move."}}}
FAUTEUIL = "Remove the fox completely, with his clothes and his hands. Show the empty burgundy leather wing armchair where he was sitting: its tufted back and seat continue naturally, and the wall and the mirror behind it. Keep everything else exactly identical: same framing, same light, same line style, same colors."
def crop(sc, n, c, k): x, y, l = c; f = f"{ICI}/zones/{n}.png"; cv2.imwrite(f, cv2.resize(lis(sc)[y:y + l, x:x + l], (k, k), interpolation=cv2.INTER_CUBIC)); return f
def liste(sc):
    L = []
    for q, (cv_, ct, vs) in S[sc].items():
        f = crop(sc, f"{sc}_{q}_tete", ct, TAILLE); L += [dict(nom=f"{sc}_{q}_{v}", refs=[f], prompt=V[v].format(N[q]) + RESTE, l=TAILLE, h=TAILLE, ref_h=TAILLE, graine=1) for v in vs]
        L.append(dict(nom=f"{sc}_{q}_vert", refs=[crop(sc, f"{sc}_{q}_cadre", cv_, 768)], prompt=f"Keep only the {N[q]}. " + VERT.replace("the character", f"the {N[q]}"), l=768, h=768, ref_h=768, graine=1))
        L.append(dict(nom=f"{sc}_{q}_fond", refs=[f"{ICI}/zones/{sc}_{q}_cadre.png"], prompt=FAUTEUIL if q == "renard" else FOND.format(N[q]), l=768, h=768, ref_h=768, graine=1))
        L += [dict(nom=f"{sc}_{q}_{p}", refs=[f"{ICI}/brut/{sc}_{q}_vert.png"], prompt=c + VR, l=768, h=768, ref_h=768, graine=1) for p, c in G.get(sc, {}).get(q, {}).items()]
    json.dump(L, open(f"{ICI}/var_{sc}.json", "w"), ensure_ascii=False, indent=1); print(sc, len(L))
if __name__ == "__main__": [liste(s) for s in ARGS]
