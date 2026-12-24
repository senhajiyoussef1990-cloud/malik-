"""Dessins de l'épisode 43 « La roue qui te fait gagner » (le forain et ses casseroles). usage : python ep43_dessins.py 1|2"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, B, ICI
OB = json.load(open(f"{ICI}/corps3.json"))[3]["prompt"].split("foot ring. ")[1]
O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
def etape1():
    P = [("nb_forain", 832, 1216, 131, f"{NB}{PERSO} A flamboyant fairground barker in his forties, tall: dark straw boater hat, waxed pointed dark moustache, big sparkling eyes, huge open showman smile, striped long-sleeved jacket, big polka dot bow tie, light trousers, two-tone shoes. Three-quarter view, his face and body turned toward the right side of the picture. Both arms are spread wide away from his body, open hands."),
         ("nb_dame43", 832, 1216, 132, f"{NB}{PERSO} An excited elegant lady in her fifties, tall and thin: small dark hat with a big flower, light curly hair, long nose, big round delighted eyes, big open mouth, dark long-sleeved coat with big light buttons, light gloves, long skirt, dark ankle boots. Three-quarter view, her face and body turned toward the left side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_gamin", 832, 1216, 133, f"{NB}{PERSO} A curious mischievous street boy of ten years old, short: big dark cap too large for him, messy light hair, one missing tooth, big round eyes, big open smile, patched long-sleeved light shirt, dark suspenders, short dark trousers, one sock down, dark shoes. Three-quarter view, his face and body turned toward the left side of the picture. Both arms are spread wide away from his body, open hands."),
         ("nb_casserole", 640, 512, 134, f"{O} One shiny old cooking pot with a long handle and a lid."),
         ("nb_roue_pied", 640, 1088, 135, f"{O} A tall empty wooden stand for a fairground wheel: one thick vertical wooden post with a small arrow pointer at the top and a wide stable wooden foot, no wheel."),
         ("nb_decor_foire", 832, 1472, 136, FOND + "An old village fair in the daytime, seen exactly from the front: striped tents in the distance, a small ferris wheel far away on the right, garlands with little flags at the top, light sky. On the far left, a small market stall with a striped awning and hanging pots. The lower third of the picture is an empty clean ground of beaten earth.")]
    P.append(("casseroles", 640, 832, 138, f"A funny wobbly tall stack of five shiny new cooking pots of different sizes and colors with their lids, piled on top of each other. {OB}"))
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep43_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep43_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
