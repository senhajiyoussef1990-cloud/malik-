"""4e série (version longue) : l'épicier parle, s'étonne, se réjouit et bouge les bras ; deux décors → ep99_4.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); Z, B = f"{ICI}/zones", f"{ICI}/brut"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same black, white and grey colors, same clothes, plain white background."
M = " The big white moustache and the glasses stay exactly the same."
STYLE = next(x for x in json.load(open(f"{ICI}/ep99_1.json")) if x["nom"] == "nb_vitrine")["prompt"].split("Painted background")[0] + "Painted background for an animated cartoon, no characters, no people, no animals, no text, no letters, no numbers. "
L = []
def d(nom, ref, p, l=640, h=640): L.append({"nom": nom, "refs": [ref], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
T = f"{Z}/nb_epicier_tete.png"
d("nb_epicier_tete_ouvert", T, "Change only the mouth under the moustache: his mouth is now wide open in a round talking shape, dark inside with a bit of tongue visible, as if saying the sound 'ah'." + M)
d("nb_epicier_tete_joie", T, "Change only the expression: he is now very happy and delighted, eyebrows raised high, bright wide open cheerful eyes with big pupils, and a big closed smile curving up under the moustache, lips together." + M)
d("nb_epicier_sansbras", f"{B}/nb_epicier_corps.png", "Remove both arms completely: no sleeves, no forearms, no hands. Only the sleeveless body remains: the grey shirt collar, the shirt on the shoulders and the complete white apron, plain and empty in front, closed by a complete dark ink outline on both sides from the shoulders down. Plain white background where the arms were outside of the body.", 832, 768)
d("nb_epicier_tete_o", T, "Change only the mouth under the moustache: his mouth is now a small round O, as if saying the sound 'oo'." + M)
d("nb_epicier_tete_mi", T, "Change only the mouth under the moustache: his mouth is now slightly open, a small flat opening, as if saying the sound 'eh'." + M)
d("nb_epicier_tete_surpris", T, "Change only the eyes and eyebrows: both eyes are now extremely wide open and perfectly round with tiny pupils, very surprised, eyebrows raised very high." + M)
L.append({"nom": "nb_decor_objets", "refs": [], "prompt": STYLE + "The inside of a simple 1930s French village shop window display, seen exactly from the front: a large plain light wall, and one long wooden shelf across the middle of the picture. On this shelf, well separated from each other, exactly three objects side by side: on the left a small coffee grinder, in the middle a big old wooden radio, on the right a shiny gramophone with a large horn. Large empty plain wall above the objects. Empty wooden floor in the lower third.", "l": 832, "h": 1472, "graine": 25})
L.append({"nom": "nb_decor_magasin", "refs": [], "prompt": STYLE + "The inside of a big modern supermarket today, seen exactly from the front, in perspective: one long wide aisle going far away in the middle, tall shelves full of products on the left and on the right, blank empty white price labels on the edges of the shelves, ceiling with long neon lights, shiny clean floor. The lower third of the picture is the empty floor of the aisle.", "l": 832, "h": 1472, "graine": 26})
json.dump(L, open(f"{ICI}/ep99_4.json", "w"), indent=1); print(len(L), "dessins")
# reprise du visage heureux (les sourcils étaient restés tristes) → ep99_5.json
N = [dict(L[0], nom=n, prompt=f"{p} {G}", graine=g) for n, p, g in (
    ("nb_epicier_tete_rire", "Change only the expression of the face: he is now a very happy laughing man. His two white eyebrows are now two high round arches, raised far above the glasses, no worried wrinkles on the forehead. His eyes are wide open, cheerful, looking to the right. Under the moustache his mouth is a big open happy smile, curved upwards, with a row of white upper teeth." + M, 3),
    ("nb_epicier_tete_sourire", "Change only the expression of the face: he is now a proud and cheerful man. His two white eyebrows are now two high round arches, raised far above the glasses, smooth forehead. Under the moustache his closed mouth is a wide simple smile line curved upwards, with small round smiling cheeks." + M, 5))]
json.dump(N, open(f"{ICI}/ep99_5.json", "w"), indent=1)
