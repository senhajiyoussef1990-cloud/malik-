"""Dessins de l'épisode 36 « La livraison offerte dès 35 € » (le passeur et ses fromages). usage : python ep36_dessins.py 1|2 → ep36_1.json / ep36_2.json"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, G, Z, B, ICI
def etape1():
    O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
    P = [("nb_passeur", 832, 1216, 51, f"{NB}{PERSO} A cheerful cunning river ferryman, a stocky man in his fifties: flat straw hat, big curled light moustache, round nose, small sly half-closed eyes, wide closed smile, dark striped sailor shirt, a neck scarf, light trousers held by a rope, dark rubber boots. Three-quarter view, his face and body turned toward the right side of the picture. Both arms are spread wide away from his body, open white gloved hands."),
         ("nb_barque", 1088, 512, 52, f"{O} A long flat wooden rowing boat seen exactly from the side, light grey planks, dark ink outlines, small raised bow on the right side, empty, no oars."),
         ("nb_decor_fleuve", 832, 1472, 53, FOND + "A wide calm river seen from the river bank. The lower third of the picture is an empty flat bank of short light grass and earth seen from the front. Behind it, a wide band of water with a few soft waves. In the distance, the other bank with small round trees, a small village with a church tower, and a light cloudy sky. A small wooden pier on the left."),
         ("nb_fromage", 512, 512, 54, f"{O} A big round wheel of cheese with one triangular slice cut out, a few round holes, seen from slightly above."),
         ("nb_panneau", 640, 832, 55, f"{O} A big empty wooden sign made of three light horizontal planks nailed on one thick wooden post, completely blank, seen from the front.")]
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep36_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep36_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
