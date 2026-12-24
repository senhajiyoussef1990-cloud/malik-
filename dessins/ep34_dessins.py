"""Dessins de l'épisode 34 « Le colis bloqué » → ep34_1.json : main au téléphone, trois couvre-chefs du filou, porte de maison (fermée, ouverte), objets."""
import json, os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); Z, B = f"{ICI}/zones", f"{ICI}/brut"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same black, white and grey colors, same clothes, same face, same mouth, same moustache, plain white background."
NB = next(x for x in json.load(open(f"{ICI}/ep99_1.json")) if x["nom"] == "nb_vitrine")["prompt"].split("Painted background")[0]
FOND = NB + "Painted background for an animated cartoon, no characters, no people, no animals, no text, no letters, no numbers. "
L = []
for g in (1, 2): L.append({"nom": f"main_mouton_tel_{g}", "refs": [f"{Z}/mouton_presente_buste.png"], "l": 512, "h": 512, "ref_h": 512, "graine": g, "prompt":
    "Draw only one single isolated cartoon hand holding a smartphone, large, in the center of a plain pure white background, in the same drawing style as the reference picture: colored cartoon, dark brown ink outline, light peach skin, small chubby child hand. "
    "It is a right hand seen from the palm side, the wrist comes straight from the bottom of the picture. It holds up a modern black smartphone, upright, the plain empty light grey screen facing us. The thumb is on the right edge of the phone, the tips of the four fingers wrap around the left edge of the phone. No body, no face, no clothes, no sleeve, no text."})
T = f"{Z}/nb_vendeur_tete.png"
for n, p, g in (("facteur", "Add a hat: he now wears a 1930s French postman's peaked cap, well placed on his head: light grey soft round top, darker band, short shiny black visor above the forehead, and one big round plain white blank badge on the front. The cap completely hides the top of his hair. His ears, eyebrows, eyes, nose, moustache and smile stay visible and unchanged.", 1),
                ("garde", "Add a hat: he now wears a tall stiff black village policeman's kepi, a cylinder with a flat top, a thick white braid around it, a short shiny black visor above the forehead, and one big white star on the front. The kepi completely hides the top of his hair. His ears, eyebrows, eyes, nose, moustache and smile stay visible and unchanged.", 1),
                ("conseiller", "Add a modern telephone headset on his head: a thin black band over his hair, one round black ear cushion on his ear, and a thin black microphone arm that comes in front of his cheek, ending near the mouth. Hair, eyebrows, eyes, nose, moustache and smile stay unchanged.", 1)):
    L.append({"nom": f"nb_vendeur_tete_{n}", "refs": [T], "l": 640, "h": 640, "ref_h": 640, "graine": g, "prompt": f"{p} {G}"})
L.append({"nom": "nb_decor_maison", "refs": [], "l": 832, "h": 1472, "graine": 31, "prompt": FOND + "The front wall of a small cosy 1930s French village house, seen exactly from the front: on the left half of the picture a big closed plain wooden door with a round knob and one stone step, a small lantern on the wall above the door; on the right half a window with open shutters and flower pots. Light plaster wall, a bit of tiled roof at the very top. The lower third of the picture is an empty clean cobblestone street seen from the front."})
O = "Black and white hand-drawn 2D animated cartoon prop, 1930s theatrical short, clean bold dark ink outlines, smooth grey cel shading. One single object, large, centered, plain pure white background, no shadow, no text, no character: "
for n, p in (("nb_cle", "a big old iron door key with a round ornate ring at the top and two teeth at the bottom, vertical."), ("nb_coffre", "a small old wooden treasure chest with iron bands and a big keyhole, closed, seen from the front, slightly from the left."), ("nb_paquet", "a brown paper parcel, a cube box tied with a string with a bow on top, one blank label, seen in three-quarter view.")):
    L.append({"nom": n, "refs": [], "l": 512, "h": 512, "graine": 3, "prompt": O + p})
json.dump(L, open(f"{ICI}/ep34_1.json", "w"), indent=1); print(len(L), [r for x in L for r in x["refs"] if not os.path.exists(r)])
