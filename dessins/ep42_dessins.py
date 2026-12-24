"""Dessins de l'épisode 42 « Le pourboire sur l'écran » (l'aubergiste et l'ardoise). usage : python ep42_dessins.py 1|2"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, B, ICI
OB = json.load(open(f"{ICI}/corps3.json"))[3]["prompt"].split("foot ring. ")[1]
O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
def etape1():
    P = [("nb_aubergiste42", 832, 1216, 121, f"{NB}{PERSO} A jovial innkeeper with a crafty look, a very big man in his fifties: bald head with dark sideburns, thick dark eyebrows, small bright eyes, big round nose, huge open smile, light shirt with long sleeves, dark vest, long light apron, dark trousers, dark clogs. Three-quarter view, his face and body turned toward the right side of the picture. Both arms are spread wide away from his body, open hands."),
         ("nb_client42", 832, 1216, 122, f"{NB}{PERSO} An embarrassed polite small gentleman in his forties: small dark flat cap, round glasses, thin light moustache, big round worried eyes, small open mouth, checked long-sleeved jacket, light scarf, dark trousers, dark shoes. Three-quarter view, his face and body turned toward the left side of the picture. Both arms are spread wide away from his body, open hands."),
         ("nb_fillette", 832, 1216, 123, f"{NB}{PERSO} A clever cheerful little girl of nine years old, short: two dark pigtails with ribbons, freckles, big round eyes, big open smile, light long-sleeved blouse, dark pinafore dress, light socks, dark shoes. Three-quarter view, her face and body turned toward the left side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_ardoise", 640, 512, 124, f"{O} An old school slate board with a wooden frame, completely empty dark surface without any writing, seen exactly from the front."),
         ("nb_tirelire", 512, 512, 125, f"{O} A small old wooden box with a slot on the top, seen from the front, slightly from above, a few coins next to it."),
         ("nb_file", 1088, 640, 126, f"{NB}One single group of people, centered, plain pure white background, no shadow, no text. A waiting line of six different old-fashioned villagers, men and women, standing side by side seen from the front, from the waist up, all staring with curious insistent eyes toward the left."),
         ("nb_decor_auberge", 832, 1472, 127, FOND + "The inside of an old country inn, seen exactly from the front: light walls with dark wooden beams, shelves with bottles and jugs, one wide wooden counter across the middle of the picture against the wall, one lantern hanging on the right. The center of the room is empty. The lower third of the picture is an empty clean wooden floor.")]
    P.append(("meuble_gueridon", 640, 832, 128, f"A small round old-fashioned French bistro table with a white marble top and one cast iron leg with three feet, two white coffee cups on saucers on the table, seen exactly from the front, slightly from above. {OB}"))
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep42_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep42_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
