"""Dessins de l'épisode 41 « L'appli de rencontre » (la marieuse). usage : python ep41_dessins.py 1|2"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, B, ICI
O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
def etape1():
    P = [("nb_marieuse", 832, 1216, 111, f"{NB}{PERSO} A sly elegant village matchmaker, a plump woman in her fifties: big dark curly bun with a feather, small half-moon glasses, beauty mark, big knowing eyes, wide open charming smile, long dark dress with puffy shoulders and long sleeves, light lace scarf, a small purse on her belt, dark boots. Three-quarter view, her face and body turned toward the right side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_horloger", 832, 1216, 112, f"{NB}{PERSO} A shy gentle clockmaker, a thin man in his thirties: tousled light hair, small round glasses, big round hopeful eyes, small nose, shy open smile, light shirt with long sleeves, dark vest with a pocket watch chain, small dark bow tie, light grey trousers, dark shoes. Three-quarter view, his face and body turned toward the left side of the picture. Both arms are spread wide away from his body, open hands."),
         ("nb_violoniste", 832, 1216, 113, f"{NB}{PERSO} A gentle young woman musician: long dark hair tied with a ribbon, big round soft eyes, small nose, light smile, simple light long-sleeved dress with a dark belt, dark flat shoes. Three-quarter view, her face and body turned toward the left side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_violon", 768, 512, 114, f"{O} An old violin with its bow lying next to it, seen from the front, horizontal."),
         ("nb_banc", 896, 512, 115, f"{O} An old wooden park bench with cast iron legs, seen exactly from the front."),
         ("nb_decor_marieuse", 832, 1472, 116, FOND + "The inside of a cosy old matchmaker's parlour, seen exactly from the front: light striped wallpaper, a wall covered with many small empty oval picture frames, one window with heavy curtains on the right, a small round table on the far left. The center of the room is empty. The lower third of the picture is an empty clean wooden floor."),
         ("nb_decor_parc", 832, 1472, 117, FOND + "A quiet old park in the evening, seen exactly from the front: big light trees, a path, one tall street lamp on the far left, small light bulbs hanging between the trees, light sky. The lower third of the picture is an empty clean ground of light gravel.")]
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep41_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep41_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
