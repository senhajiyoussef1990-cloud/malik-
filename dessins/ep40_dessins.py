"""Dessins de l'épisode 40 « La montre qui note ton sommeil » (la boulangère et l'inspecteur). usage : python ep40_dessins.py 1|2"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, B, ICI
O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
def etape1():
    P = [("nb_boulangere", 832, 1216, 101, f"{NB}{PERSO} A joyful round baker woman in her thirties: dark hair in two short braids under a big puffy light baker hat, rosy round cheeks, big round eyes, big open singing mouth, light long-sleeved blouse, dark vest, long light apron with a big pocket, dark skirt, wooden clogs. Three-quarter view, her face and body turned toward the left side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_inspecteur", 832, 1216, 102, f"{NB}{PERSO} A stiff severe inspector in his fifties, short and thin: tall narrow black bowler hat, thin moustache, a monocle, long chin, half-closed judging eyes, small tight open mouth, long dark frock coat buttoned to the neck, striped trousers, dark pointed shoes. Three-quarter view, his face and body turned toward the right side of the picture. Both arms are spread wide away from his body, open white gloved hands."),
         ("nb_carnet", 640, 640, 103, f"{O} An old thick notebook with a dark leather cover, open in the middle, two empty light pages without any writing, seen from the front."),
         ("nb_lit", 1088, 640, 104, f"{O} An old wooden bed seen exactly from the side, headboard on the right, thick white pillow, big puffy light quilt with patches."),
         ("nb_decor_chambre40", 832, 1472, 105, FOND + "Night. The inside of a small old attic bedroom, seen exactly from the front: light wooden walls, a sloping roof with beams, one round window with the moon and stars in the center, a small table with a candle on the far left. The center of the room is empty. The lower third of the picture is an empty clean wooden floor."),
         ("nb_decor_fournil", 832, 1472, 106, FOND + "Morning. The inside of an old village bakery, seen exactly from the front: light brick wall, one big round bread oven in the center with a glowing fire, wooden shelves with round breads and long loaves on the left and on the right, sun rays from a small window. The lower third of the picture is an empty clean stone floor.")]
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep40_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep40_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
