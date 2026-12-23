"""Liste des dessins de la scène d'essai « grille-pain » (écrit poses.json). Fiches : anim_code/ref/*.png"""
import json, os
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "anim_code/ref")
F, M = f"{R}/renard_face.png", f"{R}/mouton_face.png"
STYLE = "Keep exactly the same drawing style as the reference image: same line thickness, same soft shading, same colors, same fabric texture, same face design. Very expressive exaggerated cartoon pose with a strong line of action. Full body visible, plain pure white background, no shadow on the ground, no text."
RN = "The exact same fox character as in the reference image, same face, same long pointed ears, same half-closed sly eyes and thick dark eyebrows, same dark brown pinstripe three-piece suit, orange tie, white pocket square, gold watch chain, brown leather shoes."
MT = "The exact same sheep character as in the reference image, same round face, same small sheep nose, same big round brown eyes, same thick eyebrows, same cream curly wool, big orange tweed newsboy cap, floppy ears, orange herringbone vest and trousers, cream shirt, red bow tie, brown leather shoes."
TOAST = "a small shiny chrome bread toaster with two slices of golden toast sticking out of the top"
G = "three-quarter view, his face and body turned toward the left side of the picture"
D_ = "three-quarter view, his face and body turned toward the right side of the picture"
# --- 1. dessins clés, d'après les fiches
D = [
 ("renard_croise", F, f"{RN} He stands with his arms crossed on his chest. His head keeps the same shape as in the reference image and is only slightly turned toward the right side of the picture, both eyes fully visible, relaxed high arched eyebrows, half-closed sly eyes, charming amused closed-mouth smile. {STYLE}"),
]
DECOR = "Painted background for a hand-drawn 2D animated cartoon, no characters, no people, no animals, no text. A cozy retro 1930s living room seen from the front: deep teal patterned wallpaper, dark wood wainscoting, a big old wooden television set with rounded screen on legs at the far left, a floor lamp with a yellow fringed lampshade at the far right, red velvet curtains at the right edge, a round brass porthole mirror on the wall, a patterned red rug on a wooden floor. The center of the room is empty. Clean dark outlines, warm soft cel shading, warm evening light, wide empty floor in the foreground."
L = [{"nom": n, "refs": [r], "prompt": p, "l": 832, "h": 1216, "ref_h": 1024, "graine": 2} for n, r, p in D]
L.append({"nom": "decor_salon", "refs": [], "prompt": DECOR, "l": 1088, "h": 1360, "graine": 3})

L.append({"nom": "decor_haut", "refs": [f"{os.path.dirname(os.path.abspath(__file__))}/zones/decor_haut.png"], "l": 832, "h": 1472, "ref_h": 1136, "graine": 1, "prompt":
  "Extend this picture vertically. Keep the room in the middle exactly identical, same position, same size, same colors. Fill the white area at the top: the back wall ceiling continues upward as a plain warm beige plaster ceiling with wooden crown moulding at the sides, and a small old brass chandelier hanging from the ceiling. Fill the white area at the bottom: the dark wooden floor planks continue toward the viewer. No white area left, no characters, no text. Same hand-drawn cartoon style, clean dark outlines."})
# --- 2. dessins suivants : on redessine SEULEMENT une zone du dessin clé (le reste ne bouge pas d'un pixel)
# zones (x, y, l, h) dans le dessin clé -> taille de travail
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f"{ICI}/zones", exist_ok=True)
Z = {"mouton_presente": {"tete": ((190, 10, 512, 512), (640, 640)), "buste": ((0, 0, 832, 768), (832, 768))},
     "renard_croise": {}}
GARDE = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same clothes, plain white background."
V = [
 ("mouton_presente", "tete", "ferme", "Change only the mouth: his mouth is now closed in a small proud smile."),
 ("mouton_presente", "tete", "mi", "Change only the mouth: his mouth is now only slightly open, a small flat opening, as if saying the sound 'eh'."),
 ("mouton_presente", "tete", "o", "Change only the mouth: his mouth is now a small round O, as if saying the sound 'oo'."),
 ("mouton_presente", "tete", "yeux", "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking."),
 ("mouton_presente", "buste", "tendu", "Change only the arm on the right: he now stretches this arm forward and his index finger almost touches the toaster."),
 ("mouton_presente", "buste", "serre", "Change the arms: he now hugs the toaster tightly against his chest with both arms, big proud happy open-mouth smile. Same head position, same legs."),
 ("mouton_presente", "buste", "demi", "Change the arms: he is bringing the toaster back toward himself, now holding it with both hands halfway in front of his chest, arms half bent, happy smile. The two slices of golden toast are still sticking out of the top of the toaster. Same head position, same legs."),
 ("mouton_presente", "buste", "doute", "Change the expression and the arms: he now holds the toaster with both hands close to his belly, eyes very wide open with tiny pupils, small worried wobbly closed mouth, ears drooping down, one drop of sweat on his cheek. Same head position, same legs."),
 ("mouton_serre", "tete", "ferme", "Change only the mouth: his mouth is now closed in a big proud smile."),
 ("mouton_serre", "tete", "mi", "Change only the mouth: his smiling mouth is now only slightly open, showing a little of the upper teeth."),
 ("mouton_serre", "tete", "o", "Change only the mouth: his mouth is now a small round O, as if saying the sound 'oo'."),
 ("mouton_doute", "tete", "yeux", "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking."),
 ("renard_croise", "tete", "ouvert", "Change only the mouth: his mouth is now open, talking, lower jaw down, showing a bit of tongue."),
 ("renard_croise", "tete", "mi", "Change only the mouth: his mouth is now only slightly open, talking."),
 ("renard_croise", "tete", "o", "Change only the mouth: his mouth is now a small round O, as if saying the sound 'oo'."),
 ("renard_croise", "tete", "yeux", "Change only the eyes: both his eyes are now fully closed, eyelids down, blinking."),
 ("renard_croise", "tete", "sourcil", "Change only the eyebrows and eyes: one eyebrow is now raised very high in doubt, the eyes look toward the right side of the picture."),
 ("renard_croise", "buste", "demi", "Change only the arms: he is uncrossing his arms, one forearm half raised in front of his chest with a relaxed hand, the other arm going down along his body. Same head, same legs."),
 ("renard_croise", "buste", "doigt", "Change only the arms: he now holds one forearm out to the right side of the picture, away from his body, hand at chest height, index finger raised pointing up, the hand is far from his face and does not touch or cover his head, neck or tie. The other arm hangs relaxed along his body. Same head, same legs."),
]
# --- dessins clés tirés d'un autre dessin (buste collé sur les mêmes jambes) : (nouveau, base, variante)
DERIVES = [("mouton_serre", "mouton_presente", "serre"), ("mouton_doute", "mouton_presente", "doute")]
BRUT = os.environ.get("BRUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "brut"))
import numpy as np
def fondu_bas(base, var, y0, y1):
    """Garde les jambes de la base : la variante remplace le haut, avec un fondu entre y0 et y1."""
    b, v = np.asarray(base, np.float32), np.asarray(base, np.float32).copy(); a = np.asarray(var, np.float32); v[:a.shape[0], :a.shape[1]] = a
    m = np.clip((y1 - np.arange(b.shape[0])) / (y1 - y0), 0, 1)[:, None, None]; return Image.fromarray((b * (1 - m) + v * m).clip(0, 255).astype(np.uint8))
Z["mouton_serre"] = Z["mouton_doute"] = {"tete": Z["mouton_presente"]["tete"]}
Z["renard_croise"] = {"tete": ((200, 0, 416, 416), (640, 640)), "buste": ((0, 0, 832, 832), (832, 832))}
for n, b, v in DERIVES:
    f = f"{BRUT}/{b}_buste_{v}.png"
    if os.path.exists(f) and not os.path.exists(f"{ICI}/cles/{n}.png"):
        fondu_bas(Image.open(f"{ICI}/cles/{b}.png").convert("RGB"), Image.open(f).convert("RGB"), 690, 750).save(f"{ICI}/cles/{n}.png")
for b, z, n, p in V:
    if not os.path.exists(f"{ICI}/cles/{b}.png"): continue
    (x, y, l, h), (tl, th) = Z[b][z]; f = f"{ICI}/zones/{b}_{z}.png"
    if not os.path.exists(f): Image.open(f"{ICI}/cles/{b}.png").convert("RGB").crop((x, y, x + l, y + h)).resize((tl, th), Image.LANCZOS).save(f)
    L.append({"nom": f"{b}_{z}_{n}", "refs": [f], "prompt": f"{p} {GARDE}", "l": tl, "h": th, "ref_h": th, "graine": 1})
json.dump(L, open(f"{ICI}/poses.json", "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": print(len(L), [d["nom"] for d in L if not os.path.exists(f"{BRUT}/{d['nom']}.png")])
