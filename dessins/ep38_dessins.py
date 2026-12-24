"""Dessins de l'épisode 38 « Le faux conseiller bancaire » (le faux veilleur de nuit). usage : python ep38_dessins.py 1|2"""
import json, os, sys
from ep35_dessins import NB, PERSO, FOND, B, ICI
O = f"{NB}One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text."
def etape1():
    P = [("nb_fermiere", 832, 1216, 81, f"{NB}{PERSO} A kind plump farmer woman in her sixties: white hair in a bun under a small light bonnet, small round glasses, round nose, big round worried eyes, open mouth, dark long-sleeved dress, big white apron, a light shawl, dark clogs. Three-quarter view, her face and body turned toward the left side of the picture. Both arms are spread wide away from her body, open hands."),
         ("nb_veilleur", 832, 1216, 82, f"{NB}{PERSO} A thief disguised as a night watchman, a thin man in his forties: tall dark wide-brimmed hat, long pointed nose, unshaven chin, shifty eyes looking sideways, wide nervous open smile with one missing tooth, a long dark watchman coat with two rows of big buttons and a short cape on the shoulders, dark boots. Three-quarter view, his face and body turned toward the right side of the picture. Both arms are spread wide away from his body, open white gloved hands."),
         ("nb_coffre", 640, 512, 83, f"{O} A closed old wooden treasure chest with a rounded lid, dark metal bands and one big padlock, seen from the front, slightly from above."),
         ("nb_lanterne", 512, 768, 84, f"{O} An old metal night watchman lantern with a ring handle on the top and a glass with a bright candle inside."),
         ("nb_decor_ferme", 832, 1472, 85, FOND + "Night. The front of a small farmhouse, seen exactly from the front: light stone wall, one big closed wooden door in the center with a heavy ring, one small window with shutters on the right, a thatched roof at the top, a dark night sky with a moon and stars above the roof. The lower third of the picture is an empty clean ground of beaten earth."),
         ("nb_decor_chambre", 832, 1472, 86, FOND + "Night. The inside of a small old farmhouse, seen exactly from the front: rough light walls, ceiling beams, one fireplace with a small fire on the right, one big closed wooden door on the left, one small window with the moon. The center of the room is empty. The lower third of the picture is an empty clean stone tile floor.")]
    return [{"nom": n, "refs": [], "prompt": p, "l": l, "h": h, "graine": g} for n, l, h, g, p in P]
if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "1"; L = etape1() if n == "1" else __import__("ep38_dessins2").etape2()
    json.dump(L, open(f"{ICI}/ep38_{n}.json", "w"), ensure_ascii=False, indent=1); print(len(L), [d["nom"] for d in L if not os.path.exists(f"{B}/{d['nom']}.png")])
